---
id: mechanics/nonlinear-dynamics-and-chaos/phase-space
title: Phase space
summary: The space of all instantaneous states of a system; each point fixes the future, and trajectories through it represent the possible evolutions.
prerequisites: []
tags: [dynamical-systems, phase-space, hamiltonian-mechanics]
aliases: [spazio delle fasi]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: Simple Nature
    author: Benjamin Crowell
    url: https://www.lightandmatter.com/
    license: CC-BY-SA-3.0
    note: Ch. 5, microscopic entropy; checked that a monatomic gas has six phase-space dimensions per atom.
---
A photograph of a swinging pendulum does not tell you what happens next. The bob may be hanging at the bottom because it is at rest, or because it is rushing through at full speed. Add the velocity and the ambiguity is gone: angle and angular velocity together fix the entire future. **Phase space is the set of all such complete states**, with one axis for each quantity needed. The system at one instant is a single point, its evolution is a curve, and questions about motion become questions about shapes: does the curve close, spiral inwards, escape? The picture to keep in mind is a steady current filling the space, with the state carried along like a floating leaf.

## States and dimension

A deterministic system in continuous time is described by first-order differential equations

$$
\dot{\vec x} = \vec f(\vec x), \qquad \vec x = (x_1,\dots,x_N)\in M ,
$$

where $x_1,\dots,x_N$ are the state variables, each with its own units, $M$ is the phase space (an open part of $\mathbb{R}^N$ or, more generally, a manifold) and $\vec f$ is the vector field that gives the velocity of the state point. The number $N$ of variables is the dimension of phase space.

An equation of higher order takes this form once the lower derivatives are promoted to variables: $\ddot x = g(x,\dot x)$ becomes $\dot x = v$, $\dot v = g(x,v)$, so $N = 2$. A mechanical system with $n$ degrees of freedom has $N = 2n$. In [Hamilton's equations](../hamiltonian-mechanics/hamiltons-equations.md) the variables are the generalised coordinates $q_i$ and their conjugate momenta $p_i$, with $\dot q_i = \partial H/\partial p_i$ and $\dot p_i = -\partial H/\partial q_i$. A gas of $N_a$ point atoms moving in three dimensions therefore has a phase space of $6N_a$ dimensions.

If the law depends explicitly on time, $\dot{\vec x} = \vec f(\vec x,t)$, the state $\vec x$ alone no longer fixes the future. The cure is to add $t$ itself as a variable, with $\dot t = 1$. A pendulum pushed periodically thus has a three-dimensional phase space, in which $t$ can be counted modulo the driving period.

## Trajectories never cross

If $\vec f$ is continuously differentiable, the Picard–Lindelöf theorem guarantees exactly one solution through each initial state, at least for a short time. **Two different trajectories therefore cannot meet**: a shared point would be one state with two futures. A trajectory cannot cross itself either. If it returns to an earlier point it must repeat what it did before, so (unless it is a point at rest) it is a closed curve and the motion is periodic.

The map $\varphi_t$ that sends each state to the state a time $t$ later is the **flow**. It satisfies $\varphi_0 = \text{identity}$ and $\varphi_{t+s} = \varphi_t\circ\varphi_s$: waiting $s$ and then $t$ is the same as waiting $t+s$.

This rule has great force in two dimensions, where a closed curve separates inside from outside and traps whatever is inside. In three dimensions curves can pass over and under each other, and that extra room is what makes chaos possible in continuous flows.

## Reading a phase portrait

A drawing of representative trajectories is a **phase portrait**. For a pendulum of length $\ell$ with friction coefficient $\gamma$ (in $\unit{s^{-1}}$) the equations are

$$
\dot\theta = \omega, \qquad \dot\omega = -\omega_0^2\sin\theta - \gamma\omega, \qquad \omega_0 = \sqrt{g/\ell},
$$

where $\theta$ is the angle from the bottom and $\omega$ the angular velocity. Without friction the quantity $e = \tfrac12\omega^2 - \omega_0^2\cos\theta$, the energy divided by $m\ell^2$, is constant, since $\dot e = \omega\dot\omega + \omega_0^2\sin\theta\,\dot\theta = 0$. Each trajectory lies on a level curve of $e$, so the left-hand portrait below can be drawn without solving for $\theta(t)$.

![Phase portraits of a pendulum. Left, no damping: closed curves for swinging (solid), the separatrix through the inverted position (dashed) and full rotations (dotted). Right, with damping: trajectories spiral into the rest state. In both, the shaded patch of states A is carried to B after a time $2.8/\omega_0$; its area is unchanged on the left and shrinks to 0.375 of its value on the right.](../../../figures/mechanics/nonlinear-dynamics-and-chaos/pendulum-phase-portrait.svg)

Three kinds of motion appear. Closed curves around the filled dot are back-and-forth swings. Curves running from one side to the other are rotations over the top. Between them lies the **separatrix**, on which the pendulum climbs towards the inverted position and takes an infinite time to arrive. The dots are [fixed points](fixed-points.md), where $\vec f = 0$. The arrows run to the right in the upper half, because there $\dot\theta = \omega > 0$. The edges $\theta = \pi$ and $\theta = -\pi$ are the same position, so this phase space is really a cylinder.

## How areas change

Follow a small patch of initial states instead of a single one. In a time $\dd t$ a boundary element of length $\dd s$ with outward unit normal $\vers n$ sweeps the area $\vec f\cdot\vers n\,\dd s\,\dd t$. Summing round the boundary and using the divergence theorem, the area $\mathcal{A}$ of a patch $R$ changes at the rate

$$
\frac{\dd\mathcal{A}}{\dd t} = \oint_{\partial R}\vec f\cdot\vers n\,\dd s = \int_R \nabla\cdot\vec f\;\dd A .
$$

The same holds for volumes in $N$ dimensions. For the pendulum, $\nabla\cdot\vec f = \partial\omega/\partial\theta + \partial(-\omega_0^2\sin\theta - \gamma\omega)/\partial\omega = -\gamma$, so $\mathcal{A}(t) = \mathcal{A}(0)\,e^{-\gamma t}$. The figure uses $\gamma = 0.35\,\omega_0$ and $t = 2.8/\omega_0$, giving the factor $e^{-0.98} = 0.375$.

For a Hamiltonian system, $\nabla\cdot\vec f = \sum_i(\partial^2H/\partial q_i\partial p_i - \partial^2H/\partial p_i\partial q_i) = 0$. Volumes are preserved exactly, which is [Liouville's theorem](../hamiltonian-mechanics/liouvilles-theorem.md). No set of states can then be squeezed onto a smaller one, so attractors belong only to systems whose flow contracts volumes, at least on average.

## Worked example: oscillator and pendulum

**Oscillator.** A mass $m = 0.5\unit{kg}$ on a spring has angular frequency $\omega_0 = 2\unit{s^{-1}}$ and amplitude $A = 0.1\unit{m}$. Its energy is $E = \tfrac12m\omega_0^2A^2 = 0.01\unit{J}$. The curve $p^2/(2m) + \tfrac12m\omega_0^2x^2 = E$ is an ellipse with semi-axes $A$ along $x$ and $m\omega_0A = 0.1\unit{kg\,m/s}$ along $p$. It encloses the area

$$
\mathcal{A} = \pi A\cdot m\omega_0A = \frac{2\pi E}{\omega_0} = 0.0314\unit{J\,s} .
$$

**Dimensional check.** $[L]\cdot[M][L][T]^{-1} = [M][L]^2[T]^{-1}$, the dimensions of an energy times a time. This is the unit of action, and $\mathcal{A}/2\pi$ is the oscillator's [action variable](../hamiltonian-mechanics/action-angle-variables.md).

**Pendulum.** Take $\ell = 1\unit{m}$ and $g = 9.81\unit{m/s^2}$, so $\omega_0 = 3.13\unit{s^{-1}}$. The separatrix passes through $(\pi,0)$, where $e = \omega_0^2$. At the bottom this gives $\tfrac12\omega^2 - \omega_0^2 = \omega_0^2$, hence $\omega = 2\omega_0 = 6.26\unit{rad/s}$. A push that starts the bob slower than $6.26\unit{m/s}$ makes it swing; a faster one sends it over the top.

**Limiting case.** For small angles $\cos\theta\approx1 - \theta^2/2$, and the level curves become $\omega^2 + \omega_0^2\theta^2 = \text{const}$: the oscillator's ellipses again.

## Common mistakes

- **Confusing phase space with ordinary space.** The curve is not the path of the bob. A one-dimensional motion already needs a plane.
- **Leaving out a variable.** Curves plotted in positions alone, or in a projection of a larger space, may cross. That signals an incomplete state, not a failure of determinism.
- **Reading time off the curve.** A portrait shows the order of the states, not how quickly they are passed.
- **Assuming a finite dimension.** A vibrating string or a system with delayed feedback needs a whole function to specify its state, so its phase space is infinite-dimensional.

## Connections

Fixed points, [limit cycles](limit-cycles.md) and [strange attractors](strange-attractors.md) are the objects that organise phase portraits, and a [Poincaré section](poincare-sections.md) cuts a three-dimensional portrait down to a readable plane. Statistical mechanics measures how likely a macroscopic state is by its [phase-space volume](../../statistical-mechanics/foundations/phase-space-statistics.md), and [symplectic integrators](../../numerical-analysis/differential-equations/symplectic-integrators.md) are numerical methods built to respect the geometry of Hamiltonian phase space.
