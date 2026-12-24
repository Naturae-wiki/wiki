---
id: astrophysics/compact-objects/accretion
title: Accretion
summary: Infall of matter onto a compact object, often through a disk, releasing gravitational energy as radiation.
prerequisites: [astrophysics/compact-objects/astrophysical-black-holes]
tags: [astrophysics, compact-objects, accretion-disk, eddington-luminosity, x-ray-binaries, angular-momentum]
aliases: [accrescimento, disco di accrescimento, luminosità di Eddington]
references:
  - title: "Accretion disk"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Accretion_disk
    license: CC-BY-SA-4.0
    note: Checked Shakura and Sunyaev 1973 (turbulent viscosity), Balbus and Hawley 1991 (rediscovery of the magnetorotational instability), efficiency against 0.7 percent for fusion.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A waterfall can drive a turbine, because falling water gives up gravitational energy. The deeper the drop, the more energy each kilogram yields. Neutron stars and black holes are the deepest wells in nature, and gas that falls into them can release far more energy than nuclear fusion could draw from it. The capture of gas by a gravitating body is called **accretion**. It lights the brightest X-ray sources of our Galaxy and the most luminous steady objects in the universe. But a fall alone makes no light. Gas dropping straight into a black hole would take its energy along. This page asks how much energy there is, what forces the gas to give it up, and how fast the process can go.

## How much energy

Let gas start at rest far from a body of mass $M$ and radius $R$ and come to rest on its surface. Each kilogram releases $GM/R$. If mass arrives at the **accretion rate** $\dot M$ (in $\mathrm{kg/s}$), the power, when all of it is radiated, is

$$
L = \frac{GM\dot M}{R} = \eta\,\dot Mc^2,\qquad \eta = \frac{GM}{Rc^2},
$$

where $\eta$ is the **efficiency**, the fraction of the rest energy that comes out. What counts is the ratio $M/R$, the compactness.

| Body | $M$ ($M_\odot$) | $R$ | $\eta$ (percent) |
|---|---|---|---|
| Sun | 1 | $6.96\times10^5\unit{km}$ | 0.0002 |
| white dwarf | 0.6 | $8800\unit{km}$ | 0.01 |
| neutron star | 1.4 | $12\unit{km}$ | 17 |
| black hole without spin | any | last stable orbit | 5.7 |

For comparison, fusion of hydrogen into helium yields $0.7$ percent. The Newtonian figure for the neutron star is only approximate. A black hole has no surface to land on: the [5.7 percent](astrophysical-black-holes.md) is the energy given up by gas that spirals slowly to the innermost stable circular orbit at $6GM/c^2$. With spin it can reach 42 percent.

**Example.** A neutron star of $1.4\,M_\odot$ and $12\unit{km}$ that shines with $10^{31}\unit W$, 26 000 times the Sun, needs $\dot M = LR/GM = 6.5\times10^{14}\unit{kg/s}$, or only $10^{-8}\,M_\odot$ per year. If the whole surface radiates as a blackbody, $L = 4\pi R^2\sigma T^4$ (with $\sigma$ the Stefan–Boltzmann constant) gives $T = 1.8\times10^7\unit K$, and $k_BT = 1.5\unit{keV}$. The light is X-rays. Such systems are **X-ray binaries**, in which the gas comes from a companion star, either pulled over when the star grows too large for its orbit or caught from its wind.

## Why a disk forms

Gas from a companion star, or from the surroundings of a galaxy's centre, never aims exactly at the target. It has angular momentum. On a circular orbit of radius $r$ the angular momentum per unit mass is

$$
\ell = \sqrt{GMr},
$$

so a parcel that starts circling at $10^{10}\unit m$ around a black hole of $10\,M_\odot$ must lose all but $1/340$ of its $\ell$ to reach the last stable orbit at $89\unit{km}$. Energy is easy to lose: streams of gas collide, heat up and radiate. Angular momentum is not, because light carries little of it away. For a given angular momentum the orbit of lowest energy is a circle, and the motions across the common plane are damped by collisions. So the gas settles into a flat, rotating **accretion disk**.

To move inwards, the gas must hand its angular momentum to other gas farther out. The orbital angular velocity $\Omega = \sqrt{GM/r^3}$ decreases outwards, so each ring rubs against a slower neighbour. Friction brakes the inner ring, which sinks, and pushes the outer one, which receives the angular momentum. Mass flows in, angular momentum flows out, and the rubbing turns orbital energy into heat.

![Left: a disk seen from above. The inner ring turns faster than the outer one; friction between them carries angular momentum outwards (dashed) and lets gas move inwards (solid). Right: computed spectra of thin disks around two black holes, one of 10 solar masses and one of 100 million, both shining at a tenth of the Eddington limit. Each is a sum of blackbody rings. The small hole shines in X-rays, the large one in the ultraviolet](../../../figures/astrophysics/compact-objects/accretion-disk-torque-and-spectrum.svg)

## The temperature of a thin disk

What is remarkable is that the brightness of a steady disk does not depend on how strong the friction is. Assume a thin disk with orbits that are nearly circular and Newtonian, a constant $\dot M$, heat radiated where it is produced, and no friction at the inner edge $r_\text{in}$.

**Torque.** Let $\mathcal G(r)$ be the torque with which the gas inside $r$ pushes the gas outside, in $\mathrm{N\,m}$. In a steady state the angular momentum contained between $r_\text{in}$ and $r$ is constant. Inflow brings in $\dot M\ell(r)$ per second at $r$ and takes away $\dot M\ell(r_\text{in})$ at the inner edge; friction takes out $\mathcal G$. So

$$
\mathcal G(r) = \dot M\left[\ell(r)-\ell(r_\text{in})\right] = \dot M\sqrt{GMr}\left(1-\sqrt{\frac{r_\text{in}}{r}}\right).
$$

**Heat.** A torque $\mathcal G$ acting between two rings whose angular velocities differ by $\dd\Omega$ produces heat at the rate $\mathcal G\,|\dd\Omega|$. With $|\dd\Omega/\dd r| = \tfrac32\sqrt{GM}\,r^{-5/2}$, and with the two faces of the ring having the area $2\times2\pi r\,\dd r$, each face radiates per unit area

$$
D(r) = \frac{\mathcal G\,|\dd\Omega/\dd r|}{4\pi r} = \frac{3GM\dot M}{8\pi r^3}\left(1-\sqrt{\frac{r_\text{in}}{r}}\right).
$$

**Temperature.** If the disk is opaque, each ring radiates as a blackbody, $D = \sigma T^4$:

$$
T(r) = \left[\frac{3GM\dot M}{8\pi\sigma r^3}\left(1-\sqrt{\frac{r_\text{in}}{r}}\right)\right]^{1/4}.
$$

Far out $T\propto r^{-3/4}$. The maximum lies at $r = \tfrac{49}{36}r_\text{in}$ (set the derivative of $r^{-3}-r_\text{in}^{1/2}r^{-7/2}$ to zero). The disk's spectrum is a sum of many temperatures, broader than one Planck curve.

**Check: total power.** With $x = r/r_\text{in}$,

$$
L = \int_{r_\text{in}}^\infty 2D\,2\pi r\,\dd r = \frac{3GM\dot M}{2r_\text{in}}\int_1^\infty\left(x^{-2}-x^{-5/2}\right)\dd x = \frac{3GM\dot M}{2r_\text{in}}\left(1-\frac23\right) = \frac{GM\dot M}{2r_\text{in}} .
$$

This is half of the energy released down to $r_\text{in}$. The other half is still there as orbital motion. The surface of a slowly turning star stops the gas and radiates that half too; a black hole swallows it.

## What rubs?

Collisions between single particles are hopelessly weak for the job, because the particles travel only a tiny distance between collisions. The friction is thought to come from turbulence. In 1973 Nikolai Shakura and Rashid Sunyaev avoided the unknown details by writing the effective kinematic viscosity as

$$
\nu = \alpha\,c_sh,\qquad \alpha\lesssim1,
$$

where $c_s$ is the speed of sound and $h$ the half-thickness of the disk: eddies cannot be larger than the disk is thick, nor, for long, faster than sound. Vertical balance gives $h\approx c_s/\Omega$. Gas drifts in on the time scale $r^2/\nu$, that is

$$
t_\text{visc}\approx\frac{1}{\alpha\,(h/r)^2\,\Omega} .
$$

With $\alpha = 0.1$ and $h/r = 0.01$, at $10^9\unit m$ from $10\,M_\odot$ an orbit lasts 1.5 hours, but the drift takes about 1000 days. The inward motion is very slow compared with the orbital one, as the calculation above assumed.

The turbulence is now generally attributed to magnetic fields. A weak field line that connects two rings acts like a spring: it pulls the leading, inner parcel back and the outer one forward. The inner one sinks and runs ahead even more, which stretches the spring further. This **magnetorotational instability** was brought to the attention of astrophysicists by Steven Balbus and John Hawley in 1991. It needs gas ionized enough to be tied to the field.

## The Eddington limit

Light pushes. Consider ionized hydrogen at a distance $r$ from a source of luminosity $L$, with radiation and gas both spherically symmetric. Each electron intercepts the momentum flux $L/(4\pi r^2c)$ over the Thomson cross-section $\sigma_T = 6.65\times10^{-29}\unit{m^2}$, and drags along a proton of mass $m_p$. The outward push equals the weight $GMm_p/r^2$ when

$$
L_\text{Edd} = \frac{4\pi GMm_pc}{\sigma_T} = 1.26\times10^{31}\unit W\times\frac{M}{M_\odot} .
$$

The distance cancels, because both forces fall as $1/r^2$. This is the **Eddington luminosity**. Above it a steady spherical inflow of ionized hydrogen would be blown away. For $1.4\,M_\odot$ it is $1.8\times10^{31}\unit W$, and many of the brightest neutron stars in our Galaxy lie near this value. (A few neutron stars, mostly in other galaxies, far exceed it; see the limits below.)

**How fast can a black hole grow?** Of the arriving mass the fraction $\eta$ is radiated and $1-\eta$ is kept. At the Eddington limit $\dot M_\text{hole} = \frac{1-\eta}{\eta}L_\text{Edd}/c^2$, proportional to $M$. The mass therefore grows exponentially, with the time constant

$$
t = \frac{\eta}{1-\eta}\,\frac{\sigma_Tc}{4\pi Gm_p} = 50\ \text{million years for}\ \eta = 0.1 .
$$

From $100$ to $10^9\,M_\odot$ takes $\ln10^7 = 16$ such times, $0.8$ billion years, without a pause. That is why quasars seen less than a billion years after the Big Bang are a puzzle.

## Worked example: a small hole and a large one

Let two non-rotating black holes shine at $0.1\,L_\text{Edd}$ with $\eta = 0.057$ and $r_\text{in} = 6GM/c^2$.

| | $10\,M_\odot$ | $10^8\,M_\odot$ |
|---|---|---|
| $L$ | $1.3\times10^{31}\unit W$ | $1.3\times10^{38}\unit W$ |
| $\dot M$ | $4\times10^{-8}\,M_\odot$/year | $0.4\,M_\odot$/year |
| highest $T$ | $4.9\times10^6\unit K$ | $8.6\times10^4\unit K$ |
| $k_BT$ | $0.4\unit{keV}$ | $7\unit{eV}$ |

(Our Newtonian $T(r)$ is used, so the temperatures are estimates.) At a fixed fraction of the Eddington limit $\dot M\propto M$ and $r_\text{in}\propto M$, so $T^4\propto M\dot M/r_\text{in}^3\propto1/M$. *Bigger holes have cooler disks.* X-ray binaries glow in X-rays, and the giants in the centres of galaxies in ultraviolet and visible light.

## Common mistakes and limits

- **"The black hole itself shines."** All the light comes from gas outside the horizon.
- **"Friction supplies the energy."** Gravity does. Friction only decides how fast matter arrives and how much mass sits in the disk at a given $\dot M$.
- **Taking the Eddington limit as absolute.** It assumes spherical symmetry, a steady state and scattering by free electrons only. A disk that radiates mainly along its axis while gas arrives along the plane can exceed it. In the galaxy M82 a pulsating neutron star, found in 2014, appears about 100 times brighter than its limit, if it shines equally in all directions.
- **Using the thin disk at every rate.** At very low $\dot M$ the gas is so thin that it cannot radiate its heat. The flow becomes hot and thick, and its efficiency falls far below 5.7 percent. This is the case of Sagittarius A\*. Near and above $L_\text{Edd}$ disks also swell.
- **Extra components.** Many sources show X-rays harder than any disk can emit, attributed to a hot gas (*corona*) that boosts disk photons by *inverse Compton scattering*, and some launch narrow *jets*. How jets start is not fully understood.
- **Strong fields.** The magnetic field of many neutron stars and some white dwarfs cuts the disk off and leads the gas to the magnetic poles. As the star turns we see an X-ray pulsar.

## Connections

The efficiency comes from the orbits around [black holes](astrophysical-black-holes.md), and the table repeats for [neutron stars](neutron-stars.md) and [white dwarfs](white-dwarfs.md) what their compactness implies. *Active galactic nuclei* applies the results for $10^8\,M_\odot$. Disks also surround newborn stars, where the same transport of angular momentum prepares *star formation* and *planet formation*.
