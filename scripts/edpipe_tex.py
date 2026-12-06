"""Turn plain text with optional $maths$ into safe LaTeX. Used by the kit and the revision sheet."""
import re

_TEXT = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "#": r"\#", "_": r"\_",
         "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
         "<": r"\textless{}", ">": r"\textgreater{}", "|": r"\textbar{}"}
_PUNCT = {"“": "``", "”": "''", "‘": "`", "’": "'", "–": "--", "—": "---", "…": r"\ldots{}"}
_SYM = {"→": r"\rightarrow ", "←": r"\leftarrow ", "⇒": r"\Rightarrow ", "−": "-",
        "×": r"\times ", "÷": r"\div ", "·": r"\cdot ", "≤": r"\le ", "≥": r"\ge ",
        "≠": r"\ne ", "≈": r"\approx ", "±": r"\pm ", "∞": r"\infty ", "π": r"\pi ",
        "√": r"\surd ", "°": r"^\circ ", "²": "^2", "³": "^3", "½": r"\frac{1}{2}"}
_GREEK = {"α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "ε": "epsilon", "θ": "theta", "λ": "lambda",
          "μ": "mu", "ρ": "rho", "σ": "sigma", "τ": "tau", "φ": "phi", "χ": "chi", "ω": "omega",
          "Γ": "Gamma", "Δ": "Delta", "Θ": "Theta", "Λ": "Lambda", "Σ": "Sigma", "Φ": "Phi", "Ω": "Omega"}
_SYM.update({ch: "\\" + name + " " for ch, name in _GREEK.items()})


def _text_char(c):
    if c in _TEXT:
        return _TEXT[c]
    if c in _PUNCT:
        return _PUNCT[c]
    if c in _SYM:
        return f"${_SYM[c]}$"
    return c


def tex_escape(s):
    """Escape the text parts of `s`, keep $...$ maths as maths. Write a literal dollar as \\$."""
    parts = re.split(r"(?<!\\)\$", s)
    if len(parts) % 2 == 0:
        raise ValueError(f"unbalanced $ in: {s!r} (write a literal dollar sign as \\$)")
    out = []
    for i, part in enumerate(parts):
        if i % 2:
            out.append("$" + "".join(_SYM.get(c, c) for c in part) + "$")
        else:
            part = part.replace(r"\$", "\0")
            # A straight quote that opens a phrase becomes an opening quote, not a closing one.
            part = re.sub(r"(^|[\s(\[])'", "\\1‘", part)
            part = re.sub(r'(^|[\s(\[])"', "\\1“", part)
            out.append("".join(_text_char(c) for c in part).replace("\0", r"\$"))
    return "".join(out)
