---
id: relativity/solutions/schwarzschild-solution
title: Schwarzschild solution
summary: The vacuum spacetime outside a spherical non-rotating mass.
prerequisites: [relativity/foundations-of-general-relativity/einstein-field-equations, relativity/foundations-of-general-relativity/geodesics]
tags: [general-relativity, schwarzschild-metric, exact-solutions, schwarzschild-radius, geodesics]
aliases: [soluzione di Schwarzschild, metrica di Schwarzschild]
references:
  - title: "Semiclassical causal geodesics: Schwarzschild spacetime case"
    author: Aleksandra Pędrak, Andrzej Góźdź, Patryk Mach, Włodzimierz Piechocki
    url: https://arxiv.org/abs/2611.34358
    license: CC-BY-4.0
    note: "Metric in Schwarzschild coordinates, conserved energy and angular momentum, and radial equation of a geodesic (eqs. 1, 8 and 9)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Newton's theory needs one line to describe the gravity of a spherical body: outside it, the potential is $-GM/r$. What takes the place of that line in general relativity? The answer is a metric, that is, a rule which says how much time a clock records and how long a ruler must be at each distance from the mass. Karl Schwarzschild's paper with this metric was presented in January 1916, two months after Einstein's equations. Two things change with respect to flat spacetime. Clocks near the mass run slow compared with clocks far away, and circles around the mass are farther apart than their circumferences suggest. Almost every classic test of general relativity is a study of motion in this one geometry.

## The metric

We use coordinates $x^0 = ct$, $r$, $\theta$, $\varphi$ and the signature $(-,+,+,+)$ of the page on [curved spacetime](../foundations-of-general-relativity/curved-spacetime.md), so that $\dd s^2 = -c^2\dd\tau^2$ along the path of a clock, with $\tau$ its proper time. (With the opposite signature every sign of $\dd s^2$ flips, and the physics is unchanged.) Outside a spherical, non-rotating, uncharged body of mass $M$, in vacuum and with no cosmological constant,

$$
\dd s^2 = -\left(1-\frac{r_\text s}{r}\right)c^2\,\dd t^2+\frac{\dd r^2}{1-r_\text s/r}+r^2\left(\dd\theta^2+\sin^2\theta\,\dd\varphi^2\right),
\qquad r_\text s = \frac{2GM}{c^2} .
$$

The length $r_\text s$, in metres, is the **Schwarzschild radius**, $G$ is the gravitational constant and $c$ the speed of light. The formula holds only outside the matter. Inside a star the metric is different, because there the energy-momentum tensor is not zero.

## Derivation from the vacuum equations

**Form of the metric.** Spherical symmetry means that spacetime is made of spheres. We *define* $r$ by the area of each sphere, $4\pi r^2$. We also look for a static solution: nothing depends on $t$, and reversing $t$ changes nothing, so products such as $\dd t\,\dd r$ are absent. What is left is

$$
\dd s^2 = -A(r)\,c^2\dd t^2+B(r)\,\dd r^2+r^2\left(\dd\theta^2+\sin^2\theta\,\dd\varphi^2\right),
$$

with two unknown functions. Far from the mass spacetime must be flat, so $A\to1$ and $B\to1$ as $r\to\infty$.

**Connection.** A prime means $\dd/\dd r$. From the definition of the [Christoffel symbols](../foundations-of-general-relativity/christoffel-symbols.md), those that do not vanish are

$$
\Gamma^0_{0r} = \frac{A'}{2A},\quad \Gamma^r_{00} = \frac{A'}{2B},\quad \Gamma^r_{rr} = \frac{B'}{2B},\quad \Gamma^r_{\theta\theta} = -\frac rB,\quad \Gamma^r_{\varphi\varphi} = -\frac{r\sin^2\theta}{B},
$$

$$
\Gamma^\theta_{r\theta} = \Gamma^\varphi_{r\varphi} = \frac1r,\qquad \Gamma^\theta_{\varphi\varphi} = -\sin\theta\cos\theta,\qquad \Gamma^\varphi_{\theta\varphi} = \cot\theta,
$$

and those with the two lower indices exchanged. We shall need the sum $\Gamma^\lambda_{\lambda r} = \frac{A'}{2A}+\frac{B'}{2B}+\frac2r$.

**Curvature.** In vacuum the [field equations](../foundations-of-general-relativity/einstein-field-equations.md) reduce to $R_{\mu\nu} = 0$, where the [Ricci tensor](../foundations-of-general-relativity/ricci-tensor.md) is

$$
R_{\mu\nu} = \partial_\lambda\Gamma^\lambda_{\mu\nu}-\partial_\nu\Gamma^\lambda_{\lambda\mu}+\Gamma^\lambda_{\lambda\kappa}\Gamma^\kappa_{\mu\nu}-\Gamma^\lambda_{\nu\kappa}\Gamma^\kappa_{\lambda\mu} .
$$

For $\mu = \nu = 0$ the second term is zero, since nothing depends on $t$. In the last term the pairs $(\lambda,\kappa) = (0,r)$ and $(r,0)$ contribute equally:

$$
R_{00} = \left(\frac{A'}{2B}\right)'+\left(\frac{A'}{2A}+\frac{B'}{2B}+\frac2r\right)\frac{A'}{2B}-2\,\frac{A'}{2A}\,\frac{A'}{2B}
= \frac{A''}{2B}-\frac{A'B'}{4B^2}-\frac{A'^2}{4AB}+\frac{A'}{rB} .
$$

The same procedure gives

$$
R_{rr} = -\frac{A''}{2A}+\frac{A'B'}{4AB}+\frac{A'^2}{4A^2}+\frac{B'}{rB},\qquad
R_{\theta\theta} = 1-\frac1B+\frac{rB'}{2B^2}-\frac{rA'}{2AB},
$$

and $R_{\varphi\varphi} = R_{\theta\theta}\sin^2\theta$. All other components vanish.

**Solving.** Three terms cancel in the combination

$$
\frac{R_{00}}{A}+\frac{R_{rr}}{B} = \frac{1}{rB}\left(\frac{A'}{A}+\frac{B'}{B}\right) = 0 ,
$$

so $(AB)' = 0$. The product $AB$ is constant, and its value at infinity is $1$. Hence $B = 1/A$. Then $B'/B^2 = -A'$, and $R_{\theta\theta} = 0$ becomes

$$
1-A-rA' = 0\quad\Longrightarrow\quad (rA)' = 1\quad\Longrightarrow\quad A = 1+\frac Cr .
$$

The equation $R_{00} = 0$ is now $\frac{A}{2r}(rA)'' = 0$, which is satisfied. One constant $C$ remains.

**The constant is the mass.** Release a particle from rest. At that instant only $\dd x^0/\dd\tau = c/\sqrt A$ is different from zero, and the [geodesic equation](../foundations-of-general-relativity/geodesics.md) reads

$$
\frac{\dd^2r}{\dd\tau^2} = -\Gamma^r_{00}\left(\frac{\dd x^0}{\dd\tau}\right)^2 = -\frac{AA'}{2}\,\frac{c^2}{A} = -\frac{c^2A'}{2} = \frac{c^2C}{2r^2} .
$$

Far away this must be Newton's $-GM/r^2$, so $C = -2GM/c^2 = -r_\text s$. This completes the derivation.

We assumed a static metric. **Birkhoff's theorem** says that the assumption is not needed: any spherically symmetric vacuum region is described by this metric. A star that pulsates or collapses, while staying spherical, does not disturb the field outside it.

## What the coordinates mean

- **$t$** is the time shown by clocks at rest very far away. A clock at rest at $r$ records $\dd\tau = \sqrt{1-r_\text s/r}\,\dd t$, less than $\dd t$.
- **$r$** is a circumference divided by $2\pi$. It is not the distance from the centre. The distance measured with rulers at rest between two nearby spheres is $\dd\ell = \dd r/\sqrt{1-r_\text s/r}$, more than $\dd r$.

![Left: section of a curved surface that reproduces the geometry of a plane through the mass at fixed time. Each number is the length of the curve between two neighbouring dots, that is, the measured distance between circles whose values of r differ by one Schwarzschild radius. It tends to 1 far away. The height has no physical meaning. Right: rate of a clock at rest (solid) and stretch of radial distances (dashed) against r; both tend to 1 far away](../../../figures/relativity/solutions/schwarzschild-space-and-clocks.svg)

At $r = r_\text s$ one coefficient vanishes and another diverges. For ordinary bodies this is no concern, since $r_\text s$ lies deep inside the matter, where the formula does not apply. When all the mass is inside $r_\text s$ the question is serious. A scalar built from the [Riemann tensor](../foundations-of-general-relativity/riemann-curvature-tensor.md), the same in all coordinates, helps:

$$
R_{\alpha\beta\gamma\delta}R^{\alpha\beta\gamma\delta} = \frac{12\,r_\text s^2}{r^6} .
$$

It is finite at $r_\text s$ and infinite at $r = 0$. The first is a failure of the coordinates, the second a true singularity. The page on *event horizons* takes this up.

## Free motion: two constants and one equation

By symmetry an orbit stays in a plane, which we take as $\theta = \pi/2$. The metric does not depend on $t$ or $\varphi$, so along a geodesic two quantities, per unit mass, are constant:

$$
\mathcal E = c^2\left(1-\frac{r_\text s}r\right)\frac{\dd t}{\dd\tau},\qquad L = r^2\,\frac{\dd\varphi}{\dd\tau} .
$$

$\mathcal E$, in $\mathrm{J/kg}$, is the energy including rest energy; $L$, in $\mathrm{m^2/s}$, is the angular momentum. Divide $-\dd s^2 = c^2\dd\tau^2$ by $\dd\tau^2$, insert both, and multiply by $1-r_\text s/r$:

$$
\left(\frac{\dd r}{\dd\tau}\right)^2 = \frac{\mathcal E^2}{c^2}-\left(1-\frac{r_\text s}{r}\right)\left(c^2+\frac{L^2}{r^2}\right).
$$

For light $\dd s = 0$. The proper time is replaced by a parameter $\lambda$ along the ray, and the term $c^2$ in the last bracket is absent. Multiplied out, the last term contains $-r_\text sL^2/r^3$, which the Newtonian [effective potential](../../mechanics/gravitation-and-central-forces/effective-potential.md) lacks. It makes orbits precess.

## Worked examples

**How large is the effect?** For the Sun, $GM = 1.327\times10^{20}\unit{m^3/s^2}$ gives $r_\text s = 2.95\unit{km}$, against a radius of $6.957\times10^5\unit{km}$. At the surface $r_\text s/r = 4.2\times10^{-6}$. For the Earth $r_\text s = 8.9\unit{mm}$ and the ratio is $1.4\times10^{-9}$. For a neutron star of $1.4$ solar masses and radius $12\unit{km}$, $r_\text s = 4.13\unit{km}$ and the ratio is $0.34$: a clock on its surface runs at $\sqrt{1-0.345} = 0.81$ of the distant rate.

**Distance between two spheres.** Take a black hole of ten solar masses, $r_\text s = 29.5\unit{km}$, and two spheres at $r = 2r_\text s$ and $3r_\text s$. Integrating $\dd\ell$ with $x = r/r_\text s$,

$$
\ell = r_\text s\int_2^3\frac{\dd x}{\sqrt{1-1/x}} = r_\text s\left[\sqrt{x(x-1)}+\ln\left(\sqrt x+\sqrt{x-1}\right)\right]_2^3 = 1.30\,r_\text s = 38.4\unit{km}.
$$

Euclid, given the two circumferences, would have said $29.5\unit{km}$.

## Checks

- **Dimensions.** $GM/c^2$ is $\mathrm{(m^3/s^2)/(m^2/s^2)} = \mathrm m$, so $r_\text s/r$ is a pure number.
- **No mass, or great distance.** With $M\to0$ or $r\to\infty$ the metric becomes that of flat spacetime in spherical coordinates.
- **Weak field.** With the Newtonian potential $\Phi = -GM/r$, the time coefficient is $-(1+2\Phi/c^2)$ exactly.

## Common mistakes

- **Reading $r$ as a distance** or $t$ as the time of a local clock. Both must be converted with the metric.
- **Using the formula inside a body.** The Earth has no horizon $9\unit{mm}$ from its centre.
- **Taking $\dd r/\dd t$ for a measured speed.** Light moving radially has $\dd r/\dd t = \pm c\,(1-r_\text s/r)$, yet every local observer measures $c$.
- **Forgetting the assumptions.** Rotation, charge, nearby masses and a cosmological constant all change the metric. For the Sun, which turns slowly, the corrections are very small.

## Connections

The solution uses the [Einstein field equations](../foundations-of-general-relativity/einstein-field-equations.md) and [geodesics](../foundations-of-general-relativity/geodesics.md). The first coefficient alone gives the *gravitational redshift*. The radial equation gives *perihelion precession*, the *deflection of light* and the *Shapiro delay*. Followed down to $r_\text s$, the metric leads to *event horizons and black holes*, and with rotation or charge it becomes the *Kerr* or *Reissner-Nordstrom* solution.
