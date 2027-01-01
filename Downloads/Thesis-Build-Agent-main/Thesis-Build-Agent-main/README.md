# Thesis Agent

Thesis Agent converts source papers into a thesis draft using Google Gemini
models.

## Hosted Streamlit app

The app accepts up to 30 `.pdf`, `.docx`, `.tex`, and `.bib` source files, plus a
ZIP of a complete LaTeX template project. The combined source uploads are limited
to 100 MB; the uncompressed template is limited to 250 MB and the generated ZIP
to 100 MB. The template ZIP must contain a master `.tex` file with a
`\documentclass` and either `%%CHAPTERS%%` or `chapters/chapterN.tex` inputs.
The app selects the master file, runs all
workflow stages, and returns the updated template tree as a ZIP. It produces
LaTeX source files, not a compiled PDF.
The submitted metadata fills matching placeholders in `.tex` files outside
`chapters/`: `{{THESIS_TITLE}}`, `{{RESEARCH_FIELD}}`, `{{AUTHOR_NAME}}`,
`{{INSTITUTE_NAME}}`, and `{{SUPERVISOR_NAMES}}`. Add the placeholders to the
template where those values should appear; missing placeholders are reported.
Generated LaTeX body paragraphs use justified alignment; chapter heading
alignment remains controlled by the template.

The default is `gemini-3.5-flash-lite`; the model selector also offers
`gemma-4-31b-it` and `gemini-3.5-flash`. Confirm that your Google AI Studio API
key can access the selected model and has enough quota.

### Run locally

From the directory containing `app.py`, create or sync the environment with
Python 3.14:

```powershell
uv sync --python 3.14
```

Open `.streamlit/secrets.toml` and replace the empty value with your key, save,
and reload the app. If that file is missing, copy the example first:

```powershell
Copy-Item .streamlit\secrets.toml.example .streamlit\secrets.toml
notepad .streamlit\secrets.toml
```

The real `secrets.toml` is ignored by Git. You can also set
`$env:GEMINI_API_KEY` in PowerShell. Then start the app:

```powershell
uv run streamlit run app.py
```

Open `http://localhost:8501`. If no key is configured, the app shows a warning
and disables generation. If Google rejects the key, or the model is unavailable
to that key, the app shows Google's API detail and suggests trying another
model from the selector.

### Deploy to Streamlit Community Cloud

1. Push this project to a GitHub repository. Set the app's repository root to
   the directory containing `app.py`, `pyproject.toml`, and `uv.lock`.
2. Choose `app.py` as the Streamlit entry point.
3. In the app's Streamlit Cloud **Settings → Secrets**, add:

   ```toml
   GEMINI_API_KEY = "your-key"
   ```

The app passes the key only to the workflow process; it is not written to the
job configuration or returned in the ZIP. Each job runs in a separate
temporary directory. The job files remain available while you review the
outline and result, and are removed when you start over, change uploads, or
the stale-job cleanup removes jobs older than three hours. The app allows one
active generation at a time, caps each running instance at 25 generation
submissions per UTC day, and stops a job after 30 minutes.
Gemini generation requests are spaced at least five seconds apart for the first
ten requests in a job, then ten seconds apart to reduce free-tier rate limits
and service overload; this can make large jobs take longer, and other apps using
the same Google project share its quota.
Instance-local limits reset on restart, so also set appropriate Google API
quotas/usage alerts before making a shared app public. Uploaded files are
temporarily processed on the app server, and their extracted text is sent to
Google for model generation; review Google's current AI Studio data terms before
accepting sensitive material.

For local app runs, keep the key in `.streamlit/secrets.toml` or set the
`GEMINI_API_KEY` environment variable. To run the staged CLI workflow below,
set the environment variable because the CLI does not read Streamlit secrets.

## 1. Install prerequisites

Install uv if it is not already available:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Then install the project dependencies with `uv sync --python 3.14`. This creates
the project's `.venv` with Python 3.14.

## 2. Prepare the project

Run all commands from the directory that contains `thesis.py`.

- `input/papers/` - source `.pdf`, `.docx`, or `.tex` papers.
- `input/papers/*.bib` - bibliography entries used for citations.
- `input/template/` - the thesis template.
- `config.py` - the shared source for title, field, model options and default,
  context limits, token limit, section length, template path, citation style,
  and author notes. The app and CLI both import these workflow settings from it.

For LaTeX output, set `template` to the master `.tex` file in the complete
template tree. Keep the template's folders and assets there. The build copies
that tree, writes generated chapters into its `chapters/chapterN.tex` files,
and updates only the output copy of the master file to activate chapters in
outline order. Unused numbered chapter files are removed from the output;
other template assets are retained. A `%%CHAPTERS%%` placeholder is also
supported. Generated mathematical notation is normalized for pdfLaTeX, and
new section drafts are instructed to use LaTeX math delimiters.
Pandoc-generated natbib/biblatex citation commands are normalized to the
template-compatible `\cite{}` form.
The source template's page styles, chapter heading style, and front/back matter
are retained; body paragraphs are explicitly justified. Each chapter also gets
a short generated introduction before its first section. The final chapter is
written from summaries of all supplied papers and should synthesize thesis-wide
conclusions, limitations, and future scope without a chapter-by-chapter recap.
Bibliography entries from papers are
merged into the `.bib` file named by the LaTeX master file, preserving the
template's existing references and bibliography setup. The template's master,
front/back matter, styles, and assets are copied into `output/`; generated
chapters replace only the active chapter files in the output copy. For Word
output, set `template` to a `.docx` reference template.

## 3. Run the workflow

Run the stages in order:

```powershell
uv run thesis.py ingest
uv run thesis.py digest
uv run thesis.py outline
# Review and edit work/outline.json before continuing.
uv run thesis.py write
uv run thesis.py check
uv run thesis.py build
```

For convenience, `uv run thesis.py plan` runs ingest, digest, and outline;
review `work/outline.json` before continuing with `uv run thesis.py finish`,
which runs write, check, and build. `uv run thesis.py run` runs every stage
without pausing for outline review.

### Stage details

| Stage | Command | Result |
| --- | --- | --- |
| Ingest | `uv run thesis.py ingest` | Converts source papers to Markdown in `work/papers_md/`, replacing previous conversions and removing stale ones. |
| Digest | `uv run thesis.py digest` | Recreates summaries in `work/digests/` and removes summaries for papers no longer present. |
| Outline | `uv run thesis.py outline` | Creates `work/outline.json`. Edit it to change chapters, section names, or source-paper assignments. |
| Write | `uv run thesis.py write` | Generates missing chapter introductions and sections in `work/sections/`; existing drafts are preserved. |
| Check | `uv run thesis.py check` | Reports numbers absent from the papers, unknown citation keys, open TODOs, text overlap with the papers, and LaTeX math/Unicode validation results; prints findings without writing files. |
| Build | `uv run thesis.py build` | Copies the complete LaTeX template tree and replaces chapter files corresponding to the outline; unused numbered chapter files are removed from the output, while other template assets remain. Only outline chapters are activated in the output master. Paper references are merged into the template bibliography. Stale files not in the template or current build are removed. |

## 4. Regenerate content

The outline and section drafts are preserved for hand editing. Ingest, digest,
and build refresh their generated files each time they run. `write` creates only
missing sections and keeps existing drafts, including hand-edited ones.

- Delete `work/outline.json` to request a new LLM-generated outline.
- Delete a section such as `work/sections/ch01_s02.md` to generate it again.
- If you change a section title in `work/outline.json`, delete its existing
  numbered draft as well; `write` preserves existing drafts rather than
  assuming they match the revised title.
- Delete a chapter introduction such as `work/sections/ch01_intro.md` to generate
  it again.
- Run `uv run thesis.py check` to recheck the current content; this stage does not
  create or overwrite files.

The `check` stage is a review aid, not proof of correctness or a LaTeX compiler.
Always compile the output with the engine and bibliography tool required by the
template, and verify facts, numbers, citations, placeholders, and copied-text
results manually. The LaTeX conversion rejects unmatched math delimiters,
unbalanced math braces, and unsupported Unicode symbols rather than silently
writing likely-invalid output. Math-like text inside Markdown code is left
literal; correct the source draft if the check reports an error.
