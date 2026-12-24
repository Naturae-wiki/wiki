---
id: relativity/special-relativity/relativity-of-simultaneity
title: Relativity of simultaneity
summary: "Events simultaneous in one inertial frame are in general not simultaneous in another."
prerequisites: [relativity/special-relativity/lorentz-transformations]
tags: [relativity, special-relativity, simultaneity, clock-synchronization, causality]
aliases: [relatività della simultaneità, simultaneità relativa]
references:
  - title: Relativity of simultaneity
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Relativity_of_simultaneity
    license: CC-BY-SA-4.0
    note: Checked the history (Lorentz's local time, Poincaré 1900, Einstein 1905, Comstock 1910), the carriage argument, and the lines of simultaneity (example with v = 0.25 c).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

"What is happening right now on a distant star?" The question sounds as if it had one answer, even if we must wait years to learn it. It does not. Two people who pass each other in the street, and agree on everything that happens where they stand, assign different events on the star to the present moment. The word "now" has a meaning common to all observers only for things that happen in one place. This is the most surprising consequence of the two postulates of relativity, and the one from which the others are most easily understood.

## The idea in words

To say that two distant events are simultaneous we need clocks at both places, and the clocks must be synchronized. Within one inertial frame there is a natural procedure. Put a lamp exactly halfway between two clocks at rest and let it flash. Light travels at the same speed $c$ in both directions, and the distances are equal, so the clocks are set to the same reading when the flash arrives.

Now watch this from a frame in which the clocks are moving. The flash still travels at $c$ in both directions, by the second postulate. But while it is on its way, the rear clock advances to meet it, and the front clock runs away. The flash reaches the rear clock first. The two arrivals, which *define* the same time in the clocks' own frame, are not simultaneous here. Neither frame has made a mistake, and by the principle of relativity neither is privileged.

## Statement

Let the frame $S'$ move at constant velocity $v$ along the $x$ axis of $S$. For two events separated by $\Delta t$ in time and $\Delta x$ along the $x$ axis in $S$, the [Lorentz transformation](lorentz-transformations.md) gives

$$
\Delta t' = \gamma\left(\Delta t - \frac{v\,\Delta x}{c^2}\right),\qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}} .
$$

If the events are simultaneous in $S$, then $\Delta t = 0$ and

$$
\Delta t' = -\frac{\gamma\,v\,\Delta x}{c^2} .
$$

Times are in seconds, $\Delta x$ in metres, $v$ and $c$ in metres per second. So events simultaneous in $S$ are simultaneous in $S'$ only if $v = 0$ or $\Delta x = 0$. In the second case they lie in a plane perpendicular to the motion, or at the same point. The sign says that, of the two events, the one *further ahead* in the direction of motion of $S'$ happens *earlier* in $S'$.

## Derivation with light and a carriage

The result can be found directly, without the full transformation. A carriage of proper length $L_0$ moves at speed $v$ along the ground. A lamp at its middle flashes at $t = t' = 0$. In the carriage frame the light covers $L_0/2$ each way and reaches both walls at $t' = L_0/2c$.

In the ground frame the carriage has some length $L$. At time $t$ the light going backwards has travelled $ct$, and the rear wall, initially $L/2$ behind the lamp's starting point, has moved forward by $vt$. They meet when $ct_\text{r} = L/2 - vt_\text{r}$. For the front wall, $ct_\text{f} = L/2 + vt_\text{f}$. Hence

$$
t_\text{r} = \frac{L/2}{c + v},\qquad t_\text{f} = \frac{L/2}{c - v},
$$

$$
t_\text{f} - t_\text{r} = \frac{L}{2}\,\frac{(c + v) - (c - v)}{c^2 - v^2} = \frac{vL}{c^2 - v^2} = \gamma^2\,\frac{vL}{c^2} .
$$

The moving carriage is contracted, $L = L_0/\gamma$ (set $\Delta t = 0$ in $\Delta x' = \gamma(\Delta x - v\Delta t)$). The delay is therefore

$$
t_\text{f} - t_\text{r} = \frac{\gamma\,v\,L_0}{c^2}.
$$

The inverse Lorentz transformation, $\Delta t = \gamma(\Delta t' + v\,\Delta x'/c^2)$ with $\Delta t' = 0$ and $\Delta x' = L_0$, gives the same.

The expressions $c + v$ and $c - v$ are not speeds of light. They are the rates at which the gap between light and wall closes, *both measured in the ground frame*, and nothing prevents the first from exceeding $c$.

![World lines of the walls of a carriage and of a flash from its middle, with position across and time upwards, in units of half the carriage length. In the carriage frame the light reaches both walls at the same height. In the ground frame the walls move to the right at 0.5 c, and the light meets the rear wall at ct = 0.58 and the front wall at 1.73. The dashed line joins events with the same time in the carriage: on the ground it is tilted, with slope v/c](../../../figures/relativity/special-relativity/carriage-flash-two-frames.svg)

In the figure the events with one value of $t'$ form a horizontal line in the carriage frame. In the ground frame, $t' = \text{const}$ means $ct = (v/c)\,x + \text{const}$, a line with slope $v/c$. Each frame cuts spacetime into slices of "equal time", and frames in relative motion cut it along different directions.

## Moving clocks out of step

There is a second useful form. Two clocks at rest in the carriage, at its two ends, are synchronized in the carriage. What do they show *at one instant of the ground frame*? Now $\Delta t = 0$, and their distance on the ground is $\Delta x = L_0/\gamma$. Therefore

$$
\Delta t' = -\frac{\gamma v}{c^2}\,\frac{L_0}{\gamma} = -\frac{vL_0}{c^2}:
$$

the front clock is behind the rear clock by $vL_0/c^2$. A rule to remember: *the leading clock lags*. The two formulas differ by a factor $\gamma$ because they answer different questions. Here we compare clock *readings* at one ground time. Before, we asked how much ground time passes between equal readings, and since moving clocks tick slower by $\gamma$, a lag of $vL_0/c^2$ takes $\gamma vL_0/c^2$ of ground time to make up.

## Worked examples

**A fast train.** A train $400\unit{m}$ long at $300\unit{km/h} = 83.3\unit{m/s}$ has

$$
\frac{vL_0}{c^2} = \frac{83.3\times400}{(2.998\times10^8)^2}\unit{s} = 3.7\times10^{-13}\unit{s},
$$

under half a picosecond. Everyday life gives no hint of the effect.

**A fast ship.** A ship of proper length $300\unit{m}$ passes at $0.6\,c$, so $\gamma = 1.25$. Lamps at bow and stern flash together in the ship's frame. For an outside observer the stern lamp flashes first, by $\gamma vL_0/c^2 = 1.25\times0.6\times300\unit{m}/c = 0.75\unit{\mu s}$. At one instant outside, the bow clock reads $0.60\unit{\mu s}$ less than the stern clock.

**A stroll and a galaxy.** The shift grows with distance, so a small speed is enough if the distance is large. Two people pass each other, one standing and one walking at $1\unit{m/s}$ towards a galaxy $2.5$ million light years away. Their "now" in the galaxy differs by

$$
\frac{v\,\Delta x}{c^2} = \frac{1\unit{m/s}}{c}\times2.5\times10^6\unit{yr} = 8.3\times10^{-3}\unit{yr} \approx 3.0\unit{days}.
$$

The walker's present there is the *later* one. Nothing observable follows: neither person can know or influence what happens there "now", and the light that reaches both today left millions of years ago.

## Why causes still precede effects

If observers disagree about which event comes first, could one of them see an effect before its cause? Suppose that $\Delta t > 0$ in $S$. The order is reversed in $S'$ when $v\,\Delta x/c^2 > \Delta t$, that is

$$
\frac{\Delta x}{\Delta t} > \frac{c^2}{v} > c .
$$

A signal from the first event to the second would have to be faster than light. For events that can influence each other, $|\Delta x| \le c\,\Delta t$, and since $|v| < c$ the term $v\,\Delta x/c^2$ is always smaller than $\Delta t$: the order is the same in all frames. Only events that cannot affect each other have a frame-dependent order. For any such pair, with $|\Delta x| > c|\Delta t|$, there is a frame in which they are simultaneous, the one with $v = c^2\Delta t/\Delta x$.

## Checks and limiting cases

- **Dimensions.** $v\,\Delta x/c^2$ is in $\mathrm{(m/s)\,m/(m^2/s^2) = s}$.
- **Newtonian limit.** As $c \to \infty$ the shift vanishes and simultaneity becomes absolute.
- **Same place.** $\Delta x = 0$ and $\Delta t = 0$ give $\Delta t' = 0$: a meeting is a meeting for everybody.
- **Reversed motion.** Changing the sign of $v$ changes the sign of the shift, so on a train moving the other way the opposite end is reached first.

## Common mistakes

- **Blaming the delay of light.** The disagreement is not about when the light from the events *reaches* somebody. Each observer has already corrected for that.
- **Thinking that the observer's position matters.** All observers at rest in one frame agree, wherever they are. Only the velocity counts.
- **Leaving simultaneity out of a paradox.** Puzzles built on *time dilation* or *length contraction* alone, such as twins or ladders in garages, usually hide the words "at the same time". Ask: in which frame?
- **Treating the shift as a clock fault.** The clocks are correctly synchronized in their own frame.

## A little history

The combination $t - vx/c^2$ appeared in Lorentz's work of the 1890s under the name "local time", as a mathematical aid. In 1900 Poincaré pointed out that, to first order in $v/c$, this is what clocks would show if moving observers set them with light signals, taking the speed of light to be the same both ways. In 1905 Einstein made the definition of simultaneity the starting point of the theory. The flash inside a carriage was described by Comstock in 1910; Einstein's own version, in his popular book, has lightning striking the two ends of a train.

## Connections

The shift comes from the term $vx/c^2$ of the [Lorentz transformations](lorentz-transformations.md), the one with no counterpart in the [Galilean transformations](../../mechanics/kinematics/galilean-transformations.md). It explains how *length contraction* and *time dilation* can both be mutual without contradiction. *Minkowski diagrams* show it as the tilt of the $x'$ axis, and the distinction between pairs of events with fixed and with variable order becomes the *causal structure* of spacetime.
