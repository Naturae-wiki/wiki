---
id: quantum-field-theory/non-perturbative-solutions/solitons
title: Solitons
summary: Stable, localized field configurations with finite energy, such as the kink, arising from nonlinear field equations.
prerequisites: [quantum-field-theory/canonical-quantization/free-scalar-field]
tags: [quantum-field-theory, non-perturbative, solitons, kink, topological-charge, derrick-theorem]
aliases: [solitoni, solitone, kink]
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
references:
  - title: Soliton
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Soliton
    license: CC-BY-SA-4.0
    note: "Definition (permanent form, localized, unchanged by collisions); Russell's 1834 observation; the name coined by Zabusky and Kruskal (1965); topological solitons."
  - title: Derrick's theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Derrick%27s_theorem
    license: CC-BY-SA-4.0
    note: "G. H. Derrick (1964): uniform stretching shows that stationary localized solutions of nonlinear Klein–Gordon equations are unstable in three or more dimensions."
  - title: Sine-Gordon equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Sine-Gordon_equation
    license: CC-BY-SA-4.0
    note: "Integrable equation whose kinks pass through each other with only a phase shift; the kink as a twist between adjacent constant solutions."
  - title: Topological defect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Topological_defect
    license: CC-BY-SA-4.0
    note: "Stability: a configuration with a soliton cannot be continuously deformed into one without it; examples (vortices, monopoles, skyrmions, domain walls)."
---

The waves of a linear field theory do not hold together. A lump of the [free scalar field](../canonical-quantization/free-scalar-field.md) is a superposition of plane waves that travel at different speeds, so it spreads and fades. When the field equation is nonlinear this need not happen: some equations have solutions in which the energy stays concentrated in a small region forever, at rest or moving at constant speed without changing shape. Such a lump is a **soliton**. It behaves like a particle, with a position, a mass and a velocity, although it is made of nothing but the classical field. The simplest example, and the one this page works out, is the **kink**: a field in one space dimension that sits in one vacuum on the left, in a different vacuum on the right, and crosses over in between. The picture to keep in mind is a long ribbon with a half twist in it. The twist can be slid along, but it cannot be removed without turning one whole end of the ribbon round.

Natural units $\hbar = c = 1$ are used. The field is treated classically, in one space dimension $x$ and time $t$; a prime is $\partial/\partial x$ and a dot is $\partial/\partial t$.

## The model and the statement

Replace the mass term $\tfrac12m^2\phi^2$ of the free field by a potential with two minima. The [Lagrangian density](../../mechanics/classical-field-theory/lagrangian-density.md) is

$$
\mathcal L = \tfrac12\dot\phi^2 - \tfrac12\phi'^2 - V(\phi), \qquad V(\phi) = \frac{\lambda}{4}\left(\phi^2 - v^2\right)^2,
$$

with $\lambda > 0$ and $v > 0$. The field equation, $\ddot\phi - \phi'' + \lambda\phi(\phi^2 - v^2) = 0$, is nonlinear, and the energy is

$$
E = \int_{-\infty}^{\infty}\left[\tfrac12\dot\phi^2 + \tfrac12\phi'^2 + V(\phi)\right]\dd x \ge 0 .
$$

There are two states of zero energy, the **vacua** $\phi = +v$ and $\phi = -v$ everywhere. Small oscillations about either of them behave like the free field: putting $\phi = v + \eta$ and keeping terms linear in $\eta$ gives $\ddot\eta - \eta'' + 2\lambda v^2\eta = 0$, the Klein–Gordon equation with

$$
m^2 = 2\lambda v^2 .
$$

These are the ordinary particles of the theory, of mass $m$. The statement of this page is that the same theory has another static solution of finite energy, the kink centred at $x_0$,

$$
\phi_K(x) = v\tanh\!\left(\frac{m(x - x_0)}{2}\right), \qquad M = \frac{m^3}{3\lambda} = \frac{2\sqrt2}{3}\sqrt\lambda\,v^3,
$$

where $M$ is its energy, and that it is stable because it carries a conserved **topological charge**.

![Left: the potential $V(\phi)$ with its two vacua at $\phi = \pm v$ and a barrier of height $\lambda v^4/4$ between them. Right: the kink $\phi_K = v\tanh(mx/2)$ joins the vacuum $-v$ on the left to the vacuum $+v$ on the right; its energy density, shown divided by its peak value, is concentrated within a few units of $1/m$ around the centre.](../../../figures/quantum-field-theory/non-perturbative-solutions/kink-profile.svg)

The figure shows why the kink costs energy only near its centre: far to either side the field sits at the bottom of a well, and only in the transition region does it pass over the barrier.

## Derivation

**Finite energy and topological charge.** The energy can only be finite if $V(\phi) \to 0$ at both ends, so $\phi(-\infty)$ and $\phi(+\infty)$ must each be $+v$ or $-v$. Define

$$
Q = \frac{\phi(+\infty) - \phi(-\infty)}{2v} = \int_{-\infty}^{\infty}\frac{\phi'}{2v}\,\dd x .
$$

It is $0$ for the vacua, $+1$ for a kink and $-1$ for an antikink $-\phi_K$. To change $Q$ the field would have to be carried over the barrier along an infinite stretch of space, at infinite cost in energy, so $Q$ cannot change in time. It is the charge of the current $j^\mu = \epsilon^{\mu\nu}\partial_\nu\phi/2v$, which satisfies $\partial_\mu j^\mu = 0$ identically, because $\epsilon^{\mu\nu}$ is antisymmetric and $\partial_\mu\partial_\nu$ symmetric. No symmetry and no equation of motion is involved, unlike the charges of [Noether's theorem](../../mechanics/classical-field-theory/noethers-theorem-for-fields.md).

**The lowest energy with $Q = 1$.** For a static field, complete the square:

$$
E = \int\left[\tfrac12\left(\phi' - \sqrt{2V}\right)^2 + \sqrt{2V}\,\phi'\right]\dd x \ge \int_{\phi(-\infty)}^{\phi(+\infty)}\sqrt{2V(\phi)}\,\dd\phi .
$$

With $\sqrt{2V} = \sqrt{\lambda/2}\,(v^2 - \phi^2)$ for $|\phi| \le v$, the bound for a field going from $-v$ to $+v$ is

$$
M = \sqrt{\frac\lambda2}\int_{-v}^{v}\left(v^2 - \phi^2\right)\dd\phi = \sqrt{\frac\lambda2}\cdot\frac{4v^3}{3} = \frac{2\sqrt2}{3}\sqrt\lambda\,v^3 = \frac{m^3}{3\lambda},
$$

using $v = m/\sqrt{2\lambda}$ in the last step. The bound is reached when the square vanishes, $\phi' = \sqrt{\lambda/2}\,(v^2 - \phi^2)$. Separating variables, $\int\dd\phi/(v^2 - \phi^2) = \tfrac1v\operatorname{artanh}(\phi/v) = \sqrt{\lambda/2}\,(x - x_0)$, so $\phi = v\tanh\!\big(v\sqrt{\lambda/2}\,(x - x_0)\big)$, and $v\sqrt{\lambda/2} = m/2$. This first-order equation implies the static field equation: differentiating, $\phi'' = \frac{V'(\phi)\,\phi'}{\sqrt{2V}} = V'(\phi)$. The kink is therefore a solution, and it has the least energy of all fields with $Q = 1$: there is nothing of lower energy it could decay into.

**A mechanical picture.** The static equation $\phi'' = V'(\phi)$ is Newton's law for a particle of unit mass with position $\phi$ and time $x$ in the potential $-V$. This upside-down potential has two hilltops at $\pm v$, and the kink is the motion that leaves one hilltop in the infinite past and arrives at the other in the infinite future with zero total energy.

**Moving kinks.** The Lagrangian is Lorentz invariant, so a boost of the static solution is again a solution: $\phi(t, x) = v\tanh\!\big(\tfrac12m\gamma(x - ut)\big)$ with $\gamma = 1/\sqrt{1 - u^2}$. Its energy is $\gamma M$ and its momentum $\gamma Mu$, those of a relativistic particle of mass $M$.

## Worked example and checks

In one space dimension $\phi$ and $v$ are dimensionless and $\lambda$ has the dimension $[M]^2$, so $m^3/\lambda$ is a mass, as it must be. Take $\lambda = 0.100\,m^2$.

- $v = m/\sqrt{2\lambda} = 1/\sqrt{0.200} = 2.24$.
- $M = m^3/3\lambda = 3.33\,m$: the kink is heavier than three of the ordinary particles.
- The energy density of the static kink is $\tfrac12\phi'^2 + V = 2V(\phi_K) = \frac{m^4}{8\lambda}\operatorname{sech}^4\!\big(\tfrac12mx\big)$, with peak value $1.25\,m^2$. Since $\int\operatorname{sech}^4(mx/2)\,\dd x = 8/3m$, its integral is $\frac{m^4}{8\lambda}\cdot\frac{8}{3m} = \frac{m^3}{3\lambda}$, in agreement with $M$ (the figure script repeats this check numerically). The fraction of the energy within $|x| < 2/m$ is $92\%$.
- At $u = 0.600$, $\gamma = 1.25$: the energy is $4.17\,m$, the momentum $2.50\,m$, and the kink is thinner by the factor $1.25$.
- With a weaker coupling, $\lambda = 0.0100\,m^2$, the kink is heavier: $M = 33.3\,m$.

**Scaling check.** Stretch a static solution, $\phi_s(x) = \phi(sx)$. In $D$ space dimensions the gradient energy $E_\text{g} = \int\tfrac12|\nabla\phi|^2\,\dd^Dx$ and the potential energy $E_\text{p} = \int V\,\dd^Dx$ change to $s^{2-D}E_\text{g}$ and $s^{-D}E_\text{p}$. A solution is a stationary point of the energy, so the derivative at $s = 1$ must vanish:

$$
(2 - D)\,E_\text{g} - D\,E_\text{p} = 0 .
$$

For $D = 1$ this says $E_\text{g} = E_\text{p}$, and indeed each is $M/2 = 1.67\,m$ for the kink. For $D \ge 2$ neither term is positive, so each must vanish separately. In $D = 2$ this requires $E_\text{p} = 0$, a field that sits at a minimum of $V$ everywhere, and in $D \ge 3$ also $E_\text{g} = 0$, a constant field: in three or more dimensions scalar fields with $V \ge 0$ have no static solutions of finite energy other than the vacua. This scaling argument is **Derrick's theorem** (1964). Solitons in more dimensions need other ingredients, such as gauge fields or terms with more derivatives.

## Common mistakes and limits

- **A kink is not found by perturbation theory.** Expanding in powers of $\lambda$ about a vacuum describes the particles of mass $m$ and their scattering. The kink has $M \propto 1/\lambda$ and $\phi_K \propto 1/\sqrt\lambda$, which have no expansion about $\lambda = 0$. This is what **non-perturbative** means, and why the kink is heavy precisely when the coupling is weak.
- **The topological charge is not a Noether charge.** It is conserved for every field of finite energy, whether or not it solves the field equation.
- **"Soliton" has a strict and a loose meaning.** In the strict sense solitons also emerge from collisions with their shapes and speeds unchanged, as those of the sine-Gordon equation do. A kink and an antikink of this model can lose energy to radiation when they collide. Field theory uses the word loosely, for any stable localized solution of finite energy.
- **Stability here is topological.** Water-wave solitons survive because nonlinearity balances dispersion. The kink survives because no continuous change of finite energy connects it to the vacuum; with one minimum instead of two there would be no kink.
- **The solution is classical.** In the quantum theory the kink is a new kind of particle, and $M = m^3/3\lambda$ is the leading term of its mass for weak coupling, $\lambda \ll m^2$.

## Connections

The first soliton on record was a water wave that John Scott Russell followed along the Union Canal in Scotland in 1834; the name was coined by Zabusky and Kruskal in 1965. In field theory the kink is the model for everything that follows in this section. The set of vacua, here two points, is replaced by a circle or a sphere, and the charge $Q$ by a winding number classified by the homotopy groups described in [topology for physicists](../../geometry/differential-geometry/topology-for-physicists.md). Because of Derrick's theorem these higher-dimensional solitons, vortices and magnetic monopoles, need gauge fields. Instantons are the same idea in Euclidean time: solutions of finite action that describe tunnelling between vacua, and the mechanical picture above, a particle rolling between two hilltops of $-V$, is exactly the calculation done there.
