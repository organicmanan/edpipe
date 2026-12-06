# Running vs walking in the rain

Good choice to build this from scratch. You can work the whole thing out from one picture and `speed = distance / time`. Here's the road.

## 1. Model yourself as a box

Treat yourself as a box moving horizontally at speed **v** over a distance **D**:

- **Top** of the box (head and shoulders): area **A_top**, roughly 0.1 m²
- **Front** of the box (your chest, legs and face): area **A_front**, roughly 0.7 m² (1.75 m tall × 0.4 m wide)

Rain is a cloud of drops falling straight down at speed **u**, about 9 m/s. Call the amount of water per cubic metre of air **ρ**. You'll see later that ρ cancels out of every comparison, so its value doesn't matter.

The key idea: **you get wet only when your surface runs into drops, or drops run into it.** So the water you collect = ρ × (the volume of rainy air your surfaces sweep through).

## 2. The front: you always sweep the same tunnel

Picture your front face moving down the road. It sweeps out a tunnel of cross-section A_front and length D, so its volume is **A_front × D**.

Every drop inside that tunnel hits your front, *however fast you go*. Walk slowly and you meet the drops slowly; run and you meet them quickly. But you still meet every drop in the tunnel.

> **Front water = ρ · A_front · D**, which does **not** depend on v.

This surprises most people. Running does **not** reduce what hits your chest.

## 3. The top: rain keeps falling on you while you are out there

Your head is a horizontal "window" of area A_top. Every second, a column of rain of height u falls through it, so it catches water at a rate of ρ · u · A_top per second.

How long are you out there? **T = D / v.**

> **Top water = ρ · u · A_top · D / v**, which **shrinks** as v grows.

## 4. Put them together

$$
W(v) = \rho D \left( A_\text{front} + \frac{u\,A_\text{top}}{v} \right)
$$

- The first term is a **fixed floor**. You can't get below it.
- The second term is the **only part speed helps**, and it falls off like 1/v.

**Numbers** (D = 100 m, values in units of ρ·m³ so ρ drops out):

| | Front | Top | Total |
|---|---|---|---|
| Walk, 1.5 m/s | 0.7 × 100 = 70 | 0.1 × 9 × 100 / 1.5 = 60 | **130** |
| Run, 5 m/s | 70 | 0.1 × 9 × 100 / 5 = 18 | **88** |
| Infinitely fast | 70 | 0 | **70** |

So running saves about a third here. Going from walking to jogging gets you most of the benefit. Sprinting harder gives diminishing returns, because the 1/v curve flattens toward the floor of 70.

**Answer to "why":** you don't avoid the rain in front of you, you just spend less time under the rain falling on top of you.

## 5. Now add wind: the one idea that matters is *relative velocity*

Let wind push the rain sideways, so each drop also moves horizontally at speed **w** along your direction of travel:

- **w > 0**: rain from **behind** (tailwind)
- **w < 0**: rain from **in front** (headwind)

The vertical part still hits your top exactly as before: ρ u A_top D / v.

For the sides, ask: **how fast does the rain move horizontally *relative to me*?** You move at v and the rain at w, so the relative speed is **v − w**.

- If v > w, you catch up with the rain and it hits your **front**.
- If v < w, the rain catches up with you and hits your **back**.
- If v = w, you and the rain move together sideways. **Nothing hits your front or back.**

The rate on that face is ρ · A_front · |v − w|, for a time D/v:

$$
W(v) = \frac{\rho D}{v}\Big( u\,A_\text{top} + A_\text{front}\,|v - w| \Big)
$$

(I've taken the back to have the same area as the front.)

### Case A: rain from in front (headwind, w < 0)

|v − w| = v + |w|, so

$$
W = \rho D\left(A_\text{front} + \frac{u A_\text{top} + |w| A_\text{front}}{v}\right)
$$

Every speed-dependent term falls as v grows. **Run as fast as you can.** The headwind actually makes running *more* worthwhile.

### Case B: rain from behind (tailwind, w > 0)

**If you are slower than the wind (v < w):** the rain hits your back, and

$$
W = \rho D\left(\frac{u A_\text{top} + w A_\text{front}}{v} - A_\text{front}\right)
$$

This still falls as v grows, so **speed up at least to w.**

**If you are faster than the wind (v > w):** the rain hits your front, and

$$
W = \rho D\left(A_\text{front} + \frac{u A_\text{top} - w A_\text{front}}{v}\right)
$$

Now everything depends on the **sign** of $u A_\text{top} - w A_\text{front}$:

- **Positive (weak tailwind):** W still falls with v. **Run flat out.**
- **Negative (strong tailwind):** W *rises* with v. Going faster than the wind makes you wetter. **The best speed is exactly v = w.** At that speed your front and back stay dry and only your head gets wet: W = ρ D u A_top / w.

The tailwind counts as strong when

$$
w > u \cdot \frac{A_\text{top}}{A_\text{front}} \approx 9 \times \frac{0.1}{0.7} \approx 1.3\ \text{m/s}.
$$

That's a gentle breeze. So in a real tailwind of a few m/s, the best plan is to **jog at the wind's speed, not sprint.**

## 6. Summary

| Situation | Does running always win? | Best speed |
|---|---|---|
| No wind | Yes, but with diminishing returns | As fast as you can |
| Rain from in front | Yes, and by more | As fast as you can |
| Weak rain from behind (w < 1.3 m/s or so) | Yes | As fast as you can |
| Strong rain from behind | **No**, overshooting hurts | **Match the wind, v = w** |

**The one idea to keep:** water collected = (density) × (volume your surfaces sweep through the rain, *measured in the rain's own frame*). Every answer above comes from asking how fast the rain moves relative to you, and for how long.

## Check that you own it

Try these without looking back:

1. A thin person and a tall wide person run the same road in vertical rain. Which one gains more, *as a fraction*, from running instead of walking? (Hint: compare A_top/A_front.)
2. If you held a big flat board over your head (bigger A_top), would running matter more or less?
3. Tailwind w = 3 m/s. Explain in one sentence, using relative velocity, why sprinting at 6 m/s soaks your chest but jogging at 3 m/s doesn't.

Send me your answers and I'll tell you where your reasoning holds up.
