---
id: planetary-science/planetary-interiors/hydrostatic-shape-of-rotating-planets
title: Hydrostatic shape and oblateness of rotating planets
summary: Why large bodies are pulled into spheres, how rotation flattens them into oblate spheroids, and how the amount of flattening depends on how strongly the mass is concentrated towards the centre.
prerequisites: [fluid-dynamics/fluid-statics/hydrostatic-pressure]
tags: [planetary-science, planetary-interiors, geodesy, rotation]
aliases: [schiacciamento polare, figura di equilibrio dei pianeti, rigonfiamento equatoriale]
references:
  - title: "Theory of Figures to the 7th order and the interiors of Jupiter and Saturn"
    author: Nettelmann, Movshovitz, Ni, Fortney, Galanti, Kaspi et al.
    url: https://arxiv.org/abs/2110.15452
    license: CC-BY-4.0
    note: Checked the definition of the rotational parameter, Jupiter's value 0.0892, its GM and equatorial radius 71492 km, and that shape and gravity are solved together.
  - title: "The Global Perspective (Astronomy 2e)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59825/index.cnxml
    license: CC-BY-4.0
    note: Took Earth's equatorial radius 6378 km, rotation period 23 h 56 min 4 s and mass.
  - title: "EOS 314 Physical Oceanography, chapter on the Coriolis force"
    author: Klymak
    url: https://github.com/jklymak/Eos314Text/blob/main/Chap10Coriolis.tex
    license: CC-BY-4.0
    note: Checked that Earth's equatorial radius exceeds the polar radius by about 22 km because of its spin, and the tilt between gravity and the surface normal.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Small asteroids look like potatoes, but bodies more than about 300 kilometres in radius are round, and irregular shapes become rare well below that. The reason is that gravity grows with size faster than the strength of rock or ice does. In a large enough body the weight of the overlying material crushes any bump, and the body behaves over long times like a fluid, settling into the shape in which its surface is everywhere at the same gravitational potential. For a body at rest that shape is a sphere. A spinning body adds the centrifugal effect, which is strongest at the equator, so the equilibrium surface bulges there and flattens at the poles. How much it flattens depends not only on the spin but on how the mass is distributed inside, which is why the shape of a planet is a window on its interior.

## When gravity wins over strength

Consider a uniform sphere of density $\rho$ and radius $R$. Inside it, at radius $r$, the gravitational acceleration comes only from the mass inside $r$, $g(r) = G\,\tfrac43\pi r^3\rho/r^2 = \tfrac43\pi G\rho\,r$. [Hydrostatic balance](../../fluid-dynamics/fluid-statics/hydrostatic-pressure.md) gives $\dd p/\dd r = -\rho\,g(r)$, and integrating from the centre, where $p = p_c$, to the surface, where $p = 0$,

$$
p_c = \int_0^R \rho\,\tfrac43\pi G\rho\,r\,\dd r = \frac{2\pi}{3}G\rho^2R^2 .
$$

The central pressure grows as the square of the radius. A body keeps an irregular shape only if its material can support stresses of order $p_c$ without flowing. Setting $p_c$ equal to a strength $\sigma$ gives a critical radius

$$
R_\text{crit} = \sqrt{\frac{3\sigma}{2\pi G\rho^2}} .
$$

With illustrative values, $\sigma = 10^8\unit{Pa}$ for rock with $\rho = 3000\unit{kg/m^3}$, and $\sigma = 10^7\unit{Pa}$ for ice with $\rho = 1000\unit{kg/m^3}$, both give $R_\text{crit}$ near $270$ to $280\unit{km}$. The estimate is rough: real strength depends on temperature, and slow creep over billions of years lets a warm interior relax at much lower stresses. Still, it explains why the transition from lumpy to round happens at radii of a few hundred kilometres and not at metres or at thousands of kilometres.

## The equilibrium surface of a spinning body

In a frame rotating with the planet at angular velocity $\omega$, a fluid parcel feels gravity plus a centrifugal acceleration $\omega^2 s$ directed away from the axis, where $s = r\sin\theta$ is the distance from the axis and $\theta$ the colatitude. Both derive from a potential, the total being

$$
U(r,\theta) = V(r,\theta) - \tfrac12\omega^2 r^2\sin^2\theta ,
$$

with $V$ the gravitational potential. A fluid at rest in the rotating frame has a surface on which $U$ is constant, because any slope of $U$ along the surface would drive flow along it. The result is an oblate spheroid with equatorial radius $a$, polar radius $c$ and flattening

$$
f = \frac{a - c}{a} .
$$

The strength of rotation is measured by the dimensionless rotational parameter, the ratio of centrifugal to gravitational acceleration at the equator,

$$
m = \frac{\omega^2 a^3}{GM} .
$$

## Two limiting interiors

To first order in small $f$ and $m$, the gravitational potential outside an oblate body can be written as the point-mass term plus a quadrupole correction,

$$
V = -\frac{GM}{r}\left[1 - J_2\left(\frac{a}{r}\right)^2 P_2(\cos\theta)\right],\qquad P_2(x) = \tfrac12(3x^2 - 1),
$$

where the dimensionless $J_2$ measures the excess of mass in the equatorial bulge. Requiring $U$ to be the same at the equator ($r = a$, $P_2 = -\tfrac12$) and at the pole ($r = c = a(1-f)$, $P_2 = 1$):

$$
-\frac{GM}{a}\left(1 + \tfrac12 J_2\right) - \tfrac12\omega^2a^2 = -\frac{GM}{a}(1 + f)(1 - J_2),
$$

using $1/(1-f) \approx 1 + f$. Dividing by $-GM/a$ and keeping first-order terms gives $1 + \tfrac12 J_2 + \tfrac12 m = 1 + f - J_2$, that is,

$$
f = \tfrac32 J_2 + \tfrac12 m .
$$

This is Clairaut's relation between shape, gravity field and spin. It still contains $J_2$, which depends on the interior, so two extreme cases bracket the answer.

**All mass at the centre.** A tiny dense core under a massless envelope has no bulge of mass, so $J_2 = 0$ and $f = m/2$.

**Uniform density.** For a homogeneous spheroid the principal moments of inertia are $C = \tfrac25Ma^2$ about the spin axis and $A = \tfrac15M(a^2 + c^2)$ about an equatorial axis, and $J_2 = (C - A)/(Ma^2) = (a^2 - c^2)/(5a^2) \approx \tfrac25 f$. Substituting, $f = \tfrac35 f + \tfrac12 m$, so $f = \tfrac54 m$, the small-spin limit of the Maclaurin spheroid.

A real planet, denser at the centre than at the surface, lies between $m/2$ and $5m/4$; the closer it is to the lower line, the more centrally condensed it is.

![Flattening against the rotational parameter on logarithmic axes, with the uniform-density line f = 5m/4 solid and the point-mass line f = m/2 dashed. Earth, placed at its computed rotational parameter with its measured flattening, falls between the two lines, showing that it is denser towards the centre.](../../../figures/planetary-science/planetary-interiors/flattening-vs-rotation.svg)

## Worked example: Earth

Earth's sidereal rotation period is $23\unit{h}\,56\unit{min}\,4\unit{s} = 86\,164\unit{s}$, so $\omega = 2\pi/86\,164 = 7.292\times10^{-5}\unit{rad/s}$. With $a = 6.378\times10^{6}\unit{m}$, $M = 5.98\times10^{24}\unit{kg}$ and $G = 6.674\times10^{-11}\unit{m^3\,kg^{-1}\,s^{-2}}$,

$$
m = \frac{(7.292\times10^{-5})^2\,(6.378\times10^{6})^3}{6.674\times10^{-11}\times5.98\times10^{24}} = \frac{1.379\times10^{12}}{3.991\times10^{14}} = 3.46\times10^{-3}.
$$

A uniform Earth would have $f = \tfrac54 m = 4.32\times10^{-3}$, about $1/231$, so that $a - c = 27.6\unit{km}$. All mass at the centre would give $f = 1.73\times10^{-3}$, or $1/579$. The real equatorial radius exceeds the polar radius by about $22\unit{km}$, so $f \approx 22/6378 = 3.4\times10^{-3}$, roughly $1/290$: between the two limits and closer to the uniform one. Earth has a dense iron core, but a large fraction of its mass is in the mantle.

For Jupiter, the rotational parameter is $m = 0.0892$, and the two limits give $0.045$ and $0.11$, a range wide enough to be clearly visible in telescope images of the planet's disc; where its measured flattening falls in that range constrains how much heavy material sits deep inside. At such large $m$ the first-order formulas lose accuracy, which is why modern work on the giants solves for shape and gravity together to high order.

## Checks and limits

With $\omega \to 0$, $m \to 0$ and both limits give $f \to 0$: a non-rotating fluid body is a sphere, as the first section requires. Every quantity in $f = \tfrac32J_2 + \tfrac12m$ is dimensionless, and $m$ is a ratio of accelerations, $\omega^2a$ over $GM/a^2$. The linear theory assumes $m \ll 1$; as $m$ grows the uniform body follows the Maclaurin sequence, which stops being stable for fast enough spin, and a body spinning near $m = 1$ would shed material at its equator.

## Common misconceptions

Flattening is not caused by the centrifugal effect alone pushing the equator out by a fixed amount: the bulge's own gravity contributes, which is why a uniform body flattens more, $5m/4$, than a centrally condensed one, $m/2$. It is also wrong to think that only fluid planets flatten. Earth is solid, but its mantle creeps over geological times, so its shape is close to the hydrostatic one; small departures record mantle convection and the slow rebound from ice-age loads. Finally, being round is not the same as being in hydrostatic equilibrium: a body whose outer layers cooled and stiffened while it spun faster, or was more strongly tidally stretched, can keep a fossil bulge that no longer matches its present spin, so its flattening cannot be read with the formulas above.

## Where this leads

The page builds on [hydrostatic pressure](../../fluid-dynamics/fluid-statics/hydrostatic-pressure.md), and the tidal analogue of the same balance appears in [tidal deformation and Love numbers](../magnetospheres-and-tides/tidal-deformation-and-love-numbers.md). Clairaut's relation links the shape to the quadrupole of the gravity field, developed on *planetary gravity fields and the J2 coefficient*, and the position between the two limits leads to the *moment of inertia factor*, the standard measure of central condensation.
