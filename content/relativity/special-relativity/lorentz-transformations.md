---
id: relativity/special-relativity/lorentz-transformations
title: Lorentz transformations
summary: The coordinate transformations between inertial frames that preserve the speed of light.
prerequisites: [relativity/special-relativity/postulates-of-special-relativity]
tags: [relativity, special-relativity, inertial-frames, spacetime-interval, boost]
aliases: [trasformazioni di Lorentz]
references:
  - title: Lorentz transformation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lorentz_transformation
    license: CC-BY-SA-4.0
    note: Checked the history (Voigt 1887, Lorentz 1892-1904, Poincaré and Einstein 1905), rapidity, the inverse, interval invariance, and that boosts in different directions do not commute.
  - title: Derivations of the Lorentz transformations
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Derivations_of_the_Lorentz_transformations
    license: CC-BY-SA-4.0
    note: Checked the outline of the derivation from the postulates - linearity from homogeneity, the origin condition, the symmetric inverse, and the light signals.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A firework bursts. You note where and when; a pilot flying past notes where and when by their own rulers and clocks. The burst is one event, but the two records differ. The Lorentz transformations are the dictionary between them: given the position and time of an event in one inertial frame, they give its position and time in another. They replace the everyday dictionary, in which positions shift by $vt$ and time is common to all, by the only one compatible with a speed of light that is the same for everybody.

## The idea in words

An **event** is something that happens at one place and one instant. A frame labels it with four numbers $(t, x, y, z)$, read from rulers at rest in that frame and from a clock at rest *at the place of the event*, synchronized with all the others. No light travel time is involved: the labels are not what somebody sees from afar, but what the local instruments record.

The [Galilean transformations](../../mechanics/kinematics/galilean-transformations.md) change the space label and leave the time label alone. As the [postulates of special relativity](postulates-of-special-relativity.md) show, that makes light travel at different speeds in different frames. To keep $c$ fixed, the time label must change too, and by an amount that depends on *where* the event happens. Space and time labels mix, a little as the $x$ and $y$ coordinates of a point mix when the axes are rotated.

## Precise statement

Let the frame $S'$ move at constant velocity $v$ along the $x$ axis of the frame $S$, with $|v| < c$. The axes are parallel, and the origins coincide at $t = t' = 0$. This arrangement is called the **standard configuration**. An event with coordinates $(t, x, y, z)$ in $S$ has in $S'$ the coordinates

$$
t' = \gamma\left(t - \frac{v x}{c^2}\right),\qquad x' = \gamma\,(x - vt),\qquad y' = y,\qquad z' = z,
$$

$$
\gamma = \frac{1}{\sqrt{1 - v^2/c^2}}.
$$

Here $t, t'$ are in seconds, $x, y, z$ and their primed partners in metres, $v$ and $c$ in metres per second, and the **Lorentz factor** $\gamma \ge 1$ is a pure number. Such a change of frame, without rotation of the axes, is called a **boost**.

With $\beta = v/c$ and time measured as the length $ct$, the symmetry between space and time is plain:

$$
ct' = \gamma\,(ct - \beta x),\qquad x' = \gamma\,(x - \beta\,ct).
$$

The equations are linear, so the same formulas hold for the *differences* $\Delta t, \Delta x$ between two events, whatever the origin. This is the form to use in most problems.

## Derivation from the postulates

**Step 1: the transformation is linear.** Space and time are homogeneous: no place or instant is special. The separation of two events in $S'$ can then depend only on their separation in $S$, not on where and when they occur. A continuous function whose increments depend only on the increments of its arguments is linear. Since the origins coincide, there is no constant term.

**Step 2: the motion of the origin.** The transverse coordinates are unchanged, $y' = y$ and $z' = z$, by the paint-brush argument of the prerequisite page. Next, $x'$. The origin of $S'$ moves along $x = vt$, and so does the whole plane $x' = 0$, whatever $y$ and $z$ are. So $x'$ is a linear function of $t, x, y, z$ that vanishes whenever $x = vt$. Such a function cannot contain $y$ or $z$, and it must be a multiple of $x - vt$:

$$
x' = A\,(x - vt),
$$

where $A$ may depend on $v$ but not on $x$ or $t$. We take $A > 0$, so that both $x$ axes point the same way.

**Step 3: the way back.** Seen from $S'$, the frame $S$ moves at $-v$. Reverse the direction of both $x$ axes: now $S$ moves at $+v$ with respect to $S'$, exactly the standard configuration with the roles exchanged. By the principle of relativity and the isotropy of space, the same rule applies with the same factor $A$. Restoring the original directions gives

$$
x = A\,(x' + vt').
$$

**Step 4: a flash of light.** At $t = t' = 0$ a flash leaves the common origin along $+x$. By the second postulate it obeys $x = ct$ in $S$ and $x' = ct'$ in $S'$. Put these in the two equations:

$$
ct' = A\,(c - v)\,t,\qquad ct = A\,(c + v)\,t'.
$$

Multiply them, and divide by $t\,t'$:

$$
c^2 = A^2\,(c^2 - v^2)\quad\Rightarrow\quad A = \frac{1}{\sqrt{1 - v^2/c^2}} = \gamma.
$$

**Step 5: the time equation.** Solve the return equation for $t'$ and insert $x' = \gamma(x - vt)$:

$$
t' = \frac{1}{v}\left(\frac{x}{\gamma} - x'\right) = \frac{1}{v}\left(\frac{x}{\gamma} - \gamma x + \gamma v t\right) = \gamma\left[t - \frac{x}{v}\left(1 - \frac{1}{\gamma^2}\right)\right].
$$

Since $1/\gamma^2 = 1 - v^2/c^2$, the round bracket equals $v^2/c^2$, and $t' = \gamma\,(t - vx/c^2)$. The derivation is complete. Step 3 also gives the **inverse transformation**: exchange primed and unprimed labels and change the sign of $v$,

$$
t = \gamma\left(t' + \frac{v x'}{c^2}\right),\qquad x = \gamma\,(x' + vt').
$$

![Grid of the moving frame S′ drawn on the axes of S, for v = 0.5 c. Solid lines join events with the same position in S′ (x′ = 0, 1, 2, ...), dashed lines events with the same time in S′; the heavier line of each family is the zero line. The thick diagonal is a flash of light. In the Galilean grid the flash reaches x′ = 1 when ct′ = 2, so its speed in S′ is c/2. In the Lorentz grid both families tilt, and the flash passes through x′ = 1 exactly when ct′ = 1](../../../figures/relativity/special-relativity/galilean-and-lorentz-grids.svg)

## What stays the same: the interval

We used light only along $+x$. Does light in every other direction also keep its speed? Compute the combination $c^2t'^2 - x'^2$:

$$
\gamma^2\left[(ct - \beta x)^2 - (x - \beta ct)^2\right] = \gamma^2\,(1 - \beta^2)\,(c^2t^2 - x^2) = c^2t^2 - x^2,
$$

because the cross term $-2\beta\,ct\,x$ appears in both squares and cancels and $\gamma^2(1-\beta^2) = 1$. Adding the unchanged $y$ and $z$, the **spacetime interval**

$$
s^2 = c^2\,\Delta t^2 - \Delta x^2 - \Delta y^2 - \Delta z^2
$$

is the same in every inertial frame. A light signal has $s^2 = 0$ whatever its direction, and $s^2 = 0$ in one frame means $s^2 = 0$ in all: the second postulate holds in full. The interval plays the role that distance plays for rotations. Its sign sorts pairs of events: if $s^2 > 0$ (*timelike* separation) something slower than light can travel from one to the other; if $s^2 < 0$ (*spacelike*) nothing can, not even light.

The likeness to a rotation becomes exact with the **rapidity** $\varphi$, defined by $\tanh\varphi = \beta$. Then $\gamma = \cosh\varphi$, $\gamma\beta = \sinh\varphi$, and

$$
ct' = ct\cosh\varphi - x\sinh\varphi,\qquad x' = x\cosh\varphi - ct\sinh\varphi,
$$

a rotation with hyperbolic functions in place of sine and cosine. Two boosts along the same axis combine into one whose rapidity is the sum of the two.

## Worked examples

A spaceship (frame $S'$) passes a space station (frame $S$) at $v = 0.6\,c$, so $\gamma = 1/\sqrt{1 - 0.36} = 1.25$.

**Two events in a possible causal order.** On the station a lamp flashes, and $5.00\unit{\mu s}$ later a second lamp flashes $1200\unit{m}$ further along $x$. Here $c\,\Delta t = 1499.0\unit{m}$ and $v\,\Delta x/c^2 = 0.6 \times 1200\unit{m}/c = 2.40\unit{\mu s}$. In the ship's frame

$$
\Delta t' = 1.25\,(5.00 - 2.40)\unit{\mu s} = 3.25\unit{\mu s},\qquad
\Delta x' = 1.25\,(1200 - 0.6\times1499.0)\unit{m} = 376\unit{m}.
$$

Check with the interval: in $S$, $s^2 = 1499.0^2 - 1200^2 = 8.07\times10^5\unit{m^2}$; in $S'$, $c\,\Delta t' = 973.7\unit{m}$ and $973.7^2 - 375.8^2 = 8.07\times10^5\unit{m^2}$.

**Two events that swap order.** Now let the second flash come only $1.00\unit{\mu s}$ after the first, at the same distance of $1200\unit{m}$. Then

$$
\Delta t' = 1.25\,(1.00 - 2.40)\unit{\mu s} = -1.75\unit{\mu s}.
$$

For the ship the second lamp flashes *first*. No paradox follows: light covers only $300\unit{m}$ in $1.00\unit{\mu s}$, so neither flash could have influenced the other. In general the order can be reversed only if $v\,\Delta x/c^2 > \Delta t$ for some $v < c$, which requires $\Delta x > c\,\Delta t$, that is, a spacelike separation. Cause always precedes effect, in every frame.

## Checks and limiting cases

- **Dimensions.** $vx/c^2$ has units $(\mathrm{m/s})\,\mathrm{m}/(\mathrm{m^2/s^2}) = \mathrm{s}$, as a correction to a time must.
- **Zero velocity.** With $v = 0$, $\gamma = 1$ and all coordinates agree.
- **Slow motion.** For $c \to \infty$ the formulas become $x' = x - vt$, $t' = t$. At finite $c$ this needs $v \ll c$, but also $v|x|/c^2 \ll |t|$: for events far apart the time shift may matter even at low speed. For an aircraft at $250\unit{m/s}$ and events $10^7\unit{m}$ apart it is $2.8\times10^{-8}\unit{s}$: small, but well within the reach of atomic clocks.
- **Light clock.** A clock at rest in $S'$ has $\Delta x' = 0$ between ticks, so the inverse gives $\Delta t = \gamma\,\Delta t'$, the result of the light-clock argument.
- **Speed limit.** As $|v| \to c$, $\gamma \to \infty$, and beyond $c$ it would be imaginary: no inertial frame moves at or above $c$ relative to another.

## Common mistakes

- **Using $\Delta t' = \gamma\,\Delta t$ or $\Delta x' = \Delta x/\gamma$ for any pair of events.** These are special cases, valid when $\Delta x = 0$ and when $\Delta t' = 0$. If in doubt, write the two events and use the full transformation.
- **Dropping the term $vx/c^2$.** It is the source of the relativity of simultaneity, and most apparent paradoxes come from forgetting it.
- **Confusing coordinates with appearances.** What an eye or a camera records also includes the travel time of light. The transformation has already removed it.
- **Applying the simple formulas to a boost in another direction.** Split the position into parts parallel and perpendicular to $\vec v$; only the parallel part and the time change. Boosts in different directions do not commute, and together they amount to a boost and a rotation.
- **Using them between accelerated frames.** Both frames must be inertial, and gravity must be negligible.

The name honours Hendrik Lorentz, who developed these equations step by step between 1892 and 1904 as an aid in his theory of the aether; Woldemar Voigt had written similar ones in 1887. In 1905 Poincaré recognized that they form a group, and Einstein derived them from the two postulates, with no aether.

## Connections

The transformations turn the [postulates](postulates-of-special-relativity.md) into a calculating tool. Setting $\Delta t = 0$, $\Delta x = 0$ or $\Delta t' = 0$ gives in turn the *relativity of simultaneity*, *time dilation* and *length contraction*; dividing $\Delta x'$ by $\Delta t'$ gives *relativistic velocity addition*. The tilted grid in the figure is the starting point of *Minkowski diagrams*, and quantities that transform like $(ct, x, y, z)$ are the *four-vectors*. All boosts and rotations together form the [Lorentz group](../../algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups.md).
