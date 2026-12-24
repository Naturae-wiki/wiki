---
id: relativity/gravitational-waves/linearized-gravity
title: Linearized gravity
summary: Weak-field expansion of the field equations around flat spacetime, giving a wave equation for metric perturbations.
prerequisites: [relativity/foundations-of-general-relativity/einstein-field-equations, relativity/foundations-of-general-relativity/newtonian-limit]
tags: [general-relativity, gravitational-waves, linearized-gravity, lorenz-gauge, transverse-traceless-gauge, polarization]
aliases: [gravità linearizzata, teoria linearizzata della gravitazione, onde gravitazionali]
references:
  - title: Linearized gravity
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Linearized_gravity
    license: CC-BY-SA-4.0
    note: Checked the signature, the order of the steps, the trace-reversed perturbation and the transverse gauge; the formulas were derived independently.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

If the Sun were suddenly displaced, when would the Earth notice? In Newton's theory, at once. In relativity nothing can travel faster than light, so the news must cross the space between as a disturbance of the metric. The full field equations are nonlinear and hard to solve, but far from its source such a disturbance is tiny. We can then treat spacetime as flat with a small ripple on it, and keep only the first power of the ripple. This is **linearized gravity**.

What comes out resembles electromagnetism. The ripple obeys the ordinary [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md), with energy and momentum as its source. It travels at speed $c$ and has two polarizations. The difference lies in its action: a gravitational wave does not push bodies, but changes the distances between them, stretching one direction while it squeezes the other.

## The assumptions

We use the signature $(-,+,+,+)$ and $x^0 = ct$. Greek indices run from 0 to 3, Latin ones over space. We assume $\Lambda = 0$ and that there are coordinates in which

$$
g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu},\qquad |h_{\mu\nu}|\ll1 ,
$$

where $\eta_{\mu\nu} = \operatorname{diag}(-1,1,1,1)$ and the $h_{\mu\nu}$ are pure numbers. We drop every product of two $h$. To this accuracy indices are raised with $\eta^{\mu\nu}$, and $h_{\mu\nu}$ behaves as a tensor field on flat spacetime. Unlike the [Newtonian limit](../foundations-of-general-relativity/newtonian-limit.md), the calculation keeps time derivatives and allows fast motion. We write

$$
\Box = \eta^{\mu\nu}\partial_\mu\partial_\nu = \nabla^2 - \frac1{c^2}\frac{\partial^2}{\partial t^2},\qquad h = \eta^{\mu\nu}h_{\mu\nu} .
$$

## Curvature at first order

The [Christoffel symbols](../foundations-of-general-relativity/christoffel-symbols.md) are

$$
\Gamma^\lambda_{\mu\nu} = \tfrac12\left(\partial_\mu h^\lambda{}_\nu + \partial_\nu h^\lambda{}_\mu - \partial^\lambda h_{\mu\nu}\right),\qquad \Gamma^\lambda_{\lambda\mu} = \tfrac12\partial_\mu h .
$$

In the [Ricci tensor](../foundations-of-general-relativity/ricci-tensor.md) the products $\Gamma\Gamma$ are of second order. What is left is

$$
R_{\mu\nu} = \partial_\lambda\Gamma^\lambda_{\mu\nu} - \partial_\nu\Gamma^\lambda_{\lambda\mu}
= \tfrac12\left(\partial_\mu\partial_\lambda h^\lambda{}_\nu + \partial_\nu\partial_\lambda h^\lambda{}_\mu - \Box h_{\mu\nu} - \partial_\mu\partial_\nu h\right).
$$

The formula becomes simpler with the **trace-reversed perturbation**

$$
\bar h_{\mu\nu} = h_{\mu\nu} - \tfrac12\eta_{\mu\nu}h ,
$$

whose trace is $h - 2h = -h$. Call $V_\nu = \partial^\lambda\bar h_{\lambda\nu} = \partial^\lambda h_{\lambda\nu} - \frac12\partial_\nu h$. Then $\partial_\mu V_\nu + \partial_\nu V_\mu$ contains the two mixed terms and exactly $-\partial_\mu\partial_\nu h$, so

$$
R_{\mu\nu} = -\tfrac12\Box h_{\mu\nu} + \tfrac12\left(\partial_\mu V_\nu + \partial_\nu V_\mu\right).
$$

## Choosing the coordinates

The condition $|h_{\mu\nu}|\ll1$ does not fix the coordinates. Move each label by a small amount, $x'^\mu = x^\mu + \xi^\mu(x)$, with $\partial_\mu\xi_\nu$ as small as $h$. The transformation law of the metric gives, at first order,

$$
h'_{\mu\nu} = h_{\mu\nu} - \partial_\mu\xi_\nu - \partial_\nu\xi_\mu .
$$

This describes the same spacetime. It is a **gauge transformation**, like the one that changes the potentials of electromagnetism but not the fields. Taking the trace-reverse and then the divergence,

$$
\bar h'_{\mu\nu} = \bar h_{\mu\nu} - \partial_\mu\xi_\nu - \partial_\nu\xi_\mu + \eta_{\mu\nu}\,\partial_\lambda\xi^\lambda
\quad\Longrightarrow\quad V'_\nu = V_\nu - \Box\xi_\nu .
$$

The equation $\Box\xi_\nu = V_\nu$ can always be solved, being four wave equations with a given source. So we can always reach the **Lorenz gauge** (also called harmonic)

$$
\partial^\mu\bar h_{\mu\nu} = 0 .
$$

Then $R_{\mu\nu} = -\frac12\Box h_{\mu\nu}$, $R = -\frac12\Box h$ and $G_{\mu\nu} = -\frac12\Box\bar h_{\mu\nu}$. The [field equations](../foundations-of-general-relativity/einstein-field-equations.md) $G_{\mu\nu} = \frac{8\pi G}{c^4}T_{\mu\nu}$ become

$$
\Box\bar h_{\mu\nu} = -\frac{16\pi G}{c^4}\,T_{\mu\nu} .
$$

These are ten separate wave equations. Their divergence requires $\partial^\mu T_{\mu\nu} = 0$: at this order, energy and momentum are conserved as in flat spacetime. With no wave coming in from outside, the solution is the [retarded](../../differential-equations/greens-functions/retarded-and-advanced-greens-functions.md) integral

$$
\bar h_{\mu\nu}(t,\vec r) = \frac{4G}{c^4}\int\frac{T_{\mu\nu}(t - |\vec r - \vec r'|/c,\ \vec r')}{|\vec r - \vec r'|}\,\dd^3r' .
$$

A change in the source is felt at a distance $r$ after a time $r/c$.

## Waves in empty space

Where $T_{\mu\nu} = 0$ the equation is $\Box\bar h_{\mu\nu} = 0$. Consider a plane wave along $z$, in which everything is a function of $u = ct - z$. How many of the ten components are real?

**The gauge condition.** With a prime for $\dd/\dd u$, $\partial_0\to{}'$ and $\partial_z\to-{}'$, so the Lorenz condition reads $\bar h_{0\nu}' + \bar h_{z\nu}' = 0$. Ignoring constants, which are not waves, $\bar h_{z\nu} = -\bar h_{0\nu}$. In particular $\bar h_{zz} = -\bar h_{0z} = \bar h_{00}$. Six components remain: $\bar h_{00}$, $\bar h_{0x}$, $\bar h_{0y}$, $\bar h_{xx}$, $\bar h_{yy}$, $\bar h_{xy}$.

**The remaining freedom.** A further change with $\Box\xi_\mu = 0$ does not spoil the gauge, and any $\xi_\mu(u)$ satisfies this. Since $\partial_\lambda\xi^\lambda = -(\xi_0' + \xi_z')$, the six components change by

$$
\begin{aligned}
\bar h_{0x}&\to\bar h_{0x} - \xi_x', & \bar h_{0y}&\to\bar h_{0y} - \xi_y', & \bar h_{00}&\to\bar h_{00} - \xi_0' + \xi_z',\\
\bar h_{xx}&\to\bar h_{xx} - \xi_0' - \xi_z', & \bar h_{yy}&\to\bar h_{yy} - \xi_0' - \xi_z', & \bar h_{xy}&\to\bar h_{xy} .
\end{aligned}
$$

Choose $\xi_x'$ and $\xi_y'$ to cancel $\bar h_{0x}$ and $\bar h_{0y}$. Choose $\xi_0' - \xi_z'$ to cancel $\bar h_{00}$, and $\xi_0' + \xi_z'$ to cancel $\bar h_{xx} + \bar h_{yy}$. The trace is now zero, so $\bar h_{\mu\nu} = h_{\mu\nu}$. Two functions survive, and no choice of $\xi_\mu(u)$ can change them:

$$
h_+ = h_{xx} = -h_{yy},\qquad h_\times = h_{xy} = h_{yx} .
$$

This is the **transverse-traceless (TT) gauge**. The metric is

$$
\dd s^2 = -c^2\dd t^2 + (1 + h_+)\,\dd x^2 + (1 - h_+)\,\dd y^2 + 2h_\times\,\dd x\,\dd y + \dd z^2 ,
$$

with $h_+$ and $h_\times$ functions of $t - z/c$. The wave has two polarizations, "plus" and "cross". It is transverse, and moves at the speed of light.

## What a wave does to matter

In the TT gauge $\Gamma^i_{00} = \frac12\left(2\,\partial_0h_{0i} - \partial_ih_{00}\right) = 0$. By the geodesic equation, a free particle initially at rest keeps its coordinates as the wave passes. This does not mean that nothing happens, because coordinates are only labels. The *proper* distance between two such particles on the $x$ axis, with coordinate separation $L$ much smaller than the wavelength, is

$$
\int_0^L\sqrt{1 + h_+}\,\dd x \approx L\left(1 + \tfrac12h_+(t)\right).
$$

On the $y$ axis it is $L(1 - \frac12h_+)$. In general, a particle at $x^j$ from the centre of a small group is displaced by $\delta x^i = \frac12h_{ij}x^j$. The amplitude $h$ is therefore a **strain**, a change of length divided by a length. A cross wave does the same along axes turned by $45^\circ$. Half a turn of the axes gives back the same pattern, whereas for an electromagnetic wave a full turn is needed.

![A ring of free particles during one period of a gravitational wave which travels toward the reader. Dotted: the ring without the wave. The plus polarization stretches it along x while it squeezes it along y, then the reverse; the cross polarization does the same along the diagonals. The strain is exaggerated to an amplitude of 0.6; a detected wave has about a billionth of a trillionth](../../../figures/relativity/gravitational-waves/ring-of-particles-polarizations.svg)

These relative motions are physical. They agree with the tidal acceleration given by the [Riemann tensor](../foundations-of-general-relativity/riemann-curvature-tensor.md), which at this order is $R^i{}_{0j0} = -\ddot h_{ij}/(2c^2)$ in the TT gauge, and is the same in every gauge.

**Energy.** The waves carry energy. Its density cannot be located at a point, but averaged over several wavelengths the flux, in $\mathrm{W/m^2}$, is

$$
F = \frac{c^3}{32\pi G}\left\langle\dot h_{ij}\dot h_{ij}\right\rangle = \frac{c^3}{16\pi G}\left\langle\dot h_+^2 + \dot h_\times^2\right\rangle ,
$$

summed over $i, j$ in the TT gauge. We quote this result: its proof needs the terms of second order in $h$.

## Worked examples

**A static mass.** For slow matter at rest only $T_{00} = \rho c^2$ counts, and $\nabla^2\bar h_{00} = -16\pi G\rho/c^2$. Comparison with $\nabla^2\Phi = 4\pi G\rho$ gives $\bar h_{00} = -4\Phi/c^2$. Its trace is $\bar h = -\bar h_{00} = 4\Phi/c^2$, so $h_{\mu\nu} = \bar h_{\mu\nu} - \frac12\eta_{\mu\nu}\bar h$ has

$$
h_{00} = -\frac{4\Phi}{c^2} + \frac{2\Phi}{c^2} = -\frac{2\Phi}{c^2},\qquad h_{ij} = -\frac{2\Phi}{c^2}\,\delta_{ij} ,
$$

exactly the metric of the Newtonian limit.

**A wave with $h = 10^{-21}$.** Two free masses $4\unit{km}$ apart along $x$ change their distance by up to $\frac12\times10^{-21}\times4000\unit{m} = 2\times10^{-18}\unit{m}$, roughly a thousandth of the size of a proton. Yet the energy flux is not small. For a plus wave at $150\unit{Hz}$, $\langle\dot h_+^2\rangle = \frac12(2\pi\times150)^2\times10^{-42} = 4.4\times10^{-37}\unit{s^{-2}}$. The factor $c^3/(16\pi G) = 8.0\times10^{33}\unit{J\,s/m^2}$ gives $F = 3.6\times10^{-3}\unit{W/m^2}$. Spacetime is very stiff: a respectable power moves it hardly at all.

## Checks

- **Dimensions.** $G T/c^4$ is in $\mathrm{m^{-2}}$, like $\Box\bar h$. In $c^3\dot h^2/G$, $(\mathrm{m^3\,s^{-3}})(\mathrm{s^{-2}})/(\mathrm{m^3\,kg^{-1}\,s^{-2}}) = \mathrm{kg/s^3} = \mathrm{W/m^2}$.
- **Slow sources.** If $c\to\infty$ in $\Box$, the equation becomes Poisson's and the delay disappears.
- **Areas.** The ring has the area factor $(1 + \frac12h_+)(1 - \frac12h_+) = 1$ at first order, as it must in vacuum, where the Ricci tensor vanishes.

## Common mistakes and limits

- **"The coordinates do not change, so the wave is not real."** Measurable quantities are proper distances and light travel times, and these do change.
- **Taking every wavy $h_{\mu\nu}$ for a wave.** Shaking the coordinates makes ripples too. Only $h_+$ and $h_\times$ carry curvature.
- **Using the TT gauge inside the source.** The step that removes $h_{00}$ and the trace requires $T_{\mu\nu} = 0$. The Lorenz gauge is available everywhere.
- **Trusting the theory near black holes.** Where $h$ is not small, waves interact with the background and with each other. Even for weak fields, the linear equations say that matter moves as if there were no gravity. A pair of stars bound by gravity needs the next order.

## Connections

The page expands the [Einstein field equations](../foundations-of-general-relativity/einstein-field-equations.md) and contains the [Newtonian limit](../foundations-of-general-relativity/newtonian-limit.md) as its static case. The *quadrupole formula* evaluates the retarded integral for a moving source and finds the power radiated. *Interferometric gravitational-wave detectors* measure the strain defined here.
