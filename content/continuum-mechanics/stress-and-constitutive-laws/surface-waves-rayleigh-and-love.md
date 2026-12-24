---
id: continuum-mechanics/stress-and-constitutive-laws/surface-waves-rayleigh-and-love
title: "Rayleigh and Love waves"
summary: "Elastic waves guided along a free surface or a layered structure, important in seismology."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/elastic-waves]
tags: [continuum-mechanics, elasticity, surface-waves, seismology, dispersion]
aliases: [onde di Rayleigh, onde di Love, onde superficiali]
references:
  - title: "Rayleigh wave"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rayleigh_wave"
    license: "CC-BY-SA-4.0"
    note: "Checked the retrograde motion at the surface and prograde motion at depth, the speed slightly below that of shear waves, and when the waves are dispersive."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The record of a distant shallow earthquake usually begins with two modest arrivals, the P and S waves that have crossed the Earth's interior. Then, minutes later, comes the largest part: a long train of slow oscillations. These waves have not travelled through the interior. They have crept along the surface, and that is why they are still large: their energy spreads along a surface, not through a volume.

A free surface can hold a wave because the material there has nothing above it to push against. **Rayleigh waves** need only the surface itself; the ground moves in vertical ellipses. **Love waves** need a softer layer on top of a stiffer medium; the ground moves horizontally, across the direction of travel, and the wave is trapped in the layer as light is in an optical fibre.

## Setting

Let the solid fill $z>0$, with $z$ the depth, positive **downwards**, and a free surface at $z=0$. It is isotropic and linearly elastic, with Lamé parameters $\lambda,\mu$ and density $\rho$. Its [two body-wave speeds](elastic-waves.md) are $v_P=\sqrt{(\lambda+2\mu)/\rho}$ and $v_S=\sqrt{\mu/\rho}$. We look for waves that travel along $x$ with angular frequency $\omega$ and wavenumber $k$, do not depend on $y$, and die out with depth. Every quantity contains the factor $e^{i(kx-\omega t)}$, and the physical field is the real part. The phase speed is $c=\omega/k$, and the wavelength $2\pi/k$ (the letter $\lambda$ is already taken).

At $z=0$ there is no traction: $\sigma_{xz}=\sigma_{yz}=\sigma_{zz}=0$.

## Rayleigh waves

**Two decaying parts.** A P-type displacement is the gradient of a potential that satisfies the wave equation with speed $v_P$. A decay $e^{-\alpha z}$ then requires $-k^2+\alpha^2=-\omega^2/v_P^2$. An S-type displacement in the plane $x,z$ has zero divergence and speed $v_S$. So

$$
\alpha=k\sqrt{1-\frac{c^2}{v_P^2}},\qquad \beta=k\sqrt{1-\frac{c^2}{v_S^2}},
$$

$$
u_x=ikA\,e^{-\alpha z}+\beta B\,e^{-\beta z},\qquad u_z=-\alpha A\,e^{-\alpha z}+ikB\,e^{-\beta z} .
$$

The terms with $B$ have $\partial_xu_x+\partial_zu_z=ik\beta B-\beta ikB=0$, as required. Both parts decay only if $c<v_S<v_P$.

**Free surface.** The shear stress is $\sigma_{xz}=\mu(\partial_zu_x+\partial_xu_z)$. At $z=0$ it vanishes if

$$
2ik\alpha\,A+(k^2+\beta^2)\,B=0 .
$$

The normal stress is $\sigma_{zz}=\lambda\nabla\cdot\vec u+2\mu\,\partial_zu_z$. Only $A$ has a divergence, equal to $(\alpha^2-k^2)A$. With $(\lambda+2\mu)(\alpha^2-k^2)=-\rho\omega^2=\mu(\beta^2-k^2)$ one finds $\lambda(\alpha^2-k^2)+2\mu\alpha^2=\mu(\beta^2-k^2)+2\mu k^2=\mu(k^2+\beta^2)$, so $\sigma_{zz}=0$ gives

$$
(k^2+\beta^2)\,A-2ik\beta\,B=0 .
$$

Take $B$ from the first condition and insert it in the second. A non-zero $A$ exists only if $(k^2+\beta^2)^2=4k^2\alpha\beta$. Dividing by $k^4$ and writing $\xi=c^2/v_S^2$,

$$
(2-\xi)^2=4\sqrt{1-\xi}\,\sqrt{1-\xi\,\frac{v_S^2}{v_P^2}} .
$$

**There is always a solution.** Let $f$ be the left side minus the right. For small $\xi$, $f\approx-2\xi\,(1-v_S^2/v_P^2)<0$, while $f(1)=1>0$. So $f$ vanishes somewhere between $0$ and $1$: a Rayleigh wave slower than $v_S$ exists in every isotropic elastic solid. The frequency has disappeared from the equation, so in a homogeneous solid the wave is *not* dispersive.

**The speed.** For Poisson's ratio $\nu=\tfrac14$, $v_S^2/v_P^2=\tfrac13$. Squaring the equation and dividing by $\xi$ gives $\xi^3-8\xi^2+\tfrac{56}3\xi-\tfrac{32}3=0$, or $(\xi-4)(\xi^2-4\xi+\tfrac83)=0$. The only root below 1 is $\xi=2-2/\sqrt3=0.845$, and

$$
c_R=0.919\,v_S .
$$

Numerically, $c_R/v_S$ goes from $0.874$ at $\nu=0$ to $0.955$ at $\nu=\tfrac12$. The formula $(0.87+1.12\nu)/(1+\nu)$ reproduces it within $0.5\%$ in this range.

**The motion.** Eliminating $B$, for $\nu=\tfrac14$ (where $\alpha=0.847k$ and $\beta=0.393k$),

$$
u_x=ikA\left(e^{-\alpha z}-0.577\,e^{-\beta z}\right),\qquad u_z=-\alpha A\left(e^{-\alpha z}-1.732\,e^{-\beta z}\right).
$$

At the surface the first bracket is $+0.423$ and the second $-0.732$. The factor $i$ puts $u_x$ a quarter of a period away from $u_z$: with $A$ real, at $x=0$, $u_x\propto\sin\omega t$ and $u_z\propto\cos\omega t$, both with positive coefficients. When a surface point is at its highest ($\omega t=\pi$, since $z$ points down), it is moving towards $-x$. It turns in a **retrograde** ellipse, opposite to a rolling wheel, with the vertical axis $1.47$ times the horizontal one. At a depth of $0.19$ wavelengths $u_x$ changes sign, and below it the ellipses turn the other way. At one wavelength the vertical motion is down to $19\%$ of its surface value, at two wavelengths to $1.7\%$.

## Love waves

Now let the motion be along $y$ only. In a *homogeneous* half-space a wave $u_y=Be^{-\beta z}$ would need $\sigma_{yz}=-\mu\beta B=0$ at the surface, which excludes it. A layer changes this. Let the layer $0<z<H$ have shear speed $v_1$ and shear modulus $\mu_1$, and the half-space below $v_2$ and $\mu_2$, welded together. Try $v_1<c<v_2$: oscillating in the layer, decaying below.

$$
u_y=\begin{cases}A\cos\kappa z,&\kappa=k\sqrt{c^2/v_1^2-1}\quad(0<z<H)\\ B\,e^{-q(z-H)},&q=k\sqrt{1-c^2/v_2^2}\quad(z>H)\end{cases}
$$

The cosine already satisfies $\partial_zu_y=0$ at the surface. At $z=H$ displacement and shear stress $\mu\,\partial_zu_y$ must be continuous: $A\cos\kappa H=B$ and $\mu_1\kappa A\sin\kappa H=\mu_2qB$. The ratio is

$$
\tan\kappa H=\frac{\mu_2\,q}{\mu_1\,\kappa} .
$$

This **Love equation** contains $kH$, so $c$ depends on the frequency: the waves are **dispersive**. If $c<v_1$, $\kappa$ is imaginary, $\kappa\tan\kappa H$ is negative, and there is no solution. Hence Love waves of this kind exist only if the layer is the slower medium.

- **Long waves** ($kH\to0$): the layer is hardly felt, and $c\to v_2$.
- **Short waves** ($kH\to\infty$): the wave lives in the layer, and $c\to v_1$.
- **Higher modes.** The tangent has many branches. Mode $n$ has $n$ nodal planes in the layer and exists only for periods shorter than $T_n=\dfrac{2H}{n}\sqrt{\dfrac1{v_1^2}-\dfrac1{v_2^2}}$, where $q=0$ and $\kappa H=n\pi$. The fundamental, $n=0$, has no such limit.

![Left: amplitudes of a Rayleigh wave against depth in wavelengths, for a Poisson's ratio of one quarter, relative to the vertical amplitude at the surface. The horizontal one changes sign at 0.19 wavelengths, where the sense of rotation reverses. Right: speed of Love waves against period for a crust 35 km thick over a faster mantle. The full line is the phase speed of the fundamental mode, the dashed one its group speed, and the dotted one the phase speed of the first higher mode, which exists only below 12.6 s](../../../figures/continuum-mechanics/stress-and-constitutive-laws/rayleigh-depth-and-love-dispersion.svg)

## Worked examples

**A Rayleigh wave in rock.** With $v_S=3.5\unit{km/s}$ and $\nu=\tfrac14$, $c_R=3.22\unit{km/s}$. At a period of $20\unit{s}$ the wavelength is $64\unit{km}$. The motion reverses at $12\unit{km}$ and is weak below about $100\unit{km}$. A period of $100\unit{s}$ reaches five times deeper. Each period samples its own depth.

**Love waves in a simple crust.** Take $H=35\unit{km}$, $v_1=3.5\unit{km/s}$ and $\rho_1=2700\unit{kg/m^3}$ over $v_2=4.5\unit{km/s}$ and $\rho_2=3300\unit{kg/m^3}$, round values for continents. Then $\mu_1=33\unit{GPa}$ and $\mu_2=67\unit{GPa}$. Solving numerically for the fundamental mode, with the [group speed](../../mechanics/mechanical-waves/phase-and-group-velocity.md) $U=\dd\omega/\dd k$:

| Period (s) | $c$ (km/s) | $U$ (km/s) | arrival at $3000\unit{km}$ (s) |
|---|---|---|---|
| $20$ | $3.79$ | $3.38$ | $886$ |
| $40$ | $4.18$ | $3.71$ | $809$ |
| $60$ | $4.34$ | $4.06$ | $738$ |
| $100$ | $4.44$ | $4.33$ | $692$ |

A short shock at the source becomes a train more than three minutes long, with the slow oscillations first. Read backwards, the record gives $U$ at each period, and these values constrain the thickness and stiffness of the crust.

## Checks

- **Dimensions.** The Rayleigh equation contains only ratios of speeds; $\kappa H$ is a pure number.
- **No layer.** If $\mu_1=\mu_2$ and $v_1=v_2$, the interval $v_1<c<v_2$ is empty: no Love wave.
- **Spreading.** The energy from a point source crosses circles of length $2\pi r$, so the amplitude falls as $r^{-1/2}$, against $r^{-1}$ for body waves in a uniform medium. At $r=100$ times a reference distance that is $1/10$ against $1/100$. Absorption, dispersion (which lengthens the train and lowers it further) and the Earth's curvature are ignored.

## Common mistakes and limits

- **Comparing Rayleigh waves with waves on water.** Both have elliptical motion, but in deep water it is prograde and gravity is the restoring force.
- **Saying that Rayleigh waves never disperse.** They do not in a homogeneous half-space. In the real Earth, where stiffness grows with depth, they do.
- **Attributing Love waves to the surface alone.** Without a slower layer, or a gradual increase of speed with depth, they do not exist.
- **Expecting strong surface waves from deep earthquakes.** A source many wavelengths deep excites them very little, because their amplitude there is tiny.
- **Using phase speed for arrival times.** A packet travels at the group speed.

## Connections

The page builds on [elastic waves](elastic-waves.md), adding the boundary that couples the P and S parts. The page on [seismic waves](../../geophysics/solid-earth/seismic-waves.md) uses the body waves; surface waves complete the picture for the crust and upper mantle. The Love equation has the same form as that of a slab waveguide for light. On crystals, surface waves at radio frequencies are used in electronic filters.
