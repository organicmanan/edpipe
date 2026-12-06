"""Render speed-ups that leave every pixel of the video unchanged. Imported by edpipe_kit.

Set EDPIPE_FAST=0 to switch all of them off (to compare timings or to rule them out of a bug).

1. Held frames. A lesson is mostly reading pauses, and Manim converts the same picture from RGBA
   to the encoder's format once per repeated frame. Here it is converted once and encoded N times.
2. One formula cache for everything. Compiled LaTeX and Pango text land in $EDPIPE_HOME/cache
   instead of each lesson's media folder, so a formula is compiled once per machine, not once per
   lesson. Text is cached per frame size because Pango is given the frame size.
3. Copies. Mobject.copy() (run by every animation as it starts) skips the generic deepcopy
   machinery for plain values, arrays and the parsed SVG path each glyph carries.
4. A cache that parallel processes can share. Sections render in parallel, one process each
   (render_sections.py). Each process works in a private folder; finished SVGs are copied in from
   the shared cache and published back to it in one step.
"""
import contextlib
import os
from fractions import Fraction

ON = os.environ.get("EDPIPE_FAST", "1") != "0"
HOME = os.environ.get("EDPIPE_HOME") or os.path.join(os.path.expanduser("~"), ".edpipe")


def _patch_encoder():
    import av
    from manim.scene.video_segment_encoder import VideoSegmentEncoder

    def write_frame(self, pixels, *, repeat=1):
        self._validate_frame(pixels, repeat)
        time_base = Fraction(self.spec.frame_rate.denominator, self.spec.frame_rate.numerator)
        try:
            frame = av.VideoFrame.from_ndarray(pixels, format="rgba")
            if repeat > 1:
                # The same conversion the encoder would run on every repeat, done once.
                frame = frame.reformat(format=self._stream.pix_fmt)
            for _ in range(repeat):
                frame.pts = self._next_pts
                frame.time_base = time_base
                self._next_pts += 1
                for packet in self._stream.encode(frame):
                    self._container.mux(packet)
        except BaseException as error:
            raise self._operation_error("encode", error) from error

    VideoSegmentEncoder.write_frame = write_frame


def _patch_copy():
    """Mobject.copy() without the generic deepcopy machinery for the values that do not need it.

    Animations copy their mobjects when they start, and a sentence is 60+ glyphs with ~35
    attributes each. Plain values are shared, arrays are copied directly, and the parsed SVG path
    each glyph keeps (never changed after the glyph is built) is shared instead of rebuilt.
    """
    import copy
    import enum

    import numpy as np
    import svgelements
    from manim.mobject.mobject import Mobject

    plain = {int, float, bool, str, bytes, type(None), np.float64, np.int64, np.bool_}
    deepcopy, ndarray = copy.deepcopy, np.ndarray

    def __deepcopy__(self, clone_from_id):
        cls = self.__class__
        result = cls.__new__(cls)
        clone_from_id[id(self)] = result
        for k, v in self.__dict__.items():
            t = type(v)
            if t in plain or isinstance(v, (enum.Enum, svgelements.Shape)):
                new = v
            elif t is ndarray and v.dtype != object:
                new = clone_from_id.get(id(v))      # one array held under two names stays one array
                if new is None:
                    new = clone_from_id[id(v)] = v.copy(order="K")
            else:
                new = deepcopy(v, clone_from_id)
            setattr(result, k, new)
        result.original_id = str(id(self))
        return result

    Mobject.__deepcopy__ = __deepcopy__


def _shared_cache():
    import atexit
    import shutil
    from pathlib import Path

    from manim import config
    import manim.mobject.text.tex_mobject as tex_mobject
    import manim.utils.tex_file_writing as tex_file_writing
    from manim.mobject.text.text_mobject import MarkupText, Text

    cache = os.environ.get("EDPIPE_CACHE") or os.path.join(HOME, "cache")
    if "~" in cache:            # a Windows short path (USERN~1): LaTeX reads "~" as a command
        cache = os.path.realpath(cache)
    shared_tex = os.path.join(cache, "Tex")
    shared_text = os.path.join(cache, f"texts_{config.pixel_width}x{config.pixel_height}")
    # Manim rewrites and deletes files in its Tex and text folders while it works, so every process
    # works in a folder of its own. A finished SVG is copied in from the shared cache if it is
    # there, and published to the shared cache (in one step) if this process had to make it.
    work = os.path.join(cache, "work", str(os.getpid()))
    for folder in (shared_tex, shared_text, os.path.join(work, "Tex"), os.path.join(work, "texts")):
        os.makedirs(folder, exist_ok=True)
    config.tex_dir = os.path.join(work, "Tex")
    config.text_dir = os.path.join(work, "texts")
    atexit.register(shutil.rmtree, work, ignore_errors=True)

    def fetch(shared, private):
        if os.path.exists(private):
            return True
        if os.path.exists(shared):
            try:
                shutil.copyfile(shared, private)
                return True
            except OSError:         # Windows: another process is replacing it right now; make our own
                with contextlib.suppress(OSError):
                    os.remove(private)
        return False

    def publish(private, shared):
        tmp = f"{shared}.{os.getpid()}.tmp"
        try:
            shutil.copyfile(private, tmp)
            os.replace(tmp, shared)
        except OSError:             # another process is publishing or reading the same file
            with contextlib.suppress(OSError):
                os.remove(tmp)

    original_tex = tex_file_writing.tex_to_svg_file

    def tex_to_svg_file(expression, environment=None, tex_template=None):
        template = tex_template if tex_template is not None else config["tex_template"]
        name = tex_file_writing.generate_tex_file(expression, environment, template).stem + ".svg"
        private = os.path.join(work, "Tex", name)
        if not fetch(os.path.join(shared_tex, name), private):
            original_tex(expression, environment, tex_template)
            publish(private, os.path.join(shared_tex, name))
        return Path(private)

    tex_file_writing.tex_to_svg_file = tex_to_svg_file
    tex_mobject.tex_to_svg_file = tex_to_svg_file

    for cls in (Text, MarkupText):
        original = cls._text2svg

        def _text2svg(self, color, _original=original):
            name = self._text2hash(color) + ".svg"
            private = os.path.join(work, "texts", name)
            if fetch(os.path.join(shared_text, name), private):
                return str(Path(private).resolve())
            made = _original(self, color)
            publish(private, os.path.join(shared_text, name))
            return made

        cls._text2svg = _text2svg


if ON:
    for _patch in (_patch_encoder, _patch_copy, _shared_cache):
        try:
            _patch()
        except Exception as error:      # a different Manim build: render the slow way, never fail
            print(f"edpipe_fast: {_patch.__name__} not applied ({error})")
