"""Gold-standard example: how a GPU multiplies two matrices. Raw Manim 0.22.1 (MovingCameraScene).

Render:  cd examples && python -m manim -ql gpu_matmul.py GPUMatMul
Shape:   the real 4x4 product on screen -> one CPU core fills C cell by cell (64 steps) ->
         camera dives GPU -> one SM -> one thread, and back -> 16 threads own the 16 cells and step
         in lockstep (4 steps) -> the memory cost (128 global reads) -> 2x2 tiles in shared memory
         (64 global reads), with the reuse drawn.
Every number comes from gpu_matmul_solution.py: the matrices, the product, each thread's running
sum after every lockstep step, and the read counts (simulated there, not derived by hand).

The matrices stay on screen for the whole video; the camera only leaves them for the hardware dive.
  # SAY: narration for the beat that follows      # WHY: the teaching principle the beat serves
"""
from manim import *
import numpy as np
from gpu_matmul_solution import (
    N, TILE, A, B, C, PARTIAL, TERMS_00, CPU_STEPS, GPU_STEPS, CELLS,
    NAIVE_READS, TILED_READS, READS_PER_PHASE, PHASES, REUSE,
)

# Colour is a thread: A orange, B blue, C (and the threads that own it) green, shared memory purple.
C_A, C_B, C_C, C_MEM = "#ff9f1c", "#4cc9f0", "#80ed99", "#c77dff"
CELL = 0.55
Y_MAT = 1.7
row = lambda i, n=N: [i * n + k for k in range(n)]          # cell indices of row i
col = lambda j, n=N: [k * n + j for k in range(n)]          # cell indices of column j


def grid(values, centre, colour, side=CELL, font_size=28):
    """An n x n grid of boxes with its numbers. Returns (cells, numbers), both indexed i*n + j."""
    n = len(values)
    cells = VGroup(*[Square(side, color=GREY_B, stroke_width=1.5) for _ in range(n * n)])
    cells.arrange_in_grid(n, n, buff=0).move_to(centre)
    nums = VGroup(*[Integer(int(values[i][j]), font_size=font_size, color=colour).move_to(cells[i * n + j])
                    for i in range(n) for j in range(n)])
    return cells, nums


def box(cells, idx, colour, width=5):
    """A thick outline around some cells of a grid: the 'look here' marker."""
    return SurroundingRectangle(VGroup(*[cells[i] for i in idx]), color=colour, buff=0, stroke_width=width)


def counter(label, y, colour=WHITE):
    """A labelled live counter for the board on the right. Returns (group, the Integer)."""
    text = Text(label, font_size=24).move_to([2.3, y, 0], LEFT)
    num = Integer(0, font_size=34, color=colour).next_to(text, RIGHT, buff=0.2)
    return VGroup(text, num), num


def gpu_block(centre):
    """A GPU drawn as what it is: 8 streaming multiprocessors, each with threads and shared memory."""
    sms = VGroup()
    for _ in range(8):
        shell = RoundedRectangle(width=1.35, height=1.12, corner_radius=0.06, color=GREY_B, stroke_width=1.5)
        threads = VGroup(*[Square(0.16, color=GREY_B, stroke_width=1, fill_color=C_C, fill_opacity=0.0)
                           for _ in range(CELLS)]).arrange_in_grid(N, N, buff=0.035).move_to(shell).shift(UP * 0.08)
        mem = Rectangle(width=0.745, height=0.09, color=C_MEM, stroke_width=1, fill_opacity=0.6).next_to(threads, DOWN, buff=0.05)
        sms.add(VGroup(shell, threads, mem))
    sms.arrange_in_grid(2, 4, buff=0.15)
    outline = RoundedRectangle(width=sms.width + 0.4, height=sms.height + 0.75, corner_radius=0.15, color=WHITE, stroke_width=3)
    sms.move_to(outline).shift(DOWN * 0.2)
    label = Text("GPU", font_size=26).move_to(outline.get_corner(UL) + np.array([0.6, -0.3, 0]))
    return VGroup(outline, label, sms).move_to(centre)


class GPUMatMul(MovingCameraScene):
    def construct(self):
        frame = self.camera.frame
        frame.save_state()

        # ---- Beat 1: the question, with real numbers ----------------------------------------
        # SAY: "How does a GPU multiply two matrices? Here are two real ones, four by four. We need
        #       all sixteen numbers of C."
        # WHY: the question and the actual data are on screen inside five seconds; no teaser.
        question = Text("How does a GPU multiply two matrices?", font_size=32).to_edge(UP, buff=0.18)
        a_cells, a_nums = grid(A, [-5.4, Y_MAT, 0], C_A)
        b_cells, b_nums = grid(B, [-2.5, Y_MAT, 0], C_B)
        c_cells, c_nums = grid(C, [0.4, Y_MAT, 0], C_C)
        ops = VGroup(MathTex(r"\times").move_to([-3.95, Y_MAT, 0]), MathTex("=").move_to([-1.05, Y_MAT, 0]))
        names = VGroup(*[MathTex(s, color=c, font_size=36).next_to(g, UP, buff=0.1)
                         for s, c, g in [("A", C_A, a_cells), ("B", C_B, b_cells), ("C", C_C, c_cells)]])
        self.play(FadeIn(question), FadeIn(a_cells, a_nums, b_cells, b_nums, c_cells, ops, names), run_time=1.2)
        self.wait(2.5)

        # ---- Beat 2: one CPU core, one cell at a time ---------------------------------------
        # SAY: "One cell of C is one row of A times one column of B. Top-left: one times two, plus
        #       two times one, plus zero times zero, plus one times three. Seven. Four multiply-adds."
        # WHY: numbers first: the rule is shown on one concrete cell before any symbol appears.
        cpu = VGroup(Square(1.1, color=WHITE, stroke_width=3), Text("1 CPU core", font_size=24))
        cpu.arrange(DOWN, buff=0.15).move_to([-5.6, -2.0, 0])
        parts = ["C_{00}", "="]
        for k, (x, y) in enumerate(TERMS_00):
            parts += [str(x), r"\cdot", str(y), "+" if k < N - 1 else "="]
        work = MathTex(*parts, str(int(C[0][0])), font_size=40).move_to([-2.5, 0.0, 0])
        work[0].set_color(C_C), work[-1].set_color(C_C)
        for k in range(N):
            work[2 + 4 * k].set_color(C_A), work[4 + 4 * k].set_color(C_B)
        rbox, cbox = box(a_cells, row(0), C_A), box(b_cells, col(0), C_B)
        cpu_line, cpu_n = counter("1 core, steps:", 2.6)
        self.play(FadeIn(cpu), Create(rbox), Create(cbox), FadeIn(cpu_line))
        self.play(Write(work), ChangeDecimalToValue(cpu_n, N), run_time=3)
        self.play(TransformFromCopy(work[-1], c_nums[0]))
        self.wait(0.8)

        # SAY: "A single core does exactly that, sixteen times over, one cell after another.
        #       Sixty-four steps, in a queue."
        # WHY: routine repetition runs fast; the counter, not the viewer's patience, carries the cost.
        for n in range(1, CELLS):
            i, j = divmod(n, N)
            self.play(rbox.animate.move_to(VGroup(*[a_cells[x] for x in row(i)])),
                      cbox.animate.move_to(VGroup(*[b_cells[x] for x in col(j)])),
                      FadeIn(c_nums[n], scale=1.6), ChangeDecimalToValue(cpu_n, (n + 1) * N), run_time=0.32)
        assert cpu_n.get_value() == CPU_STEPS
        self.wait(1)

        # ---- Beat 3: what a GPU actually is (camera dive) ------------------------------------
        # SAY: "A GPU does not have one fast core. It has thousands of small ones. Wipe C and do it
        #       again, the GPU's way."
        # WHY: the CPU box itself becomes the GPU, so the comparison is one picture changing.
        gpu = gpu_block([-3.65, -2.25, 0])
        outline, gpu_label, sms = gpu
        self.play(FadeOut(c_nums), FadeOut(rbox), FadeOut(cbox),
                  ReplacementTransform(cpu[0], outline), ReplacementTransform(cpu[1], gpu_label))
        self.play(LaggedStart(*[FadeIn(sm, scale=0.8) for sm in sms], lag_ratio=0.08), run_time=1.2)

        # SAY: "Zoom in. The chip is a grid of streaming multiprocessors. Each one runs a crowd of
        #       threads and has a small, fast, shared memory of its own."
        # WHY: the camera move IS the explanation of scale: block, then SM, then one thread.
        sm = sms[1]
        threads, mem = sm[1], sm[2]
        z1 = 3.0 / frame.width
        cap1 = Text("one SM: threads + shared memory", font_size=28).scale(z1).next_to(sm, UP, buff=0.06)
        # NOTE: Cairo strokes are in world units, so they thicken as the camera dives. Thin them with the zoom.
        self.play(frame.animate.set(width=3.0).move_to(sm.get_center() + UP * 0.12),
                  sms.animate.set_stroke(width=0.4), outline.animate.set_stroke(width=0.8), run_time=2)
        self.play(FadeIn(cap1), threads.animate.set_fill(C_C, 0.45), Indicate(mem, color=C_MEM, scale_factor=1.15))
        self.wait(1.5)

        # SAY: "Closer: one thread. It is tiny, and its whole job is one cell of C. This thread owns
        #       C zero-zero: row zero of A times column zero of B. The sum we just did by hand."
        # WHY: symbols arrive only now, on the thing that executes them, after the numbers.
        th = threads[0]
        z2 = 0.45 / 14.222
        note = VGroup(Text("thread (0,0)", font_size=30),
                      Text("owns one cell of C", font_size=28),
                      MathTex("C_{00}", "=", r"\sum_k", "A_{0k}", "B_{k0}", font_size=46)).arrange(DOWN, buff=0.3)
        note[2][0].set_color(C_C), note[2][3].set_color(C_A), note[2][4].set_color(C_B)
        note.scale(z2).move_to(th)
        self.play(frame.animate.set(width=0.45).move_to(th), FadeOut(cap1), outline.animate.set_stroke(width=0.15),
                  sms.animate.set_stroke(width=0.08), th.animate.set_fill(C_C, 0.15).set_stroke(width=0.08),
                  run_time=2)   # th is inside sms: its own animation goes last so it wins
        self.play(FadeIn(note))
        self.wait(2.5)

        # SAY: "Back out. Sixteen cells, sixteen threads: each thread takes one cell."
        # WHY: the threads physically fly onto the cells they own; ownership is seen, not stated.
        self.play(Restore(frame), FadeOut(note), outline.animate.set_stroke(width=3),
                  sms.animate.set_stroke(width=1.2), th.animate.set_fill(C_C, 0.45).set_stroke(width=1.2), run_time=2)
        owners = VGroup(*[threads[n].copy() for n in range(CELLS)])
        self.play(LaggedStart(*[owners[n].animate.replace(c_cells[n]).set_fill(C_C, 0.18).set_stroke(C_C, 2)
                                for n in range(CELLS)], lag_ratio=0.06), run_time=2)

        # ---- Beat 4: lockstep (the hard idea: four small steps) ------------------------------
        # SAY: "The threads run as a warp: all sixteen execute the same instruction at the same
        #       moment. Step one: every thread multiplies its entry from column zero of A by its entry
        #       from row zero of B. Our thread adds one times two."
        # WHY: the worked line from the CPU beat stays on the board; each lockstep step underlines
        #      the term thread (0,0) is adding, so the new idea hangs on the old numbers.
        acc = VGroup(*[Integer(0, font_size=28, color=C_C).move_to(c_cells[n]) for n in range(CELLS)])
        gpu_line, gpu_n = counter(f"{CELLS} threads, steps:", 2.0, C_C)
        k_a, k_b = box(a_cells, col(0), C_A), box(b_cells, row(0), C_B)
        self.play(FadeIn(acc), FadeIn(gpu_line), Create(k_a), Create(k_b))
        for k in range(N):
            under = Underline(VGroup(work[2 + 4 * k], work[3 + 4 * k], work[4 + 4 * k]), color=C_C, buff=0.08)
            new = [Integer(int(PARTIAL[k][n // N][n % N]), font_size=28, color=C_C).move_to(c_cells[n]) for n in range(CELLS)]
            pace = 1.4 if k == 0 else 0.8          # the first step is the idea; the rest are repeats
            self.play(k_a.animate.move_to(VGroup(*[a_cells[x] for x in col(k)])),
                      k_b.animate.move_to(VGroup(*[b_cells[x] for x in row(k)])), Create(under), run_time=pace * 0.6)
            self.play(*[Transform(acc[n], new[n]) for n in range(CELLS)],
                      threads.animate(rate_func=there_and_back).set_fill(C_C, 1.0),
                      owners.animate(rate_func=there_and_back).set_fill(C_C, 0.7),
                      ChangeDecimalToValue(gpu_n, k + 1), run_time=pace)
            self.play(FadeOut(under), run_time=0.25)
            if k == 0:
                self.wait(1)
        assert gpu_n.get_value() == GPU_STEPS
        # SAY: "Four steps, and all of C is done. Not sixty-four in a queue: four, side by side."
        # WHY: the two counters sit one above the other so the comparison needs no extra words.
        self.play(FadeOut(k_a), FadeOut(k_b), Circumscribe(VGroup(cpu_line, gpu_line), color=C_C))
        self.wait(1.5)

        # ---- Beat 5: the real bottleneck is memory -------------------------------------------
        # SAY: "But there is a catch. A and B live in global memory, far from the threads, and slow.
        #       Every thread fetched four numbers of A and four of B: one hundred and twenty-eight
        #       slow reads, and most of them fetch a number some neighbour also fetched."
        # WHY: a count from the simulation, shown on the data being read, motivates the next idea.
        reads_line, reads_n = counter("global reads:", 1.4)
        self.play(FadeIn(reads_line))
        self.play(ChangeDecimalToValue(reads_n, NAIVE_READS),
                  LaggedStart(*[Indicate(m, scale_factor=1.5, color=WHITE) for m in [*a_nums, *b_nums]], lag_ratio=0.03),
                  run_time=2.5)
        self.wait(1)

        # SAY: "The fix is tiling. Group the threads into two-by-two blocks. One block needs only a
        #       two-by-two tile of A and a two-by-two tile of B at a time. Copy those eight numbers
        #       once into the SM's shared memory."
        # WHY: draw the actual memory: numbers visibly travel from the matrices into shared memory.
        tile_line, tile_n = counter(f"with {TILE}x{TILE} tiles:", 0.8, C_MEM)
        s_title = Text("shared memory of one SM", font_size=24, color=C_MEM).move_to([3.3, -0.85, 0])
        sa_cells, _ = grid(np.zeros((TILE, TILE)), [0.9, -1.85, 0], C_A)
        sb_cells, _ = grid(np.zeros((TILE, TILE)), [5.7, -1.85, 0], C_B)
        VGroup(sa_cells, sb_cells).set_stroke(C_MEM, 2.5)
        blk_cells, _ = grid(np.zeros((TILE, TILE)), [3.3, -1.85, 0], C_C)
        blk_cells.set_stroke(C_C, 2.5).set_fill(C_C, 0.18)
        blk_tag = Text("4 threads", font_size=24, color=C_C).next_to(blk_cells, DOWN, buff=0.12)

        def tiles(bi, bj, ph):
            """Cell indices of the A tile, B tile and C block for block (bi, bj) in phase ph."""
            a_idx = [(bi * TILE + i) * N + ph * TILE + k for i in range(TILE) for k in range(TILE)]
            b_idx = [(ph * TILE + k) * N + bj * TILE + j for k in range(TILE) for j in range(TILE)]
            c_idx = [(bi * TILE + i) * N + bj * TILE + j for i in range(TILE) for j in range(TILE)]
            return a_idx, b_idx, c_idx

        a_idx, b_idx, c_idx = tiles(0, 0, 0)
        t_a, t_b, t_c = box(a_cells, a_idx, C_A), box(b_cells, b_idx, C_B), box(c_cells, c_idx, C_C)
        others = VGroup(*[acc[n] for n in range(CELLS) if n not in c_idx])
        self.play(FadeIn(tile_line), FadeIn(s_title), FadeIn(sa_cells, sb_cells, blk_cells, blk_tag),
                  Create(t_c), others.animate.set_opacity(0.3))
        self.play(Create(t_a), Create(t_b))
        held = VGroup(*[a_nums[x].copy() for x in a_idx], *[b_nums[x].copy() for x in b_idx])
        slots = [*sa_cells, *sb_cells]
        self.play(LaggedStart(*[held[n].animate.move_to(slots[n]) for n in range(len(held))], lag_ratio=0.12),
                  ChangeDecimalToValue(tile_n, READS_PER_PHASE), run_time=2.5)

        # SAY: "Now the reuse. This one number of A, read once, feeds two threads: the two in its
        #       row. This one number of B feeds the two in its column. One slow read, two uses."
        # WHY: the saving is drawn as arrows on the picture: one source, two consumers.
        arrows = VGroup(
            *[Arrow(sa_cells[0].get_center(), blk_cells[j].get_center(), color=C_A, buff=0.2, stroke_width=4) for j in row(0, TILE)],
            *[Arrow(sb_cells[0].get_center(), blk_cells[i].get_center(), color=C_B, buff=0.2, stroke_width=4) for i in col(0, TILE)])
        reuse = Text(f"1 read, used by {REUSE} threads", font_size=24).move_to([3.3, -3.05, 0])
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.25), FadeIn(reuse), run_time=2)
        self.play(blk_cells.animate(rate_func=there_and_back).set_fill(C_C, 0.9), run_time=0.8)
        self.wait(1.5)

        # SAY: "Second phase: the next tile of A, the next tile of B, eight more reads, and this
        #       block's four cells are finished. Sixteen slow reads instead of thirty-two."
        # WHY: the same move repeated once at normal speed confirms the pattern before speeding up.
        def phase(bi, bj, ph, pace):
            a_idx, b_idx, c_idx = tiles(bi, bj, ph)
            fresh = VGroup(*[a_nums[x].copy() for x in a_idx], *[b_nums[x].copy() for x in b_idx])
            done = (bi * (N // TILE) + bj) * PHASES + ph + 1          # phases finished so far
            self.play(Transform(t_a, box(a_cells, a_idx, C_A)), Transform(t_b, box(b_cells, b_idx, C_B)),
                      Transform(t_c, box(c_cells, c_idx, C_C)), run_time=pace * 0.5)
            self.play(*[fresh[n].animate.move_to(slots[n]) for n in range(len(fresh))], FadeOut(held),
                      ChangeDecimalToValue(tile_n, done * READS_PER_PHASE),
                      blk_cells.animate(rate_func=there_and_back).set_fill(C_C, 0.9), run_time=pace)
            return fresh

        self.play(FadeOut(arrows))
        held = phase(0, 0, 1, 1.6)
        self.wait(1)

        # SAY: "The other three blocks do the same, on their own tiles."
        # WHY: already understood, so it runs fast; only the counter and the moving outlines matter.
        self.play(others.animate.set_opacity(1), run_time=0.5)
        for bi in range(N // TILE):
            for bj in range(N // TILE):
                for ph in range(PHASES):
                    if (bi, bj) != (0, 0):
                        held = phase(bi, bj, ph, 0.45)
        assert tile_n.get_value() == TILED_READS

        # SAY: "Sixty-four slow reads instead of one hundred and twenty-eight: half. That factor is the
        #       tile width. Real GPUs use tiles of sixteen or thirty-two, and cut slow reads by that
        #       much. Many small threads in lockstep, fed from shared memory: that is how a GPU
        #       multiplies matrices."
        # WHY: end on the two measured numbers, drawn to scale, not on a slogan.
        self.play(FadeOut(t_a), FadeOut(t_b), FadeOut(t_c), FadeOut(reuse), FadeOut(blk_tag))
        unit = 4.4 / NAIVE_READS
        bars = VGroup()
        for label, value, colour, y in [("no tiles", NAIVE_READS, GREY_B, -3.1), ("2x2 tiles", TILED_READS, C_MEM, -3.6)]:
            tag = Text(label, font_size=24).move_to([0.2, y, 0], LEFT)
            bar = Rectangle(width=value * unit, height=0.3, color=colour, fill_opacity=0.8, stroke_width=0).move_to([1.7, y, 0], LEFT)
            num = Integer(value, font_size=30, color=colour).next_to(bar, RIGHT, buff=0.15)
            bars.add(VGroup(tag, bar, num))
        self.play(LaggedStart(*[AnimationGroup(FadeIn(b[0]), GrowFromEdge(b[1], LEFT), FadeIn(b[2])) for b in bars], lag_ratio=0.5),
                  run_time=2)
        self.play(Circumscribe(VGroup(reads_line, tile_line), color=C_MEM))
        self.wait(3)
