---
id: cosmology/large-scale-structure/cosmological-perturbations
title: "Cosmological perturbations"
summary: "Linear growth of small density fluctuations under gravity in an expanding universe."
prerequisites: []
tags: [cosmology, large-scale-structure, density-contrast, gravitational-instability, growth-factor, jeans-length]
aliases: [perturbazioni cosmologiche, perturbazioni di densità, instabilità gravitazionale]
references:
  - title: "Structure formation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Structure_formation"
    license: "CC-BY-SA-4.0"
    note: "Linear regime as a pressureless fluid; stalled growth of sub-horizon dark matter perturbations in the radiation era; dark matter growing before baryons; CMB fluctuations of a few parts in 100,000."
  - title: "Jeans instability"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Jeans_instability"
    license: "CC-BY-SA-4.0"
    note: "Jeans (1902); scales above the Jeans length collapse, smaller scales oscillate."
  - title: "Meszaros effect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Meszaros_effect"
    license: "CC-BY-SA-4.0"
    note: "Mészáros (1974): growth of dark matter perturbations around matter-radiation equality."
  - title: "Lambda-CDM model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lambda-CDM_model"
    license: "CC-BY-SA-4.0"
    note: "Planck 2018 value of the dark energy density parameter, 0.6847, used for the growth factor today."
  - title: "Observable universe"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Observable_universe"
    license: "CC-BY-SA-4.0"
    note: "Redshift of photon decoupling, about 1090."
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
---
On the largest scales the universe is nearly uniform, yet it contains galaxies, clusters and voids. The link between the two facts is **gravitational instability**. A region slightly denser than average pulls on its surroundings a little more strongly than average, gathers matter, becomes denser still, and pulls harder. Small irregularities grow. The theory of **cosmological perturbations** follows this growth while the irregularities are still small, so that the equations can be linearized. Its central result is that in an expanding universe the growth is slow: not the exponential runaway one would find in a static medium, but a power law in time, because the expansion keeps pulling matter apart while gravity gathers it. The picture to keep in mind is a faint pattern of light and dark whose *contrast* is slowly turned up while the pattern itself stays the same.

## Setting and definitions

The unperturbed universe is described by the [cosmological principle](../homogeneous-universe/cosmological-principle.md): a uniform density $\bar\rho(t)$ and a **scale factor** $a(t)$ (dimensionless, $a = 1$ today) by which all distances grow. A point moving with the expansion has physical position $\vec r = a(t)\,\vec x$ with a fixed **comoving coordinate** $\vec x$, and the **Hubble rate** is $H = \dot a/a$ ($\mathrm{s^{-1}}$). Matter conservation gives $\bar\rho \propto a^{-3}$, that is $\dot{\bar\rho} = -3H\bar\rho$. For the acceleration, consider a sphere of comoving radius $x$: by the [shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md) a point on its surface feels only the mass inside, $M = \tfrac{4}{3}\pi\bar\rho\,(ax)^3$, so $\ddot a\,x = -GM/(ax)^2$ and

$$
\frac{\ddot a}{a} = -\frac{4\pi G}{3}\,\bar\rho , \qquad G = 6.674\times10^{-11}\unit{m^3\,kg^{-1}\,s^{-2}} .
$$

The perturbation is measured by the **density contrast**

$$
\delta(\vec x, t) = \frac{\rho(\vec x, t) - \bar\rho(t)}{\bar\rho(t)} ,
$$

a dimensionless field with $\delta \ge -1$ (density cannot be negative) and zero mean. The velocity is split as $\vec v = H\vec r + \vec u$, where $\vec u$ ($\mathrm{m/s}$) is the **peculiar velocity**, the motion relative to the expansion. Linear theory assumes $|\delta| \ll 1$ and keeps only terms of first order in $\delta$ and $\vec u$.

## Derivation of the growth equation

Treat matter as a fluid obeying Newtonian gravity, which is valid on scales much smaller than $c/H$ and for speeds much smaller than $c$. In the [Eulerian description](../../continuum-mechanics/continuum-kinematics/lagrangian-and-eulerian-descriptions.md) the equations are mass conservation, the momentum equation and [Poisson's equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md) for the [gravitational potential](../../mechanics/gravitation-and-central-forces/gravitational-potential.md) $\Phi$:

$$
\frac{\partial\rho}{\partial t} + \nabla_{r}\cdot(\rho\vec v) = 0, \qquad \frac{\dd\vec v}{\dd t} = -\nabla_{r}\Phi - \frac{1}{\rho}\nabla_{r}p, \qquad \nabla_{r}^2\Phi = 4\pi G\rho .
$$

**Change of variables.** Use $\vec x = \vec r/a$ as the space coordinate. Then $\nabla_r = \nabla/a$ (with $\nabla$ the gradient in $\vec x$), and a time derivative at fixed $\vec r$ becomes $\partial/\partial t - H\vec x\cdot\nabla$ at fixed $\vec x$, because a fixed $\vec r$ slides through the comoving grid at the rate $\dot{\vec x} = -H\vec x$.

**Continuity.** With $\rho\vec v = \rho H a\vec x + \rho\vec u$ and $\nabla\cdot\vec x = 3$,

$$
\frac{\partial\rho}{\partial t} - H\vec x\cdot\nabla\rho + \frac{1}{a}\left(3Ha\rho + Ha\,\vec x\cdot\nabla\rho\right) + \frac{1}{a}\nabla\cdot(\rho\vec u) = \frac{\partial\rho}{\partial t} + 3H\rho + \frac{1}{a}\nabla\cdot(\rho\vec u) = 0 .
$$

Insert $\rho = \bar\rho(1+\delta)$ and use $\dot{\bar\rho} = -3H\bar\rho$: the background terms cancel, leaving $\dot\delta + \tfrac{1}{a}\nabla\cdot[(1+\delta)\vec u] = 0$. To first order,

$$
\dot\delta = -\frac{1}{a}\,\nabla\cdot\vec u . \tag{1}
$$

**Momentum.** Follow a fluid element, whose comoving position changes at the rate $\dot{\vec x} = \vec u/a$. Its velocity is $\vec v = \dot a\vec x + \vec u$, so its acceleration is $\ddot a\,\vec x + \dot a\,\vec u/a + \dd\vec u/\dd t = \ddot a\,\vec x + H\vec u + \dd\vec u/\dd t$. Split the potential as $\Phi = \bar\Phi + \phi$, where $\bar\Phi$ is produced by $\bar\rho$ and $\phi$ by the excess density $\bar\rho\delta$. The background force is $-\nabla_r\bar\Phi = -\tfrac{4\pi G}{3}\bar\rho\,a\vec x = \ddot a\,\vec x$, which cancels the first term of the acceleration. For small perturbations $\dd\vec u/\dd t \approx \partial\vec u/\partial t$ (the difference is of second order), and the pressure perturbation is $\delta p = c_s^2\,\bar\rho\,\delta$ with $c_s$ the speed of sound. To first order,

$$
\frac{\partial\vec u}{\partial t} + H\vec u = -\frac{1}{a}\nabla\phi - \frac{c_s^2}{a}\nabla\delta , \qquad \nabla^2\phi = 4\pi G\bar\rho\,a^2\,\delta . \tag{2}
$$

The term $H\vec u$ is a friction-like effect of the expansion: with no forces, $\vec u \propto 1/a$.

**Combining.** Take the [divergence](../../geometry/vector-and-tensor-calculus/divergence.md) of the first equation in (2) and substitute $\nabla\cdot\vec u = -a\dot\delta$ from (1). The left side becomes $-\dot a\dot\delta - a\ddot\delta - Ha\dot\delta = -a(\ddot\delta + 2H\dot\delta)$, the right side $-4\pi G\bar\rho\,a\,\delta - (c_s^2/a)\nabla^2\delta$. Dividing by $-a$:

$$
\boxed{\;\ddot\delta + 2H\dot\delta = 4\pi G\bar\rho\,\delta + \frac{c_s^2}{a^2}\nabla^2\delta\;}
$$

Gravity ($4\pi G\bar\rho\,\delta$) drives growth, the expansion ($2H\dot\delta$, the **Hubble drag**) brakes it, and pressure resists compression. **Dimensional check:** $[G\bar\rho] = [L]^3[M]^{-1}[T]^{-2}\cdot[M][L]^{-3} = [T]^{-2}$, as for $\ddot\delta$, $H\dot\delta$ and $c_s^2/a^2$ times two inverse (comoving) lengths.

## Fourier modes and the Jeans length

The equation is linear with coefficients that depend only on time, so it is natural to expand $\delta$ in plane waves, $\delta(\vec x,t) = \sum_{\vec k}\delta_{\vec k}(t)\,e^{i\vec k\cdot\vec x}$ (a [Fourier](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) decomposition, with comoving wavenumber $k$). Each mode evolves on its own, with $\nabla^2 \to -k^2$:

$$
\ddot\delta_{\vec k} + 2H\dot\delta_{\vec k} = \left(4\pi G\bar\rho - \frac{c_s^2k^2}{a^2}\right)\delta_{\vec k} .
$$

The sign of the bracket decides the fate of the mode. It vanishes at the **Jeans wavenumber** $k_\text{J} = a\sqrt{4\pi G\bar\rho}/c_s$, that is at the physical **Jeans length**

$$
\lambda_\text{J} = \frac{2\pi a}{k_\text{J}} = c_s\sqrt{\frac{\pi}{G\bar\rho}} .
$$

Perturbations larger than $\lambda_\text{J}$ grow; smaller ones oscillate as sound waves, damped by the Hubble drag. **Limiting case:** for a static medium ($H = 0$, $a = 1$) a trial solution $\delta_{\vec k}\propto e^{i\omega t}$ gives $\omega^2 = c_s^2k^2 - 4\pi G\bar\rho$, the dispersion relation found by Jeans in 1902: ordinary sound for large $k$, exponential growth for $k < k_\text{J}$.

For cold dark matter and for ordinary matter on large scales the pressure term is negligible. The equation then contains no $k$ at all: every mode grows at the same rate, and

$$
\delta(\vec x, t) = D(t)\,\delta(\vec x, t_\text{i})/D(t_\text{i}) ,
$$

where the **linear growth factor** $D(t)$ is the growing solution of $\ddot D + 2H\dot D = 4\pi G\bar\rho\,D$. The pattern is preserved; only its contrast changes.

## Worked example: a matter-dominated universe

Take a universe containing only matter, with exactly the expansion rate at which every shell moves at its [escape velocity](../../mechanics/gravitation-and-central-forces/escape-velocity.md): $\tfrac12(Hr)^2 = GM/r$, i.e. $H^2 = \tfrac{8\pi G}{3}\bar\rho$ (the *Einstein–de Sitter* model). Try $a \propto t^{2/3}$: then $H = 2/(3t)$ and $\ddot a/a = -2/(9t^2)$, so the acceleration equation requires $4\pi G\bar\rho = 2/(3t^2)$, and indeed $H^2 = 4/(9t^2) = \tfrac{2}{3}\cdot 4\pi G\bar\rho$. The growth equation becomes

$$
\ddot\delta + \frac{4}{3t}\dot\delta - \frac{2}{3t^2}\delta = 0 .
$$

It is a [second-order linear equation](../../differential-equations/ordinary-differential-equations/second-order-linear-odes.md) of the equidimensional type; a power $\delta = t^n$ gives $n(n-1) + \tfrac43 n - \tfrac23 = 0$, i.e. $3n^2 + n - 2 = 0$, with roots $n = \tfrac23$ and $n = -1$:

$$
\delta(t) = A\,t^{2/3} + B\,t^{-1} .
$$

The **decaying mode** $t^{-1}$ fades away; the **growing mode** is $\delta \propto t^{2/3} \propto a$. The density contrast grows in proportion to the scale factor.

**Numbers.** The cosmic microwave background was released when the universe was about $1090$ times smaller than today ($a \approx 1/1090$), and its temperature fluctuations are a few parts in $10^{5}$. Take, generously, a contrast $\delta = 10^{-4}$ in ordinary matter at that time. Growing as $\delta\propto a$ it reaches today $10^{-4}\times 1090 \approx 0.11$. That is still linear, yet the real universe is full of objects with $\delta \gg 1$. Perturbations in ordinary matter alone, starting at the level seen in the background radiation, did not have time to form galaxies. The standard way out is dark matter: it does not interact with radiation, so its perturbations began to grow earlier and were already larger when ordinary matter was released and fell into them.

## Beyond pure matter

When something other than clustering matter contributes to the expansion, $H$ is larger than matter alone would give, while only the matter density sources the perturbation: $\ddot\delta + 2H\dot\delta = 4\pi G\bar\rho_\text{m}\delta$. Drag wins and growth slows.

- **Cosmological constant or low density.** With $E(a) = H/H_0$ and $\Omega_\text{m}$ the present matter density in units of $3H_0^2/(8\pi G)$, the growing solution for matter plus a cosmological constant or curvature is $D(a) = \tfrac52\Omega_\text{m}E(a)\int_0^a \dd a'/[a'E(a')]^3$, normalised to $D = a$ at early times. For a flat universe with $\Omega_\text{m} = 0.315$ a numerical integration gives $D(1) = 0.79$: structures today have about four fifths of the contrast they would have had with matter alone. From $a = 0.5$ to $a = 1$ the growth is $0.788/0.478 = 1.65$ instead of $2$.
- **Radiation era.** Early on radiation dominates the expansion. For dark matter on scales inside the horizon, with $y = a/a_\text{eq}$ ($a_\text{eq}$: scale factor at which matter and radiation densities are equal), the growing solution is $\delta \propto 1 + \tfrac32 y$ (Mészáros, 1974): for $y\ll1$ the contrast is almost frozen, and it grows by only a factor $2.5$ up to equality; for $y \gg 1$ the matter result $\delta\propto a$ is recovered.

![Linear growth factor $D(a)$ against the scale factor, normalised to $D = a$ at early times. Solid line with disc: matter only at the critical density, $D = a$. Dashed line with square: flat universe with $\Omega_\text{m} = 0.315$ and a cosmological constant. Dotted line with triangle: the same matter density with no cosmological constant (open universe). Growth slows as soon as matter no longer dominates the expansion.](../../../figures/cosmology/large-scale-structure/linear-growth-factor.svg)

## Common mistakes and limits

- **Growth is not exponential.** Jeans' static result does not apply: the Hubble drag turns the exponential into the power law $\delta\propto a$. This slowness is why the initial amplitude matters so much.
- **Growing contrast, falling density.** While $\delta\propto a$ grows, the excess density $\bar\rho\,\delta \propto a^{-3}\cdot a = a^{-2}$ still decreases. A linear overdensity expands, only more slowly than its surroundings; it turns around and collapses only when $\delta$ approaches $1$.
- **Validity.** Linear theory fails when $|\delta|\sim1$; since $\delta\ge-1$ while overdensities are unbounded, the field then stops being symmetric about zero. Galaxies and clusters are nonlinear objects.
- **Newtonian limits.** The derivation holds for non-relativistic matter on scales well inside the horizon $c/H$. Larger scales and the perturbations of radiation need general relativity, where even the definition of $\delta$ depends on the choice of coordinates.
- **Normalisation.** Some authors set $D = 1$ today instead of $D = a$ at early times. Only ratios of $D$ have physical meaning.

## Connections

The background quantities $a$, $H$ and $\bar\rho$ come from the [cosmological principle](../homogeneous-universe/cosmological-principle.md); their full dynamics, including radiation and the cosmological constant, is the subject of the *Friedmann equations*. Two pages build directly on this one. The *matter power spectrum* measures the mean squared amplitude of the modes $\delta_{\vec k}$; because modes evolve independently, it scales as $D^2$ on large scales, and the stalled growth in the radiation era imprints a bend on it. *CMB anisotropies* are the oscillating, pressure-supported solutions of the same kind of equation for the fluid of photons and ordinary matter before the background radiation was released.
