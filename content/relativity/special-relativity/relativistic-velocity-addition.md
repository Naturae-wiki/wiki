---
id: relativity/special-relativity/relativistic-velocity-addition
title: Relativistic velocity addition
summary: "The composition law for velocities that never exceeds the speed of light."
prerequisites: [relativity/special-relativity/lorentz-transformations]
tags: [relativity, special-relativity, velocity, rapidity, fizeau-experiment]
aliases: [composizione relativistica delle velocità, addizione relativistica delle velocità]
references:
  - title: Velocity-addition formula
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Velocity-addition_formula
    license: CC-BY-SA-4.0
    note: Checked the addition of rapidities, that the composition is neither commutative nor associative, that both orders give the same speed, and Fresnel's drag formula.
  - title: Fizeau experiment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fizeau_experiment
    license: CC-BY-SA-4.0
    note: Checked the dates - Fizeau 1851, Michelson and Morley's more accurate repetition 1886, von Laue's explanation by velocity addition 1907.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Walk forward at $1\unit{m/s}$ in a train that runs at $30\unit{m/s}$, and the ground sees you move at $31\unit{m/s}$. Nobody doubts the sum. Yet it cannot be exactly right. If you switch on a torch in the same train, the ground must see the light move at $c$, not at $c + 30\unit{m/s}$. A rule that turns $1$ and $30$ into very nearly $31$, and $c$ and $30$ into exactly $c$, cannot be ordinary addition. This page derives the rule that does both.

## The idea in words

A velocity is a distance divided by a time. When we pass from the train to the ground, the Galilean rule corrects the distance and assumes that the time is the same. In relativity both the distance and the time between two events change with the frame, and so their ratio changes in a more complicated way. The time correction depends on how far the object has moved, so it is important precisely when the object is fast. It always works in the direction of keeping the result below $c$.

The word "addition" is a tradition. What is meant is a change of frame: *the same* object has velocity $\vec u'$ for one observer and $\vec u$ for another.

## Statement

Let the frame $S'$ move at constant velocity $v$ along the $x$ axis of $S$, with parallel axes. An object has velocity $(u'_x, u'_y, u'_z)$ in $S'$. Its velocity in $S$ is

$$
u_x = \frac{u'_x + v}{1 + \dfrac{v\,u'_x}{c^2}},\qquad
u_y = \frac{u'_y}{\gamma\left(1 + \dfrac{v\,u'_x}{c^2}\right)},\qquad
u_z = \frac{u'_z}{\gamma\left(1 + \dfrac{v\,u'_x}{c^2}\right)},
$$

with $\gamma = 1/\sqrt{1 - v^2/c^2}$. All velocities are in metres per second, and $c$ is the speed of light in vacuum. For the opposite change, from $S$ to $S'$, exchange $\vec u$ and $\vec u'$ and change the sign of $v$.

If the relative velocity $\vec v$ has any direction, split $\vec u'$ into its parts parallel and perpendicular to $\vec v$:

$$
\vec u = \frac{\vec v + \vec u'_\parallel + \vec u'_\perp/\gamma}{1 + \vec v\cdot\vec u'/c^2}.
$$

## Derivation

Take two nearby events on the path of the object, separated by $\dd x', \dd y', \dd z'$ in the time $\dd t'$. The inverse [Lorentz transformation](lorentz-transformations.md) gives the separations in $S$:

$$
\dd x = \gamma\,(\dd x' + v\,\dd t'),\qquad \dd y = \dd y',\qquad \dd z = \dd z',\qquad
\dd t = \gamma\left(\dd t' + \frac{v\,\dd x'}{c^2}\right).
$$

The velocity in $S$ is $\dd x/\dd t$. Divide, and then divide numerator and denominator by $\dd t'$, using $u'_x = \dd x'/\dd t'$:

$$
u_x = \frac{\gamma\,(\dd x' + v\,\dd t')}{\gamma\,(\dd t' + v\,\dd x'/c^2)} = \frac{u'_x + v}{1 + v\,u'_x/c^2}.
$$

The factors $\gamma$ cancel. For the transverse component there is none in the numerator to cancel:

$$
u_y = \frac{\dd y'}{\gamma\,(\dd t' + v\,\dd x'/c^2)} = \frac{u'_y}{\gamma\,(1 + v\,u'_x/c^2)},
$$

and $u_z$ is found in the same way. Transverse *lengths* are the same in both frames, but transverse *velocities* are not, because the time is different.

The derivation used differentials and not a constant velocity of the object, so it holds at each instant for an accelerated object too. Only the frames must be inertial.

## The speed of light is the limit

Insert $u'_x = c$ in the first formula:

$$
u_x = \frac{c + v}{1 + v/c} = \frac{c + v}{(c + v)/c} = c ,
$$

for every $v$. Light has the same speed in both frames, as the second postulate requires.

To see what happens in general, compute $1 - u^2/c^2$, with $u^2 = u_x^2 + u_y^2 + u_z^2$. Write $D = 1 + v u'_x/c^2$. Then

$$
D^2\left(1 - \frac{u^2}{c^2}\right) = \left(1 + \frac{v u'_x}{c^2}\right)^2 - \frac{(u'_x + v)^2}{c^2} - \left(1 - \frac{v^2}{c^2}\right)\frac{u_y'^2 + u_z'^2}{c^2}.
$$

In the first two terms the products $2vu'_x/c^2$ cancel, and what is left, $1 + v^2u_x'^2/c^4 - u_x'^2/c^2 - v^2/c^2$, is the product $(1 - v^2/c^2)(1 - u_x'^2/c^2)$. Collecting the common factor,

$$
1 - \frac{u^2}{c^2} = \frac{\left(1 - v^2/c^2\right)\left(1 - u'^2/c^2\right)}{\left(1 + \vec v\cdot\vec u'/c^2\right)^2}.
$$

If $|v| < c$ and $u' < c$, the right side is positive, so $u < c$. No chain of changes of frame takes an object from below to above the speed of light. If $u' = c$ the right side is zero and $u = c$, *in every direction*, not only along $x$.

![Left: velocity in S against velocity in S′ for motion along one line, when S′ moves at 0, 0.5 c and 0.9 c. The curves bend so as to meet at the corner where both velocities equal c, while the thin Galilean lines go straight through the limit. Right: 0.6 c along x and 0.8 c along y composed in the two orders. Both results have length 0.88 c but they point in different directions](../../../figures/relativity/special-relativity/velocity-composition.svg)

## Along one line: rapidities add

For motion along a line, define the *rapidity* $\varphi$ of a velocity $v$ by $v/c = \tanh\varphi$, and likewise $u'/c = \tanh\varphi'$. The addition formula for the hyperbolic tangent is

$$
\tanh(\varphi' + \varphi) = \frac{\tanh\varphi' + \tanh\varphi}{1 + \tanh\varphi'\tanh\varphi} = \frac{1}{c}\,\frac{u' + v}{1 + u'v/c^2} .
$$

The right side is $u/c$: the composed velocity has rapidity $\varphi' + \varphi$. Rapidities have no upper limit, and they do add. The speed of light corresponds to infinite rapidity.

## Different directions: the order matters

Compose $0.6\,c$ along $x$ with $0.8\,c$ along $y$, in the two possible orders.

*Order A.* $S'$ moves at $0.6\,c$ along $x$, and the object moves at $0.8\,c$ along $y'$ in $S'$. Here $\vec v\cdot\vec u' = 0$ and $1/\gamma = 0.8$, so $\vec u = (0.6,\ 0.8\times0.8)\,c = (0.60,\ 0.64)\,c$.

*Order B.* $S'$ moves at $0.8\,c$ along $y$, and the object at $0.6\,c$ along $x'$. Now $1/\gamma = 0.6$ and $\vec u = (0.36,\ 0.80)\,c$.

The speeds are equal, $0.877\,c$ in both cases, because the formula for $1 - u^2/c^2$ is symmetric in $\vec v$ and $\vec u'$. The directions are not: $46.8^\circ$ and $65.8^\circ$ from the $x$ axis, $18.9^\circ$ apart. The same rotation separates the axes of the two final frames. For a body whose velocity changes direction continuously, the small rotations accumulate, and this is the origin of *Thomas precession*.

## Worked examples

**Two particle beams.** In a laboratory two particles approach each other head-on, each at $0.75\,c$. How fast is one in the rest frame of the other? With $v = u' = 0.75\,c$,

$$
u = \frac{1.5\,c}{1 + 0.5625} = 0.96\,c .
$$

In the laboratory the *distance* between them shrinks at $1.5\,c$. That is allowed: it is not the velocity of any object in any frame.

**Two cars.** Each travels at $30\unit{m/s}$ towards the other. The correction factor is $1 + 900/c^2 = 1 + 1.0\times10^{-14}$, and the relative speed is below $60\unit{m/s}$ by $6.0\times10^{-13}\unit{m/s}$.

**Light in flowing water.** In still water light travels at $c/n$, with $n = 1.333$. If the water flows at speed $V$ in the same direction, set $u' = c/n$ and $v = V$. For $V \ll c$, use $1/(1 + V/nc) \approx 1 - V/nc$ and drop terms in $V^2$:

$$
u = \frac{c/n + V}{1 + V/(nc)} \approx \frac{c}{n} + V - \frac{V}{n^2} = \frac{c}{n} + V\left(1 - \frac{1}{n^2}\right).
$$

The light gains only $1 - 1/n^2 = 0.437$ of the speed of the water. For $V = 7\unit{m/s}$ that is $3.1\unit{m/s}$. Fizeau observed this partial dragging in 1851, and Michelson and Morley confirmed it with better accuracy in 1886. The formula had been proposed by Fresnel on the basis of a partly dragged aether. In 1907 von Laue showed that it is simply the relativistic composition of velocities. (Dispersion adds a further small correction, neglected here.)

## Checks and limiting cases

- **Dimensions.** $v\,u'_x/c^2$ is a pure number, so $u$ is a velocity.
- **Slow motion.** If $v u'_x \ll c^2$ and $\gamma \approx 1$, then $\vec u \approx \vec u' + \vec v$, the [Galilean rule](../../mechanics/kinematics/galilean-transformations.md).
- **Object at rest in $S'$.** $\vec u' = 0$ gives $u_x = v$ and $u_y = u_z = 0$.
- **There and back.** $u'_x = -v$ gives $u_x = 0$.

## Common mistakes

- **Leaving transverse components unchanged.** They are divided by $\gamma\,(1 + vu'_x/c^2)$. Even with $u'_x = 0$ the factor $\gamma$ remains.
- **Putting the wrong $\gamma$.** It belongs to the relative velocity of the *frames*, not to the velocity of the object.
- **Using the formula inside a single frame.** The gap between two objects, as measured by one observer, changes at the ordinary vector difference of their velocities. The new law is needed only when changing observer.
- **Sign errors.** Fix the direction of $v$ first: it is the velocity of $S'$ in $S$. Check that an object at rest in $S'$ gets velocity $+v$ in $S$.

## Connections

The law is the [Lorentz transformation](lorentz-transformations.md) divided by itself, and it replaces the rule of [relative motion](../../mechanics/kinematics/relative-motion.md) at high speed. The awkward denominator comes from dividing by a time that depends on the frame. Dividing by proper time instead gives the *four-velocity*, which transforms as simply as the coordinates. The rotation that appears when velocities are not parallel leads to *Thomas precession*, and mathematically it reflects the fact that boosts alone do not form a subgroup of the [Lorentz group](../../algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups.md).
