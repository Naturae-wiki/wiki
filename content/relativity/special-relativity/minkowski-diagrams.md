---
id: relativity/special-relativity/minkowski-diagrams
title: Minkowski diagrams
summary: Spacetime diagrams showing events, worldlines, light cones and the geometry of boosts.
prerequisites: [relativity/special-relativity/lorentz-transformations]
tags: [relativity, special-relativity, spacetime, light-cone, worldline, boost]
aliases: [diagrammi di Minkowski, diagrammi spazio-tempo]
references:
  - title: Spacetime diagram
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Spacetime_diagram
    license: CC-BY-SA-4.0
    note: Checked the attribution to Minkowski (1908), the vertical time axis, the unequal unit lengths on the axes of the two frames, and the role of the unit hyperbola.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A railway timetable can be drawn as a graph: distance along one axis, time along the other, one line for each train. Where two lines cross, two trains meet. A Minkowski diagram is this graph, drawn with units in which light moves at $45^\circ$. Its power is that a change of inertial frame does not call for a new picture. The events stay where they are on the paper; only the grid laid over them changes. Hermann Minkowski developed such diagrams in 1908, and they remain the quickest way to see what a problem in special relativity is really asking.

## Events, worldlines and the 45-degree rule

Take an inertial frame $S$ with coordinates $(t, x, y, z)$ and suppose that all the motion is along $x$. Plot $x$ to the right and $ct$ upwards, where $c$ is the speed of light. Both axes are then lengths, in metres, drawn to the same scale. Seconds and light-seconds, or years and light years, do just as well.

- An **event** is a point.
- The history of a particle is a curve, its **worldline**. Motion with constant velocity $u$ is a straight line $x = x_0 + (u/c)\,ct$. It makes with the *time* axis an angle $\theta$ given by $\tan\theta = u/c$, so a body at rest is a vertical line and faster bodies lean over more.
- A light signal has $x = x_0 \pm ct$: a line at $45^\circ$.

A body with mass always moves slower than light, so its worldline, even when curved, is everywhere steeper than $45^\circ$.

## The light cone

Through any event $O$ draw the two light lines. With a second space dimension added they would sweep out a cone, hence the name **light cone**. For an event separated from $O$ by $c\,\Delta t$ and $\Delta x$, the invariant interval, with the sign convention of the [Lorentz transformations](lorentz-transformations.md) page (plus for time, minus for space), is

$$
s^2 = c^2\Delta t^2 - \Delta x^2 .
$$

The light lines are the set $s^2 = 0$. They divide the diagram into regions on which every inertial observer agrees:

- **Future**: $s^2 > 0$, $\Delta t > 0$. Events that something slower than light, leaving $O$, can reach.
- **Past**: $s^2 > 0$, $\Delta t < 0$. Events from which something slower than light can reach $O$.
- **Elsewhere**: $s^2 < 0$. Events that can neither influence $O$ nor be influenced by it. Their time order with respect to $O$ depends on the frame.

## The axes of a moving frame

Let $S'$ move at speed $v = \beta c$ along $x$, with the origins coinciding at $t = t' = 0$. Then

$$
ct' = \gamma\,(ct - \beta x),\qquad x' = \gamma\,(x - \beta\,ct),\qquad \gamma = \frac{1}{\sqrt{1-\beta^2}} .
$$

**The time axis.** The $ct'$ axis is the set $x' = 0$, which is $x = \beta\,ct$. It is simply the worldline of the origin of $S'$, and it leans away from the $ct$ axis by an angle $\alpha$ with $\tan\alpha = \beta$.

**The space axis.** The $x'$ axis is the set $ct' = 0$, which is $ct = \beta x$. It leans away from the $x$ axis by the *same* angle, but upwards. The two axes close like scissors towards the light line. That is how the light line can bisect the angle between the axes in both frames: light has speed $c$ in both.

All events at one place in $S'$ lie on a line parallel to the $ct'$ axis, and all events at one time in $S'$ on a line parallel to the $x'$ axis. To read the primed coordinates of an event, therefore, follow lines *parallel to the primed axes*, not perpendicular to them.

![Two Minkowski diagrams for a frame moving at 0.6 c. Left: the tilted axes ct′ and x′ close symmetrically on the light line. The dotted hyperbolas mark one unit on every axis. Event E is read along dashed lines parallel to the axes: x = 2.6, ct = 2.2 in one frame, x′ = 1.6, ct′ = 0.8 in the other. Right: a ship sends a radio signal when its clock shows 10 min, the station answers at 20 min by its own clock, and the answer arrives when the ship's clock shows 40 min](../../../figures/relativity/special-relativity/minkowski-axes-and-radio-exchange.svg)

## The scale on the tilted axes

One more thing is needed: where is the mark "1" on each tilted axis? The invariance of the interval settles it. The mark on the $ct'$ axis is the event with $ct' = 1$ and $x' = 0$, for which $c^2t'^2 - x'^2 = 1$. Since the interval has the same value in $S$, the mark satisfies

$$
c^2t^2 - x^2 = 1 .
$$

This is a hyperbola, and it does not contain $\beta$. The unit marks of *all* moving clocks that left the origin lie on this one curve. In the same way, the unit marks of all space axes lie on $x^2 - c^2t^2 = 1$.

Intersect the first curve with $x = \beta\,ct$: $c^2t^2(1 - \beta^2) = 1$, so the mark is at $ct = \gamma$, $x = \gamma\beta$. Measured with a ruler on the paper, its distance from the origin is

$$
\sqrt{\gamma^2 + \gamma^2\beta^2} = \sqrt{\frac{1+\beta^2}{1-\beta^2}} ,
$$

which is $1.46$ for $\beta = 0.6$. A unit on the tilted axes looks longer than one on the upright axes. This is a property of the paper, not of nature. The paper obeys Pythagoras, with a plus sign, while spacetime obeys the interval, with a minus sign.

**Tangents are lines of simultaneity.** Differentiate $c^2t^2 - x^2 = 1$ along the curve: $2ct\,\dd(ct) = 2x\,\dd x$, so the slope of the tangent is $x/ct$. At the mark on the $ct'$ axis this equals $\beta$, the slope of the $x'$ axis. So the line of events simultaneous (in $S'$) with the tick "1" of the moving clock is the tangent to the hyperbola there.

## What a boost does to the grid

Add and subtract the two transformation equations:

$$
ct' + x' = \gamma(1 - \beta)\,(ct + x),\qquad ct' - x' = \gamma(1 + \beta)\,(ct - x).
$$

Write $k = \gamma(1+\beta) = \sqrt{(1+\beta)/(1-\beta)}$. Because $\gamma^2(1-\beta)(1+\beta) = 1$, the other factor is $1/k$. A boost thus stretches the coordinate along one light line by $k$ and shrinks the one along the other by the same factor. Areas on the diagram are unchanged, and so is the product $(ct + x)(ct - x)$, which is the interval. A rotation moves points along circles; a boost moves them along hyperbolas, and no boost can carry a point across a light line.

## Two effects read off the picture

**Time dilation.** The tick "1" of the moving clock is at height $ct = \gamma > 1$. In $S$ it happens later than the tick "1" of the clock at rest. But the tangent through it, the line of simultaneity of $S'$, meets the $ct$ axis at $\gamma - \beta\,(\gamma\beta) = 1/\gamma < 1$: for $S'$ it is the clock of $S$ that is late. Both statements are visible at once and do not conflict.

**Length contraction.** A rod of unit length at rest in $S'$ has one end on the $ct'$ axis and the other on the parallel line through the mark "1" of the $x'$ axis, the event $(ct, x) = (\gamma\beta, \gamma)$. That line, $x = \gamma + \beta\,(ct - \gamma\beta)$, meets the $x$ axis ($ct = 0$) at $\gamma(1 - \beta^2) = 1/\gamma$. The rod measured in $S$ is shorter than one unit.

## Worked examples

**Reading an event.** In the left diagram, $\beta = 0.6$ and $\gamma = 1.25$. Event $E$ is at $x = 2.6$, $ct = 2.2$ (in any common unit). Then

$$
ct' = 1.25\,(2.2 - 0.6\times2.6) = 0.8,\qquad x' = 1.25\,(2.6 - 0.6\times2.2) = 1.6 .
$$

The interval from the origin is $2.2^2 - 2.6^2 = -1.92$ in $S$ and $0.8^2 - 1.6^2 = -1.92$ in $S'$. It is negative, so $E$ is in the elsewhere of the origin. A frame in which the two events are simultaneous has its $x'$ axis through $E$, so $\beta = 2.2/2.6 = 0.846$. In faster frames $E$ happens *before* the origin event.

**A conversation with a ship.** A ship passes a station at $0.6\,c$, and both set their clocks to zero. When the ship's clock shows $10\unit{min}$ it sends a radio message. For the station this event is at $t = \gamma\times10 = 12.5\unit{min}$ and $x = 0.6\times12.5 = 7.5$ light-minutes. The message travels at $45^\circ$ and arrives at $12.5 + 7.5 = 20\unit{min}$. The station answers at once. The answer catches the ship when $0.6\,t = t - 20\unit{min}$, so at $t = 50\unit{min}$, when the ship's clock shows $50/1.25 = 40\unit{min}$.

The readings are $10 \to 20 \to 40$. Each leg doubles the time, and $2$ is the factor $k = \sqrt{1.6/0.4}$ found above. Station and ship are on an equal footing, as the principle of relativity demands, although the diagram drawn in $S$ looks lopsided.

## Checks and limiting cases

- **Dimensions.** Both axes carry lengths, and $\beta$, $\gamma$, $k$ are pure numbers.
- **No motion.** For $\beta = 0$ the axes coincide and $k = 1$.
- **Towards light speed.** As $\beta \to 1$, both primed axes close on the light line and their unit marks run off to infinity.
- **Everyday speed.** At $7.8\unit{km/s}$, the speed of a satellite in low orbit, the tilt $\alpha$ is about $5$ seconds of arc. Diagrams for daily life drawn at this scale look Newtonian. In the Galilean limit only the time axis tilts, and the space axis stays put.

## Common mistakes

- **Comparing lengths on tilted axes with a ruler.** Use the hyperbolas, or compute the interval.
- **Dropping perpendiculars.** Coordinates in $S'$ are read along lines parallel to its axes.
- **Tilting both axes the same way round.** That is a rotation. In a boost they turn towards each other, or, for $v < 0$, away from each other.
- **Reading the diagram as a map.** A worldline is not a path in space: a body at rest has one too, and a straight tilted line may be a train on a curved track if $x$ is measured along the rails.
- **Forgetting what is left out.** The simple diagram has one space dimension and assumes inertial frames without gravity. Accelerated bodies may be drawn, as curved worldlines, but the tilted grid belongs to inertial frames only.

## Connections

The diagram is the geometric form of the [Lorentz transformations](lorentz-transformations.md), and it makes the *relativity of simultaneity*, *time dilation* and *length contraction* visible as tilts and cuts. The arrow from one event to another is the first example of a *four-vector*, and the tangent to a worldline, scaled to unit interval, leads to the four-velocity. The factor $k$ is the *relativistic Doppler effect* for motion along the line of sight. In general relativity the light cones survive but tilt from point to point, and *Penrose diagrams* keep the $45^\circ$ rule for light even there.
