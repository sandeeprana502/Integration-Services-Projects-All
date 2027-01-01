"""Helpers for producing pdfLaTeX-compatible LaTeX from generated Markdown."""
import re
import unicodedata


MATH_SYMBOLS = {
    "α": r"\alpha", "β": r"\beta", "γ": r"\gamma", "δ": r"\delta",
    "ε": r"\epsilon", "ζ": r"\zeta", "η": r"\eta", "θ": r"\theta",
    "ι": r"\iota", "κ": r"\kappa", "λ": r"\lambda", "μ": r"\mu",
    "ν": r"\nu", "ξ": r"\xi", "ο": "o", "π": r"\pi", "ρ": r"\rho",
    "σ": r"\sigma", "τ": r"\tau", "υ": r"\upsilon", "φ": r"\phi",
    "χ": r"\chi", "ψ": r"\psi", "ω": r"\omega",
    "Γ": r"\Gamma", "Δ": r"\Delta", "∆": r"\Delta", "Θ": r"\Theta",
    "Λ": r"\Lambda", "Ξ": r"\Xi", "Π": r"\Pi", "Σ": r"\Sigma",
    "Υ": r"\Upsilon", "Φ": r"\Phi", "Ψ": r"\Psi", "Ω": r"\Omega",
    "∈": r"\in", "≤": r"\leq", "≥": r"\geq", "≠": r"\neq",
    "≈": r"\approx", "×": r"\times", "·": r"\cdot", "→": r"\to",
    "←": r"\leftarrow", "↔": r"\leftrightarrow", "∑": r"\sum",
    "∞": r"\infty", "∂": r"\partial", "∇": r"\nabla", "±": r"\pm",
    "∝": r"\propto", "∩": r"\cap", "∪": r"\cup", "∅": r"\emptyset",
    "≡": r"\equiv", "∼": r"\sim", "∀": r"\forall", "∃": r"\exists",
    "∧": r"\land", "∨": r"\lor", "∴": r"\therefore", "−": "-",
}

TEXT_SYMBOLS = {
    "–": "--", "—": "---", "…": r"\ldots{}", "“": "``", "”": "''",
    "‘": "`", "’": "'", "\u00a0": "~", "©": r"\copyright{}",
    "®": r"\textregistered{}",
}
CODE_BLOCK = re.compile(r"(?m)^(```|~~~)[^\n]*\n.*?^\1[ \t]*$", re.DOTALL)
CODE_SPAN = re.compile(r"(`+)[^\n]*?\1")
MATH_SEGMENT = re.compile(
    r"((?<!\\)\$\$.*?(?<!\\)\$\$|(?<!\\)\$(?!\$)[^$\n]*(?<!\\)\$|"
    r"\\\[.*?\\\]|\\\(.*?\\\))",
    re.DOTALL,
)
GREEK_CHARACTERS = "".join(
    char for char in MATH_SYMBOLS if char.isalpha() or char == "∆"
)
GREEK_CLASS = re.escape(GREEK_CHARACTERS)
SCRIPT = re.compile(r"([A-Za-z" + GREEK_CLASS + r"]+)<(sub|sup)>([^<>]+)</\2>")
GREEK_VARIABLE = re.compile(r"([" + GREEK_CLASS + r"])([A-Za-z0-9]+)")
SUPERSCRIPTS = {
    "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5",
    "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "⁺": "+", "⁻": "-",
    "⁼": "=", "⁽": "(", "⁾": ")", "ⁱ": "i", "ⁿ": "n",
    "ᵃ": "a", "ᵇ": "b", "ᶜ": "c", "ᵈ": "d", "ᵉ": "e", "ᶠ": "f",
    "ᵍ": "g", "ʰ": "h", "ʲ": "j", "ᵏ": "k", "ˡ": "l", "ᵐ": "m",
    "ᵒ": "o", "ᵖ": "p", "ʳ": "r", "ˢ": "s", "ᵗ": "t", "ᵘ": "u",
    "ᵛ": "v", "ʷ": "w", "ˣ": "x", "ʸ": "y", "ᶻ": "z",
}
SUBSCRIPTS = {
    "₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4", "₅": "5",
    "₆": "6", "₇": "7", "₈": "8", "₉": "9", "₊": "+", "₋": "-",
    "₌": "=", "₍": "(", "₎": ")", "ₐ": "a", "ₑ": "e", "ₕ": "h",
    "ᵢ": "i", "ⱼ": "j", "ₖ": "k", "ₗ": "l", "ₘ": "m", "ₙ": "n",
    "ₒ": "o", "ₚ": "p", "ᵣ": "r", "ₛ": "s", "ₜ": "t", "ᵤ": "u",
    "ᵥ": "v", "ₓ": "x",
}
UNICODE_SCRIPT = re.compile(
    r"((?:[0-9]+|[A-Za-z" + GREEK_CLASS + r"]))([" +
    re.escape("".join((*SUPERSCRIPTS, *SUBSCRIPTS))) + r"]+)"
)
BRACKETED_UNICODE_SCRIPT = re.compile(
    r"(\([^()\n]*\)|\[[^\[\]\n]*\]|\|[^|\n]*\|)([" +
    re.escape("".join((*SUPERSCRIPTS, *SUBSCRIPTS))) + r"]+)"
)
LATEX_MATH_COMMAND = re.compile(
    r"\\(leq|geq|neq|in|notin|sqrt|times|cdot|to|leftarrow|"
    r"leftrightarrow|sum|infty|partial|nabla|pm|propto|cap|cup|"
    r"alpha|beta|gamma|delta|epsilon|theta|lambda|mu|pi|rho|sigma|"
    r"phi|omega|Gamma|Delta|Theta|Lambda|Sigma|Phi|Omega)\b"
    r"(?:\s*(?:[_^](?:\{[^{}]*\}|[A-Za-z0-9])))?"
)


def _unicode_script_suffix(text):
    suffix, index = [], 0
    while index < len(text):
        mapping = SUPERSCRIPTS if text[index] in SUPERSCRIPTS else SUBSCRIPTS
        marker = "^" if mapping is SUPERSCRIPTS else "_"
        end = index + 1
        while end < len(text) and text[end] in mapping:
            end += 1
        value = "".join(mapping[char] for char in text[index:end])
        suffix.append(f"{marker}{{{value}}}")
        index = end
    return "".join(suffix)


def _math_content(text):
    def script(match):
        exponent = "^" if match.group(2) == "sup" else "_"
        base = _replace_symbols(match.group(1))
        value = _replace_symbols(match.group(3))
        return f"{base}{exponent}{{{value}}}"

    text = SCRIPT.sub(script, text)
    text = BRACKETED_UNICODE_SCRIPT.sub(
        lambda m: _math_content(m.group(1)) + _unicode_script_suffix(m.group(2)),
        text,
    )
    text = UNICODE_SCRIPT.sub(
        lambda m: _replace_symbols(m.group(1)) + _unicode_script_suffix(m.group(2)),
        text,
    )
    text = GREEK_VARIABLE.sub(
        lambda m: f"{MATH_SYMBOLS[m.group(1)]}_{{{m.group(2)}}}", text
    )
    text = re.sub(r"√\(([^()\n]+)\)",
                  lambda m: r"\sqrt{" + _math_content(m.group(1)) + "}", text)
    return _replace_symbols(text)


def _replace_symbols(text):
    return "".join(MATH_SYMBOLS.get(char, char) for char in text)

def _validate_math_braces(text):
    depth = 0
    for index, char in enumerate(text):
        if char not in "{}":
            continue
        slashes = 0
        previous = index - 1
        while previous >= 0 and text[previous] == "\\":
            slashes += 1
            previous -= 1
        if slashes % 2:
            continue
        depth += 1 if char == "{" else -1
        if depth < 0:
            break
    if depth:
        raise ValueError("Unbalanced braces in a LaTeX math expression.")


def latex_safe_markdown(text):
    """Convert common Unicode math notation to explicit pdfLaTeX math."""
    code = []

    def protect_code(match):
        code.append(match.group(0))
        return f"LATEXCODETOKEN{len(code) - 1}END"

    text = CODE_BLOCK.sub(protect_code, text)
    text = CODE_SPAN.sub(protect_code, text)
    parts = MATH_SEGMENT.split(text)
    for index, part in enumerate(parts):
        if index % 2:
            if part.startswith("$$"):
                opening, closing = "$$", "$$"
            elif part.startswith(r"\["):
                opening, closing = r"\[", r"\]"
            elif part.startswith(r"\("):
                opening, closing = r"\(", r"\)"
            else:
                opening, closing = "$", "$"
            content = part[len(opening):-len(closing)]
            _validate_math_braces(content)
            parts[index] = opening + _math_content(content) + closing
            continue

        if re.search(r"(?<!\\)\$", part):
            raise ValueError("Unmatched LaTeX math delimiter '$'.")

        square_roots = []

        def protect_square_root(match):
            square_roots.append("$\\sqrt{" + _math_content(match.group(1)) + "}$")
            return f"@@LATEXMATH{len(square_roots) - 1}@@"

        part = re.sub(r"√\(([^()\n]+)\)", protect_square_root, part)

        def script(match):
            exponent = "^" if match.group(2) == "sup" else "_"
            base = _replace_symbols(match.group(1))
            value = _replace_symbols(match.group(3))
            return f"${base}{exponent}{{{value}}}$"

        part = SCRIPT.sub(script, part)
        part = BRACKETED_UNICODE_SCRIPT.sub(
            lambda m: f"${_math_content(m.group(1))}"
            f"{_unicode_script_suffix(m.group(2))}$",
            part,
        )
        part = UNICODE_SCRIPT.sub(
            lambda m: f"${_replace_symbols(m.group(1))}"
            f"{_unicode_script_suffix(m.group(2))}$",
            part,
        )

        def greek_variable(match):
            return f"${MATH_SYMBOLS[match.group(1)]}_{{{match.group(2)}}}$"

        part = GREEK_VARIABLE.sub(greek_variable, part)
        part = LATEX_MATH_COMMAND.sub(lambda m: f"${m.group(0)}$", part)
        part = re.sub(
            r"√\(([^()\n]+)\)",
            lambda m: "$\\sqrt{" + _math_content(m.group(1)) + "}$",
            part,
        )
        part = re.sub(
            "[" + re.escape("".join(MATH_SYMBOLS)) + "]",
            lambda m: f"${MATH_SYMBOLS[m.group(0)]}$",
            part,
        )
        part = "".join(TEXT_SYMBOLS.get(char, char) for char in part)
        if "√" in part:
            raise ValueError("A square-root symbol must have its expression in parentheses.")
        unsupported = sorted({
            char for char in part
            if ord(char) > 127 and (
                unicodedata.category(char).startswith("S")
                or "SUPERSCRIPT" in unicodedata.name(char, "")
                or "SUBSCRIPT" in unicodedata.name(char, "")
            )
        })
        if unsupported:
            chars = ", ".join(f"{char} (U+{ord(char):04X})" for char in unsupported)
            raise ValueError(f"Unsupported Unicode symbol(s) in LaTeX text: {chars}")
        for root_index, formula in enumerate(square_roots):
            part = part.replace(f"@@LATEXMATH{root_index}@@", formula)
        parts[index] = part
    result = "".join(parts)
    for index, content in enumerate(code):
        result = result.replace(f"LATEXCODETOKEN{index}END", content)
    return result
