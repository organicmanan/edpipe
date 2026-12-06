"""Running in the rain (long road).

Q1
Question (word for word from the request): Why do you get less wet when you run through the rain
          than when you walk? Does running always win? How fast should you go, and does it matter
          if the wind blows the rain at a slant (from in front or from behind)?
Answer (from rain_solution.py): water caught = rho*D*[A_top*u + A_front*|v - w|] / v.
          The body is a box 1.8 m tall, 0.3 m deep, 0.5 m wide (top 0.15 m^2, front 0.9 m^2);
          rain falls at u = 6 m/s, holds rho = 1 g per m^3 of air; road D = 100 m.
          No wind: walk 2 m/s -> 45 (head) + 90 (front) = 135 g; run 6 m/s -> 15 + 90 = 105 g.
            Running wins only because the head part shrinks; the front part is the tube you sweep,
            0.9 m^2 x 100 m = 90 g at ANY speed, so even an endless sprint costs 90 g.
          Rain from in front (w = 2 m/s): walk 225 g, run 135 g: run as fast as you can.
          Rain from behind (w = 2 m/s): walk at 2 (= wind) -> 45 g, front dry; run 6 -> 75 g;
            crawl 1 -> 180 g (back wet). Best speed = the wind's speed.
          Weak rain from behind (w = 0.5 m/s): match 0.5 -> 180 g; run 6 -> 97.5 g: run.
          Rule: match the wind exactly when the rain leans more than the box's diagonal
            (w/u > A_top/A_front = depth/height = 1/6, here w > 1 m/s); otherwise run flat out.
          So running does NOT always win: rain from behind, leaning more than the box's diagonal, is the exception.
New concepts: catch per second = density x window x speed through it (medium, S01);
              rain as you see it = its arrow minus yours, split into down and sideways (hard, S02:
                this viewer has never had a feel for relative motion);
              the front part is the swept tube, the same at any speed (hard, S03);
              wind changes only the sideways arrow, v - w (medium, S04);
              keep pace with rain from behind: front and back stay dry (medium, S04);
              best speed: match the wind iff the rain leans more than the box diagonal (hard, S05)
              -- 6 in all. S06 (the code) teaches nothing new.
Budget: S01 20 + 60 + 20 (routine set-up: the box's areas, the column's volume) = 100 s; S02 10 + 120 = 130 s;
        S03 10 + 10 (total = rate x time, routine) + 120 = 140 s;
        S04 10 + 60 + 60 + 20 (the cases' arithmetic) = 150 s; S05 10 + 140 (hard: the switch, derived) + 10 (answer) = 160 s;
        S06 30 s (code, routine). Total about 740 s (1833 spoken words).
Picture: side view of the actual problem: the box person on a 100 m road (start and finish flags),
         rain drops in the air. The box stays at a fixed place, left; when "you" move, the road and
         drops slide backwards under it (your own view). At the box's top-front corner the core
         picture: the rain-as-you-see-it arrow, split into a down arrow (through the top window) and
         a sideways arrow (through the front window). Question band on top; area().cols(0.5, 0.5):
         the road and box left, the working column right. S06 shows the code in the working zone.
Colours: blue = rain, its drops and its fall speed u (down arrow) and rho;
         yellow = your speed v; teal = the wind's sideways speed w;
         pink = the sideways arrow as you see it (v - w);
         orange = top window, A_top and every gram on the head;
         violet = front (and back) window, A_front, every gram on the front or back, and the tube;
         white = distance D and time. Answers get the box and tick, never a new colour.
Wrong move: S01 NO_WRONG (no rule yet to misuse; the column is built from the picture).
            S02 "moving faster drives more rain onto your head each second": fails, the down arrow
              stays 6 long when the sideways arrow grows.
            S03 "3 times as fast, 3 times less wet: 135/3 = 45 g": fails, the 90 g tube is still on
              the road.
            S04 "rain from behind: run as fast as you can to escape it": fails, at 6 m/s the pink
              arrow points into your face again, 75 g against 45 g.
            S05 "rain from behind: always match the wind": fails at w = 0.5, 180 g against 97.5 g.
Check: S01 three columns in 3 s = 2.7 g. S02 the slab swept in one second, 0.9 x 2 = 1.8 m^3.
       S03 shrink the top to nothing: the board's 90 g at any speed. S04 at v = w a drop beside the
       face keeps level with it all the way. S05 both winds against the diagonal: 2 m/s leans more
       (matching won, 45 < 75), 0.5 m/s leans less (running won, 97.5 < 180).
-- long road --
Problem first: walk at 2 m/s or run at 6 m/s across 100 m of rain? Running is out for less time
               but catches more each second: the viewer cannot say which wins.
Core picture: the box with the rain arrow as you see it, split into a down arrow through the top
              window and a sideways arrow through the front window. Every case is this picture with
              the sideways arrow changed: no wind v, from in front v + 2, from behind v - 2 (zero
              when matching, pointing at your back when slower). The best-speed rule is read off the
              same picture: the rain's lean against the box's diagonal.
Kid line (per idea, each said once after its picture): S01 a bucket catches the column that reaches
          it each second; S02 what hits a car's windscreen depends on how the drops move compared
          with the car; S03/S04 the marbles (below); S05 a seesaw, head cost against wind saving.
          The main one, S03 and S04: "It's like walking through a crowd of falling marbles: your head catches the marbles that
          fall while you are out; your front catches the ones you bump into. How many you bump into
          depends on how you move compared with the marbles."
Code: def wet(v, w):
          T = D / v                                 # time out: distance over speed
          head = RHO * A_TOP * U * T                # down arrow through the top window
          front = RHO * A_FRONT * abs(v - w) * T    # sideways arrow through the front (or back)
          return head + front
      best = min(range(1, 11), key=lambda v: wet(v, 2))   # -> 2, the wind's speed
After: 1. Rain from behind at w = 2 m/s, u = 6 m/s, the same box, 100 m, but you are injured and
          cannot go faster than 1.5 m/s. What speed do you choose, how wet do you get, and where?
          Answer: 1.5 m/s (below the wind, more speed always helps); 66.7 s out; head 60 g, back
          30 g, total 90 g.
       2. Rain falls at 6 m/s and is blown from behind so it leans at angle theta from the vertical
          (w = 6 tan theta). For the 1.8 m x 0.3 m box, for which angles is running flat out not
          best? Best speed and least water over 100 m, in terms of theta, then at theta = 30 deg.
          Answer: tan theta > 1/6, theta > 9.46 deg; v = 6 tan theta; least water
          = rho*A_top*D / tan theta = 15 / tan theta g; at 30 deg: v = 2*sqrt(3) = 3.46 m/s,
          15*sqrt(3) = 25.98 g.
       3. A cyclist: top 0.3 m^2, front 0.6 m^2, rain 6 m/s from in front at w = 3 m/s, 600 m,
          1 g/m^3. Water at 5 m/s and at 10 m/s, and the speed needed to stay under 500 g.
          Answer: W = 360 + 2160/v; 792 g and 576 g; v > 2160/140 = 108/7 = 15.4 m/s (360 g is
          the floor no speed beats).
"""
from edpipe_kit import *
from rain_solution import (
    RHO, U, U_FAST, HEIGHT, DEPTH, WIDTH, A_TOP, A_FRONT, D, V_WALK, V_RUN, V_SLOW, WIND, WEAK,
    V_MAX, COLUMN, HEAD_RATE, HEAD_3, FACE_RATE_WALK, FACE_RATE_RUN, T_WALK, HEAD_WALK, FACE_WALK,
    TOT_WALK, HEAD_RUN, FACE_RUN, TOT_RUN, TUBE_VOL, SPEEDUP, WRONG_THIRD, HW_SIDE_WALK,
    HW_FACE_RATE_WALK, HW_FACE_WALK, HW_TOT_WALK, HW_SIDE_RUN, HW_FACE_RUN, HW_TOT_RUN,
    TW_TOT_WALK, TW_SIDE_RUN, TW_FACE_RUN, TW_TOT_RUN, TW_SIDE_SLOW, T_SLOW, TW_HEAD_SLOW,
    TW_BACK_SLOW, TW_TOT_SLOW, T_WEAK, HEAD_WEAK, WK_FACE_RUN, WK_TOT_RUN, SAVE_STRONG,
    NET_STRONG, SAVE_WEAK, NET_WEAK, W_STAR, RATIO_DEN, LEAN_DEN, WEAK_LEAN_DEN, BEST_V,
)

Q_TEXT = ("Why do you get less wet when you run through the rain than when you walk? Does running "
          "always win? How fast should you go, and does it matter if the wind blows the rain at a "
          "slant (from in front or from behind)?")
Q_SHORT = "Walk or run in the rain? How fast? Does slanted rain change it?"


class S01_Q1_HeadWindow(LessonScene):
    SECTION = "Rain on a still head"
    NEW = ["water caught each second = water per cubic metre x window area x speed through the window"]
    NO_WRONG = ("The viewer has no rule yet to misapply: the column is built from the picture step by "
                "step, and any guess before it would be an invented mistake.")

    def construct(self):
        # SHOW: question band appears <- the request
        self.ask(Q_TEXT, short=Q_SHORT, read=[
            "Why do you get less wet running than walking? Does running always win? How fast should "
            "you go, and does slanted rain matter?"])
        # SHOW: a road in the left zone, start and finish flags, "100 m" on it <- D = 100
        with self.voice(f"Give it numbers. You must cross {D} metres of open road in the rain."):
            pass
        # SHOW: the box person appears at the start: "1.8 m" tall, "0.3 m" deep, "0.5 m" wide in a
        #       small corner sketch <- HEIGHT, DEPTH, WIDTH
        with self.voice(f"Make yourself a box: {HEIGHT:g} metres tall, {DEPTH:g} metres deep, "
                        f"{WIDTH:g} metres wide."):
            pass
        # SHOW: blue drops fill the air and fall; a blue down arrow "6 m/s" beside one drop <- U = 6
        with self.voice(f"With no wind, the rain falls straight down at {U} metres per second."):
            pass
        # SHOW: a 1 m cube outlined in the air among the drops, label "1 g of water" <- RHO = 1
        with self.voice(f"Every cubic metre of air holds {RHO} gram of falling water."):
            pass
        # SHOW: label under the road "walk 2 m/s or run 6 m/s?" <- V_WALK = 2, V_RUN = 6
        with self.voice(f"Walk at {V_WALK} metres per second, or run at {V_RUN}? We cannot say yet. "
                        "So start simpler: stand still."):
            pass
        # SHOW: the top face of the box outlined orange, label "top 0.15 m²" <- 0.3 x 0.5 on the box
        with self.voice(f"Standing still, rain lands only on your top: {DEPTH:g} by {WIDTH:g}, a "
                        f"window of {A_TOP:g} square metres. You own rectangle areas."):
            pass
        # SHOW: a dashed column rises from the top window, 6 m tall (scaled), drops inside it; its
        #       drops slide down into the window and the column empties <- the 6 m/s arrow
        with self.voice(f"How much lands in one second? A drop falls {U} metres in a second, so "
                        f"exactly the drops within {U} metres above you arrive."):
            pass
        # SHOW: working, right: "0.15 m² × 6 m = 0.9 m³"; the 0.15 flies from the window label, the 6
        #       from the arrow <- A_TOP, U
        with self.voice(f"That column's volume is the window times its height: {A_TOP:g} times {U}, "
                        f"which is {COLUMN:g} cubic metres."):
            pass
        # SHOW: the line extends: "× 1 g/m³ = 0.9 g each second", orange result <- the "1 g" cube
        with self.voice(f"Each cubic metre holds {RHO} gram, so that is {HEAD_RATE:g} grams on your "
                        "head every second."):
            pass
        # SHOW: a second rain beside it, the same 1 g per m³, arrow 12 m/s; its column is twice as
        #       tall <- U_FAST = 12, the same cube label
        with self.voice(f"So speed matters. Rain just as thick but falling at {U_FAST} would pour a "
                        "column twice as tall each second."):
            pass
        # SHOW: the fast rain fades; names appear under their numbers in the line: 1 -> ρ,
        #       0.15 -> A, 6 -> u <- the three numbers in the line
        with self.voice("Name the numbers. Rho, a Greek letter, is the density: water per cubic "
                        "metre. A is the window's area. u, the speed straight through it."):
            pass
        # SHOW: the line becomes "catch per second = ρ × A × u" in place, boxed <- the named line
        with self.voice("So water caught each second is rho times A times u: density, times window, "
                        "times speed through the window."):
            pass
        # SHOW: a bucket sketch beside the box, with its own short column
        with self.voice("It's like a bucket in the rain: each second, it catches the column that "
                        "reaches it in that second."):
            pass
        # SHOW (CHECK): a counter on the head ticks 0.9, 1.8, 2.7 as three columns pour in, one per
        #       second; tick beside the working <- HEAD_RATE, HEAD_3
        with self.voice(f"Check: stand for three seconds. Three columns pour in, and the counter "
                        f"reads {HEAD_3:g} grams."):
            pass
        # HOLD: the box, its column, the boxed rule ρ × A × u
        self.hold()


class S02_Q1_YourView(LessonScene):
    SECTION = "Rain as you see it"
    NEW = ["rain as you see it: its arrow minus your arrow, split into a down part and a sideways part"]

    def construct(self):
        # SHOW: question band appears <- the request
        self.ask(Q_TEXT, short=Q_SHORT, read=[
            f"Now you move. You walk at {V_WALK} metres per second, and there is no wind."])
        # SHOW: the road and drops slide left under the fixed box; drops strike its front face;
        #       yellow arrow "2 m/s" on the box <- V_WALK
        with self.voice("Now drops hit your front as well. How many each second? Our rule needs the "
                        "rain's speed straight through the window."):
            pass
        # SHOW: the front face outlined violet, label "front 0.9 m²" <- 1.8 x 0.5 on the box
        with self.voice(f"Your front is a second window: {HEIGHT:g} by {WIDTH:g}, which is "
                        f"{A_FRONT:g} square metres."):
            pass
        # SHOW: one blue drop falling straight down beside the front face, its arrow parallel to it
        with self.voice("But the rain falls straight down, along your front, never through it. So "
                        "why does your front get wet?"):
            pass
        # SHOW: road and drops keep sliding left; label over the box "your view: you stand still"
        with self.voice("Look from your own eyes. To you, you stand still, and the whole world "
                        "slides backwards."):
            pass
        # SHOW: on one drop, a pink sideways arrow "2 m/s" pointing at the box <- the yellow 2,
        #       reversed
        with self.voice(f"So to you, every drop also slides towards you at {V_WALK} metres per "
                        f"second, while it still falls at {U}."):
            pass
        # SHOW: the blue down arrow and the pink arrow join tip to tail; a slanted blue arrow closes
        #       the triangle <- the two arrows on the drop
        with self.voice("Add the two arrows tip to tail, as you already own with vectors. To you, "
                        "the rain comes in at a slant."):
            pass
        # SHOW: label beside the slanted arrow "rain's arrow − your arrow"
        with self.voice("Adding your arrow reversed is subtracting it. So the slanted arrow is the "
                        "rain's arrow minus yours. This picture we keep."):
            pass
        # SHOW: both window outlines flash as they ride along with the box
        with self.voice("Why your view? Your windows move with you, so only how drops move compared "
                        "with the windows decides what crosses them."):
            pass
        # SHOW: the slanted arrow moves to the box's top-front corner and splits: down part "6"
        #       through the top window, pink sideways part "2" into the front window <- the triangle
        with self.voice(f"Split it into components, which you own. The down part, {U}, goes through "
                        f"your top. The sideways part, {V_WALK}, through your front."):
            pass
        # SHOW: working: "top: 0.9 g each second" (from S01), under it "front: 1 × 0.9 × 2 = 1.8 g
        #       each second", violet <- rho, the front label, the pink 2
        with self.voice(f"Same rule on the front window: {RHO} times {A_FRONT:g} times {V_WALK} is "
                        f"{FACE_RATE_WALK:g} grams each second."):
            pass
        # SHOW (WRONG): label "faster → more on the head?" written by the top line
        with self.voice("Tempting: moving faster also drives more rain onto your head each second."):
            pass
        # SHOW (WRONG): the yellow arrow grows to 6 and the pink arrow grows to 6; the down arrow
        #       stays 6 long; the label is crossed out <- V_RUN
        with self.voice(f"Speed up to {V_RUN}. Only the sideways arrow grows. The down arrow stays "
                        f"{U}, so your top still catches {HEAD_RATE:g}."):
            pass
        # SHOW: new violet line "front: 1 × 0.9 × 6 = 5.4 g each second" <- the pink 6
        with self.voice(f"Your front, though, now catches {FACE_RATE_RUN:g} grams a second. Each "
                        "second, running gets you wetter."):
            pass
        # SHOW: label "what you catch depends on rain minus you"
        with self.voice("It's like a car in the rain: what hits the windscreen depends on how the "
                        "drops move compared with the car."):
            pass
        # SHOW (CHECK): back to walking: a violet slab 2 m deep in front of the face is shaded, then
        #       sweeps into the face in one second; "0.9 × 2 = 1.8 m³"; tick on the 1.8 line
        #       <- the pink 2, the front label
        with self.voice(f"Check: walking, in one second your front sweeps a slab of air {V_WALK} "
                        f"metres long: {FACE_RATE_WALK:g} cubic metres, so {FACE_RATE_WALK:g} grams."):
            pass
        # HOLD: the box, the split arrow, the catch lines
        self.hold()


class S03_Q1_WalkOrRun(LessonScene):
    SECTION = "Walk or run: the tube"
    NEW = ["the front part is the tube of air you sweep: the same water at any speed"]

    def construct(self):
        # SHOW: question band appears <- the request
        self.ask(Q_TEXT, short=Q_SHORT, read=[
            "Running catches more each second, but is out for less time. Which wins?"])
        # SHOW: S02's catch lines (top 0.9; front 1.8 walking, 5.4 running) parked at the top of the
        #       working <- S02
        with self.voice("To compare, take totals: the catch each second, times the seconds you are "
                        "out."):
            pass
        # SHOW: the box shrinks to a thin violet board, front only <- the front window
        with self.voice("Start smaller: a thin board, all front and no top. Carry it down the road."):
            pass
        # SHOW: working: "walk: 100 ÷ 2 = 50 s" <- the road's 100 m, the yellow 2
        with self.voice(f"Walking: time is distance over speed, which you own. {D} over {V_WALK} is "
                        f"{T_WALK:g} seconds."):
            pass
        # SHOW: "1.8 × 50 = 90 g" violet <- the 1.8 line, the 50
        with self.voice(f"{FACE_RATE_WALK:g} grams a second, for {T_WALK:g} seconds: {FACE_WALK:g} "
                        "grams on the board."):
            pass
        # SHOW: "run: 5.4 × 100/6 = 90 g" violet <- the 5.4 line, the road's 100, the yellow 6
        with self.voice(f"Running: {FACE_RATE_RUN:g} grams a second, for {D} over {V_RUN} seconds. "
                        f"That is {FACE_RUN:g} grams. Exactly the same."):
            pass
        # SHOW: a violet tube grows from the board along the road to the finish flag,
        #       "0.9 m² × 100 m" <- the board's 0.9, the road's 100
        with self.voice(f"Why? The board slices through a tube of air: {A_FRONT:g} square metres "
                        f"across, {D} metres long."):
            pass
        # SHOW: "0.9 × 100 = 90 m³ → 90 g" under the tube <- the tube's two labels
        with self.voice(f"It holds {TUBE_VOL:g} cubic metres: {FACE_WALK:g} grams. The board collects "
                        "each slice as it passes."):
            pass
        # SHOW: drops fall through the tube: some leave its floor, as many enter its roof
        with self.voice("Drops fall out of the tube, but new ones fall in just as fast. Every slice "
                        "always holds the same water."):
            pass
        # SHOW: the board runs the tube quickly, then slowly; the 90 stays
        with self.voice("So fast or slow, the board cuts the same tube once, and catches the same "
                        "water."):
            pass
        # SHOW: the top window comes back, orange: the full box again <- the box
        with self.voice("Now put your top back. The top sweeps nothing: rain just lands on it, "
                        "second after second."):
            pass
        # SHOW: "walk: head 0.9 × 50 = 45 g", orange <- the 0.9 line, the 50
        with self.voice(f"Walking: {HEAD_RATE:g} grams a second for {T_WALK:g} seconds is "
                        f"{HEAD_WALK:g} grams on your head."):
            pass
        # SHOW: "walk total: 45 + 90 = 135 g" <- the 45, the tube's 90
        with self.voice(f"Plus the tube's {FACE_WALK:g}: walking costs {TOT_WALK:g} grams."):
            pass
        # SHOW: "run: head 0.9 × 100/6 = 15 g", orange <- the 0.9 line, the road's 100, the yellow 6
        with self.voice(f"Running: the same {HEAD_RATE:g} a second, for {D} over {V_RUN} seconds, is "
                        f"only {HEAD_RUN:g} grams."):
            pass
        # SHOW: "run total: 15 + 90 = 105 g" <- the 15, the tube's 90
        with self.voice(f"Plus the same {FACE_RUN:g}: running costs {TOT_RUN:g} grams. Running wins."):
            pass
        # SHOW (WRONG): "135 ÷ 3 = 45 g?" written <- TOT_WALK, the 6 over the 2
        with self.voice(f"Tempting: {SPEEDUP} times as fast, so {SPEEDUP} times less wet. "
                        f"{TOT_WALK:g} over {SPEEDUP} is {WRONG_THIRD:g} grams."):
            pass
        # SHOW (WRONG): the violet tube is boxed, still full; the 45 is crossed out <- the tube's 90
        with self.voice(f"But the tube is still on the road, with its {FACE_RUN:g} grams. Running "
                        "only shrank the head part."):
            pass
        # SHOW: the 45 and 15 head lines boxed together; label "running saves only the head part"
        with self.voice("In words: running saves only what falls on your head. What you walk into, "
                        "you get anyway."):
            pass
        # SHOW: in place, 100 -> D, 2 -> v, 0.9 -> ρ A_top u: the head line becomes
        #       "ρ A_top u · D/v" <- the 45 line
        with self.voice("In letters: D is the road, v your speed, so time out is D over v."):
            pass
        # SHOW: (same line, held) the head line's letters settle
        with self.voice("Head part: rho, A top, u, times D over v."):
            pass
        # SHOW: the front line becomes "ρ A_front D" in place, no v in it <- the tube's 90 line
        with self.voice("Front part: rho, A front, D. No v at all: that is the tube."):
            pass
        # SHOW: a dial on v turns up; the head part shrinks towards 0; the total settles on 90
        with self.voice(f"So with no wind, faster always helps, but never below the tube's "
                        f"{FACE_RUN:g} grams."):
            pass
        # SHOW (CHECK): the top window shrinks to nothing; the head term goes to 0; the total reads
        #       90 at any v; tick <- the board's 90
        with self.voice(f"Check: shrink your top to nothing. The head part vanishes, leaving the "
                        f"board's {FACE_WALK:g} grams at any speed."):
            pass
        # HOLD: box, tube, the totals 135 and 105, the formula
        self.hold()
        # SHOW: a few marbles in the air; those in the tube light up as the box passes them
        with self.voice("It's like walking through falling marbles: your head catches those that "
                        "fall while you're out, your front the ones you bump into."):
            pass


class S04_Q1_Wind(LessonScene):
    SECTION = "Slanted rain"
    NEW = ["wind changes only the sideways arrow you see: v minus w",
           "keep pace with rain from behind, and your front and back stay dry"]

    def construct(self):
        # SHOW: question band appears <- the request
        self.ask(Q_TEXT, short=Q_SHORT, read=[
            "Now the wind blows the rain at a slant, from in front or from behind."])
        # SHOW: drops now fall at a slant; a teal sideways arrow "2 m/s" on one drop beside its blue
        #       "6" <- WIND, U
        with self.voice(f"Now a wind carries the rain sideways at {WIND} metres per second, while it "
                        f"still falls at {U}."):
            pass
        # SHOW: the core picture at the box's corner; only the pink sideways arrow is boxed
        with self.voice(f"Still {RHO} gram per cubic metre, still the same picture. The down arrow "
                        "is unchanged. Only the sideways arrow you see changes."):
            pass
        # SHOW: the teal arrow points at the box (rain from in front); the pink arrow grows to
        #       2 + 2 = 4 <- the teal 2, the yellow 2
        with self.voice(f"Rain from in front. It already comes at you at {WIND}. Walking adds your "
                        f"{V_WALK}. Sideways, you see {HW_SIDE_WALK}."):
            pass
        # SHOW: "front: 0.9 × 4 = 3.6 g/s, × 50 s = 180 g" violet <- the front label, the pink 4,
        #       the 50
        with self.voice(f"Your front catches {A_FRONT:g} times {HW_SIDE_WALK}, so "
                        f"{HW_FACE_RATE_WALK:g} grams a second. Over {T_WALK:g} seconds, "
                        f"{HW_FACE_WALK:g} grams."):
            pass
        # SHOW: "+ head 45 = 225 g" <- S03's walking head line
        with self.voice(f"The head part is unchanged, {HEAD_WALK:g}. Walking costs {HW_TOT_WALK:g} "
                        "grams."):
            pass
        # SHOW: the pink arrow grows to 6 + 2 = 8; "run: 0.9 × 8 × 100/6 = 120, + 15 = 135 g"
        #       <- the yellow 6, the teal 2
        with self.voice(f"Running, you see {HW_SIDE_RUN} sideways: {HW_FACE_RUN:g} on the front, "
                        f"{HEAD_RUN:g} on the head, {HW_TOT_RUN:g} in all."):
            pass
        # SHOW: "from in front: run" boxed
        with self.voice("From in front, running still wins. Go as fast as you can."):
            pass
        # SHOW: the teal arrow flips to point forward (rain from behind); at walking speed the pink
        #       arrow shrinks, 2 − 2 = 0, and vanishes <- the teal 2, the yellow 2
        with self.voice(f"Now rain from behind. It drifts forward at {WIND}, and you walk at "
                        f"{V_WALK}. Compared with you, it does not drift at all."):
            pass
        # SHOW: drops fall straight down past the front face, none touching it
        with self.voice("The sideways arrow is zero. To you the rain falls straight down, and your "
                        "front stays dry."):
            pass
        # SHOW: "walk with the wind: head 45 + front 0 = 45 g" <- the walking head line
        with self.voice(f"Only the head part is left: {TW_TOT_WALK:g} grams. Better than running with "
                        "no wind."):
            pass
        # SHOW (WRONG): label "outrun it?"
        with self.voice("Tempting: the rain is behind you, so outrun it as fast as you can."):
            pass
        # SHOW (WRONG): the yellow arrow grows to 6; the pink arrow reappears, 6 − 2 = 4, into the
        #       face <- the yellow 6, the teal 2
        with self.voice(f"At {V_RUN} you overtake the drops. You see them come sideways at "
                        f"{TW_SIDE_RUN}, into your face again."):
            pass
        # SHOW (WRONG): "0.9 × 4 × 100/6 = 60, + 15 = 75 g" next to the 45; the label crossed out
        with self.voice(f"Front {TW_FACE_RUN:g}, plus head {HEAD_RUN:g}: {TW_TOT_RUN:g} grams. More "
                        f"than walking's {TW_TOT_WALK:g}."):
            pass
        # SHOW: the yellow arrow shrinks to 1; the pink arrow flips to the back face: 1 − 2, size 1
        #       <- V_SLOW, the teal 2
        with self.voice(f"And slower, at {V_SLOW}? Now the drops overtake you, {TW_SIDE_SLOW} "
                        "sideways, and hit your back."):
            pass
        # SHOW: the back face outlined violet, "0.9 m²", the same size as the front <- the box
        with self.voice("Your back is the same size as your front, so the same rule works on it."):
            pass
        # SHOW: "100 s out: back 0.9 × 1 × 100 = 90, head 90, = 180 g" <- the road's 100, the 1
        with self.voice(f"You are out {T_SLOW:g} seconds. Back {TW_BACK_SLOW:g}, head "
                        f"{TW_HEAD_SLOW:g}: {TW_TOT_SLOW:g} grams. Worst of all."):
            pass
        # SHOW: the three totals 180, 45, 75 lined up under speeds 1, 2, 6; the 45 boxed
        with self.voice("In words: with rain from behind, keep pace with the wind. Then nothing "
                        "crosses your front or your back."):
            pass
        # SHOW: in place, the teal 2 -> w; the pink arrow's label becomes "v − w" <- the arrows
        with self.voice("In letters: call the wind's sideways speed w. The sideways arrow you see "
                        "is v minus w."):
            pass
        # SHOW: from in front, the teal label reads "w = −2"; pink "2 − (−2) = 4" <- the headwind
        with self.voice("Wind from in front counts as negative w, so v minus w becomes v plus the "
                        "wind, as we found."):
            pass
        # SHOW: the front line becomes "ρ A_front |v − w| · D/v" in place; bars around v − w
        with self.voice("The front part is rho, A front, the size of v minus w, times D over v. Size "
                        "means: ignore the sign."):
            pass
        # SHOW (CHECK): back to v = w; one drop next to the face is tracked down the road, keeping
        #       level with it all the way; tick <- the zero pink arrow
        with self.voice("Check on the road: walking with the wind, a drop beside your face moves "
                        "forward with it, and never touches."):
            pass
        # HOLD: the box with zero sideways arrow; the totals 180, 45, 75
        self.hold()
        # SHOW: marbles drawn drifting forward with the box
        with self.voice("The marbles still work. The wind makes them drift. Move with the drift, "
                        "and you bump into none."):
            pass


class S05_Q1_BestSpeed(LessonScene):
    SECTION = "How fast should you go?"
    NEW = ["best speed: match the wind when the rain leans more than your box's diagonal; otherwise "
           "run flat out"]

    def construct(self):
        # SHOW: question band appears <- the request
        self.ask(Q_TEXT, short=Q_SHORT, read=[
            "How fast should you go? With rain from behind, is matching the wind always best?"])
        # SHOW: the teal arrow shrinks to "0.5 m/s", rain from behind <- WEAK
        with self.voice(f"Try a weak wind from behind: {WEAK:g} metres per second. Matching it means "
                        f"walking at {WEAK:g}."):
            pass
        # SHOW: "100 ÷ 0.5 = 200 s; head 0.9 × 200 = 180 g" <- the road's 100, the teal 0.5
        with self.voice(f"That takes {T_WEAK:g} seconds. Your front stays dry, but your head "
                        f"collects {HEAD_WEAK:g} grams."):
            pass
        # SHOW (WRONG): label "always match the wind?" over the 180
        with self.voice("Tempting rule: with rain from behind, always match the wind."):
            pass
        # SHOW (WRONG): the pink arrow 6 − 0.5; "run 6: front 82.5 + head 15 = 97.5 g" beside the
        #       180; the label crossed out <- the yellow 6, the teal 0.5
        with self.voice(f"But run at {V_RUN}: front {WK_FACE_RUN:g}, head {HEAD_RUN:g}, total "
                        f"{WK_TOT_RUN:g}. Running wins this time."):
            pass
        # SHOW: back to the 2 m/s wind; front catch per second written "0.9 × (v − 2) = 0.9 × v − 1.8"
        #       <- the pink v − w with the teal 2
        with self.voice(f"So where is the switch? Back to the {WIND} metre wind, at any speed faster "
                        "than it. Split the front's catch per second."):
            pass
        # SHOW: "0.9 × v" boxed, linked to the violet tube <- the tube from S03
        with self.voice(f"The part {A_FRONT:g} times v, over the whole trip, is just the tube again: "
                        f"{FACE_RUN:g} grams, whatever your speed."):
            pass
        # SHOW: "− 1.8" boxed, teal <- 0.9 × the teal 2
        with self.voice(f"The other part, minus {SAVE_STRONG:g} grams a second, is rain the wind "
                        "carries forward, so your front misses it."):
            pass
        # SHOW: "each second out: head + 0.9, wind − 1.8 → − 0.9" <- the orange 0.9, the − 1.8
        with self.voice(f"So beyond the tube, each second out costs {HEAD_RATE:g} on the head and "
                        f"saves {SAVE_STRONG:g}. Net, it saves {-NET_STRONG:g}."):
            pass
        # SHOW: arrow "→ stay out longer: slow down to 2" <- the − 0.9
        with self.voice("Going slower means more seconds out, and here each one saves water. So "
                        "slow down."):
            pass
        # SHOW: the yellow arrow drops below the teal 2; the pink arrow flips to the back <- S04's
        #       180 g at 1 m/s
        with self.voice(f"But not below {WIND}. Slower than the wind, the drops hit your back, and "
                        "both head and back catch more."):
            pass
        # SHOW: the same line for the weak wind: "+ 0.9 − 0.45 → + 0.45 → run" <- the teal 0.5
        with self.voice(f"Weak wind: each second costs {HEAD_RATE:g} and saves only {SAVE_WEAK:g}. "
                        f"Net, it costs {NET_WEAK:g}. So spend as few seconds as you can: run."):
            pass
        # SHOW: the same line twice more: "no wind: + 0.9 − 0 → run"; "from in front: + 0.9 + 1.8
        #       → run" <- the teal 0, the teal −2
        with self.voice("No wind saves nothing. Rain from in front adds to your front instead. Every "
                        "second costs, so run as fast as you can."):
            pass
        # SHOW: "0.9 × w = 0.9 → w = 1 m/s" <- the head 0.9, the front 0.9
        with self.voice(f"The switch is where saving equals cost: {A_FRONT:g} times w equals "
                        f"{HEAD_RATE:g}. That is w equals {W_STAR:g} metre per second."):
            pass
        # SHOW: in place: head 0.9 -> "A_top u", 0.9 × w -> "A_front w":
        #       "match the wind if A_front w > A_top u"
        with self.voice("In letters: match the wind when A front times w beats A top times u. "
                        "Otherwise, run flat out."):
            pass
        # SHOW: both sides divided: "w / u > A_top / A_front = 0.3 / 1.8" <- the box's depth and
        #       height (the width cancels)
        with self.voice(f"The width cancels, so this says: w over u beats {DEPTH:g} over "
                        f"{HEIGHT:g}, your depth over your height."):
            pass
        # SHOW: the box's diagonal drawn, leaning 0.3 across for 1.8 down <- the box's edges
        with self.voice(f"On the picture, that is your box's diagonal. It leans {DEPTH:g} across "
                        f"for every {HEIGHT:g} down: 1 in {RATIO_DEN:g}."):
            pass
        # SHOW: the rain's arrow (teal across, blue down) laid over the diagonal
        with self.voice(f"And w over u is how far the rain leans: {WIND} across for every {U} down."):
            pass
        # SHOW: "2 / 6 = 1 in 3" beside the rain arrow, "1 in 6" beside the diagonal <- the arrow's
        #       teal 2 and blue 6, the diagonal's label
        with self.voice(f"That is 1 in {LEAN_DEN:g}: it leans more than your 1 in {RATIO_DEN:g}."):
            pass
        # SHOW: the rule boxed beside the diagonal: "leans more: match the wind / less: run"
        with self.voice("Rain from behind leaning more than your diagonal: match the wind. Leaning "
                        "less, or from in front: run flat out."):
            pass
        # SHOW (CHECK): the 2 m/s arrow lies outside the diagonal; tick beside 45 < 75 <- S04's
        #       totals
        with self.voice(f"Check: the {WIND} metre wind leans more than the diagonal, and matching "
                        f"won, {TW_TOT_WALK:g} grams to {TW_TOT_RUN:g}."):
            pass
        # SHOW (CHECK): the 0.5 arrow lies inside the diagonal; tick beside 97.5 < 180 <- this
        #       section's totals
        with self.voice(f"The {WEAK:g} metre wind leans 1 in {WEAK_LEAN_DEN:g}, less, and running "
                        f"won, {WK_TOT_RUN:g} to {HEAD_WEAK:g}."):
            pass
        # HOLD: the box, its diagonal, the two rain arrows, the boxed rule
        self.hold()
        # SHOW: a seesaw sketch: "head cost" on one side, "wind saving" on the other
        with self.voice("It's like a seesaw: rain on your head on one side, the wind's saving on the "
                        "other. Head heavier: run. Saving heavier: match the wind."):
            pass
        # SHOW: the answer card: "no wind or from in front: run, ≥ 90 g / from behind, leaning more
        #       than the diagonal: match the wind" <- the boxed rules above
        with self.voice(f"So running does not always win. Rain from behind, leaning more: match the wind. "
                        f"Otherwise run flat out, and still pay the tube's {FACE_RUN:g} grams."):
            pass
        # HOLD: the answer card
        self.hold()


class S06_Q1_Code(LessonScene):
    SECTION = "The same thing as code"
    NEW = []            # the formula from S03 to S05, typed as code: routine, so it goes fast

    def construct(self):
        # SHOW: question band appears <- the request
        self.ask(Q_TEXT, short=Q_SHORT, read=["Last, the whole answer as code."])
        # SHOW: in the working zone, code line "def wet(v, w):" <- the formula on the answer card
        with self.voice("From scratch: one function, how wet you get for a speed and a wind."):
            pass
        # SHOW: code line "T = D / v" <- the time line
        with self.voice("Time out: the road over your speed."):
            pass
        # SHOW: code line "head = RHO * A_TOP * U * T", orange <- the head part
        with self.voice("Head: rho, A top, u, times the time. The down arrow through the top."):
            pass
        # SHOW: code lines "front = RHO * A_FRONT * abs(v - w) * T", violet; "return head + front"
        #       <- the front part
        with self.voice("Front: rho, A front, the size of v minus w, times the time. abs means "
                        "size. Return the two added."):
            pass
        # SHOW: a loop runs v = 1 to 10 with w = 2; a table fills: 180, 45, 60, 67.5, ...; the 45
        #       row boxed <- BEST_V, V_MAX, the function
        with self.voice(f"Try every whole speed from 1 to {V_MAX} with the {WIND} metre wind. The "
                        f"least water comes at {BEST_V}: the wind's speed."):
            pass
