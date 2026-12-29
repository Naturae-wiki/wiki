---
id: planetary-science/magnetospheres-and-tides/tidal-deformation-and-love-numbers
title: Tidal deformation and Love numbers
summary: How tidal forces stretch planets and moons, how the dimensionless Love numbers measure the size of that response, and why they reveal whether a body is rigid, fluid or hides an ocean beneath its surface.
prerequisites: [mechanics/gravitation-and-central-forces/tides]
tags: [planetary-science, tides, geophysics, interiors]
aliases: [numeri di Love, deformazione mareale]
references:
  - title: "The Nearest Planets: An Overview"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59845/index.cnxml
    license: CC-BY-4.0
    note: Took the Earth's diameter, 12,756 km, and mean density, 5.5 g/cm3, for the worked example.
  - title: "Saturn's Interior After the Cassini Grand Finale"
    author: Fortney, Militzer et al.
    url: https://arxiv.org/abs/2304.09215
    license: CC-BY-4.0
    note: Checked that Love numbers measure a planet's tidal response and Saturn's k2 of 0.382 from Cassini tracking and astrometry.
  - title: "Love number"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Love_number
    license: CC-BY-SA-4.0
    note: Checked fluid k2 = 3/2, h2 = 5/2, rigid zero, Earth k2 about 0.3 and h2 about 0.6, Love 1909, Shida's l, spacecraft measurement of k and h, Europa ocean contrast.
  - title: "Tidal Evolution of Asteroidal Binaries. Ruled by Viscosity. Ignorant of Rigidity"
    author: Efroimsky
    url: https://arxiv.org/abs/1506.09157
    license: CC0-1.0
    note: Checked the static Love number of a uniform elastic sphere, k2 = (3/2)/(1 + 19 mu/(2 g rho R)), its equation 1.
  - title: "Earth tide"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Earth_tide
    license: CC-BY-SA-4.0
    note: Checked that the solid Earth's semidiurnal tide has vertical amplitudes of tens of centimetres (M2 about 38 cm) and matters for GPS geodesy and gravimetry.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A tide does not only raise the oceans. It stretches the whole solid body of a planet or moon along the line to the body that causes it. How much the body stretches depends on what it is made of: a ball of liquid yields completely, a ball of steel hardly at all. Love numbers, named after the mathematician A. E. H. Love, are the dimensionless numbers that say how far a body falls between those extremes. They can be measured from outside, by tracking the gravity field of a moon from a passing spacecraft or by watching the ground rise and fall, so they are one of the few ways to see into a planet without drilling. A large Love number on an icy moon is the signature of a liquid ocean that lets the shell above it move freely.

## The tidal potential and the response

On the [tides](../../mechanics/gravitation-and-central-forces/tides.md) page the tidal acceleration came from subtracting the common acceleration of a body's centre. The same result can be written as a potential. Take a body of radius $R$, mass $m$ and surface gravity $g = Gm/R^2$, and a perturber of mass $M$ at distance $d \gg R$. Expanding the perturber's potential about the body's centre and dropping the constant and the uniform part, the leading tidal potential at a point at distance $r$ from the centre, at angle $\psi$ from the line to the perturber, is

$$
W_2(r,\psi) = \frac{GMr^2}{d^3}\,P_2(\cos\psi), \qquad P_2(x) = \tfrac12\left(3x^2 - 1\right).
$$

Here $W_2$ has units of $\mathrm{J/kg}$, and the sign convention is that the tidal acceleration is $+\nabla W_2$. Taking the radial derivative at $\psi = 0$ gives $2GMr/d^3$, the stretching acceleration found on the tides page, as it should.

The body responds in two ways, both proportional to $W_2$ because the response is linear for small deformations. Its surface moves outward by a height

$$
\zeta = h_2\,\frac{W_2(R,\psi)}{g},
$$

and the redistributed mass adds its own potential, which at the surface is

$$
\Phi_\text{induced} = k_2\,W_2(R,\psi).
$$

The numbers $h_2$ and $k_2$ are the **Love numbers** of degree 2. A third, $l_2$ (the Shida number), describes horizontal displacement and is not needed here. The ratio $W_2/g$ is the height of the *equilibrium tide*, the bulge that a weightless film of liquid on a rigid ball would form, so $h_2$ compares the real bulge of the body with that reference.

## The fluid limit: deriving $h_2 = 5/2$ and $k_2 = 3/2$

For a body of uniform density $\rho$ that behaves as a fluid, both numbers can be found by hand.

First, the induced potential. The bulge is a thin layer of surface mass density $\sigma = \rho\zeta$ with the angular shape $P_2(\cos\psi)$. A layer $\sigma_2 P_2$ on a sphere of radius $R$ produces at the surface the potential $\tfrac{4\pi G R}{5}\sigma_2 P_2$, a standard result of expanding the layer's potential in Legendre polynomials (the factor $1/(2\ell+1)$ with $\ell = 2$). With $\sigma_2 = \rho\zeta_2$ and the mean density of a uniform body $\bar\rho = \rho = 3g/(4\pi G R)$,

$$
\Phi_\text{induced} = \frac{4\pi G R \rho}{5}\,\zeta = \frac35\,g\,\zeta = \frac35\,h_2\,W_2 .
$$

So $k_2 = \tfrac35 h_2$ for a uniform body.

Second, the shape. A fluid in equilibrium has its surface on an equipotential of the total potential, which includes the body's own gravity, the tide and the induced term. Lifting the surface by $\zeta$ raises its own gravitational potential by $g\zeta$; for the surface to stay equipotential this must equal the extra potential, $W_2 + \Phi_\text{induced}$:

$$
g\zeta = W_2\,(1 + k_2) \quad\Longrightarrow\quad h_2 = 1 + k_2 .
$$

Solving $h_2 = 1 + \tfrac35 h_2$ gives $h_2 = 5/2$ and $k_2 = 3/2$. The bulge is two and a half times the equilibrium tide, because the bulge's own gravity pulls more material into it.

## A solid body resists

A solid has a shear modulus (rigidity) $\mu$, in pascals, which resists the deformation. For a uniform, incompressible elastic sphere the classical solution of the elasticity equations gives

$$
k_2 = \frac{3/2}{1 + \tilde\mu}, \qquad h_2 = \frac{5/2}{1 + \tilde\mu}, \qquad \tilde\mu = \frac{19\,\mu}{2\,\rho g R}.
$$

The *effective rigidity* $\tilde\mu$ compares the elastic stiffness with the gravitational stress $\rho g R$ that self-gravity can exert across the body. We quote the factor 19/2 for $k_2$ rather than derive it; the derivation solves the equations of elasticity inside the sphere. The formula for $h_2$ then follows from $k_2 = \tfrac35 h_2$, which was derived above without using fluidity and so holds for any uniform incompressible body, whose only redistributed mass is the surface bulge. The structure is what matters. For $\mu \to 0$ the fluid values return, and for $\mu \to \infty$ both numbers vanish: a perfectly rigid body does not deform. The ratio $k_2/h_2 = 3/5$ is the same in both limits, because it comes only from the shape of the bulge and the uniform density.

![The Love numbers h2, solid line, and k2, dashed line, of a uniform incompressible elastic sphere, plotted against its effective rigidity on a logarithmic scale. At small rigidity they approach the fluid values 2.5 and 1.5; at large rigidity both fall towards zero. The two dots mark the Earth-like example worked on this page.](../../../figures/planetary-science/magnetospheres-and-tides/love-numbers-rigidity.svg)

## Worked example: an Earth-like ball of rock

Take the Earth's diameter of $12\,756\unit{km}$, so $R = 6.378\times10^6\unit{m}$, a mean density of $\rho = 5500\unit{kg/m^3}$, $g = 9.81\unit{m/s^2}$, and a rigidity of $\mu = 1\times10^{11}\unit{Pa}$, a value of the right order for rock deep in a planet and assumed here for illustration.

```python
R, rho, g, mu = 6.378e6, 5500.0, 9.81, 1e11
mt = 19 * mu / (2 * rho * g * R)
k2, h2 = 1.5 / (1 + mt), 2.5 / (1 + mt)
G, M, d = 6.674e-11, 7.35e22, 3.84e8        # the Moon as perturber
W = G * M * R**2 / d**3                      # tidal potential amplitude, J/kg
print(f"mu~ = {mt:.2f}, k2 = {k2:.2f}, h2 = {h2:.2f}")
print(f"equilibrium tide {W/g:.3f} m, body tide {h2*W/g:.3f} m")
```

```output
mu~ = 2.76, k2 = 0.40, h2 = 0.66
equilibrium tide 0.359 m, body tide 0.239 m
```

By hand: $\rho g R = 5500 \times 9.81 \times 6.378\times10^6 = 3.44\times10^{11}\unit{Pa}$, so $\tilde\mu = 9.5\times10^{11}/3.44\times10^{11} = 2.76$, and $k_2 = 1.5/3.76 = 0.40$. With the Moon's mass $7.35\times10^{22}\unit{kg}$ at $3.84\times10^8\unit{m}$ (values assumed for illustration), the amplitude of $W_2/g$ is $0.36\unit{m}$; the ground under the sub-lunar point rises by $h_2$ times that, about $24\unit{cm}$ at the peak of $P_2$. The solid Earth really does rise and fall by tens of centimetres twice a day, unnoticed because everything around us moves with it. The measured values for the Earth are about $k_2 \approx 0.3$ and $h_2 \approx 0.6$, close to this estimate. The real Earth is not uniform: its dense core and fluid outer core change the numbers, which is exactly why measured Love numbers carry information about the interior.

## How Love numbers are measured

The surface displacement $h_2$ is measured on Earth with precise satellite positioning and gravimeters that record the daily rise and fall of the ground. Elsewhere, $k_2$ is the more accessible number, because it changes the body's external gravity field. A spacecraft flying past a moon several times, at different points of the moon's eccentric orbit, feels a gravity field that changes as the tide changes. Tracking the Doppler shift of its radio signal measures that change, and so $k_2$. Altimetry from orbit can measure $h_2$ by mapping the surface rising and falling.

The diagnostic power lies in the contrast. A moon of ice and rock that is solid throughout has a small $k_2$: its gravity is weak, so $\rho g R$ is small compared with the rigidity of ice and rock, and $\tilde\mu$ is large. If a global ocean separates a thin ice shell from the interior, the shell floats on the liquid and follows the tide almost like a fluid, and $k_2$ becomes many times larger. A measured $k_2$ well above what a solid model allows is therefore strong evidence of an ocean.

## Checks and limiting cases

Units: $W_2$ is in $\mathrm{J/kg} = \mathrm{m^2/s^2}$, so $W_2/g$ is a length and $h_2$ is a pure number; $\mu/(\rho g R)$ is $\mathrm{Pa}/\mathrm{Pa}$, also dimensionless. Small bodies have small $\rho g R$, so for the same material $\tilde\mu$ is large and they are stiffer in tidal terms: an asteroid barely deforms, while for a giant planet $\tilde\mu \to 0$ and it behaves as a fluid. The fluid value $k_2 = 3/2$ is an upper limit for a uniform body; a body with mass concentrated towards its centre has a smaller fluid $k_2$, because its bulge involves only the light outer layers. So even a fluid giant planet has $k_2$ below $3/2$: tracking of the Cassini spacecraft gave Saturn $k_2 \approx 0.38$, and such measured values constrain how centrally condensed a planet is.

## Common misconceptions

**"Only the oceans have tides."** The solid body deforms too, by an amount comparable to the open-ocean tide.

**"A larger Love number means a softer material."** It means a softer response at that scale, which also depends on size and density through $\tilde\mu$, and on whether there is a liquid layer anywhere inside.

**"Love numbers are constants of a body."** They depend on the frequency of the forcing. A body that is elastic over a day can flow over millions of years, so the long-term shape of a rotating planet follows the fluid Love number. Real bodies also respond with a delay, which is what turns tides into heat.

## Connections

The page builds on the tidal acceleration of the [tides](../../mechanics/gravitation-and-central-forces/tides.md) page and on the [gravitational potential](../../mechanics/gravitation-and-central-forces/gravitational-potential.md). The [Roche limit](roche-limit.md) is where the same tidal stretching becomes strong enough to break a body apart. Later pages use Love numbers: *tidal heating* follows from the delay in the response, *planetary gravity fields and the J2 coefficient* uses the fluid Love number for rotational flattening, and *subsurface oceans in icy moons* relies on measured $k_2$ values.
