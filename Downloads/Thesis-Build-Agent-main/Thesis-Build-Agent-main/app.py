"""Streamlit interface for generating a thesis ZIP with Gemini."""
from io import BytesIO
from datetime import datetime, timezone
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import zipfile

import streamlit as st

from config import CONFIG


ROOT = Path(__file__).resolve().parent
BASE_CONFIG = CONFIG
MODELS = BASE_CONFIG["models"]
DEFAULT_MODEL = BASE_CONFIG["model"]
ALLOWED_PAPER_TYPES = {".pdf", ".docx", ".tex", ".bib"}
MAX_PAPERS = 30
MAX_UPLOAD_BYTES = 100 * 1024 * 1024
MAX_TEMPLATE_UNPACKED_BYTES = 250 * 1024 * 1024
MAX_OUTPUT_ZIP_BYTES = 100 * 1024 * 1024
MAX_TEMPLATE_FILES = 2000
WORKFLOW_TIMEOUT_SECONDS = 1800
MAX_REQUESTS_PER_DAY = 25
_JOB_LOCK = threading.Lock()
_RATE_LOCK = threading.Lock()
_RATE_DAY = None
_DAILY_REQUESTS = 0


def context_tokens_for_model(model):
    return BASE_CONFIG.get("model_context_tokens", {}).get(
        model, BASE_CONFIG["context_tokens"]
    )


def master_tex_candidates(archive_bytes):
    """Find template master files that the existing LaTeX builder can use."""
    with zipfile.ZipFile(BytesIO(archive_bytes)) as archive:
        infos = archive.infolist()
        if len(infos) > MAX_TEMPLATE_FILES:
            raise ValueError(f"Template ZIP exceeds {MAX_TEMPLATE_FILES} files.")
        if sum(info.file_size for info in infos) > MAX_TEMPLATE_UNPACKED_BYTES:
            raise ValueError("Unpacked template exceeds the 250 MB limit.")
        candidates = []
        for info in infos:
            relative = PurePosixPath(info.filename)
            if (
                info.is_dir()
                or not relative.parts
                or "\\" in info.filename
                or relative.is_absolute()
                or any(
                    part in ("", ".", "..") or ":" in part
                    for part in relative.parts
                )
                or info.file_size > 4 * 1024 * 1024
                or Path(info.filename).suffix.lower() != ".tex"
            ):
                continue
            try:
                text = archive.read(info).decode("utf-8", errors="ignore")
            except (UnicodeDecodeError, KeyError):
                continue
            has_document = r"\documentclass" in text
            has_chapters = "%%CHAPTERS%%" in text or re.search(
                r"\\(?:input|include)\s*\{\s*chapters[/\\]chapter\d+(?:\.tex)?\s*\}",
                text,
                re.IGNORECASE,
            )
            if has_document and has_chapters:
                candidates.append(info.filename)
        return sorted(candidates)


def extract_template(archive_bytes, destination, master_file):
    """Extract a bounded template ZIP without allowing traversal or symlinks."""
    destination = Path(destination).resolve()
    seen = set()
    total_size = 0
    total_written = 0
    with zipfile.ZipFile(BytesIO(archive_bytes)) as archive:
        infos = archive.infolist()
        if len(infos) > MAX_TEMPLATE_FILES:
            raise ValueError(f"Template ZIP exceeds {MAX_TEMPLATE_FILES} files.")
        for info in infos:
            name = info.filename
            relative = PurePosixPath(name)
            if (
                not name
                or "\\" in name
                or relative.is_absolute()
                or not relative.parts
                or any(
                    part in ("", ".", "..")
                    or ":" in part
                    or part.endswith((".", " "))
                    for part in relative.parts
                )
            ):
                raise ValueError(f"Unsafe path in template ZIP: {name!r}")
            normalized = relative.as_posix().casefold()
            if normalized in seen:
                raise ValueError(f"Duplicate template path: {name}")
            seen.add(normalized)
            if (info.external_attr >> 16) & 0o170000 == 0o120000:
                raise ValueError(f"Template ZIP contains a symbolic link: {name}")
            total_size += info.file_size
            if total_size > MAX_TEMPLATE_UNPACKED_BYTES:
                raise ValueError("Unpacked template exceeds the 250 MB limit.")
            target = (destination / Path(*relative.parts)).resolve()
            if target != destination and destination not in target.parents:
                raise ValueError(f"Unsafe path in template ZIP: {name!r}")
            if info.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(info) as source, target.open("xb") as output:
                while True:
                    chunk = source.read(64 * 1024)
                    if not chunk:
                        break
                    total_written += len(chunk)
                    if total_written > MAX_TEMPLATE_UNPACKED_BYTES:
                        raise ValueError(
                            "Unpacked template exceeds the 250 MB limit."
                        )
                    output.write(chunk)

    master_relative = PurePosixPath(master_file)
    if (
        not master_relative.parts
        or master_relative.is_absolute()
        or any(
            part in ("", ".", "..") or ":" in part
            for part in master_relative.parts
        )
        or master_relative.as_posix().casefold() not in seen
    ):
        raise ValueError(f"Invalid master LaTeX path: {master_file!r}")
    master_path = (destination / Path(*master_relative.parts)).resolve()
    if destination not in master_path.parents or not master_path.is_file():
        raise ValueError(f"Master LaTeX file not found in template ZIP: {master_file}")
    return master_path


def template_config_path(master_file):
    """Return the job-relative POSIX path stored in the job config."""
    return (PurePosixPath("input/template") / PurePosixPath(master_file)).as_posix()


def create_output_zip(output_directory):
    """Package the generated template tree with stable relative paths."""
    output_directory = Path(output_directory)
    files = sorted(path for path in output_directory.rglob("*") if path.is_file())
    if not files:
        raise ValueError("The workflow did not produce any output files.")
    buffer = BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            arcname = path.relative_to(output_directory).as_posix()
            with path.open("rb") as source, archive.open(
                arcname, "w", force_zip64=True
            ) as target:
                while True:
                    chunk = source.read(64 * 1024)
                    if not chunk:
                        break
                    target.write(chunk)
                    if buffer.tell() > MAX_OUTPUT_ZIP_BYTES:
                        raise ValueError("Generated ZIP exceeds the 100 MB limit.")
    return buffer.getvalue()


def write_papers(uploads, destination):
    if not uploads:
        raise ValueError("Upload at least one research paper.")
    if len(uploads) > MAX_PAPERS:
        raise ValueError(f"Upload no more than {MAX_PAPERS} files at a time.")

    total_size = 0
    used_names = set()
    destination.mkdir(parents=True, exist_ok=True)
    for upload in uploads:
        filename = PureWindowsPath(upload.name).name
        suffix = Path(filename).suffix.lower()
        if not filename or suffix not in ALLOWED_PAPER_TYPES:
            raise ValueError(
                "Research uploads must be PDF, DOCX, TEX, or BIB files."
            )
        content = upload.getvalue()
        total_size += len(content)
        if total_size > MAX_UPLOAD_BYTES:
            raise ValueError("Research uploads exceed the 100 MB total limit.")
        base = Path(filename).stem
        candidate = filename
        index = 2
        while candidate.casefold() in used_names:
            candidate = f"{base}_{index}{suffix}"
            index += 1
        used_names.add(candidate.casefold())
        (destination / candidate).write_bytes(content)


def get_api_key():
    try:
        key = st.secrets.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY")
    except FileNotFoundError:
        key = os.environ.get("GEMINI_API_KEY")
    return key.strip() if key and key.strip() else None


def reserve_daily_request():
    global _RATE_DAY, _DAILY_REQUESTS
    today = datetime.now(timezone.utc).date()
    with _RATE_LOCK:
        if _RATE_DAY != today:
            _RATE_DAY = today
            _DAILY_REQUESTS = 0
        if _DAILY_REQUESTS >= MAX_REQUESTS_PER_DAY:
            raise ValueError(
                "This app has reached its 25-submission daily limit. "
                "Please try again "
                "tomorrow."
            )
        _DAILY_REQUESTS += 1


def friendly_generation_error(details, model=DEFAULT_MODEL):
    lowered = details.casefold()
    if any(
        message in lowered
        for message in ("api key not valid", "invalid api key", "api_key_invalid")
    ) or any(
        message in lowered
        for message in ("unauthenticated", "permission_denied", "401", "403")
    ):
        return (
            "Gemini rejected the API key or denied access. Check the key in "
            ".streamlit/secrets.toml and model access, then try again."
        )
    if (
        "model" in lowered
        and any(
            message in lowered
            for message in (
                "not found",
                "not available",
                "not supported",
                "invalid_argument",
            )
        )
    ) or "404" in lowered or "not_found" in lowered:
        return (
            f"Gemini could not access model {model}. Check the model name and "
            "that it is available to your API key. Try another model in the "
            f"selector. Google API detail: {details}"
        )
    if "429" in lowered or "resource_exhausted" in lowered or "quota" in lowered:
        return (
            "Gemini reported a quota or rate limit. This workflow makes multiple "
            "model requests per paper; wait briefly and retry with fewer papers if "
            "needed. Google API detail: "
            f"{details}"
        )
    return f"Thesis generation failed:\n{details}"


def validate_gemini_access(api_key, model=DEFAULT_MODEL):
    from google import genai
    from google.genai.errors import APIError

    client = genai.Client(api_key=api_key)
    try:
        client.models.get(model=model)
    except APIError as error:
        raise RuntimeError(friendly_generation_error(str(error), model)) from error
    finally:
        client.close()


JOB_PREFIX = "thesis-agent-"


def discard_job():
    job = st.session_state.pop("job", None)
    if job:
        shutil.rmtree(job, ignore_errors=True)
    for key in ("outline", "result_zip", "log"):
        st.session_state.pop(key, None)


def remove_stale_jobs(max_age=3 * 3600):
    for path in Path(tempfile.gettempdir()).glob(JOB_PREFIX + "*"):
        if path.is_dir() and time.time() - path.stat().st_mtime > max_age:
            shutil.rmtree(path, ignore_errors=True)


def update_config(job, **values):
    path = job / "job_config.json"
    config = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    config.update(values)
    path.write_text(json.dumps(config, indent=2), encoding="utf-8")


def create_job(papers, template_zip, master_file, model, metadata):
    if model not in MODELS:
        raise ValueError(f"Unsupported Gemini model: {model}")
    job = Path(tempfile.mkdtemp(prefix=JOB_PREFIX))
    try:
        write_papers(papers, job / "input" / "papers")
        extract_template(template_zip, job / "input" / "template", master_file)
        config = {k: v for k, v in BASE_CONFIG.items()
                  if k not in {"models", "model_context_tokens"}}
        config.update(metadata)
        config.update(model=model,
                      context_tokens=context_tokens_for_model(model),
                      template=template_config_path(master_file))
        update_config(job, **config)
    except Exception:
        shutil.rmtree(job, ignore_errors=True)
        raise
    return job


def run_stage(job, stage):
    api_key = get_api_key()
    if not api_key:
        raise ValueError("Gemini API key is missing.")
    config = json.loads((job / "job_config.json").read_text(encoding="utf-8"))
    validate_gemini_access(api_key, config["model"])
    if not _JOB_LOCK.acquire(blocking=False):
        raise RuntimeError("Another request is being processed. Try again soon.")
    try:
        os.utime(job)
        result = subprocess.run(
            [sys.executable, str(ROOT / "thesis.py"), stage],
            cwd=job,
            env={**os.environ, "GEMINI_API_KEY": api_key, "PYTHONUTF8": "1"},
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=WORKFLOW_TIMEOUT_SECONDS,
            check=False,
        )
    except subprocess.TimeoutExpired as error:
        raise RuntimeError("Stage exceeded the 30-minute limit.") from error
    finally:
        _JOB_LOCK.release()
    if result.returncode:
        details = (result.stderr or result.stdout or "No output")[-6000:]
        raise RuntimeError(friendly_generation_error(details, config["model"]))
    return result.stdout


def load_outline(job):
    data = json.loads((job / "work" / "outline.json").read_text(encoding="utf-8"))
    try:
        return {"chapters": [
            {"title": str(c["title"]),
             "sections": [str(s) for s in c["sections"]],
             "papers": list(c.get("papers") or [])}
            for c in data["chapters"]
        ]}
    except (KeyError, TypeError) as error:
        raise ValueError("Gemini returned a malformed outline. Try again.") from error


def set_outline(plan):
    st.session_state["outline"] = plan
    # New widget keys, so old values are not reused.
    st.session_state["version"] = st.session_state.get("version", 0) + 1


def review_outline(job):
    st.subheader("Step 2: Review the outline")
    st.caption("The last chapter is written as the thesis-wide conclusion.")
    papers = sorted(p.stem for p in (job / "work" / "digests").glob("*.md"))
    rows = []
    for i, ch in enumerate(st.session_state["outline"]["chapters"]):
        key = f"{st.session_state['version']}_{i}"
        with st.expander(f"Chapter {i + 1}: {ch['title']}"):
            order = st.number_input("Order (1.5 goes between 1 and 2)",
                                    value=float(i + 1), key=f"o{key}")
            title = st.text_input("Title", ch["title"], key=f"t{key}")
            sections = st.text_area("Sections (one per line)",
                                    "\n".join(ch["sections"]), key=f"s{key}")
            chosen = st.multiselect(
                "Source papers (empty = all)", papers,
                [p for p in ch["papers"] if p in papers], key=f"p{key}")
            if not st.checkbox("Remove chapter", key=f"r{key}"):
                rows.append((order, i, {
                    "title": title.strip(),
                    "sections": [s.strip() for s in sections.splitlines()
                                 if s.strip()],
                    "papers": chosen,
                }))
    edited = {"chapters": [r[2] for r in sorted(rows, key=lambda r: r[:2])]}

    if st.button("Add chapter"):
        chapters = edited["chapters"]
        chapters.insert(max(len(chapters) - 1, 0), {
            "title": "New chapter", "sections": ["New section"], "papers": []})
        set_outline(edited)
        st.rerun()

    feedback = st.text_area("Or tell Gemini what to change")
    redo = st.button("Regenerate outline")
    approve = st.button("Approve and write thesis", type="primary")
    if not (redo or approve):
        return
    if not edited["chapters"] or any(
        not c["title"] or not c["sections"] for c in edited["chapters"]
    ):
        st.error("Every chapter needs a title and at least one section.")
        return
    if redo and not feedback.strip():
        st.error("Enter your feedback first.")
        return
    try:
        (job / "work" / "outline.json").write_text(
            json.dumps(edited, indent=2), encoding="utf-8")
        st.session_state.pop("result_zip", None)
        with st.spinner("Working..."):
            if redo:
                update_config(job, outline_feedback=feedback.strip())
                run_stage(job, "outline")
                set_outline(load_outline(job))
                st.rerun()
            st.session_state["log"] = run_stage(job, "finish")
            st.session_state["result_zip"] = create_output_zip(job / "output")
    except (ValueError, RuntimeError, OSError) as error:
        st.error(str(error))


def main():
    st.set_page_config(page_title="Thesis Assistant", page_icon="📚")
    st.title("Thesis Writing Assistant with Google Gemini")
    remove_stale_jobs()
    st.write(
        "Upload research papers and a complete LaTeX template ZIP. The app "
        "generates a thesis draft and returns the updated template as a ZIP."
    )
    st.warning(
        "Text extracted from your uploads is sent to the selected Google Gemini "
        "model; uploaded files stay on the server while you review the outline, "
        "until you click Start over or old jobs are cleaned up. Avoid "
        "confidential material unless you have reviewed Google AI Studio's data "
        "terms. This public app uses the operator's API key and quota, permits "
        "one generation at a time, and has a 25-submission daily limit per "
        "running instance. Configure Google-side quotas too."
    )
    api_key = get_api_key()
    if not api_key:
        st.error(
            "Gemini API key is not configured. Open .streamlit/secrets.toml and "
            "replace the empty value with your key. If the file is missing, copy "
            ".streamlit/secrets.toml.example to create it, then reload this app."
        )
        st.code(
            'GEMINI_API_KEY = "PASTE_YOUR_GOOGLE_AI_STUDIO_KEY_HERE"',
            language="toml",
        )

    papers = st.file_uploader(
        "Research papers (PDF, DOCX, TEX, BIB)",
        type=["pdf", "docx", "tex", "bib"],
        accept_multiple_files=True,
        key="papers_upload",
        on_change=discard_job,
    )
    template_upload = st.file_uploader(
        "Complete LaTeX template project (ZIP)",
        type=["zip"],
        key="template_upload",
        on_change=discard_job,
    )

    master_choices = []
    template_bytes = template_upload.getvalue() if template_upload else b""
    if template_bytes:
        try:
            master_choices = master_tex_candidates(template_bytes)
        except (OSError, ValueError, zipfile.BadZipFile, RuntimeError) as error:
            st.error(f"Could not read the template ZIP: {error}")
    if master_choices:
        master_file = st.selectbox("Master LaTeX file", master_choices)
    else:
        master_file = ""
        if template_upload:
            st.error(
                "No master .tex file with a document class and chapter inputs "
                "was found in the template ZIP."
            )

    with st.form("generation_form"):
        model = st.selectbox(
            "Gemini model",
            MODELS,
            index=MODELS.index(DEFAULT_MODEL),
            help="Check that your API key can use the selected model.",
        )
        title = st.text_input("Thesis title", value=BASE_CONFIG["title"])
        field = st.text_input("Research field", value=BASE_CONFIG["field"])
        author = st.text_input("Author name")
        institute = st.text_input("Institute name")
        supervisors = st.text_area("Supervisor names (one per line)")
        notes = st.text_area("Optional author notes")
        submitted = st.form_submit_button(
            "Step 1: Generate outline", disabled=not api_key
        )

    if submitted:
        discard_job()
        if not title.strip():
            st.error("Enter a thesis title.")
        elif not template_bytes or not master_file:
            st.error("Upload a valid template ZIP and select its master .tex file.")
        else:
            try:
                with st.spinner("Reading papers and planning..."):
                    values = dict(title=title, field=field, author=author,
                                  institute=institute, supervisors=supervisors,
                                  notes=notes)
                    job = create_job(
                        papers or [], template_bytes, master_file, model,
                        {k: v.strip() for k, v in values.items()},
                    )
                    st.session_state["job"] = job
                    reserve_daily_request()
                    run_stage(job, "plan")
                    set_outline(load_outline(job))
            except (ValueError, RuntimeError, OSError) as error:
                st.error(str(error))

    job = st.session_state.get("job")
    if job and not job.exists():
        discard_job()
        st.warning("The job expired. Please start again.")
    elif job and "outline" in st.session_state:
        review_outline(job)

    if st.session_state.get("result_zip"):
        st.success("Your thesis draft is ready.")
        with st.expander("Check report"):
            st.code(st.session_state["log"])
        st.download_button(
            "Download thesis ZIP",
            data=st.session_state["result_zip"],
            file_name="thesis-output.zip",
            mime="application/zip",
        )
    if st.session_state.get("job"):
        st.button("Start over", on_click=discard_job)


if __name__ == "__main__":
    main()