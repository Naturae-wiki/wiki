---
id: geometry/differential-geometry/fiber-bundles-and-gauge-connections
title: Fiber bundles and gauge connections
summary: The geometric framework for gauge fields, with the connection as the gauge potential and curvature as field strength.
prerequisites: [geometry/differential-geometry/curvature, geometry/differential-geometry/differential-forms, algebra/lie-groups-and-lie-algebras/lie-groups-and-lie-algebras]
tags: [fiber-bundles, gauge-theory, yang-mills]
aliases: [fibrati, connessioni di gauge]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
The wave function of an electron has a phase at every point of space, and only differences of phase can be observed. But how does one compare the phases at two *different* points? There is no universal zero of phase, just as on a curved surface there is no universal direction. One needs a rule for carrying a phase from one point to the next. That rule is a **gauge connection**, and physicists know it as the electromagnetic potential. The space in which it lives, with a copy of the circle of phases standing over each point of space, is a **fiber bundle**. In this language the potential is a connection, the field strength is its curvature, and charged particles feel fields because parallel transport depends on the path.

## Bundles

A **fiber bundle** has a total space $E$, a base manifold $M$ (here space or spacetime) and a projection $\pi: E \to M$. The set of points above $x \in M$ is the **fiber** over $x$, and every fiber is a copy of one space $F$. Over a small enough region $U$ the bundle looks like the product $U\times F$; a choice of such a description is a **local trivialization**, or in physics a choice of gauge. Where two regions overlap, the two descriptions of the same fiber differ by a **transition function** $g(x)$ with values in a [Lie group](../../algebra/lie-groups-and-lie-algebras/lie-groups-and-lie-algebras.md) $G$, the gauge group.

If the fiber is $G$ itself, the bundle is a **principal bundle**. If it is a vector space on which $G$ acts by matrices, the bundle is an *associated* one. A matter field $\psi(x)$ picks one point in the fiber over each $x$. This is called a **section**, and it is locally just a function with values in $\mathbb C^N$.

A cylinder and a Möbius strip show why the global shape matters. Both are bundles of line segments over a circle and look the same over any short arc, but only the cylinder is a product. A bundle that is a product globally is called **trivial**.

## The connection and its transformation law

Change the gauge by $g(x) \in G$, so that $\psi' = g\psi$. The ordinary derivative gives $\partial_\mu\psi' = g\,\partial_\mu\psi + (\partial_\mu g)\psi$, and the second term spoils any comparison. The remedy is that of the [covariant derivative](connections-and-covariant-derivative.md) of vectors. Introduce matrices $\mathcal A_\mu(x)$ with values in the Lie algebra of $G$ (anti-Hermitian for a unitary group), and set

$$
D_\mu\psi = \partial_\mu\psi + \mathcal A_\mu\psi .
$$

Demand that $D\psi$ change like $\psi$ itself, $D'_\mu\psi' = g\,D_\mu\psi$. Writing out both sides,

$$
g\,\partial_\mu\psi + (\partial_\mu g)\psi + \mathcal A'_\mu g\psi = g\,\partial_\mu\psi + g\mathcal A_\mu\psi .
$$

This must hold for every $\psi$, so

$$
\mathcal A'_\mu = g\,\mathcal A_\mu\,g^{-1} - (\partial_\mu g)\,g^{-1} .
$$

The matrix-valued [1-form](differential-forms.md) $\mathcal A = \mathcal A_\mu\,\dd x^\mu$ describes the connection in one gauge. Its last term shows that $\mathcal A$ is not a tensor: at a given point it can always be made zero by a choice of gauge.

## Electromagnetism as a connection

For electromagnetism $G = \mathrm U(1)$, the group of phases. With metric $\operatorname{diag}(1,-1,-1,-1)$ and $x^0 = ct$, the potential is $A_\mu = (\varphi/c, -\vec A)$, where $\varphi$ is the electric potential in volts and $\vec A$ the vector potential in $\mathrm{T\,m}$. For a particle of charge $q$ (in coulombs, with its sign),

$$
\mathcal A_\mu = \frac{\mathrm iq}{\hbar}A_\mu .
$$

Take $g = e^{-\mathrm iq\lambda/\hbar}$ with a real function $\lambda(x)$. All factors commute, and the transformation law becomes $A'_\mu = A_\mu + \partial_\mu\lambda$, the gauge transformation known from electrodynamics.

A phase carried along a curve is **parallel transported** if $D\psi = 0$ along it. For a path in space at fixed time, $A_\mu\,\dd x^\mu = -\vec A\cdot\dd\vec\ell$, so $\dd\psi = \frac{\mathrm iq}{\hbar}\,\vec A\cdot\dd\vec\ell\;\psi$. Around a closed loop $C$ the phase factors multiply to the **holonomy**

$$
\exp\!\left(\frac{\mathrm iq}{\hbar}\oint_C\vec A\cdot\dd\vec\ell\right) = \exp\!\left(\frac{\mathrm iq\Phi}{\hbar}\right),
$$

where $\Phi = \int\vec B\cdot\dd\vec a$ is the magnetic flux through the loop, by [Stokes' theorem](../vector-and-tensor-calculus/stokes-theorem.md).

![(a) Over every point of a loop stands a fiber, the circle of phases, drawn cut open as a vertical line. Transport along the loop lifts it to a curve that ends in the starting fiber, but higher by $q\Phi/\hbar$, here $2\pi/3$. (b) The transported phase along the way depends on the gauge (solid and dashed), but the change over the closed loop does not.](../../../figures/geometry/differential-geometry/phase-transport-holonomy.svg)

A change of gauge adds a multiple of $\lambda(\text{end}) - \lambda(\text{start})$ to the transported phase. For a closed loop this difference is zero, which is why the two curves in panel (b) meet again.

**Worked example: the Aharonov–Bohm effect.** A thin solenoid of radius $1.0\unit{\mu m}$ holds a field of $1.0\unit{mT}$; outside it $\vec B = 0$. The flux is $\Phi = \pi(10^{-6})^2(10^{-3})\unit{Wb} = 3.14\times10^{-15}\unit{Wb}$. Electrons passing on opposite sides, together, enclose this flux. With $h/e = 4.136\times10^{-15}\unit{Wb}$, the size of their relative phase is $2\pi\,\Phi/(h/e) = 2\pi\times0.760 = 4.77\unit{rad}$, and the interference fringes shift by $0.76$ of a period, although no electron touches the field. If $\Phi$ were exactly $h/e$ the phase would be $2\pi$ and nothing would change. The units check: $\mathrm{C\,Wb} = \mathrm{J\,s}$, so $q\Phi/\hbar$ is a pure number.

## Curvature is the field strength

Transport around a tiny loop measures the commutator of covariant derivatives, as for the [curvature](curvature.md) of a surface. Apply $D_\mu D_\nu$ to $\psi$:

$$
D_\mu D_\nu\psi = \partial_\mu\partial_\nu\psi + (\partial_\mu\mathcal A_\nu)\psi + \mathcal A_\nu\partial_\mu\psi + \mathcal A_\mu\partial_\nu\psi + \mathcal A_\mu\mathcal A_\nu\psi .
$$

Subtract the same with $\mu$ and $\nu$ exchanged. All derivatives of $\psi$ cancel, and $[D_\mu, D_\nu]\psi = \mathcal F_{\mu\nu}\psi$ with

$$
\mathcal F_{\mu\nu} = \partial_\mu\mathcal A_\nu - \partial_\nu\mathcal A_\mu + [\mathcal A_\mu, \mathcal A_\nu], \qquad \mathcal F = \dd\mathcal A + \mathcal A\wedge\mathcal A .
$$

From $D' = gDg^{-1}$ it follows that $\mathcal F' = g\mathcal Fg^{-1}$: unlike $\mathcal A$, the curvature transforms without an extra term. For $\mathrm U(1)$ the commutator vanishes, $\mathcal F = \frac{\mathrm iq}{\hbar}F$, and $F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu$ is the electromagnetic field tensor, which is gauge invariant.

**A non-abelian example.** For $G = \mathrm{SU}(2)$ take constant potentials $\mathcal A_x = -\tfrac{\mathrm i}2b\,\sigma_1$ and $\mathcal A_y = -\tfrac{\mathrm i}2b\,\sigma_2$, with $\sigma_i$ the Pauli matrices and $b$ an inverse length. All derivatives vanish, yet $\mathcal F_{xy} = [\mathcal A_x, \mathcal A_y] = -\tfrac14b^2[\sigma_1, \sigma_2] = -\tfrac{\mathrm i}2b^2\sigma_3$. Transport around a square of side $s$ should therefore rotate the internal state by an angle of about $b^2s^2$. For $bs = 0.1$, multiplying the four matrix exponentials gives $0.00999\unit{rad}$ against the predicted $0.0100$. For $bs = 0.2$ it gives $0.0399$ against $0.0400$: the agreement improves as the loop shrinks.

In Yang–Mills theory the density of the action is $\frac{1}{2\kappa^2}\operatorname{tr}\mathcal F_{\mu\nu}\mathcal F^{\mu\nu}$, with $\kappa$ the coupling constant and $\hbar = c = 1$; the trace is negative for anti-Hermitian matrices. The commutator in $\mathcal F$ makes it more than quadratic in $\mathcal A$, so the gauge fields interact with each other, as gluons do.

## Bundles that are not products

Surround a magnetic monopole of flux $\Phi_\text m$ by a sphere. No single smooth $\vec A$ covers the whole sphere, since Stokes' theorem would then make the total flux zero. Two gauges are needed, one for each hemisphere, joined on the equator by $\psi_\text N = e^{\mathrm in\varphi}\psi_\text S$, with $\varphi$ now the longitude. The transition function must be single valued, so $n$ is an integer. The difference of the two potentials accounts for the whole flux:

$$
\frac{q\Phi_\text m}{\hbar} = 2\pi n .
$$

This is **Dirac's quantization condition**. The integer $n$ is the *Chern number* of the bundle (see [topology for physicists](topology-for-physicists.md)). For $n \ne 0$ the bundle is twisted, like the Möbius strip, and no change of gauge can undo it.

## Common mistakes and connections

- **"The potential is unobservable."** Its value at a point is, but its holonomy around a loop is measurable.
- **"Zero field means no effect."** That is guaranteed only where every loop can be shrunk to a point. Outside the solenoid the connection is flat, and the holonomy is still not $1$ in general.
- **Mixing conventions.** Physics books often write $D_\mu = \partial_\mu \pm \mathrm iqA_\mu$ with Hermitian fields, and the signs depend on the metric and on the sign of the charge. The formulas for $\mathcal A$ and $\mathcal F$ above do not depend on the metric.
- **Confusing gauge transformations with motions.** They change the description over each point, not the point.

Gauge potentials with $\mathrm{SU}(N)$ describe the weak and strong interactions; see [SU(3)](../../algebra/lie-groups-and-lie-algebras/su3-group.md) for the eight gluons. The flux unit $h/2e$ of [superconductors](../../condensed-matter-physics/superconductivity/superconductivity-phenomenology.md) is the holonomy condition for charge $2e$. The [Christoffel symbols](connections-and-covariant-derivative.md) are the same construction with tangent vectors in the fibers.
