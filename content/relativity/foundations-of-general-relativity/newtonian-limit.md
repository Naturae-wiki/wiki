---
id: relativity/foundations-of-general-relativity/newtonian-limit
title: Newtonian limit
summary: Recovering Newtonian gravity and the Poisson equation from general relativity for weak fields and slow motion.
prerequisites: [relativity/foundations-of-general-relativity/einstein-field-equations, relativity/foundations-of-general-relativity/geodesics]
tags: [general-relativity, newtonian-limit, weak-field, poisson-equation, gravitational-potential]
aliases: [limite newtoniano, limite di campo debole]
references:
  - title: "Twenty-Three Lectures on General Relativity"
    author: "William H. Kinney"
    url: "https://arxiv.org/abs/2612.06502"
    license: "CC-BY-SA-4.0"
    note: "Sections 11.1-11.3: weak static metric with both potentials, Poisson equation from R00, geodesic equation reduced to Newton (c = 1)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Newton's theory of gravity guides spacecraft and predicts eclipses. A theory that replaces it must give the same answers wherever Newton's has been tested and found good. General relativity looks completely different: there is no force, and the unknown is a set of ten functions instead of one potential. The **Newtonian limit** shows how one theory hides inside the other. When gravity is weak and bodies move slowly, nine of the ten functions hardly matter for their motion, the tenth is the Newtonian potential in disguise, and the geodesic and field equations turn into the two laws of Newton's theory.

The surprise is where the potential sits. Ordinary gravity, the kind that makes apples fall, is almost entirely a distortion of *time*.

## The assumptions

We use the signature $(-,+,+,+)$, $x^0 = ct$, and Latin indices $i, j, k = 1, 2, 3$ for space. The limit requires four conditions.

1. **Weak field.** There are coordinates in which $g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}$ with $|h_{\mu\nu}|\ll1$. We keep only first order in $h$.
2. **Slow bodies.** Speeds satisfy $v\ll c$, for the test bodies and for the sources.
3. **Static field.** Time derivatives of $h_{\mu\nu}$ are neglected. If the sources move slowly this is a good approximation close to them, since $\partial_0 h$ is smaller than $\partial_ih$ by a factor of order $v/c$.
4. **Small stresses.** Inside the sources $p\ll\rho c^2$, with $\rho$ the mass density and $p$ the pressure.

We also take $\Lambda = 0$.

## The equation of motion

A freely falling body obeys the [geodesic equation](geodesics.md)

$$
\frac{\dd^2x^i}{\dd\tau^2} + \Gamma^i_{\mu\nu}\frac{\dd x^\mu}{\dd\tau}\frac{\dd x^\nu}{\dd\tau} = 0 .
$$

For slow motion $\dd x^0/\dd\tau\approx c$ while $\dd x^j/\dd\tau\approx v^j$. The terms with one or two space components of the velocity are therefore smaller than the term with $\mu = \nu = 0$ by factors $v/c$ and $v^2/c^2$, and

$$
\frac{\dd^2x^i}{\dd\tau^2}\approx-\Gamma^i_{00}\,c^2 .
$$

The [Christoffel symbol](christoffel-symbols.md) is $\Gamma^i_{00} = \frac12g^{i\sigma}(2\partial_0g_{\sigma0} - \partial_\sigma g_{00})$. The time derivative drops out by assumption 3. At first order $g^{i\sigma}$ may be replaced by $\eta^{i\sigma}$, since it multiplies a quantity already of first order:

$$
\Gamma^i_{00} = -\tfrac12\,\partial_ih_{00} .
$$

To the same accuracy $\dd\tau$ may be replaced by $\dd t$. The result is

$$
\frac{\dd^2x^i}{\dd t^2} = \frac{c^2}2\,\frac{\partial h_{00}}{\partial x^i} .
$$

Newton's law is $\ddot x^i = -\partial\Phi/\partial x^i$, with $\Phi$ the [gravitational potential](../../mechanics/gravitation-and-central-forces/gravitational-potential.md) in $\mathrm{m^2/s^2}$. The two agree if $\frac12c^2h_{00} = -\Phi + \text{constant}$. Far from all masses both $h_{00}$ and $\Phi$ vanish, so the constant is zero and

$$
h_{00} = -\frac{2\Phi}{c^2},\qquad g_{00} = -\left(1 + \frac{2\Phi}{c^2}\right).
$$

The mass of the falling body never appeared. That all bodies fall alike is built into the geometry. The same $g_{00}$ was found from the redshift of light on the page on [curved spacetime](curved-spacetime.md).

## The field equation

Use the [field equations](einstein-field-equations.md) in the form $R_{\mu\nu} = \frac{8\pi G}{c^4}\left(T_{\mu\nu} - \frac12Tg_{\mu\nu}\right)$. For slow matter with small stresses the only large component is $T_{00} = \rho c^2$, and $T = -\rho c^2$. The $00$ component is

$$
R_{00} = \frac{8\pi G}{c^4}\left(\rho c^2 - \tfrac12\rho c^2\right) = \frac{4\pi G\rho}{c^2} .
$$

On the left, in the [Ricci tensor](ricci-tensor.md) the terms $\Gamma\Gamma$ are of second order and time derivatives vanish, so

$$
R_{00} = \partial_i\Gamma^i_{00} = -\tfrac12\nabla^2h_{00} = \frac{\nabla^2\Phi}{c^2} .
$$

Equating the two,

$$
\nabla^2\Phi = 4\pi G\rho ,
$$

which is **Poisson's equation**, equivalent to Newton's inverse-square law with $\Phi\to0$ at infinity (see [Gauss's law for gravity](../../mechanics/gravitation-and-central-forces/gausss-law-for-gravity.md)). There is some circularity to admit: the constant $8\pi G/c^4$ was chosen to make this work. What is not put in by hand is the structure, a linear second-order equation with the mass density as its only source.

## The rest of the metric

Slow bodies do not notice $h_{ij}$, but light does. The field equations determine it. Try

$$
g_{ij} = \left(1 - \frac{2\Psi}{c^2}\right)\delta_{ij},\qquad g_{0i} = 0,
$$

with an unknown static function $\Psi$. To first order the symbols needed are

$$
\Gamma^k_{ij} = \frac1{c^2}\left(\delta_{ij}\partial_k\Psi - \delta_{ki}\partial_j\Psi - \delta_{kj}\partial_i\Psi\right),\qquad \Gamma^0_{0i} = \frac{\partial_i\Phi}{c^2} ,
$$

and the sum over $k$ gives $\Gamma^k_{ki} = -3\,\partial_i\Psi/c^2$. Without the products $\Gamma\Gamma$, $R_{ij} = \partial_k\Gamma^k_{ij} - \partial_j\left(\Gamma^0_{0i} + \Gamma^k_{ki}\right)$. The first term is $(\delta_{ij}\nabla^2\Psi - 2\,\partial_i\partial_j\Psi)/c^2$, so

$$
R_{ij} = \frac1{c^2}\left[\delta_{ij}\nabla^2\Psi + \partial_i\partial_j(\Psi - \Phi)\right].
$$

The right side of the field equations is $\frac{8\pi G}{c^4}\cdot\frac12\rho c^2\,\delta_{ij} = \frac{4\pi G\rho}{c^2}\,\delta_{ij}$. Both sides agree if $\Psi = \Phi$, by Poisson's equation. The metric of a weak static field is

$$
\dd s^2 = -\left(1 + \frac{2\Phi}{c^2}\right)c^2\dd t^2 + \left(1 - \frac{2\Phi}{c^2}\right)\left(\dd x^2 + \dd y^2 + \dd z^2\right).
$$

For light, $\dd s^2 = 0$ gives a coordinate speed $c\,(1 + 2\Phi/c^2)$. Half of the change comes from the time part and half from the space part. This is why light passing the Sun is deflected twice as much as the equivalence principle alone suggests.

## Worked example: the Earth

Model the Earth as a uniform sphere with $M = 5.97\times10^{24}\unit{kg}$ and $R = 6.371\times10^6\unit{m}$. At the surface

$$
h_{00} = \frac{2GM}{Rc^2} = 1.39\times10^{-9} .
$$

The metric differs from flat by about one part in a billion. The acceleration depends on the slope: $\partial_rh_{00} = -2GM/(R^2c^2) = -2.1844\times10^{-16}\unit{m^{-1}}$, and

$$
\frac{c^2}2\,\partial_rh_{00} = -\tfrac12\times(2.998\times10^8)^2\times2.1844\times10^{-16} = -9.82\unit{m/s^2} .
$$

The factor $c^2\approx9\times10^{16}\unit{m^2/s^2}$ makes everyday weight out of a tiny distortion. Between the ground and a point $1\unit{km}$ higher $h_{00}$ changes by only $2.2\times10^{-13}$.

![A uniform sphere with the Earth's mass and radius. Left: the metric perturbation is largest at the centre, of order one part in a billion, and falls off as 1/r outside. Right: the acceleration of free fall obtained from its slope; it is zero at the centre, where the curve on the left is flat, largest at the surface, and falls as the inverse square outside](../../../figures/relativity/foundations-of-general-relativity/metric-well-uniform-earth.svg)

## How good is the limit?

The neglected terms are of relative order $|\Phi|/c^2$ and $v^2/c^2$. For bodies held in orbit by gravity the two are comparable, since $v^2 = GM/r$ on a circular orbit.

| Situation | $GM/(rc^2)$ |
|---|---|
| Surface of the Earth | $7.0\times10^{-10}$ |
| Earth's orbit around the Sun | $9.9\times10^{-9}$ |
| Mercury's orbit (mean radius) | $2.6\times10^{-8}$ |
| Surface of the Sun | $2.1\times10^{-6}$ |
| Neutron star, $1.4$ solar masses, $12\unit{km}$ | $0.17$ |

Small effects can still be seen when they accumulate, as in the slow turning of Mercury's orbit, or when clocks are precise enough. A clock on a satellite at $26\,600\unit{km}$ from the Earth's centre gains about $46\unit{\mu s}$ a day on one on the ground because of the potential, and loses about $7\unit{\mu s}$ because of its speed. Near a neutron star the limit fails.

## Checks

- **Dimensions.** $c^2\,\partial_ih_{00}$ is $\mathrm{(m^2/s^2)\,m^{-1}} = \mathrm{m/s^2}$, an acceleration.
- **No mass.** $\rho = 0$ everywhere, with $\Phi\to0$ at infinity, gives $\Phi = 0$ and flat spacetime.
- **Limit $c\to\infty$.** At fixed $\Phi$ the metric becomes flat, but $c^2h_{00}$, and with it the acceleration, stays finite. Newton's theory is the limit of infinite signal speed.

## Common mistakes

- **"Space is curved like a rubber sheet, and that is why things fall."** For slow bodies the space part $h_{ij}$ contributes only terms of order $v^2/c^2$. Falling comes from $g_{00}$.
- **Applying the limit to light.** Light is not slow. Both $h_{00}$ and $h_{ij}$ act on it equally.
- **Expecting action at a distance to survive.** Poisson's equation has no time derivative, so changes in $\rho$ act at once everywhere. This is a product of assumption 3. The full equations propagate changes at speed $c$.
- **Thinking weak field means weak acceleration.** The condition is $|\Phi|\ll c^2$, not a small $g$.

## Connections

The page joins the [geodesic equation](geodesics.md) and the [field equations](einstein-field-equations.md) to Newton's [universal gravitation](../../mechanics/gravitation-and-central-forces/universal-gravitation.md). Keeping the time derivatives, for the same small $h_{\mu\nu}$, leads to *linearized gravity* and gravitational waves. The *Schwarzschild solution* gives the exact field of a spherical mass, whose constant is identified by comparison with this limit, and *perihelion precession* and the *deflection of light* are the first corrections and tests.
