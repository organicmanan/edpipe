"""Walking or running in the rain.

Brief: 720p, pace beginner, narration on. Baseline: high-school maths (speed = distance / time,
areas of rectangles, basic vectors and their components, simple algebra and graphs); no real feel
for this kind of physics. Goal: truly understand it, explain it simply, solve hard questions on it.

The sheet gives no numbers, so the lesson puts one set on the picture as labelled givens and
derives everything else from them (B_edpipe131_solution.py):
  road D = 100 m; walk 2 m/s, run 5 m/s; the person is a box 1.6 m tall, 0.5 m wide, 0.2 m deep,
  so top area 0.1 m^2 and front area 0.8 m^2; rain falls at 8 m/s; the air holds 0.5 mL of
  falling water per m^3; wind 3 m/s (and a gentle 0.5 m/s in S04).
Model: rain on the top per second = water per m^3 x top area x fall speed = 0.4 mL/s, whatever
  you do. Rain on the front (or back) per second = water per m^3 x front area x the speed at which
  you and the drops close in horizontally = 0.4 mL/s per 1 m/s of closing speed.
  Total = (D / v) x (0.5 x 0.1 x 8 + 0.5 x 0.8 x |v - w|),  w = the rain's forward drift.
  For v > w: total = 40 + (0.4 - 0.4 w) x time out, where 40 mL is the tunnel of air the front
  sweeps (0.8 m^2 x 100 m x 0.5 mL/m^3) and is the same at any speed.

Q (the whole sheet, one question; one section per part)
Question (word for word from the sheet): Why do you get less wet when you run through the rain
          than when you walk? Does running always win? How fast should you go, and does it matter
          if the wind blows the rain at a slant (from in front or from behind)?
Picture (all sections): side view. Question band on top. area().cols(0.58, 0.42): left = the road
          (100 m, flag at the end) with the person as a box on it and the rain as dots in the air;
          a small drop-arrow diagram (fall 8 down, drift sideways) parked bottom-left of the
          picture. Right = the ledger: one row per speed, columns time | top | front/back | total.
Colours: sky blue = the rain and every mL-per-m^3 figure; orange = the top face, its area and every
          top mL; violet = the front face, its area, the tunnel and every front mL; teal = the back
          face and every back mL; yellow = your speed (walk, run, sprint); pink = the wind / the
          rain's drift; green = total mL. Emphasis is a box or a dim, never a colour.

S01  Still air
Answer: walk 50 s: top 20 + front 40 = 60 mL; run 20 s: top 8 + front 40 = 48 mL. Running wins
        because only the top depends on time; the front's 40 mL is set by the road.
New concepts: rain on a face per second = the column of air that reaches it (light);
              the top's rain grows with time out (medium);
              the front sweeps a tunnel: the same rain at any speed (hard)
Budget: 20 + 10 (the box, routine) + 30 + 60 + 120 = 240 s
Wrong move: "walking is out 2.5 times longer, so the front gets 2.5 times more" - fails: the
            walker's and runner's tunnels, laid one above the other, are the same 100 m.
Check: sprint at 10 m/s: top 4 + front 40 = 44; never below the tunnel's 40.

S02  Rain from in front
Answer: walk: top 20 + front 100 = 120 mL; run: top 8 + front 64 = 72 mL. Always run flat out.
New concepts: drops and you close in at your speed plus the wind's (medium);
              front = tunnel + wind rain per second x time (medium)
Budget: 20 + 10 (top unchanged, routine) + 60 + 60 = 150 s
Wrong move: "the front gets 40 at any speed, as in still air" - fails: standing still, the
            slanted drops already hit the front, 1.2 mL every second.
Check: 40 + (0.4 + 1.2) x 50 = 120, the walking total counted face by face.

S03  Rain from behind
Answer: walk 2: top 20 + back 20 = 40 mL; match 3: top about 13.3, nothing else; run 5: top 8 +
        front 16 = 24 mL. Best: move at the wind's speed, 3 m/s.
New concepts: drops from behind close in at the difference of speeds, and can hit your back
              (medium); with this tailwind the best speed is the wind's speed (medium here: the
              reason it holds is S04's)
Budget: 20 + 60 + 60 = 140 s
Wrong move: "run as fast as you can, as before" - fails: running gets 24 mL against about 13.3,
            the front ploughing into drops that matching the wind never touches.
Check: sprint at 10: top 4 + front 28 = 32, worse again.

S04  How fast, in any rain
Answer: faster than the drift, total = 40 + (0.4 - 0.4 w) x time. Tailwind w = 3: minus 0.8 per
        second, so match the wind. Compare top area x fall speed (0.8) with front area x tailwind
        (2.4): wind side bigger -> match the wind; top side bigger -> run flat out. Dividing
        wind here: 0.8 / 0.8 = 1 m/s. Headwind: always run. Gentle tailwind 0.5: run (44 mL)
        beats matching it (80 mL).
New concepts: total = tunnel + (top rate - wind relief) x time (light: S02's split, reused);
              the comparison that picks the speed (hard)
Budget: 20 + 30 + 120 = 170 s
Wrong move: "wind behind you, so always match it" - fails at 0.5 m/s: 200 s out, 80 mL on top
            alone, against 44 running.
Check: the rule gives 40 + 0.2 x 20 = 44 for the gentle wind, the same as counted face by face.
"""
from edpipe_kit import *
from B_edpipe131_solution import (
    D, VR, RHO, H, WID, DEP, A_TOP, A_FR, WALK, RUN, TOP_RATE, COL, TUNNEL_VOL, TUNNEL,
    WIND, WEAK, WIND_RATE, W_STAR, t, top, side, total, sp,
)

Q_TEXT = ("Why do you get less wet when you run through the rain than when you walk? "
          "Does running always win? How fast should you go, and does it matter if the wind "
          "blows the rain at a slant (from in front or from behind)?")
SPRINT = 10


class S01_StillAir(LessonScene):
    SECTION = "Still air: why running helps"
    NEW = ["rain on a face per second = the column of air that reaches it",
           "the top's rain grows with time out",
           "the front sweeps a tunnel: the same rain at any speed"]

    def construct(self):
        # SHOW: question band on top <- the sheet
        self.ask(Q_TEXT, short="Walk or run? Still air first.",
                 read=["Why do you get less wet running through rain than walking?",
                       "Does running always win, how fast should you go, and what if wind slants the rain?",
                       "Start with no wind: rain falling straight down."])
        # SHOW: the road appears in the picture zone, flag at its end, label "100 m" <- a given we choose
        with self.voice(f"Put numbers on it. You have {D} metres of road to cover."):
            pass
        # SHOW: yellow labels "walk 2 m/s" and "run 5 m/s" under the road <- givens
        with self.voice(f"Walking is {WALK} metres per second. Running is {RUN} metres per second."):
            pass
        # SHOW: the person appears as a box on the road, labels 1.6 m, 0.5 m, 0.2 m <- givens
        with self.voice("Treat yourself as a box. In still air, rain lands on two faces: the top and the front."):
            pass
        # SHOW: top face turns orange, "0.2 x 0.5 = 0.1 m^2" beside it <- the depth and width labels
        with self.voice(f"The top is {sp(DEP)} by {sp(WID)} metres, so its area is {sp(A_TOP)} square metres."):
            pass
        # SHOW: front face turns violet, "1.6 x 0.5 = 0.8 m^2" beside it <- the height and width labels
        with self.voice(f"The front is {sp(H)} by {sp(WID)} metres: {sp(A_FR)} square metres, eight times the top."):
            pass
        # SHOW: blue dots fill the air and fall; blue arrow "8 m/s" pointing down <- a given
        with self.voice(f"The rain falls straight down at {VR} metres per second."):
            pass
        # SHOW: a 1 m cube outlined in the rain, blue label "0.5 mL per m^3" <- a given
        with self.voice(f"Every cubic metre of air holds {sp(RHO)} millilitres of falling water. "
                        "That number says how hard it rains."):
            pass
        # SHOW: road and labels dim; the box stands still <- reduced case
        with self.voice("First, the simplest case: stand still for one second. Which drops land on your head?"):
            pass
        # SHOW: an orange column grows up from the top face, 8 m tall <- 8 m/s for 1 s
        with self.voice(f"Any drop up to {VR} metres above you falls that far in one second. "
                        "So that whole column lands on you."):
            pass
        # SHOW: "0.1 x 8 = 0.8 m^3" beside the column <- the top's 0.1 and the column's 8 m
        with self.voice(f"A column's volume is its base area times its height: {sp(A_TOP)} times {VR} "
                        f"is {sp(COL)} cubic metres."):
            pass
        # SHOW: "0.8 x 0.5 = 0.4 mL each second" in orange <- the column's 0.8 and the cube's 0.5
        with self.voice(f"Each cubic metre holds {sp(RHO)} millilitres, so your top collects "
                        f"{sp(TOP_RATE)} millilitres every second."):
            pass
        # SHOW: the box slides forward; the column slides with it, same height <- the same 8 m/s fall
        with self.voice("Moving forward doesn't change that column. The drops still fall onto your top "
                        "at the same rate. Only the time counts."):
            pass
        # SHOW: ledger appears right; time column: "100 / 2 = 50 s", "100 / 5 = 20 s" <- the road and the speeds
        with self.voice(f"Walking {D} metres at {WALK} metres per second takes {sp(t(WALK))} seconds. "
                        f"Running at {RUN} takes {sp(t(RUN))}."):
            pass
        # SHOW: top column: "0.4 x 50 = 20", "0.4 x 20 = 8" in orange <- the 0.4 mL/s and the times
        with self.voice(f"So the top gets {sp(top(WALK))} millilitres walking, and only {sp(top(RUN))} running. "
                        "Less time out, less rain on top."):
            pass
        # SHOW: the falling dots stop in mid-air <- reduced case for the front
        with self.voice("Now the front. Make it simple first: freeze the rain, so every drop hangs still in the air."):
            pass
        # SHOW: the box walks the road; a violet tunnel trails its front face; the dots in it vanish onto the face
        with self.voice("Walk through it. Your front scoops up every drop in the tunnel of air ahead of it."):
            pass
        # SHOW: the box returns and runs the road; the same violet tunnel, the same dots vanish
        with self.voice("Run through instead. Same tunnel, same drops. Your speed changes nothing."):
            pass
        # SHOW: tunnel labelled "0.8 x 100 = 80 m^3" <- the front's 0.8 and the road's 100
        with self.voice(f"The tunnel's volume is the front's area times the road: {sp(A_FR)} times {D} "
                        f"is {sp(TUNNEL_VOL)} cubic metres."):
            pass
        # SHOW: "80 x 0.5 = 40 mL" in violet under the tunnel <- the tunnel's 80 and the cube's 0.5
        with self.voice(f"At {sp(RHO)} millilitres per cubic metre, that is {sp(TUNNEL)} millilitres on your front."):
            pass
        # SHOW: the dots fall again; at the tunnel's floor one leaves as one enters at its roof
        with self.voice("Now let the rain fall again. Each drop that falls out through the tunnel's floor "
                        "is replaced by one falling in through its roof."):
            pass
        # SHOW: blue label "still 0.5 mL per m^3" inside the tunnel <- the cube's 0.5
        with self.voice(f"So the tunnel always holds {sp(RHO)} millilitres per cubic metre, and your front "
                        f"still collects {sp(TUNNEL)}, at any speed."):
            pass
        # SHOW (WRONG): front column, walk row: "40 x 2.5 = 100" <- the 50 s and 20 s in the time column
        with self.voice(f"Tempting: walking is out {sp(t(WALK))} seconds, not {sp(t(RUN))}, so the front "
                        f"should get {sp(t(WALK) / t(RUN))} times as much."):
            pass
        # SHOW (WRONG): walker's and runner's tunnels drawn one above the other, both 100 m; "100" crossed out
        with self.voice("But compare the two tunnels. Both are the same length and hold the same water. "
                        "Walking adds no drops ahead of you."):
            pass
        # SHOW: front column: "40", "40" in violet <- the tunnel's 40 mL
        with self.voice(f"So the front gets {sp(TUNNEL)} millilitres walking, and {sp(TUNNEL)} running."):
            pass
        # SHOW: total column: "20 + 40 = 60", "8 + 40 = 48" in green <- the top and front columns
        with self.voice(f"Add the faces. Walking: {sp(total(WALK, 0))} millilitres. "
                        f"Running: {sp(total(RUN, 0))}. Running wins."):
            pass
        # SHOW: box round the top column, then round the front column
        with self.voice("In words: speed only cuts your time under the falling rain, which shrinks the top's share. "
                        "The front's share is fixed by the road."):
            pass
        # SHOW (CHECK): ledger row "sprint 10 m/s: 10 s, 4, 40, 44" <- 0.4 mL/s, the tunnel's 40
        with self.voice(f"Check with a sprint at {SPRINT} metres per second. Top {sp(top(SPRINT))}, "
                        f"front still {sp(TUNNEL)}: {sp(total(SPRINT, 0))}. Never below {sp(TUNNEL)}."):
            pass
        # HOLD: the ledger with walk 60, run 48, sprint 44
        self.hold()
        # SHOW: box round "60" and "48" <- the total column
        with self.voice(f"So running helps, but here it saves only {sp(total(WALK, 0) - total(RUN, 0))} millilitres. "
                        "The tunnel is the part you cannot outrun."):
            pass


class S02_Headwind(LessonScene):
    SECTION = "Rain slanting into your face"
    NEW = ["drops and you close in at your speed plus the wind's",
           "front = tunnel + wind rain per second x time"]

    def construct(self):
        # SHOW: question band on top <- the sheet
        self.ask(Q_TEXT, short="Rain slanting into your face",
                 read=["Now add wind. First it blows the rain toward your face."])
        # SHOW: road, box with its 0.1 and 0.8 m^2 labels, "0.5 mL per m^3", ledger with times 50 s and 20 s,
        #       all redrawn as S01 left them; the dots now slant toward the box;
        #       drop arrow: blue 8 down, pink 3 toward the box <- the wind, a given
        with self.voice(f"Say the wind pushes each drop toward you at {WIND} metres per second, "
                        f"while it still falls at {VR}."):
            pass
        # SHOW: orange column over the top face, "0.4 mL each second" <- the 8 m/s part of the drop arrow
        with self.voice(f"Drifting sideways slides drops along your top, not into it. Only the {VR} metres per second "
                        f"of falling counts: still {sp(TOP_RATE)} millilitres a second."):
            pass
        # SHOW: top column: "20", "8" in orange <- the 0.4 and the times 50 and 20
        with self.voice(f"Same times as before, so the top still gets {sp(top(WALK))} walking and {sp(top(RUN))} running."):
            pass
        # SHOW: box stands still; slanted dots strike its violet front <- reduced case
        with self.voice("Simplest case: stand still. The slanted drops now hit your front even though you aren't moving."):
            pass
        # SHOW: a violet slab 3 m thick outlined in front of the face <- the pink 3 m/s, for 1 s
        with self.voice(f"In one second, every drop up to {WIND} metres in front of you reaches your face."):
            pass
        # SHOW: "0.8 x 3 = 2.4 m^3", then "x 0.5 = 1.2 mL each second" <- the front's 0.8, the slab's 3, the cube's 0.5
        with self.voice(f"That slab is {sp(A_FR)} times {WIND}: {sp(A_FR * WIND)} cubic metres, "
                        f"carrying {sp(WIND_RATE)} millilitres every second."):
            pass
        # SHOW (WRONG): front column: "40 at any speed" <- the still-air result
        with self.voice(f"Tempting: keep the still-air rule. The front gets {sp(TUNNEL)} millilitres, whatever your speed."):
            pass
        # SHOW (WRONG): the standing box and its 1.2 mL/s slab boxed; "40 at any speed" crossed out
        with self.voice("But standing still you were already getting wet in front. Now the front's share grows with time too."):
            pass
        # SHOW: yellow arrow 2 forward on the box, pink arrow 3 back on a drop
        with self.voice(f"Now walk at {WALK}. You move toward the drops while they move toward you."):
            pass
        # SHOW: "2 + 3 = 5 m/s" between the arrows <- the yellow 2 and the pink 3
        with self.voice(f"So you close in on each other at {WALK} plus {WIND}: {WALK + WIND} metres per second."):
            pass
        # SHOW: violet slab 5 m thick; "0.8 x 5 x 0.5 = 2 mL each second" <- the 5 and the front's 0.8
        with self.voice(f"Each second, a slab {WALK + WIND} metres thick hits your front: "
                        f"{sp(RHO * A_FR * (WALK + WIND))} millilitres a second."):
            pass
        # SHOW: front column, walk row: "2 x 50 = 100" in violet <- the 2 mL/s and the 50 s
        with self.voice(f"Over {sp(t(WALK))} seconds, that is {sp(side(WALK, -WIND))} millilitres on your front."):
            pass
        # SHOW: the "5" splits into yellow "2" and pink "3"; "0.4 x 2 x 50 = 40" under the 2 <- the walk speed, the 50 s
        with self.voice(f"Split the {WALK + WIND} into its parts. Your own {WALK} alone gives "
                        f"{sp(RHO * A_FR * WALK)} a second for {sp(t(WALK))} seconds: {sp(TUNNEL)}, the tunnel, as before."):
            pass
        # SHOW: "1.2 x 50 = 60" under the 3 <- the standing slab's 1.2 mL/s, the 50 s
        with self.voice(f"The wind's {WIND} gives the standing-still {sp(WIND_RATE)} a second, for {sp(t(WALK))} "
                        f"seconds: {sp(side(WALK, -WIND) - TUNNEL)}. So front equals tunnel plus wind rain."):
            pass
        # SHOW: yellow arrow grows to 5; "5 + 3 = 8 m/s" <- the run speed and the pink 3
        with self.voice(f"Running at {RUN}, you close in at {RUN + WIND} metres per second, "
                        f"for {sp(t(RUN))} seconds."):
            pass
        # SHOW: front column, run row: "40 + 1.2 x 20 = 64" in violet <- the tunnel and the slab's 1.2
        with self.voice(f"Front: the tunnel's {sp(TUNNEL)}, plus {sp(WIND_RATE)} for {sp(t(RUN))} seconds, "
                        f"makes {sp(side(RUN, -WIND))}."):
            pass
        # SHOW: total column: "120", "72" in green <- the top and front columns
        with self.voice(f"Totals: walking {sp(total(WALK, -WIND))} millilitres, running {sp(total(RUN, -WIND))}. "
                        "Into the wind, running wins by even more."):
            pass
        # SHOW: box round the two per-second figures, 0.4 and 1.2
        with self.voice("In words: every second out costs you top rain and wind rain. "
                        "With rain in your face, go as fast as you can."):
            pass
        # SHOW (CHECK): "40 + (0.4 + 1.2) x 50 = 120" beside the walk total <- tunnel, the two per-second figures, 50 s
        with self.voice(f"Check: tunnel {sp(TUNNEL)}, plus {sp(TOP_RATE + WIND_RATE)} a second for "
                        f"{sp(t(WALK))} seconds, is {sp(total(WALK, -WIND))}. It matches."):
            pass
        # HOLD: the ledger, walk 120 and run 72
        self.hold()


class S03_Tailwind(LessonScene):
    SECTION = "Rain slanting from behind"
    NEW = ["drops from behind close in at the difference of speeds, and can hit your back",
           "with this tailwind, the best speed is the wind's speed"]

    def construct(self):
        # SHOW: question band on top <- the sheet
        self.ask(Q_TEXT, short="Rain slanting from behind",
                 read=["Now the wind blows from behind, so the rain slants forward, the way you are going."])
        # SHOW: road, box with its 0.1 and 0.8 m^2 labels, "0.5 mL per m^3", ledger with times 50 s and 20 s,
        #       redrawn as before; dots slant forward; drop arrow: blue 8 down, pink 3 forward <- the wind, a given
        with self.voice(f"Each drop falls at {VR} and drifts forward at {WIND} metres per second, the way you go."):
            pass
        # SHOW: yellow "3 m/s" on the box; box and two nearby dots move together <- reduced case
        with self.voice(f"Simplest case first: move at exactly {WIND} metres per second, the same as the drift."):
            pass
        # SHOW: the gap between the box and a nearby drop stays the same as both move
        with self.voice("Watch a drop beside you. It keeps its distance and just falls. To you, the rain is straight down."):
            pass
        # SHOW: front face and back face stay dry; only the orange column over the top
        with self.voice("And you don't move through it, so no drop reaches your front or your back. Only the top gets wet."):
            pass
        # SHOW: ledger row "3 m/s: 100 / 3 ≈ 33.3 s; top 0.4 x 100/3 ≈ 13.3; front 0; total ≈ 13.3" <- road, 3 m/s, 0.4 mL/s
        with self.voice(f"The trip takes {D} over {WIND}, {sp(t(WIND))} seconds. "
                        f"At {sp(TOP_RATE)} a second, the top gets {sp(top(WIND))}. That's all."):
            pass
        # SHOW: yellow arrow 2 on the box, pink 3 on a drop; the back face turns teal
        with self.voice(f"Now walk at {WALK}. The drops drift faster than you, so they catch up and hit your back."):
            pass
        # SHOW: "3 - 2 = 1 m/s" between the arrows <- the pink 3 and the yellow 2
        with self.voice(f"They gain on you at {WIND} minus {WALK}: {WIND - WALK} metre per second."):
            pass
        # SHOW: teal slab 1 m thick behind the box; "0.8 x 1 x 0.5 = 0.4 mL each second" <- the 1 m/s, the 0.8
        with self.voice(f"So each second, a slab {WIND - WALK} metre thick hits your back: "
                        f"{sp(RHO * A_FR * (WIND - WALK))} millilitres."):
            pass
        # SHOW: ledger walk row: back "0.4 x 50 = 20" teal, top 20, total "40" green <- the 0.4 and the 50 s
        with self.voice(f"For {sp(t(WALK))} seconds that's {sp(side(WALK, WIND))} on your back. "
                        f"With {sp(top(WALK))} on top, {sp(total(WALK, WIND))} in all."):
            pass
        # SHOW: yellow arrow grows to 5; the back turns plain, the front violet; "5 - 3 = 2 m/s" <- the run speed, the pink 3
        with self.voice(f"Now run at {RUN}. You outrun the drops, and catch them with your front, "
                        f"at {RUN} minus {WIND}: {RUN - WIND} metres per second."):
            pass
        # SHOW: ledger run row: front "0.8 x 20 = 16" violet, top 8, total "24" green <- 0.8 mL/s from the 2, the 20 s
        with self.voice(f"That's {sp(RHO * A_FR * (RUN - WIND))} a second for {sp(t(RUN))} seconds: "
                        f"{sp(side(RUN, WIND))} on the front. With {sp(top(RUN))} on top, {sp(total(RUN, WIND))}."):
            pass
        # SHOW (WRONG): label "fastest is best" beside the run row's 24 <- still air and headwind
        with self.voice("Tempting: run as fast as you can, as in still air and in the headwind."):
            pass
        # SHOW (WRONG): the 24 and the 13.3 boxed side by side; the running box's front hit by drops; label crossed out
        with self.voice(f"But running gets {sp(total(RUN, WIND))}, and matching the wind gets {sp(total(WIND, WIND))}. "
                        "Outrun the rain and your front ploughs into drops again."):
            pass
        # SHOW: box round the 3 m/s row
        with self.voice("In words: with this wind behind you, move at the wind's speed. "
                        "The rain falls straight down on you, and only your top gets wet."):
            pass
        # SHOW: arrow from the walk row to the 3 m/s row: "slower: rain on your back"
        with self.voice("Slower than the wind, the drops catch your back, and you're out longer. That's worse too."):
            pass
        # SHOW (CHECK): ledger row "sprint 10: top 4, front 28, total 32" <- 0.4 mL/s, 10 - 3 = 7 m/s
        with self.voice(f"Check with a sprint at {SPRINT}. Closing at {SPRINT - WIND}, front {sp(side(SPRINT, WIND))}; "
                        f"top {sp(top(SPRINT))}: {sp(total(SPRINT, WIND))}. Past the wind's speed, faster is wetter."):
            pass
        # HOLD: the ledger: 40, about 13.3, 24, 32
        self.hold()


class S04_Rule(LessonScene):
    SECTION = "How fast should you go, in any rain"
    NEW = ["total = tunnel + (top rate minus wind relief) x time",
           "the comparison that picks the speed"]

    def construct(self):
        # SHOW: question band on top <- the sheet
        self.ask(Q_TEXT, short="How fast, in any rain?",
                 read=["How fast should you go? One rule settles every case."])
        # SHOW: road, box with its 0.1 and 0.8 m^2 labels, "0.5 mL per m^3", forward drift arrow 3, and S03's ledger
        #       (rows 2, 3, 5 m/s; times 50, 100/3, 20 s) redrawn; box round the run row's front 16
        with self.voice("Take the tailwind run again, and split its front the way we split the headwind."):
            pass
        # SHOW: "16 = 40 - 1.2 x 20" under the row <- the tunnel's 40, the wind's 1.2 mL/s, the 20 s
        with self.voice(f"Front {sp(side(RUN, WIND))} is the tunnel's {sp(TUNNEL)}, minus {sp(WIND_RATE)} a second "
                        f"for {sp(t(RUN))} seconds."):
            pass
        # SHOW: pink drift arrow and yellow run arrow, both pointing forward, boxed
        with self.voice("Minus, because the drops drift away from your face. "
                        "A headwind adds wind rain each second; a tailwind takes it away."):
            pass
        # SHOW: "total = 40 + (0.4 - 1.2) x time" <- the tunnel, the top's 0.4, the wind's 1.2
        with self.voice(f"While you are faster than the drift, the total is the tunnel {sp(TUNNEL)}, plus {sp(TOP_RATE)} minus {sp(WIND_RATE)} "
                        "for every second out."):
            pass
        # SHOW: "(0.4 - 1.2) = -0.8" boxed <- the bracket above
        with self.voice(f"That is {sp(TOP_RATE - WIND_RATE)} a second. Each extra second out makes you drier."):
            pass
        # SHOW: yellow arrow shrinks to the pink arrow's length, 3 <- S03's walk row
        with self.voice("So slow down, but not below the wind: then the drops hit your back. "
                        "The best is exactly the wind's speed."):
            pass
        # SHOW: under "40": "0.5 x 0.8 x 100" (water per m^3 x front area x road) <- the tunnel's labels
        with self.voice(f"Now say where each number came from. The {sp(TUNNEL)} is water per cubic metre, "
                        "times front area, times road length."):
            pass
        # SHOW: under "0.4": "0.5 x 0.1 x 8" (water per m^3 x top area x fall speed) <- the top column's labels
        with self.voice(f"The {sp(TOP_RATE)} is water per cubic metre, times top area, times fall speed."):
            pass
        # SHOW: under "1.2": "0.5 x 0.8 x 3" (water per m^3 x front area x wind) <- the slab's labels
        with self.voice(f"The {sp(WIND_RATE)} is water per cubic metre, times front area, times wind speed."):
            pass
        # SHOW: the two "0.5"s in the bracket dimmed; "top area x fall speed  vs  front area x wind" <- the bracket
        with self.voice("Both share the water per cubic metre, so the sign is one comparison: "
                        "top area times fall speed, against front area times wind speed."):
            pass
        # SHOW: "0.1 x 8 = 0.8  vs  0.8 x 3 = 2.4" <- the box's areas, the 8, the 3
        with self.voice(f"Here: {sp(A_TOP)} times {VR} is {sp(A_TOP * VR)}. {sp(A_FR)} times {WIND} is "
                        f"{sp(A_FR * WIND)}. The wind side wins, so match the wind."):
            pass
        # SHOW (WRONG): pink arrow shrinks to "0.5 m/s"; ledger row "match 0.5 m/s" <- a gentler given wind
        with self.voice(f"Tempting: wind behind you, so always match it. Try a gentle tailwind of {sp(WEAK)} metres per second."):
            pass
        # SHOW (WRONG): row "100 / 0.5 = 200 s; top 0.4 x 200 = 80" <- the road, the 0.5, the top's 0.4
        with self.voice(f"Matching it takes {sp(t(WEAK))} seconds, so the top alone soaks up {sp(top(WEAK))} millilitres."):
            pass
        # SHOW (WRONG): row "run 5: closing 5 - 0.5 = 4.5; front 0.4 x 4.5 x 20 = 36; top 8; total 44"; "match" crossed out
        with self.voice(f"Run at {RUN} instead: you close in at {sp(RUN - WEAK)}, so the front gets "
                        f"{sp(side(RUN, WEAK))}, plus {sp(top(RUN))} on top: {sp(total(RUN, WEAK))}. Running wins."):
            pass
        # SHOW: "0.1 x 8 = 0.8  vs  0.8 x 0.5 = 0.4" under the first comparison <- the box's areas, the 8, the 0.5
        with self.voice(f"The comparison saw it coming: {sp(A_TOP * VR)} against {sp(A_FR)} times {sp(WEAK)}, "
                        f"which is {sp(A_FR * WEAK)}. Top side bigger, so run."):
            pass
        # SHOW: "0.8 x wind = 0.8" <- the front area 0.8 and the top side 0.8
        with self.voice(f"The two sides balance when front area {sp(A_FR)}, times the wind, equals the top side, "
                        f"{sp(A_TOP * VR)}."):
            pass
        # SHOW: "wind = 0.8 / 0.8 = 1 m/s" boxed <- the line above
        with self.voice(f"So for this box, the dividing tailwind is {sp(W_STAR)} metre per second. "
                        "Stronger than that, match it. Weaker, run."):
            pass
        # SHOW: rule boxed: "tailwind stronger -> match it; otherwise -> run flat out; headwind -> run"
        with self.voice("In words: if the wind behind you drives the rain forward hard enough, move with it. "
                        "Otherwise, including any headwind, run flat out."):
            pass
        # SHOW (CHECK): "40 + (0.4 - 0.2) x 20 = 44" beside the 44 <- tunnel, top's 0.4, gentle wind's 0.2, 20 s
        with self.voice(f"Check with the rule: {sp(TUNNEL)} plus {sp(TOP_RATE - RHO * A_FR * WEAK)} a second "
                        f"for {sp(t(RUN))} seconds is {sp(total(RUN, WEAK))}. Same as counted."):
            pass
        # HOLD: the boxed rule and the two comparisons
        self.hold()
        # SHOW: strip under the rule: "tunnel + per-second x time -> sign -> speed" <- the steps just done
        with self.voice("In the exam: find the tunnel, find what each second out adds or removes, "
                        "and let its sign pick your speed."):
            pass
