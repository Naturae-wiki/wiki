---
id: astrophysics/galaxies/galactic-dynamics
title: Galactic dynamics
summary: Orbits and collisionless dynamics of stars in galactic gravitational potentials.
prerequisites: [astrophysics/galaxies/milky-way]
tags: [astrophysics, galaxies, stellar-dynamics, epicycles, relaxation-time, jeans-equations]
aliases: [dinamica galattica, dinamica stellare]
references:
  - title: Stellar dynamics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Stellar_dynamics
    license: CC-BY-SA-4.0
    note: Checked that relaxation in galaxies outlasts the age of the universe, the link between the collisionless Boltzmann and Vlasov equations, and the use of the Jeans equations by Jeans and Oort.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A galaxy is a gas whose molecules are stars, but a very strange gas. In air a molecule travels a ten-thousandth of a millimetre before it hits another. In the disk of the [Milky Way](milky-way.md) a star can go round the centre for the whole age of the universe and never touch, or even seriously disturb, another star. What it feels is the smooth, combined pull of all the matter together. So **galactic dynamics** rests on two questions. What are the orbits in a given smooth gravitational field? And how must billions of orbits be populated so that together they make the very field in which they move? The answers let us weigh galaxies, including the matter that does not shine.

## Why stars do not collide

Direct hits are negligible. With $0.1$ stars like the Sun per cubic parsec, moving at $50\unit{km/s}$ relative to each other, a star would wait about $3\times10^{19}$ years for one, ignoring the focusing effect of gravity, which shortens the time but not enough to matter. Distant encounters are more subtle, because each deflects a star a little and the deflections add up.

Consider a system of $N$ stars of mass $m$ in a region of radius $R$. A star passes another at speed $v$ and closest distance $b$. It feels an acceleration of about $Gm/b^2$ for a time of about $2b/v$, and so gains a sideways velocity

$$
\delta v\approx\frac{Gm}{b^2}\,\frac{2b}{v} = \frac{2Gm}{bv},
$$

where $G$ is the gravitational constant. The kicks have random directions, so their average is zero, but their squares add. In one crossing the star meets $\frac{N}{\pi R^2}\,2\pi b\,\dd b$ others at distances between $b$ and $b+\dd b$. Summing,

$$
\Delta v^2 = \int_{b_\text{min}}^{R}\left(\frac{2Gm}{bv}\right)^2\frac{2N}{R^2}\,b\,\dd b
= 8N\left(\frac{Gm}{Rv}\right)^2\ln\frac{R}{b_\text{min}} .
$$

The formula fails for encounters so close that $\delta v\approx v$, so we cut at $b_\text{min}\approx Gm/v^2$. In a system held together by its own gravity $v^2\approx GNm/R$. Then $Gm/(Rv) \approx v/N$ and $R/b_\text{min}\approx N$, and

$$
\frac{\Delta v^2}{v^2}\approx\frac{8\ln N}{N}\quad\text{per crossing}.
$$

After $N/(8\ln N)$ crossings the star has forgotten its original orbit. With the crossing time $R/v$, the **relaxation time** is

$$
t_\text{relax}\approx\frac{N}{8\ln N}\,\frac{R}{v} .
$$

**Numbers.** For a galaxy with $N = 10^{11}$ stars of one solar mass within $10\unit{kpc}$, $v = 210\unit{km/s}$, the crossing time is $4.7\times10^7$ years and $t_\text{relax}\approx2\times10^{16}$ years, a million times the age of the universe. A globular cluster with $10^5$ stars of $0.5\,M_\odot$ within $5\unit{pc}$ has $v = 6.6\unit{km/s}$, crosses in $7\times10^5$ years, and relaxes in under a billion. Clusters are shaped by encounters. Galaxies are **collisionless**. The more particles share the mass, the smoother the field: this is why dark matter made of light particles, if they interact only through gravity, is collisionless too.

## The collisionless Boltzmann equation

Let $f(\vec r,\vec v,t)$ be the number of stars per unit volume of space and of velocity. If each star moves smoothly in the potential $\Phi(\vec r,t)$, stars are conserved along their flow in phase space, and

$$
\frac{\partial f}{\partial t}+\vec v\cdot\nabla f-\nabla\Phi\cdot\frac{\partial f}{\partial\vec v} = 0 .
$$

This is the [Vlasov equation](../../plasma-physics/kinetic-theory-of-plasmas/vlasov-equation.md) of plasma physics with gravity in place of the electric force. The potential comes from all matter: $\nabla^2\Phi = 4\pi G\rho$, with $\rho$ the total mass density.

Observers rarely measure $f$. They measure averages. Take motion in one direction $z$, multiply the equation by $v_z$ and integrate over velocities. Since $\int v_z\,\partial f/\partial v_z\,\dd v_z = -n$ (by parts, $f$ vanishing at high speeds), where $n$ is the number density of stars, a steady state with no mean motion obeys

$$
\frac{\dd(n\sigma_z^2)}{\dd z} = -n\,\frac{\dd\Phi}{\dd z},
$$

where $\sigma_z^2$ is the mean square of $v_z$. This is a **Jeans equation**. It is hydrostatic equilibrium, with $n\sigma_z^2$ in the role of a pressure: random motion holds the stars up. But unlike a gas, a stellar system may have different $\sigma$ in different directions, since no collisions make them equal.

**Example: weighing the disk.** Above a thin, wide sheet with mass $\Sigma$ per unit area, [Gauss's law](../../mechanics/gravitation-and-central-forces/gausss-law-for-gravity.md) gives $\dd\Phi/\dd z = 2\pi G\Sigma$. Assume stars with constant $\sigma_z$ and $n\propto e^{-z/h}$ at heights where most of the disk's mass is below them. The Jeans equation becomes $\sigma_z^2/h = 2\pi G\Sigma$. For illustrative values $\sigma_z = 20\unit{km/s}$ and $h = 300\unit{pc}$,

$$
\Sigma = \frac{\sigma_z^2}{2\pi Gh} = \frac{(2.0\times10^4)^2}{2\pi\times6.674\times10^{-11}\times9.26\times10^{18}}\unit{kg/m^2}
= 0.10\unit{kg/m^2}\approx49\,M_\odot\unit{pc^{-2}} .
$$

Jan Oort used this kind of argument to estimate the density of matter near the Sun. Comparing the result with the stars and gas actually counted tells whether something is missing.

## Nearly circular orbits: epicycles

Most disk stars move on almost circular orbits. Let $R$ be the distance from the axis. In an axisymmetric potential the angular momentum per unit mass $L$ is conserved, and the radial motion in the plane is that of a particle in the [effective potential](../../mechanics/gravitation-and-central-forces/effective-potential.md)

$$
\Phi_\text{eff}(R) = \Phi(R)+\frac{L^2}{2R^2},\qquad \ddot R = -\frac{\dd\Phi_\text{eff}}{\dd R} .
$$

The minimum, at $R_g$, is the circular orbit, the **guiding centre**, with angular velocity $\Omega$: $\dd\Phi/\dd R = R\Omega^2$ and $L = R_g^2\Omega$. For a small displacement $x = R-R_g$ the motion is harmonic, $\ddot x = -\kappa^2x$, and the **epicyclic frequency** $\kappa$ is

$$
\kappa^2 = \frac{\dd^2\Phi_\text{eff}}{\dd R^2} = \frac{\dd(R\Omega^2)}{\dd R}+\frac{3L^2}{R^4}
= \Omega^2+2R\Omega\frac{\dd\Omega}{\dd R}+3\Omega^2 = 4\Omega^2+2R\Omega\frac{\dd\Omega}{\dd R},
$$

evaluated at $R_g$. Meanwhile the star's angular velocity is $L/R^2\approx\Omega(1-2x/R_g)$: it runs ahead when inside and lags when outside. With $x = X\sin\kappa t$, the displacement $y$ forward along the orbit obeys $\dot y = -2\Omega x$, so

$$
y = \frac{2\Omega}{\kappa}X\cos\kappa t .
$$

Relative to the guiding centre the star traces a small ellipse, the **epicycle**, in the sense opposite to the galaxy's rotation.

![Left: computed orbit of a star in a galaxy with a flat rotation curve of 220 km/s, during four radial oscillations; it is a rosette that does not close. Right: one oscillation of the same orbit, seen by an observer who turns with the star's mean rotation. The computed path (solid) is close to the epicycle ellipse (dashed), although the excursion is as large as 1 kpc in 8](../../../figures/astrophysics/galaxies/star-orbit-epicycle.svg)

**Limiting cases.** Around a point mass $\Omega\propto R^{-3/2}$, so $R\,\dd\Omega/\dd R = -\tfrac32\Omega$ and $\kappa = \Omega$: one oscillation per turn, a closed Kepler ellipse. In a uniform sphere $\Omega$ is constant and $\kappa = 2\Omega$, an ellipse with its centre at the galaxy's centre. A flat rotation curve lies between: $\Omega\propto1/R$ and $\kappa = \sqrt2\,\Omega$. Since $\sqrt2$ is irrational, a nearly circular orbit does not close.

**Example: the Sun's neighbourhood.** The Oort constants defined for the [Milky Way](milky-way.md) satisfy $\Omega = A-B$ and $R\,\dd\Omega/\dd R = -2A$, so $\kappa^2 = 4\Omega(\Omega-A) = -4B(A-B)$. With $A = 15.3$ and $B = -11.9\unit{km\,s^{-1}\,kpc^{-1}}$,

$$
\kappa = \sqrt{4\times11.9\times27.2} = 36\unit{km\,s^{-1}\,kpc^{-1}},\qquad\frac{\kappa}{\Omega} = 1.32 .
$$

The oscillation takes $2\pi/\kappa = 170$ million years, against 226 million for a turn. A star that crosses $R_g$ with a radial velocity of $10\unit{km/s}$ swings by $X = 10/36 = 0.28\unit{kpc}$ to either side, and by $2\Omega/\kappa = 1.5$ times as much along the orbit. The velocities of a few nearby stars thus reveal how the Galaxy's rotation changes with radius.

## Hot, cold and unstable disks

A disk in which random speeds are small compared with rotation is called *cold*, a roundish galaxy held up by random motions *hot*. A disk that is too cold breaks up under its own gravity, by the same contest that decides the *Jeans instability*, with rotation as an extra opponent of collapse. For ripples of wavenumber $k$ in a thin disk of gas with sound speed $c_s$, analysis gives (we quote it for tightly wound ripples)

$$
\omega^2 = \kappa^2-2\pi G\Sigma k+c_s^2k^2 .
$$

The right side is smallest at $k = \pi G\Sigma/c_s^2$, where it equals $\kappa^2-(\pi G\Sigma/c_s)^2$. The disk is stable against such ripples if this is positive:

$$
Q\equiv\frac{c_s\kappa}{\pi G\Sigma} > 1 .
$$

Pressure stops small ripples, rotation large ones. For stars Alar Toomre found the same form, with the radial velocity spread $\sigma_R$ for $c_s$ and $3.36$ for $\pi$. With rounded local values $\sigma_R = 35\unit{km/s}$ and $\Sigma = 50\,M_\odot\unit{pc^{-2}}$, $Q\approx1.7$. The disk is stable, but not by much, and it responds strongly to disturbances. That is a condition in which spiral patterns can thrive.

## Checks, common mistakes and limits

- **Dimensions.** $\sigma^2/(Gh)$: $\mathrm{(m^2\,s^{-2})/(m^3\,kg^{-1}\,s^{-2}\cdot m)} = \mathrm{kg/m^2}$.
- **"Collisionless" does not mean "without interaction".** Stars interact all the time, through the common field.
- **Galaxies that collide.** Their stars pass by each other; their gas clouds do collide. The changing potential still reshapes both systems, in a few crossing times.
- **Orbits are not Kepler ellipses.** Those need a central point mass. A central black hole of mass $M$ dominates only within about $GM/\sigma^2$: for $4\times10^6\,M_\odot$ and $\sigma = 100\unit{km/s}$, less than $2\unit{pc}$.
- **Mass from random motions needs assumptions.** A steady state must hold, and different shapes of orbits can mimic different masses.
- **Limits.** Epicycles assume small excursions and an axisymmetric field. Bars, spiral arms and heavy gas clouds scatter stars and slowly heat the disk. A heavy body, such as a satellite galaxy, loses energy to the stars it attracts into its wake (*dynamical friction*).

## Connections

The page starts from the rotation and structure of the [Milky Way](milky-way.md). *Galaxy rotation curves* applies $R\Omega^2 = \dd\Phi/\dd R$ to outer disks and finds that the visible matter is not enough. *Active galactic nuclei* uses the motions near the centre to weigh black holes.
