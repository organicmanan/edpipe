"""edpipe voiceover: offline narration for Manim scenes (Kokoro-82M via kokoro-onnx, Apache-2.0).

    from edpipe_voice import VoiceMixin
    class S01(VoiceMixin, Scene):
        def construct(self):
            with self.voice("Two red balls out of seven.") as v:
                self.play(Write(eq), run_time=v.duration * 0.6)   # body runs under the audio
            self.say_over("So the answer is three over seven.")    # speak, no animation

Environment:
    EDPIPE_VOICE        voice name (default af_heart; bf_emma etc. for UK) or "off" = silent mode
                        (no synthesis, no audio; waits use an estimated reading time)
    EDPIPE_VOICE_SPEED  default speaking speed (1.0)
    EDPIPE_VOICE_GAP    silence after each line, seconds (0.25)
    EDPIPE_VOICE_THREADS onnxruntime threads per process (default min(4, cpus))
    EDPIPE_HOME         model + cache live in $EDPIPE_HOME/voice (default ~/.edpipe)

CLI:  python edpipe_voice.py --fetch          download the model (setup.sh does this)
      python edpipe_voice.py --check          verify model + engine import (no synthesis)
      python edpipe_voice.py "text" [...]     normalize + synthesize, print path/duration
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
import unicodedata
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

ENGINE = "kokoro-onnx"
MODEL_VERSION = "kokoro-v1.0-int8"
_BASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
FILES = {  # name -> sha256
    "kokoro-v1.0.int8.onnx": "6e742170d309016e5891a994e1ce1559c702a2ccd0075e67ef7157974f6406cb",
    "voices-v1.0.bin": "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d",
}
SAMPLE_RATE = 24000          # Kokoro output; silent pads use the same rate so sections concat with -c copy
DEFAULT_VOICE = "af_heart"
CHARS_PER_SEC = 17.0         # measured Kokoro af_heart @1.0 on normalized text (~17.3-17.6 cps)


class UnspeakableError(ValueError):
    """normalize() met something it cannot turn into words (nothing is silently dropped)."""


# ----------------------------------------------------------------------------- paths / config
def home() -> Path:
    h = os.environ.get("EDPIPE_HOME")
    return Path(h) if h else Path.home() / ".edpipe"


def voice_dir() -> Path:
    return home() / "voice"


def cache_dir() -> Path:
    d = voice_dir() / "cache"
    d.mkdir(parents=True, exist_ok=True)
    return d


def current_voice() -> str:
    return (os.environ.get("EDPIPE_VOICE") or DEFAULT_VOICE).strip()


def is_silent() -> bool:
    if current_voice().lower() in ("off", "0", "none", "silent", "false"):
        return True
    return _dry_run()  # manim --dry_run never synthesizes


def _default_speed() -> float:
    return float(os.environ.get("EDPIPE_VOICE_SPEED", "1.0"))


def _gap() -> float:
    return float(os.environ.get("EDPIPE_VOICE_GAP", "0.25"))


# ----------------------------------------------------------------------------- normalize
_GREEK = {
    "α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "ε": "epsilon", "ζ": "zeta", "η": "eta",
    "θ": "theta", "ι": "iota", "κ": "kappa", "λ": "lambda", "μ": "mu", "ν": "nu", "ξ": "xi",
    "π": "pi", "ρ": "rho", "σ": "sigma", "τ": "tau", "φ": "phi", "χ": "chi", "ψ": "psi", "ω": "omega",
    "Γ": "gamma", "Δ": "delta", "Θ": "theta", "Λ": "lambda", "Π": "pi", "Φ": "phi", "Ψ": "psi",
    "Ω": "omega",
}
# LaTeX commands -> unicode/words (applied first, so later rules see one form)
_LATEX = {
    **{n: c for c, n in _GREEK.items() if c.islower()},
    "Gamma": "Γ", "Delta": "Δ", "Theta": "Θ", "Lambda": "Λ", "Pi": "Π", "Phi": "Φ", "Psi": "Ψ",
    "Omega": "Ω", "Sigma": "Σ", "varepsilon": "ε", "varphi": "φ", "vartheta": "θ",
    "times": "×", "cdot": "·", "div": "÷", "pm": "±", "mp": "minus or plus",
    "le": "≤", "leq": "≤", "ge": "≥", "geq": "≥", "ne": "≠", "neq": "≠", "approx": "≈",
    "sim": "≈", "to": "→", "rightarrow": "→", "implies": "→", "Rightarrow": "→",
    "infty": "∞", "sum": "Σ", "prod": "the product of", "int": "the integral of",
    "degree": "°", "circ": "°", "percent": "%", "ldots": "...", "dots": "...", "cdots": "...",
    "log": "log", "ln": "ln", "sin": "sine", "cos": "cosine", "tan": "tan", "exp": "exp",
    "lim": "the limit", "partial": "partial", "nabla": "del", "in": "in", "cup": "union",
    "cap": "intersection", "mid": "given", "neg": "not", "lnot": "not",
}
_LATEX_DROP = ("left", "right", "big", "Big", "bigg", "Bigg", "displaystyle", "textstyle",
               "mathrm", "mathbf", "mathit", "text", "textbf", "textit", "operatorname", "quad", "qquad")
_SYMBOLS = [  # (symbol, words) - plain table, testable
    ("≈", " approximately "), ("≤", " less than or equal to "), ("≥", " greater than or equal to "),
    ("≠", " not equal to "), ("→", " goes to "), ("⇒", " which gives "), ("∞", " infinity "),
    ("Σ", " the sum of "), ("×", " times "), ("·", " times "), ("÷", " divided by "),
    ("±", " plus or minus "), ("−", " minus "), ("√", " the square root of "), ("°", " degrees "),
    ("∝", " is proportional to "), ("∈", " in "), ("∴", " therefore "), ("′", " prime "),
    ("=", " equals "), ("+", " plus "), ("<", " less than "), (">", " greater than "),
    ("*", " times "), ("&", " and "), ("…", "..."), ("–", ", "), ("—", ", "),
    ("“", '"'), ("”", '"'), ("‘", "'"), ("’", "'"), ("@", " at "), ("#", " number "),
]
_SUPER = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ", "0123456789-+n")
_SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
# units after a number: symbol -> (singular, plural)
_UNITS = {
    "MΩ": ("megohm", "megohms"), "kΩ": ("kilohm", "kilohms"), "Ω": ("ohm", "ohms"),
    "mA": ("milliamp", "milliamps"), "μA": ("microamp", "microamps"), "µA": ("microamp", "microamps"),
    "A": ("amp", "amps"), "kV": ("kilovolt", "kilovolts"), "mV": ("millivolt", "millivolts"),
    "V": ("volt", "volts"), "GHz": ("gigahertz", "gigahertz"), "MHz": ("megahertz", "megahertz"),
    "kHz": ("kilohertz", "kilohertz"), "Hz": ("hertz", "hertz"), "μF": ("microfarad", "microfarads"),
    "µF": ("microfarad", "microfarads"), "nF": ("nanofarad", "nanofarads"), "pF": ("picofarad", "picofarads"),
    "mF": ("millifarad", "millifarads"), "F": ("farad", "farads"), "mH": ("millihenry", "millihenries"),
    "μH": ("microhenry", "microhenries"), "µH": ("microhenry", "microhenries"), "H": ("henry", "henries"),
    "kW": ("kilowatt", "kilowatts"), "mW": ("milliwatt", "milliwatts"), "W": ("watt", "watts"),
    "ms": ("millisecond", "milliseconds"), "μs": ("microsecond", "microseconds"),
    "µs": ("microsecond", "microseconds"), "s": ("second", "seconds"), "km": ("kilometre", "kilometres"),
    "cm": ("centimetre", "centimetres"), "mm": ("millimetre", "millimetres"), "m": ("metre", "metres"),
    "kg": ("kilogram", "kilograms"), "g": ("gram", "grams"), "kJ": ("kilojoule", "kilojoules"),
    "J": ("joule", "joules"), "N": ("newton", "newtons"), "%": ("percent", "percent"),
}
_UNIT_RE = re.compile(r"(\d(?:[\d.]*\d)?)[ \t]*(" + "|".join(sorted(map(re.escape, _UNITS), key=len, reverse=True))
                      + r")(?![A-Za-z0-9])")
_POW_WORDS = {"2": "squared", "3": "cubed"}
# Allowed after normalization: letters, digits, whitespace, light punctuation.
_SPEAKABLE = re.compile(r"[A-Za-z0-9\s.,;:!?'\"()\-/]")
_DIGIT = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six",
          "7": "seven", "8": "eight", "9": "nine"}


def _latex(s: str) -> str:
    """Rewrite LaTeX constructs (inside $...$ or bare) into unicode / words."""
    s = re.sub(r"\\[,;:! ]", " ", s)                       # spacing commands
    s = re.sub(r"\\(?:text|textbf|textit|mathrm|mathbf|mathit|operatorname)\s*\{([^{}]*)\}", r" \1 ", s)
    s = re.sub(r"\\(?:d|t)?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r" (\1) over (\2) ", s)
    s = re.sub(r"\\sqrt\s*\{([^{}]*)\}", r" the square root of (\1) ", s)
    for cmd in _LATEX_DROP:
        s = re.sub(r"\\" + cmd + r"(?![A-Za-z])", " ", s)
    s = re.sub(r"\\([A-Za-z]+)", lambda m: f" {_LATEX[m.group(1)]} " if m.group(1) in _LATEX else m.group(0), s)
    s = s.replace(r"\%", "%").replace(r"\$", " dollars ").replace(r"\{", "(").replace(r"\}", ")")
    return s


def _simplify_parens(s: str) -> str:
    # "(3) over (7)" -> "3 over 7" when the group is a single token
    return re.sub(r"\(\s*([A-Za-z0-9.]+)\s*\)", r"\1", s)


def normalize(text: str) -> str:
    """Math-ish text -> speakable English. Raises UnspeakableError naming anything left over."""
    s = unicodedata.normalize("NFC", text)
    s = re.sub(r"\$([^$]*)\$", r" \1 ", _latex(s))   # paired $...$ only; a lone $ hits the gate
    # powers: x^2, x^{2}, x², x^{-1}, e^{x}
    s = re.sub(r"([⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ]+)", lambda m: "^{" + m.group(1).translate(_SUPER) + "}", s)
    s = s.translate(_SUB)

    def _pow(m: re.Match) -> str:
        e = (m.group(1) or m.group(2)).strip()
        if e in _POW_WORDS:
            return f" {_POW_WORDS[e]} "
        e = re.sub(r"^-", "minus ", e)
        return f" to the power {e} "
    s = re.sub(r"\^\s*(?:\{([^{}]*)\}|(-?[A-Za-z0-9.]+))", _pow, s)
    # subscripts: p_{13} -> p 13, V_out -> V out
    s = re.sub(r"_\s*(?:\{([^{}]*)\}|([A-Za-z0-9]+))", lambda m: " " + (m.group(1) or m.group(2)) + " ", s)
    s = _simplify_parens(s)
    # units and percentages after numbers (before Greek so μF / kΩ stay units)
    s = _UNIT_RE.sub(lambda m: f"{m.group(1)} " + _UNITS[m.group(2)][0 if m.group(1) == "1" else 1], s)
    for ch, w in _GREEK.items():
        s = s.replace(ch, f" {w} ")
    s = s.replace("µ", " mu ")
    # fractions a/b (numbers or single symbols); 1/2 -> one half
    s = re.sub(r"(?<![\w/])1\s*/\s*2(?![\w/])", " one half ", s)
    s = re.sub(r"(?<![/\w])([A-Za-z0-9.]+)\s*/\s*([A-Za-z0-9.]+)(?![/\w])", r"\1 over \2", s)
    # minus: "-3", "a - b", "3-2" (hyphenated words like "two-step" are left alone)
    s = re.sub(r"(?<![A-Za-z0-9])-(?=\s*[\d.])", " minus ", s)
    s = re.sub(r"(?<=[\d)])\s*-\s*(?=[\w(])|(?<=\w)\s+-\s+(?=[\w(])", " minus ", s)
    for ch, w in _SYMBOLS:
        s = s.replace(ch, w)
    s = re.sub(r"(?<=\d),(?=\d{3}\b)", "", s)                           # 1,000 -> 1000
    s = re.sub(r"(\d*)\.(\d+)", lambda m: (m.group(1) or "0") + " point " +
               " ".join(_DIGIT[d] for d in m.group(2)), s)              # 0.25 -> 0 point two five
    s = re.sub(r"(\d)(?!st\b|nd\b|rd\b|th\b|s\b)([A-Za-z])", r"\1 \2", s)  # 2x -> 2 x
    s = re.sub(r"\(\s*\)", " ", s)
    s = re.sub(r"\(\s+", "(", s)
    s = re.sub(r"\s+([.,;:!?)])", r"\1", s)
    s = re.sub(r"\s+", " ", s).strip()
    bad = [(i, c) for i, c in enumerate(s) if not _SPEAKABLE.match(c)]
    if bad:
        i, c = bad[0]
        name = unicodedata.name(c, f"U+{ord(c):04X}")
        raise UnspeakableError(f"unspeakable {c!r} ({name}) in {s[max(0, i - 20):i + 20]!r} "
                               f"(from {text!r}); rephrase or add a rule to edpipe_voice")
    if not re.search(r"[A-Za-z0-9]", s):
        raise UnspeakableError(f"nothing speakable in {text!r}")
    return s


# ----------------------------------------------------------------------------- engine
def _download(name: str, dest: Path) -> None:
    tmp = dest.with_name(f"{dest.name}.{os.getpid()}.part")
    with urllib.request.urlopen(_BASE + name, timeout=60) as r, open(tmp, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
    h = hashlib.sha256(tmp.read_bytes()).hexdigest()
    if h != FILES[name]:
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f"edpipe_voice: checksum mismatch for {name}")
    os.replace(tmp, dest)


def fetch_model() -> Path:
    """Download the model once into $EDPIPE_HOME/voice (safe if several processes race)."""
    d = voice_dir()
    d.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        p = d / name
        if p.exists() and p.stat().st_size > 0:
            continue
        lock = d / f"{name}.lock"
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            while not p.exists() and lock.exists() and time.time() - lock.stat().st_mtime < 900:
                time.sleep(1)   # another process is downloading
            if p.exists():
                continue
            lock.unlink(missing_ok=True)
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        try:
            print(f"edpipe_voice: downloading {name} ...", file=sys.stderr)
            _download(name, p)
        finally:
            os.close(fd)
            lock.unlink(missing_ok=True)
    return d


_KOKORO = None


def _engine():
    global _KOKORO
    if _KOKORO is None:
        import logging
        for name in ("phonemizer", "kokoro_onnx"):   # espeak init / word-count chatter
            logging.getLogger(name).setLevel(logging.ERROR)
        import onnxruntime as rt
        from kokoro_onnx import Kokoro
        d = fetch_model()
        opts = rt.SessionOptions()
        opts.intra_op_num_threads = int(os.environ.get("EDPIPE_VOICE_THREADS", min(4, os.cpu_count() or 1)))
        opts.inter_op_num_threads = 1
        sess = rt.InferenceSession(str(d / "kokoro-v1.0.int8.onnx"), sess_options=opts,
                                   providers=["CPUExecutionProvider"])
        _KOKORO = Kokoro.from_session(sess, str(d / "voices-v1.0.bin"))
    return _KOKORO


def _lang(voice: str) -> str:
    return "en-gb" if voice[:1] == "b" else "en-us"


@dataclass
class Clip:
    path: str | None          # wav (24 kHz mono 16-bit); None in silent mode
    duration: float           # seconds
    words: list | None        # [(word, start, end)] or None (kokoro-onnx int8 has no duration output)
    text: str = ""            # original text
    spoken: str = ""          # normalized text that was synthesized
    cached: bool = False


def estimate_duration(spoken: str, speed: float = 1.0) -> float:
    return max(0.4, len(spoken) / CHARS_PER_SEC / speed)


def _key(voice: str, speed: float, spoken: str) -> str:
    return hashlib.sha256(json.dumps([ENGINE, MODEL_VERSION, voice, round(speed, 3), spoken]).encode()).hexdigest()[:32]


def _atomic_write_bytes(dest: Path, data: bytes) -> None:
    fd, tmp = tempfile.mkstemp(dir=dest.parent, prefix=dest.name + ".", suffix=".tmp")
    with os.fdopen(fd, "wb") as f:
        f.write(data)
    try:
        os.replace(tmp, dest)
    except PermissionError:   # Windows: another process has dest open; its content is identical (same key)
        os.unlink(tmp)
        if not dest.exists():
            raise


def _wav_bytes(samples, sr: int = SAMPLE_RATE) -> bytes:
    import io
    import wave
    import numpy as np
    pcm = (np.clip(np.asarray(samples, dtype=np.float32), -1, 1) * 32767).astype("<i2")
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())
    return buf.getvalue()


def speak(text: str, voice: str | None = None, speed: float | None = None) -> Clip:
    """Normalize + synthesize (cached). In silent mode returns an estimated-duration Clip with no path."""
    voice = voice or current_voice()
    speed = _default_speed() if speed is None else speed
    spoken = normalize(text)
    if is_silent():
        return Clip(None, estimate_duration(spoken, speed), None, text, spoken)
    k = _key(voice, speed, spoken)
    wav, meta = cache_dir() / f"{k}.wav", cache_dir() / f"{k}.json"
    if wav.exists() and meta.exists():
        m = json.loads(meta.read_text("utf-8"))
        return Clip(str(wav), m["duration"], m.get("words"), text, spoken, cached=True)
    audio, sr = _engine().create(spoken, voice=voice, speed=speed, lang=_lang(voice))
    if sr != SAMPLE_RATE:
        raise RuntimeError(f"edpipe_voice: engine returned {sr} Hz, expected {SAMPLE_RATE}")
    dur = len(audio) / sr
    _atomic_write_bytes(wav, _wav_bytes(audio, sr))
    _atomic_write_bytes(meta, json.dumps({"duration": dur, "words": None, "text": spoken,
                                          "voice": voice, "speed": speed, "engine": ENGINE,
                                          "model": MODEL_VERSION}).encode())
    return Clip(str(wav), dur, None, text, spoken)


def silence(seconds: float) -> str:
    """Path of a cached silent wav (24 kHz mono 16-bit) of the given length."""
    ms = max(50, int(round(seconds * 1000)))
    p = cache_dir() / f"silence_{ms}ms.wav"
    if not p.exists():
        import numpy as np
        _atomic_write_bytes(p, _wav_bytes(np.zeros(ms * SAMPLE_RATE // 1000, dtype=np.float32)))
    return str(p)


def _dry_run() -> bool:
    m = sys.modules.get("manim")   # never import manim just to ask (slow); outside manim it's not a dry run
    try:
        return bool(m and m.config.dry_run)
    except Exception:
        return False


def add_sound(scene, path: str, time_offset: float = 0.0) -> None:
    """scene.add_sound that survives Manim's partial-movie cache.

    Manim 0.22.1 sets renderer.skip_animations=True on a cache hit and leaves it set until the next
    play(), and Manager.add_sound drops sounds while it is set. So on a re-render, a line spoken right
    after a cached animation would silently vanish. Here a cache-hit skip is told apart from a real skip
    (section skip, -n range, still output, --dry_run) and the sound goes to the file writer directly."""
    if _dry_run():
        return
    r = getattr(scene, "renderer", None)
    fw = getattr(r, "file_writer", None)
    if r is None or fw is None or not getattr(r, "skip_animations", False):
        scene.add_sound(path, time_offset=time_offset)
        return
    from manim import config
    real_skip = (getattr(r, "_original_skipping_status", False)
                 or (fw.sections and fw.sections[-1].skip_animations)
                 or fw.output_spec.is_still
                 or (config.from_animation_number > 0 and r.num_plays < config.from_animation_number))
    if not real_skip:
        fw.add_sound(path, scene.time + time_offset)


def ensure_audio(scene) -> None:
    """Lay a silent 24 kHz track from t=0 to the scene's current time, so every section mp4 has an
    audio stream as long as its video (needed for `ffmpeg -f concat -c copy`). Idempotent."""
    if _dry_run():
        return
    t = float(getattr(scene, "time", 0.0))
    if getattr(scene, "_voice_padded_to", None) == t:
        return
    fps = float(getattr(getattr(scene, "camera", None), "frame_rate", 0) or 15)
    add_sound(scene, silence(t + 1 / fps), time_offset=-t)  # frame rounding can make video a bit longer than scene.time
    scene._voice_padded_to = t


# ----------------------------------------------------------------------------- Manim mixin
@dataclass
class Line:
    scene: object
    clip: Clip
    start: float
    gap: float
    log: dict = field(default_factory=dict)

    @property
    def duration(self) -> float:
        return self.clip.duration

    @property
    def elapsed(self) -> float:
        return self.scene.time - self.start

    @property
    def remaining(self) -> float:
        """Seconds of audio still to play from now (>= 0)."""
        return max(0.0, self.clip.duration - self.elapsed)

    def frac(self, f: float) -> float:
        return self.clip.duration * f

    def at(self, word: str) -> float:
        """Seconds from clip start where `word` is spoken (first occurrence).
        Uses word timestamps when present, else a character-position estimate."""
        w = word.lower()
        if self.clip.words:
            for tok, s, _e in self.clip.words:
                if tok.lower().strip(".,;:!?") == w:
                    return s
        spoken = self.clip.spoken.lower()
        for cand in (w, normalize(word).lower()):
            m = re.search(r"(?<![a-z0-9])" + re.escape(cand) + r"(?![a-z0-9])", spoken)
            if m:
                return self.clip.duration * m.start() / max(1, len(spoken))
        raise KeyError(f"{word!r} not in spoken line {self.clip.spoken!r}")

    def until(self, word: str) -> float:
        """Seconds from now until `word` is spoken (>= 0), e.g. self.wait(v.until('seven'))."""
        return max(0.0, self.at(word) - self.elapsed)


class _VoiceCtx:
    def __init__(self, scene, text, voice, speed, gap):
        self.scene, self.text, self.voice, self.speed, self.gap = scene, text, voice, speed, gap

    def __enter__(self) -> Line:
        sc = self.scene
        if getattr(sc, "_voice_active", False):
            raise RuntimeError("edpipe_voice: voice lines cannot nest")
        clip = speak(self.text, self.voice, self.speed)
        if clip.path:
            add_sound(sc, clip.path)
        sc._voice_active = True
        self.line = Line(sc, clip, sc.time, self.gap)
        return self.line

    def __exit__(self, exc_type, exc, tb):
        sc, line = self.scene, self.line
        sc._voice_active = False
        if exc_type is not None:
            return False
        elapsed = line.elapsed
        rest = line.clip.duration + line.gap - elapsed
        if rest > 1e-3:
            sc.wait(rest)
        entry = {"text": line.clip.text, "spoken": line.clip.spoken, "start": round(line.start, 3),
                 "duration": round(line.clip.duration, 3), "animated": round(elapsed, 3),
                 "drift": round(max(0.0, elapsed - line.clip.duration), 3),
                 "waited": round(max(0.0, rest), 3), "silent": line.clip.path is None,
                 "cached": line.clip.cached,
                 # The exact cache key's inputs, so --warm can synthesise this line ahead of the render.
                 "voice": self.voice or current_voice(),
                 "speed": _default_speed() if self.speed is None else self.speed}
        sc._voice_log.append(entry)
        return False


class VoiceMixin:
    """Mix into a Manim Scene *before* Scene: class S(VoiceMixin, Scene)."""

    @property
    def _voice_log(self) -> list:
        log = self.__dict__.get("_voice_log_list")
        if log is None:
            log = self.__dict__["_voice_log_list"] = []
        return log

    def voice(self, text: str, voice: str | None = None, speed: float | None = None,
              gap: float | None = None) -> _VoiceCtx:
        """`with self.voice("..") as v:` audio starts at the body; on exit waits out the rest
        (+ gap). If the body ran longer than the audio the overrun is logged as drift."""
        return _VoiceCtx(self, text, voice, speed, _gap() if gap is None else gap)

    def say_over(self, text: str, **kw) -> Line:
        """Speak a line over the current frame (no animation)."""
        with self.voice(text, **kw) as v:
            pass
        return v

    def voice_time(self, text: str, speed: float | None = None) -> float:
        """Duration a line will take, for planning run_times before speaking it."""
        return self.voice_estimate(text, speed)

    def voice_estimate(self, text: str, speed: float | None = None) -> float:
        """Duration a line will take (synthesizes, cached; estimate in silent mode)."""
        return speak(text, speed=speed).duration

    def voice_report(self) -> dict:
        log = self._voice_log
        return {"lines": len(log), "spoken_s": round(sum(e["duration"] for e in log), 2),
                "drift_s": round(sum(e["drift"] for e in log), 2), "log": log}

    def tear_down(self):
        ensure_audio(self)
        rep = self.voice_report()
        out = os.environ.get("EDPIPE_VOICE_LOG")
        if out and rep["lines"]:
            Path(out).parent.mkdir(parents=True, exist_ok=True)
            with open(out, "a", encoding="utf-8") as f:
                f.write(json.dumps({"scene": type(self).__name__, **rep}) + "\n")
        return super().tear_down()


# ----------------------------------------------------------------------------- CLI
def _check() -> int:
    ok = True
    try:
        import kokoro_onnx  # noqa: F401
        import onnxruntime  # noqa: F401
    except Exception as e:
        print(f"missing: voice engine ({e})")
        ok = False
    for name in FILES:
        if not (voice_dir() / name).exists():
            print(f"missing: {voice_dir() / name}")
            ok = False
    try:
        assert normalize("$x^2$ = 3/7 ≈ 0.43, 5 kΩ") == "x squared equals 3 over 7 approximately 0 point four three, 5 kilohms"
        for bad in ("costs $5", r"\foo x", "a ⊕ b", "x_"):
            try:
                normalize(bad)
                raise AssertionError(f"{bad!r} should be unspeakable")
            except UnspeakableError:
                pass
    except Exception as e:
        print(f"voice normalize self-test failed: {e}")
        ok = False
    print("edpipe_voice: OK" if ok else "edpipe_voice: incomplete")
    return 0 if ok else 1


def warm(voice_json: str) -> int:
    """Synthesise, ahead of the render, every spoken line a --check (or --script) run recorded in
    <lesson>_voice.json, into the same cache the render reads. Run detached by build_video.sh; one
    warm at a time per machine (a second one exits: the next check starts another)."""
    lock = cache_dir() / ".warm.lock"
    try:
        lock.mkdir()
    except FileExistsError:
        # (os.kill(pid, 0) would terminate the process on Windows, so a lock is judged by its age:
        # a running warm touches it after every line.)
        try:
            if time.time() - lock.stat().st_mtime < 120:
                return 0                  # another warm is running
        except OSError:
            pass                          # left behind by a killed warm: take it over
    (lock / "pid").write_text(str(os.getpid()))
    made = 0
    try:
        with open(voice_json, encoding="utf-8") as f:
            sections = json.load(f)
        for lines in sections.values():
            for e in lines:
                if not e.get("voice"):     # ("spoken" is false in every dry run: not a filter here)
                    continue
                try:
                    c = speak(e["text"], e["voice"], e["speed"])
                    made += not c.cached
                except Exception:         # an unspeakable line fails the build itself, not here
                    continue
                os.utime(lock)
    finally:
        shutil.rmtree(lock, ignore_errors=True)
    print(f"edpipe_voice: warmed {made} new line(s)")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "--warm":
        sys.exit(warm(a[1]))
    if a == ["--fetch"]:
        print(fetch_model())
    elif a == ["--check"]:
        sys.exit(_check())
    elif not a:
        print(__doc__)
    else:
        for t in a:
            t0 = time.time()
            c = speak(t)
            print(f"{time.time() - t0:6.2f}s  {c.duration:6.2f}s  cached={c.cached}  {c.spoken!r}  {c.path}")
