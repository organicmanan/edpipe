"""Running in the rain: when does speed keep you dry?

Q1
Question (word for word from the request): Why do you get less wet when you run through the rain
          than when you walk? Does running always win? How fast should you go, and does it matter
          if the wind blows the rain at a slant (from in front or from behind)?
Setup (model choices, on screen in a setup strip under the question, all from rain_solution.py):
          street D = 100 m; body a box H = 1.8 m tall, WIDTH = 0.5 m wide, DEPTH = 0.2 m chest to
          back, so front area A_FRONT = 0.9 m^2 and top area A_TOP = 0.1 m^2; rain falls at
          VR = 8 m/s; heavy rain holds RHO = 1 mL of water per m^3 of air; walk 2 m/s, run 5 m/s.
Answer (from rain_solution.py):
          Wetness W(v) = RHO * D * (A_TOP*VR + A_FRONT*|v - w|) / v, w = wind speed along your path
          (+ from behind, - in your face).
          No wind: front always gets RHO*D*A_FRONT = 90 mL (a fixed tunnel), top gets 0.8 mL/s x time.
            Walk 2 m/s: 90 + 40 = 130 mL. Run 5 m/s: 90 + 16 = 106 mL. Never below 90 mL. Run flat out.
          Headwind 2 m/s: walk 220 mL, run 142 mL. Run flat out.
          Tailwind 2 m/s: run 5 m/s: 16 + 54 = 70 mL; move at 2 m/s (the wind's speed): 40 mL, front
            dry; 1 m/s: 170 mL (back soaked). Best: move at the wind's speed.
          The rule (faster than the wind): W = RHO*D*[A_FRONT + (A_TOP*VR - A_FRONT*w)/v].
            A_TOP*VR > A_FRONT*w: run flat out. A_FRONT*w > A_TOP*VR: move at the wind's speed.
            Switch at w = A_TOP*VR/A_FRONT ~ 0.89 m/s for this body. Light breeze 0.5 m/s from behind:
            matching gives 160 mL, running at 5 gives 97 mL, so run.
          So running does NOT always win: with a tailwind stronger than about 0.89 m/s, walk with the wind.
New concepts: rain as water spread through the air (light);
              the front sweeps a fixed tunnel of rain, whatever your speed (hard);
              the top catches rain for as long as you are out (medium);
              seen from you, a drop's forward speed is its own minus yours (medium);
              tailwind: at the wind's speed your front stays dry (hard);
              the wetness formula for any speed and any wind (medium);
              the one comparison that decides run or match (hard)
              (7 concepts, one over the "about 6" guide: the formula cannot be split from its rule)
Budget: S01 20 + 30 + 120 + 2x10 = 190 s; S02 60 + 5x10 = 110 s; S03 60 + 120 + 10 = 190 s;
        S04 60 + 3x10 = 90 s; S05 120 + 2x10 = 140 s. Total about 720 s (beginner pace).
Picture: side view of the 100 m street with the box-person on it and blue drops in the air; front
         face orange, top face yellow. Question band on top with the setup strip under it.
         area().cols(0.58, 0.42): street and body left (an "from your eyes" inset box appears in its
         lower corner in S03; the graph takes that corner in S04-S05), working column right.
         Each section is its own scene and opens on the board the previous one left (no wipe).
Colours: blue = rain: drops, fall speed VR, RHO, every "mL per m^3". orange = the front: front face,
         A_FRONT, the tunnel, every front rate and front amount (and back, which is the same face
         size). yellow = the top: top face, A_TOP, the rain column, every top rate and top amount.
         teal = the wind w and its arrows. white = your speed v, times, totals. Emphasis is a box
         (spot), never a colour.
Wrong move: S01 "running, more drops hit your chest each second, so the front gets wetter" - fails:
            4.5 mL/s x 20 s and 1.8 mL/s x 50 s are both 90, the same tunnel on the street.
            S02 "2.5 times faster, so 2.5 times drier: 52 mL" - fails: the tunnel's 90 sits in both
            totals, untouched; only the top shrinks.
            S03 "running always wins, so run in the tailwind" - fails: running gives 70 mL, moving at
            the wind's speed gives 40; in the inset the runner's chest meets slanted drops, the
            matcher's chest meets none.
            S04 "drop the bars, write v - w" - fails at 1 m/s in the tailwind: front -90 mL, total
            -10 mL, while the S03 inset shows the back soaked.
            S05 "any wind from behind: match it" - fails for a 0.5 m/s breeze: 160 mL matching against
            97 mL running; the breeze's graph has its low point far right, not at 0.5.
Check: S01 the tunnel volume 90 m^3 x 1 mL = 90, equal to both rate x time products.
       S02 the runner by rates: (4.5 + 0.8) mL/s x 20 s = 106, equal to 90 + 16.
       S03 at 2 m/s the drop beside the chest moves at 2 m/s, so does the chest: it never touches;
           only the top's 0.8 x 50 = 40.
       S04 the formula at 1, 2, 5 m/s gives 170, 40, 70: S03's three counted totals.
       S05 the plain-code search over speeds picks 2 m/s and 40 mL, the graph's low point and S03's
           answer.
-- long road --
Problem first: you are 100 m from shelter in heavy rain. Walk or run? Intuition says run, but you
               also crash into more drops per second. Which wins, and does wind change it? The
               viewer cannot settle it without splitting the body into front and top.
Core picture: the box crossing the street leaves an orange tunnel behind it (fixed size) while a
              yellow column of rain keeps dropping on its top (grows with time); with wind, the
              drops seen "from your eyes" tilt by your speed minus the wind's.
Kid line: "Your chest pays for the path, your head pays for the time. So hurry, unless the wind is
          carrying the rain along with you: then walk with it."
Code: plain Python, no libraries, each line one row of the working:
          def wet(v, w):
              t = D / v                              # time = distance / speed
              top = RHO * A_TOP * VR * t             # top rate x time
              front = RHO * A_FRONT * abs(v - w) * t # front rate x time (chest or back)
              return top + front
          best = None
          for k in range(1, 21):                     # speeds 0.5, 1.0, ... 10 m/s
              v = k / 2
              if best is None or wet(v, 2) < wet(best, 2):
                  best = v
          print(best, wet(best, 2))                  # 2.0 40.0
After: 1. A child 1.0 m tall, 0.3 m wide, 0.2 m deep crosses the same 100 m in the same rain with
          the 2 m/s tailwind. Best speed, and how wet? (A_FRONT*w = 0.6 > A_TOP*VR = 0.48, so move
          at 2 m/s: 0.48 mL/s x 50 s = 24 mL.)
       2. Same tailwind 2 m/s, adult box, but you must cross in at most 25 s to catch a bus. Best
          speed and wetness? (Must go at least 4 m/s; above the wind, slower is drier because
          A_FRONT*w > A_TOP*VR, so exactly 4 m/s: 0.8 x 25 + 0.9 x 2 x 25 = 20 + 45 = 65 mL.)
       3. Show that, with a tailwind w, matching it (RHO*D*A_TOP*VR/w) beats any very fast run
          (which tends to RHO*D*A_FRONT) exactly when A_FRONT*w > A_TOP*VR. (A_TOP*VR/w < A_FRONT
          rearranges to A_TOP*VR < A_FRONT*w; the same comparison as in the video.)
"""
from edpipe_kit import *
from rain_solution import (
    Q_TEXT, Q_SHORT, D, H, WIDTH, DEPTH, A_FRONT, A_TOP, VR, RHO, V_WALK, V_RUN,
    T_WALK, T_RUN, TUNNEL, FRONT, FRONT_RATE_WALK, FRONT_RATE_RUN,
    TOP_RATE, TOP_WALK, TOP_RUN, WET_WALK, WET_RUN, SPEEDUP, NAIVE_RUN, RUN_RATE,
    W_TAIL, REL_TAIL_RUN, FRONT_RATE_TAIL_RUN, FRONT_TAIL_RUN, TAIL_RUN, TAIL_MATCH,
    V_SLOW, T_SLOW, REL_TAIL_SLOW, BACK_RATE_SLOW, TAIL_SLOW,
    TOP_SIDE, FRONT_SIDE, W_WEAK, T_WEAK, WEAK_MATCH, WEAK_RUN, FRONT_SIDE_WEAK, W_STAR,
    W_HEAD, REL_HEAD_RUN, HEAD_WALK, HEAD_RUN, BEST_V, BRACKET_TAIL, B_MATCH, B_RUN, V_MIN, V_MAX,
    NOBARS_FRONT, NOBARS_SLOW,
)


class S01_Front(LessonScene):
    SECTION = "Walk or run: the front"
    NEW = ["rain as water spread through the air",
           "the front sweeps a fixed tunnel of rain, whatever your speed"]

    def construct(self):
        # SHOW: question band on top <- the request
        self.ask(Q_TEXT, short=Q_SHORT, read=[
            "Why do you get less wet running through rain than walking? Does running always win?",
            "How fast should you go, and does it matter if the wind slants the rain?"])
        # SHOW: setup strip under the band; the street appears, flags at both ends, "100 m" <- setup strip D
        with self.voice(f"To settle it with numbers: you must cross {D} metres of open street in heavy rain, "
                        "with no umbrella."):
            pass
        # SHOW: box-person at the start flag, labels 1.8 m, 0.5 m, 0.2 m <- setup strip H, WIDTH, DEPTH
        with self.voice(f"Treat your body as a box: {H} metres tall, {WIDTH} wide, {DEPTH} from chest to back. "
                        "Upright, at a steady speed."):
            pass
        # SHOW: blue drops fill the air above the street, falling straight down; arrow "8 m/s" <- setup strip VR
        with self.voice(f"No wind yet. The rain falls straight down, at about {VR} metres per second."):
            pass
        # SHOW: one cubic metre outlined among the drops, label "1 mL" in blue <- setup strip RHO
        with self.voice(f"Heavy rain carries about {RHO} millilitre of water in every cubic metre of air, "
                        "spread out as drops."):
            pass
        # SHOW: (same cube, held) the cube's drops pulse once
        with self.voice("So the water you collect is set by how much rain-filled air meets your body. "
                        "That is the whole question."):
            pass
        # SHOW: a second box appears below the first; labels "walk 2 m/s" and "run 5 m/s" in white <- setup strip
        with self.voice(f"Two choices: walk at {V_WALK} metres per second, or run at {V_RUN}. Which keeps you drier?"):
            pass
        # SHOW: front face of each box turns orange <- the boxes
        with self.voice("Rain can reach you in two places. First the front, the face that pushes into the air ahead."):
            pass
        # SHOW: top face of each box turns yellow <- the boxes
        with self.voice("Then the top, your head and shoulders, where falling rain lands. Take the front first."):
            pass
        # SHOW: the drops stop falling, frozen in mid-air <- the drops
        with self.voice("A simpler world first. Freeze every drop, hanging still in the air."):
            pass
        # SHOW: the walker crosses the street; drops met by the orange front vanish, an orange tunnel stays behind <- front face
        with self.voice("Walk through them. Your front scoops up every drop in its way, and leaves an empty tunnel behind."):
            pass
        # SHOW: the runner crosses faster; its orange tunnel draws, the same size as the walker's <- front face
        with self.voice("Now run through the same frozen drops. The tunnel is exactly the same size. Speed changed nothing."):
            pass
        # SHOW: drops start falling again; a drop beside the front slides down along the face <- the drops
        with self.voice("Now let the rain fall again. Falling moves a drop straight down, along your front, never into it."):
            pass
        # SHOW: (same beat) the two tunnels stay on the street
        with self.voice("So falling adds nothing at the front. The front still meets just the drops in its tunnel."):
            pass
        # SHOW: front face labels 1.8 and 0.5 slide into the working: "front = 1.8 x 0.5 = 0.9 m^2" in orange <- box labels
        with self.voice(f"How big is the tunnel? Across, it is your front: {H} by {WIDTH}, so {A_FRONT} square metres."):
            pass
        # SHOW: "tunnel = 100 x 0.9 = 90 m^3" in orange <- street's 100 m, the 0.9 above
        with self.voice(f"It is as long as the street, {D} metres. So it holds {TUNNEL} cubic metres of air."):
            pass
        # SHOW: "front water = 90 x 1 = 90 mL" in orange <- tunnel's 90, the 1 mL cube
        with self.voice(f"With {RHO} millilitre in each cubic metre, your front collects {FRONT} millilitres. "
                        "Walking or running."):
            pass
        # SHOW (WRONG): on the runner, the front sweeps 0.9 x 5 = 4.5 m^3 each second, "4.5 mL/s" <- 0.9 above, run 5
        with self.voice(f"Tempting: but the runner crashes into more drops. Each second, his front sweeps {A_FRONT} "
                        f"times {V_RUN}: {FRONT_RATE_RUN} millilitres."):
            pass
        # SHOW (WRONG): on the walker, "0.9 x 2 = 1.8 mL/s" <- 0.9 above, walk 2
        with self.voice(f"The walker sweeps {A_FRONT} times {V_WALK}: only {FRONT_RATE_WALK} each second. "
                        "So running soaks your front more?"):
            pass
        # SHOW (WRONG): under each rate, "time = 100 / 5 = 20 s" and "100 / 2 = 50 s" <- street 100, the speeds
        with self.voice(f"Count the seconds too. Time is distance over speed: the runner is out {T_RUN} seconds, "
                        f"the walker {T_WALK}."):
            pass
        # SHOW (WRONG): "4.5 x 20 = 90" and "1.8 x 50 = 90"; "soaks more" crossed out <- the rates and times above
        with self.voice(f"{FRONT_RATE_RUN} times {T_RUN} is {FRONT}. {FRONT_RATE_WALK} times {T_WALK} is {FRONT}. "
                        "Exactly the same."):
            pass
        # SHOW: under the two products, "more per second, fewer seconds" <- the two products
        with self.voice("More drops each second, but fewer seconds. They cancel exactly, because both fronts empty "
                        "the same tunnel."):
            pass
        # SHOW (CHECK): box on the tunnel's 90 m^3, then on both 90s; tick <- tunnel row, the products
        with self.voice(f"Check on the street: the tunnel is {TUNNEL} cubic metres at {RHO} millilitre each. "
                        f"{FRONT}, as both sums said."):
            pass
        # HOLD: the two equal tunnels and "front = 90 mL"
        self.hold()
        # SHOW: label "chest pays for the path" under the tunnels <- the tunnels
        with self.voice("Like a kid walking through a hall of soap bubbles: stroll or sprint, you pop the same bubbles."):
            pass


class S02_Top(LessonScene):
    SECTION = "Walk or run: the top"
    NEW = ["the top catches rain for as long as you are out"]

    def construct(self):
        # SHOW: question band, street, both boxes, tunnels and the front rows as S01 left them (new scene, same board); tunnels dim; box on the yellow top faces <- the boxes
        with self.voice("Now the top. Here the rain really does fall in, so the story is different."):
            pass
        # SHOW: "top = 0.5 x 0.2 = 0.1 m^2" in yellow <- box labels 0.5, 0.2
        with self.voice(f"The top is {WIDTH} by {DEPTH} metres, so {A_TOP} square metres."):
            pass
        # SHOW: walker stopped; a yellow column 8 m tall stands on its top, falling into it <- arrow 8 m/s
        with self.voice(f"Stand still for one second. Rain falls {VR} metres a second, so every drop up to {VR} "
                        "metres above your head lands on it."):
            pass
        # SHOW: (same column, held) label "8 m" beside it in blue
        with self.voice(f"That is a column of air, your top's size, {VR} metres tall, emptied onto you each second."):
            pass
        # SHOW: "0.1 x 8 = 0.8 m^3 each second -> 0.8 mL/s" in yellow <- the column, the 1 mL cube
        with self.voice(f"That column is {A_TOP} times {VR}, {TOP_RATE} cubic metres of air: {TOP_RATE} millilitres "
                        "on your head every second."):
            pass
        # SHOW: the box slides along the street; the column rides along with it, same height <- the column
        with self.voice("Moving sideways does not shrink it: the rain still falls straight down, so the column just "
                        "rides along above you."):
            pass
        # SHOW: "top water = 0.8 x time" in yellow <- 0.8 above
        with self.voice("So the top's water is that rate times the seconds you are outside. Here, time is what matters."):
            pass
        # SHOW: "walk: 0.8 x 50 = 40 mL" <- 0.8 above, walker's 50 s from S01
        with self.voice(f"Walking, you are out {T_WALK} seconds: {TOP_RATE} times {T_WALK}, {TOP_WALK} millilitres."):
            pass
        # SHOW: "run: 0.8 x 20 = 16 mL" <- 0.8 above, runner's 20 s
        with self.voice(f"Running, only {T_RUN} seconds: {TOP_WALK} shrinks to {TOP_RUN}."):
            pass
        # SHOW: "walk total = 90 + 40 = 130 mL" <- tunnel's 90, top's 40
        with self.voice(f"Add the front. Walking: {FRONT} plus {TOP_WALK}, {WET_WALK} millilitres."):
            pass
        # SHOW: "run total = 90 + 16 = 106 mL" <- tunnel's 90, top's 16
        with self.voice(f"Running: {FRONT} plus {TOP_RUN}, {WET_RUN}. With no wind, running wins."):
            pass
        # SHOW (WRONG): "5 / 2 = 2.5 times faster -> 130 / 2.5 = 52 mL?" <- the two speeds, walk total
        with self.voice(f"Tempting: running {SPEEDUP} times as fast should make you {SPEEDUP} times drier. "
                        f"{WET_WALK} over {SPEEDUP} is {NAIVE_RUN}."):
            pass
        # SHOW (WRONG): box on the 90 in both totals; "52" crossed out <- the two total rows
        with self.voice(f"But speed only shrinks the top. The front's {FRONT} sits in both totals, untouched. "
                        f"So {WET_RUN}, not {NAIVE_RUN}."):
            pass
        # SHOW: a third box labelled "very fast" crosses in a blink: tunnel drawn, top column gone; "-> 90 mL" <- tunnel row
        with self.voice(f"Even infinitely fast, the top gets nothing, but the front still empties its tunnel: "
                        f"{FRONT} millilitres. You never beat that."):
            pass
        # SHOW: "no wind: run as fast as you can" under the totals <- the totals
        with self.voice(f"So, no wind: run as fast as you can. Every bit of speed helps, but only down to {FRONT}."):
            pass
        # SHOW (CHECK): on the runner, "(4.5 + 0.8) x 20 = 5.3 x 20 = 106"; tick by the run total <- S01's 4.5, 0.8 above, 20 s
        with self.voice(f"Check by rates: each second the runner takes {FRONT_RATE_RUN} plus {TOP_RATE}, "
                        f"{RUN_RATE} millilitres, for {T_RUN} seconds. {WET_RUN}."):
            pass
        # HOLD: the box with its tunnel and the yellow column, the two totals
        self.hold()
        # SHOW: label "head pays for the time" beside the column <- the column
        with self.voice("The core picture: a tunnel of fixed size at the front, and a roof that drips for as long "
                        "as you are out."):
            pass


class S03_Wind(LessonScene):
    SECTION = "Rain on a slant"
    NEW = ["seen from you, a drop's forward speed is its own minus yours",
           "tailwind: at the wind's speed your front stays dry"]

    def construct(self):
        # SHOW: question band, street, box and the walk/run total rows as S02 left them (new scene, same board); box on "slant ... from behind" in the band <- the question
        with self.voice(f"Now the wind. Say it blows from behind you, carrying the rain forward at {W_TAIL} metres "
                        "per second."):
            pass
        # SHOW: the drops tilt forward; one drop's arrow splits into 8 down (blue) and 2 forward (teal) <- VR, W_TAIL
        with self.voice(f"Split it into components, as you know from vectors: each drop moves {VR} down, and "
                        f"{W_TAIL} forward, your way."):
            pass
        # SHOW: the S01 tunnel flickers on the street, then dims <- S01 tunnel
        with self.voice("The tunnel picture breaks: the drops drift forward while you cross. "
                        "What does your front really meet?"):
            pass
        # SHOW: an inset box "from your eyes" opens lower left: the walker, no wind <- S01's walker
        with self.voice(f"Look from your own eyes. Start with a case we know: no wind, walking at {V_WALK}."):
            pass
        # SHOW: in the inset, the street and drops slide backward; each drop gets a white "2" arrow pointing back <- walk 2
        with self.voice(f"To you, the street slides backward at {V_WALK} metres per second, and so does every drop "
                        "in the air."):
            pass
        # SHOW: in the inset, tilted drops strike the orange front; "0.9 x 2 = 1.8 mL/s" boxed in the working <- S01's 1.8 row
        with self.voice(f"So they come at your chest at {V_WALK}. That is the walker's front rate from before, "
                        f"{A_FRONT} times {V_WALK}: {FRONT_RATE_WALK}."):
            pass
        # SHOW: rule written in the working: "forward speed seen by you = its own - yours" in white <- the inset arrows
        with self.voice("The rule: a drop's forward speed, as you see it, is its own forward speed minus yours."):
            pass
        # SHOW: in the inset, the 8 m/s down part stays, boxed <- VR arrow
        with self.voice(f"The downward part is untouched, still {VR}. So the top still gets {TOP_RATE} millilitres "
                        "every second, wind or not."):
            pass
        # SHOW: inset switches to the runner in the tailwind: "2 - 5 = -3", drops hit the chest at 3 <- W_TAIL, run 5
        with self.voice(f"Now the tailwind, running at {V_RUN}. Forward speed {W_TAIL} minus {V_RUN} is minus "
                        f"{REL_TAIL_RUN}: drops hit your chest at {REL_TAIL_RUN}."):
            pass
        # SHOW: "front: 0.9 x 3 = 2.7 mL/s, x 20 s = 54 mL" in orange <- 0.9, the 3, runner's 20 s
        with self.voice(f"Front: {A_FRONT} times {REL_TAIL_RUN}, {FRONT_RATE_TAIL_RUN} a second, for {T_RUN} "
                        f"seconds: {FRONT_TAIL_RUN} millilitres."):
            pass
        # SHOW: "run total = 16 + 54 = 70 mL" <- top's 16 from S02, front's 54
        with self.voice(f"Add the top's {TOP_RUN}: running in this tailwind gives {TAIL_RUN} millilitres."):
            pass
        # SHOW: inset switches to a walker at 2: "2 - 2 = 0", the drops fall straight down beside the chest <- W_TAIL, walk 2
        with self.voice(f"Now move at {W_TAIL}, the wind's own speed. {W_TAIL} minus {W_TAIL} is zero. "
                        "To you, the rain falls straight down."):
            pass
        # SHOW: "front: 0.9 x 0 = 0"; "top: 0.8 x 50 = 40 mL" in yellow <- the 0, S02's 0.8, walker's 50 s
        with self.voice(f"Nothing crosses your front. Only the top gets wet: {TOP_RATE} for {T_WALK} seconds, "
                        f"{TAIL_MATCH} millilitres."):
            pass
        # SHOW (WRONG): "no wind taught us: always run" written beside 70 <- S02's answer line
        with self.voice(f"Tempting: we just learned that running wins, so run. But running gives {TAIL_RUN}, "
                        f"moving with the wind {TAIL_MATCH}."):
            pass
        # SHOW (WRONG): inset shows the two side by side: slanted drops on the runner's chest, none on the matcher's; "always run" crossed out <- the inset
        with self.voice("Running overtakes the drops and drives your chest into them. Matching the wind lets them fall "
                        "past you."):
            pass
        # SHOW: inset: a walker at 1: "2 - 1 = +1", drops hit the back; "(0.9 + 0.8) x 100 = 170 mL" <- W_TAIL, speed 1, back = front size
        with self.voice(f"Slower is no better. At {V_SLOW}, the rain catches up and hits your back: "
                        f"{BACK_RATE_SLOW} plus {TOP_RATE}, for {T_SLOW} seconds, {TAIL_SLOW}."):
            pass
        # SHOW: "170 > 40 < 70" with the speeds 1, 2, 5 under them <- the three totals
        with self.voice(f"So in this tailwind the driest speed is the wind's speed, {W_TAIL}. Front and back stay dry; "
                        "only the top pays."):
            pass
        # SHOW (CHECK): on the street, a drop beside the matcher's chest and the chest move together at 2; tick on 40 <- W_TAIL, walk 2
        with self.voice(f"Check on the street: the drop beside your chest moves forward at {W_TAIL}, and so do you. "
                        "It never touches you."):
            pass
        # HOLD: the inset with drops falling straight past the matcher, "40 mL" ticked
        self.hold()
        # SHOW: label "walk beside it" under the inset <- the inset
        with self.voice("Like walking next to a friend at their pace: you never bump into them."):
            pass


class S04_Formula(LessonScene):
    SECTION = "One formula for any wind"
    NEW = ["the wetness formula for any speed and any wind"]

    def construct(self):
        # SHOW: question band, street, box, inset and the tailwind rows as S03 left them (new scene, same board); the runner's rows gather: "(top rate + front rate) x time" <- those rows
        with self.voice("Every case did the same thing: top rate plus front rate, times the time outside. "
                        "Write it once, for any speed."):
            pass
        # SHOW: under "1 x 0.1 x 8", letters appear in place: "rho A_top v_r", in yellow/blue <- S02's 0.8 row
        with self.voice(f"Top rate was {RHO} times {A_TOP} times {VR}. Call them rho, the rain per cubic metre; "
                        "the top area; the fall speed."):
            pass
        # SHOW: under "1 x 0.9 x |5 - 2|", letters in place: "rho A_front |v - w|" in orange <- S03's 2.7 row
        with self.voice("Front rate was rho, times front area, times the gap between your speed v and the wind's "
                        "speed w."):
            pass
        # SHOW: bars round "v - w" <- the |5 - 2| above
        with self.voice("The bars mean the size of the gap, sign dropped. A positive gap hits your chest, a negative "
                        "one your back."):
            pass
        # SHOW: "time = d / v" under "100 / 5" <- S01's time row
        with self.voice("Time was distance over speed: d over v."):
            pass
        # SHOW: the three join: "W = rho d (A_top v_r + A_front |v - w|) / v", boxed <- the three rows above
        with self.voice("Together: wetness is rho times d, times top area times fall speed plus front area times the "
                        "gap, all over v."):
            pass
        # SHOW (WRONG): a copy of W without the bars, "(v - w)", at v = 1, w = 2: "front = 100 x 0.9 x (1 - 2) = -90" <- the boxed W, slow walker's 1
        with self.voice(f"Tempting: skip the bars, just write v minus w. Try the slow walker, {V_SLOW} metre per "
                        f"second: the front gets {NOBARS_FRONT} millilitres."):
            pass
        # SHOW (WRONG): "total = 80 - 90 = -10 mL"; the S03 inset of the soaked back returns beside it; the copy crossed out <- the -90, top's 80
        with self.voice(f"Total: {NOBARS_SLOW}. Less than no water, while the picture shows his back soaked. "
                        "The sign only says which side gets hit."):
            pass
        # SHOW: box on the bars of the real W <- the boxed W
        with self.voice("So the bars stay: the front or the back meets rain at the size of the gap, whichever way "
                        "it points."):
            pass
        # SHOW (CHECK): W evaluated at w = 2 for v = 1, 2, 5: "170, 40, 70"; tick beside S03's three totals <- the boxed W, S03's totals
        with self.voice(f"Check against the street: at {V_SLOW}, {W_TAIL} and {V_RUN}, the formula gives "
                        f"{TAIL_SLOW}, {TAIL_MATCH} and {TAIL_RUN}, exactly what we counted."):
            pass
        # SHOW: graph lower left, wetness against speed for w = 2 (teal), through those three points <- the three values
        with self.voice(f"Plot it for every speed. It dips to {TAIL_MATCH} at the wind's speed, and rises both ways."):
            pass
        # HOLD: the boxed formula and its graph
        self.hold()


class S05_Rule(LessonScene):
    SECTION = "Run or match: the rule"
    NEW = ["the one comparison that decides run or match: top x fall speed against front x wind"]

    def construct(self):
        # SHOW: question band, the boxed W and its graph as S04 left them (new scene, same board); under W, "|v - w| = v - w" <- the bars
        with self.voice("When is matching better than running? Look at speeds above the wind's. There the gap is "
                        "simply v minus w."):
            pass
        # SHOW: "W = rho d [ A_front + (A_top v_r - A_front w) / v ]"; the A_front term boxed orange <- the boxed W
        with self.voice("Split the fraction. Front area alone, which ignores your speed: the tunnel again. "
                        "Plus a second part, divided by v."):
            pass
        # SHOW: box on "(A_top v_r - A_front w)" <- the line above
        with self.voice("Everything hangs on the top of that second part: top area times fall speed, "
                        "minus front area times wind."):
            pass
        # SHOW: "> 0: faster is drier -> run" <- the boxed bracket
        with self.voice("If it is positive, dividing by a bigger v shrinks it. Faster is drier: run flat out."):
            pass
        # SHOW: "< 0: faster is wetter -> match the wind" <- the boxed bracket
        with self.voice("If it is negative, dividing by a bigger v brings it closer to zero. That is bigger, "
                        "so faster is wetter."):
            pass
        # SHOW: "0.8 - 1.8 = -1": "-1 / 2 = -0.5 -> 100 x (0.9 - 0.5) = 40", "-1 / 5 = -0.2 -> 100 x (0.9 - 0.2) = 70" <- S02's 0.8, S03's 0.9 x 2, the two speeds
        with self.voice(f"Our tailwind: {TOP_SIDE} minus {FRONT_SIDE} is {BRACKET_TAIL}. Over {W_TAIL}, "
                        f"{B_MATCH}; over {V_RUN}, {B_RUN}, closer to zero. Hence {TAIL_MATCH} and {TAIL_RUN}."):
            pass
        # SHOW: arrow on the graph from 5 down to 2; box on the 170 at 1 <- the graph
        with self.voice(f"So slow down, but only to the wind's speed. Below it the rain hits your back, as the "
                        f"{TAIL_SLOW} showed."):
            pass
        # SHOW: "0.8 < 1.8 -> match" boxed under the -1 row <- the -1 row
        with self.voice("The rule in one comparison: top area times fall speed against front area times wind. "
                        "Wind bigger: match it."):
            pass
        # SHOW (WRONG): "any tailwind: match it", and a light breeze w = 0.5 (teal) <- question band "from behind"
        with self.voice(f"Tempting now: with any wind from behind, match it. Try a light breeze, {W_WEAK} metres "
                        "per second."):
            pass
        # SHOW (WRONG): "0.8 x 200 = 160" and "run 5: 97"; the breeze's curve on the graph, low point far right; "any tailwind" crossed out <- 0.8, 100 / 0.5, the formula
        with self.voice(f"Matching it, you are out {T_WEAK} seconds: {WEAK_MATCH} millilitres. Running at {V_RUN} "
                        f"gives {WEAK_RUN}. Running wins."):
            pass
        # SHOW: "0.8 > 0.9 x 0.5 = 0.45 -> run" <- the comparison row, the 0.5 breeze
        with self.voice(f"The comparison says so: {TOP_SIDE} beats {A_FRONT} times {W_WEAK}, {FRONT_SIDE_WEAK}. "
                        "Top side bigger: run."):
            pass
        # SHOW: "switch: w = 0.8 / 0.9 ≈ 0.89 m/s" <- the 0.8 and the 0.9 in the comparison row
        with self.voice(f"The switch is where the two sides are equal: wind {TOP_SIDE} over {A_FRONT}, about "
                        f"{W_STAR} metres per second, for this body."):
            pass
        # SHOW: headwind w = -2 (teal); bracket "0.8 + 0.9 x 2 > 0"; graph falls all the way right; "walk 220, run 142" <- the formula
        with self.voice(f"Wind in your face: w is minus {W_HEAD}, so the top of the second part becomes a sum, "
                        f"always positive. Run: {HEAD_RUN} against {HEAD_WALK}."):
            pass
        # SHOW: plain code beside the graph, five lines: wet(v, w) = top + front, each line pointing at its row <- the boxed W
        with self.voice("The same formula as plain code. Each line is one row on the board: time, top, front, "
                        "then the sum."):
            pass
        # SHOW: the loop under it; speeds 0.5 to 10 step 0.5 tried, output "2.0 40.0" <- the code
        with self.voice(f"A loop tries every speed from {V_MIN} to {V_MAX} metres per second and keeps the driest. "
                        f"Tailwind {W_TAIL}: it picks {BEST_V}."):
            pass
        # SHOW (CHECK): "2.0 40.0" moves onto the graph's low point; tick <- the code output, the graph
        with self.voice(f"Check: the code's answer, {TAIL_MATCH} millilitres at {BEST_V}, is the graph's low point, "
                        "and the walker who matched the wind."):
            pass
        # SHOW: answer boxed under the working: "no wind / headwind: run flat out; tailwind > 0.89 m/s: move with it" <- the comparison rows
        with self.voice(f"Answer. No wind or headwind: run as fast as you can. Tailwind stronger than about {W_STAR}: "
                        "move at the wind's speed."):
            pass
        # HOLD: the boxed answer, the graph, the box with its tunnel and column
        self.hold()
        # SHOW: "chest pays for the path, head pays for the time" under the answer <- S01, S02 labels
        with self.voice("In a kid's words: your chest pays for the path, your head pays for the time. Hurry, "
                        "unless the wind carries the rain with you."):
            pass
