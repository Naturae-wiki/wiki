---
id: relativity/special-relativity/four-vectors
title: Four-vectors
summary: Vectors in spacetime whose norm is invariant under Lorentz transformations, such as four-position and four-velocity.
prerequisites: [relativity/special-relativity/lorentz-transformations, relativity/special-relativity/minkowski-diagrams]
tags: [relativity, special-relativity, four-vector, four-velocity, proper-time, minkowski-metric]
aliases: [quadrivettori, quadrivettore, tetravettori]
references:
  - title: Four-vector
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Four-vector
    license: CC-BY-SA-4.0
    note: Checked the definition by the Lorentz transformation, the two signature conventions, the constant norm of the four-velocity, its orthogonality to the four-acceleration, and the wave four-vector.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In ordinary space we write $\vec F = m\vec a$ and not three separate equations, because the arrows mean the same thing however the axes are turned. Relativity adds a new kind of turning, the boost, which mixes space with time. An arrow made of three space components is not up to it: its components in another frame depend on a fourth number that it does not contain. A four-vector supplies the missing component. A law written with four-vectors, if it holds in one inertial frame, holds in all of them.

## Definition

A **four-vector** $A$ is a set of four components $A^\mu$, $\mu = 0, 1, 2, 3$, all in the same unit, which under a change of inertial frame transform as the coordinates $(ct, x, y, z)$ do. We write $A = (A^0, \vec A)$, with $A^0$ the time component and $\vec A$ the space part. For a frame $S'$ moving at $v = \beta c$ along $x$, the [Lorentz transformation](lorentz-transformations.md) gives

$$
A'^0 = \gamma\,(A^0 - \beta A^1),\qquad A'^1 = \gamma\,(A^1 - \beta A^0),\qquad A'^2 = A^2,\qquad A'^3 = A^3,
$$

with $\gamma = 1/\sqrt{1-\beta^2}$. Under a rotation of the axes $A^0$ is unchanged and $\vec A$ rotates as usual. The upper numbers are indices, not powers.

The first example is the displacement between two events, $\Delta X = (c\,\Delta t, \Delta\vec r)$: an arrow on a [Minkowski diagram](minkowski-diagrams.md). The **four-position** $X = (ct, \vec r)$ is the displacement from the origin. Since the transformation is linear, sums of four-vectors, and products of a four-vector with a number that all frames agree on (a **scalar**), are again four-vectors.

## The invariant product

The product of two four-vectors is

$$
A\cdot B = A^0B^0 - \vec A\cdot\vec B = A^0B^0 - A^1B^1 - A^2B^2 - A^3B^3 .
$$

The signs $(+,-,-,-)$ are called the **signature**, and they are the ones used for the interval on the page on Lorentz transformations. They can be collected in the matrix $\eta_{\mu\nu} = \operatorname{diag}(1,-1,-1,-1)$, the **Minkowski metric**, so that $A\cdot B = \sum_{\mu\nu}\eta_{\mu\nu}A^\mu B^\nu$. Many books use the opposite signs; every product then changes sign, and the physics does not.

**The product is the same in all inertial frames.** For the boost above,

$$
A'^0B'^0 - A'^1B'^1 = \gamma^2\left[(A^0 - \beta A^1)(B^0 - \beta B^1) - (A^1 - \beta A^0)(B^1 - \beta B^0)\right].
$$

Expand. The mixed terms $-\beta A^0B^1$ and $-\beta A^1B^0$ appear in both products and cancel. What is left is

$$
\gamma^2\left[A^0B^0 + \beta^2A^1B^1 - A^1B^1 - \beta^2A^0B^0\right] = \gamma^2(1-\beta^2)\,(A^0B^0 - A^1B^1) = A^0B^0 - A^1B^1 .
$$

The transverse components do not change, and rotations preserve $A^0$, $B^0$ and $\vec A\cdot\vec B$. A boost in any direction can be built from rotations and a boost along $x$, so the result is general.

The **squared norm** $A\cdot A$, also written $A^2$, may have either sign. $A$ is **timelike** if it is positive, **spacelike** if negative, **lightlike** (or null) if zero without $A$ being zero. For the displacement, $\Delta X\cdot\Delta X = c^2\Delta t^2 - |\Delta\vec r|^2 = s^2$, the interval.

## Four-velocity

The derivative of $X$ with respect to coordinate time $t$ is not a four-vector, because $\dd t$ depends on the frame. The proper time $\tau$, shown by a clock that travels with the body, does not: between two nearby events on the worldline, $c^2\dd\tau^2 = \dd X\cdot\dd X$. For a body with velocity $\vec u$ this reads $c^2\dd\tau^2 = (c^2 - u^2)\,\dd t^2$, so

$$
\frac{\dd t}{\dd\tau} = \gamma_u = \frac{1}{\sqrt{1 - u^2/c^2}} .
$$

The **four-velocity** is therefore

$$
U = \frac{\dd X}{\dd\tau} = \gamma_u\,\frac{\dd}{\dd t}(ct, \vec r) = \gamma_u\,(c, \vec u),
$$

in metres per second. Its norm is always the same:

$$
U\cdot U = \gamma_u^2\,(c^2 - u^2) = c^2 .
$$

So the four-velocity carries only three independent numbers, the components of $\vec u$. It is tangent to the worldline, and on a diagram the tips of all possible $U/c$ lie on the unit hyperbola.

![Left: four-velocities, divided by c, of bodies at rest, at 0.6 c and at 0.8 c. The arrows look longer and longer, but their tips all lie on the same dotted hyperbola, so their invariant norm is the same. Right: worldline (thick) of a body with constant proper acceleration, with its four-velocity U (solid arrows, tangent) and four-acceleration A (dashed arrows, scaled) at three moments. The two arrows are mirror images in the 45 degree direction, which is how two orthogonal vectors look on this diagram](../../../figures/relativity/special-relativity/four-velocity-hyperbola.svg)

**Velocity addition again.** Let a body move at $u$ along $x$, and view it from $S'$. The rule for $U$ gives

$$
\gamma_{u'}\,c = \gamma\gamma_u\,(c - \beta u),\qquad \gamma_{u'}\,u' = \gamma\gamma_u\,(u - v).
$$

Divide the second by the first and multiply by $c$: $u' = (u - v)/(1 - uv/c^2)$, the *relativistic velocity addition* law. The awkward denominator is just the time component of $U$.

**Relative speed.** Take two bodies with four-velocities $U_1$ and $U_2$ and compute $U_1\cdot U_2$ in the rest frame of the first. There $U_1 = (c, 0)$ and $U_2 = \gamma_\text{rel}\,(c, \vec u_\text{rel})$, so

$$
U_1\cdot U_2 = \gamma_\text{rel}\,c^2 .
$$

As the left side is invariant, it may be computed in any frame. This one line replaces a change of frame.

## Four-acceleration

Differentiate once more, and from here on let $A$ stand for $\dd U/\dd\tau$. From $U\cdot U = c^2$, constant along the worldline,

$$
0 = \frac{\dd}{\dd\tau}(U\cdot U) = 2\,U\cdot A .
$$

The **four-acceleration** is always orthogonal to the four-velocity. In the frame in which the body is momentarily at rest $U = (c, 0)$, so orthogonality requires $A = (0, \vec\alpha)$. Here $\vec\alpha$ is the **proper acceleration**, what an accelerometer on board shows. Hence $A\cdot A = -\alpha^2$: the four-acceleration is spacelike.

To express it with $\vec u$ and $\vec a = \dd\vec u/\dd t$, first find $\dd\gamma_u/\dd t = \gamma_u^3\,\vec u\cdot\vec a/c^2$. Then, since $\dd/\dd\tau = \gamma_u\,\dd/\dd t$,

$$
A = \left(\gamma_u^4\,\frac{\vec u\cdot\vec a}{c},\ \ \gamma_u^2\,\vec a + \gamma_u^4\,\frac{\vec u\cdot\vec a}{c^2}\,\vec u\right).
$$

## The wave four-vector

A plane wave has phase $\omega t - \vec k\cdot\vec r$, with $\omega$ the angular frequency in $\mathrm{rad/s}$ and $\vec k$ the wave vector in $\mathrm{rad/m}$. The phase counts crests, and a count of crests between two events does not depend on who counts. With

$$
K = \left(\frac{\omega}{c}, \vec k\right)
$$

the phase is $K\cdot X$. It must have the same value in all frames for *every* event $X$. Writing $X$ in terms of $X'$ and matching the coefficients of $ct', x', y', z'$ shows that the components of $K$ must then transform by the four-vector rule. For light in vacuum $\omega = c|\vec k|$, so $K\cdot K = 0$: $K$ is lightlike.

Light has no four-velocity. Along its path $\dd\tau = 0$, and $\dd X/\dd\tau$ has no meaning. $K$ takes over its role.

## Worked examples

**Two beams at right angles.** One particle moves at $0.6\,c$ along $x$, another at $0.8\,c$ along $y$. Their factors are $\gamma_1 = 1.25$ and $\gamma_2 = 1.667$, and

$$
\gamma_\text{rel} = \frac{U_1\cdot U_2}{c^2} = \gamma_1\gamma_2\left(1 - \frac{\vec u_1\cdot\vec u_2}{c^2}\right) = 1.25\times1.667\times1 = 2.083 .
$$

The relative speed is $c\sqrt{1 - 1/2.083^2} = 0.877\,c$.

**A year at one $g$.** A rocket starts from rest and keeps a constant proper acceleration $\alpha = 9.81\unit{m/s^2}$ along $x$. The four-velocity with $U\cdot U = c^2$ can be written $U = (c\cosh\varphi, c\sinh\varphi)$, where $\varphi$ is the rapidity. Then $A = c\,\frac{\dd\varphi}{\dd\tau}(\sinh\varphi, \cosh\varphi)$ and $A\cdot A = -c^2(\dd\varphi/\dd\tau)^2$. Setting this equal to $-\alpha^2$ gives $\varphi = \alpha\tau/c$. Integrating $U$ from rest at the origin,

$$
t = \frac{c}{\alpha}\sinh\frac{\alpha\tau}{c},\qquad x = \frac{c^2}{\alpha}\left(\cosh\frac{\alpha\tau}{c} - 1\right).
$$

After $\tau = 1$ year on board, $\varphi = 1.033$. The speed is $c\tanh\varphi = 0.775\,c$, the time at the starting point is $1.19$ years, and the distance is $0.56$ light years. A Newtonian estimate $\alpha\tau$ would give $1.03\,c$.

## Checks and limiting cases

- **Dimensions.** All components of one four-vector share a unit: metres for $X$, $\mathrm{m/s}$ for $U$, $\mathrm{m/s^2}$ for $A$, $\mathrm{rad/m}$ for $K$.
- **Slow motion.** For $u \ll c$, $U \approx (c, \vec u)$ and $A \approx (0, \vec a)$: the space parts become the Newtonian vectors.
- **Rocket at short times.** For $\alpha\tau \ll c$, $x \approx \alpha\tau^2/2$ and $t \approx \tau$.
- **Same body twice.** $U_1 = U_2$ gives $\gamma_\text{rel} = 1$, zero relative speed.

## Common mistakes

- **Putting a time in front of any vector.** $(c, \vec u)$ is not a four-vector, because it lacks the factor $\gamma_u$. The test is always the transformation rule.
- **Using the Euclidean product.** The minus sign is essential. In particular a vector of zero norm need not be zero, and a lightlike vector is orthogonal to itself.
- **Mixing signatures.** With $(-,+,+,+)$ one finds $U\cdot U = -c^2$. Before copying a formula, check which signs its source uses.
- **Expecting the norm of $U$ to measure speed.** It is $c^2$ for everybody. The speed is in the direction of $U$.
- **Confusing invariant with conserved.** Invariant means equal in all frames; conserved means constant in time. A quantity may be one without the other.

## Connections

Four-vectors give the interval of the [Lorentz transformations](lorentz-transformations.md) and the arrows of [Minkowski diagrams](minkowski-diagrams.md) an algebra. Multiplying $U$ by the mass gives the four-momentum of *relativistic dynamics*, and transforming $K$ gives the *relativistic Doppler effect* and aberration. Objects with more than one index, *tensors*, extend the idea, and when the constant matrix $\eta_{\mu\nu}$ is allowed to vary from point to point it becomes the metric of *curved spacetime*.
