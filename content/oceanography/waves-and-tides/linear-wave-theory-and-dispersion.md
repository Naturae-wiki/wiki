---
id: oceanography/waves-and-tides/linear-wave-theory-and-dispersion
title: "Linear wave theory and wave dispersion"
summary: "The dispersion relation for surface gravity waves, deep and shallow water limits, phase and group velocity, and particle orbits."
prerequisites: [fluid-dynamics/ideal-fluids/gravity-waves]
tags: [oceanography, ocean-waves, dispersion, group-velocity, linear-theory]
aliases: [teoria lineare delle onde, teoria di Airy, dispersione delle onde marine]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Airy wave theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Airy_wave_theory"
    license: "CC-BY-SA-4.0"
    note: "Assumptions, dispersion relation, depth limits 1/2 and 1/20 of the wavelength, orbits, 4% at half a wavelength, group speed, Stokes drift formula, Airy 1841."
  - title: "Swell (ocean)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Swell_(ocean)"
    license: "CC-BY-SA-4.0"
    note: "Sorting of swell by period, travel time 4πX/(gT), 10 000 km example with periods of 15 and 14 s, distance of the storm from the change of period."
---

Two numbers fix most of the character of a simple wave on the sea: how often the crests pass and how deep the water is. From these, linear wave theory gives the distance between crests, their speed and the speed of the energy. Add the height of the wave, and it gives the motion of the water at every depth and the pressure on the sea floor. It treats the sea as a sum of regular waves that pass through one another without interacting, and it works surprisingly well as long as the waves are not steep.

The key is *dispersion*. Long waves and short waves travel at different speeds, so the sea sorts them. A confused sea under a storm becomes, a few days and thousands of kilometres later, a regular swell whose period slowly shortens.

The page on [surface gravity waves](../../fluid-dynamics/ideal-fluids/gravity-waves.md) solves the full boundary-value problem. Here we recover the result by a short route and then put it to work in the ocean.

## The dispersion relation from three conditions

Consider a wave of small amplitude $a$ on water of uniform depth $h$, with $z$ upwards from the rest level:

$$
\eta = a\cos(kx-\omega t),\qquad k = \frac{2\pi}{\lambda},\qquad \omega = \frac{2\pi}{T}.
$$

Here $\lambda$ is the wavelength in metres and $T$ the period in seconds. The crest-to-trough height is $H = 2a$. We assume that the water is incompressible, that its motion has no rotation and no friction, and that $a$ is much smaller than both $\lambda$ and $h$. Surface tension and the Earth's rotation are left out, which is reasonable for periods from about a second to many minutes.

**1. Volume, no rotation, and a solid bottom.** Velocities that satisfy $\partial u/\partial x+\partial w/\partial z=0$ and $\partial u/\partial z=\partial w/\partial x$, with $w=0$ at $z=-h$ and $w=\partial\eta/\partial t$ at the surface, are

$$
u = a\omega\,\frac{\cosh k(z+h)}{\sinh kh}\cos(kx-\omega t),\qquad
w = a\omega\,\frac{\sinh k(z+h)}{\sinh kh}\sin(kx-\omega t).
$$

Differentiation confirms both equations: the $x$ derivative of $u$ and the $z$ derivative of $w$ are equal and opposite.

**2. Pressure.** Just below the surface, the extra pressure is the weight of the water in the crest, $p'=\rho g\eta$.

**3. Newton's law along $x$ at $z=0$.** Neglecting products of small quantities, $\rho\,\partial u/\partial t=-\partial p'/\partial x$, so

$$
\rho a\omega^2\coth(kh)\sin(kx-\omega t) = \rho gak\sin(kx-\omega t)
\quad\Longrightarrow\quad
\omega^2 = gk\tanh kh .
$$

This is the **dispersion relation**. The height does not appear in it: in linear theory, high and low waves of the same period travel together. The crests move at the phase speed

$$
c = \frac\omega k = \frac{gT}{2\pi}\tanh kh .
$$

## Deep, shallow, and everything between

When $h>\lambda/2$, $\tanh kh$ differs from $1$ by less than $0.4$ per cent. The bottom is not felt, and

$$
c_0 = \frac{gT}{2\pi},\qquad \lambda_0 = \frac{gT^2}{2\pi}.
$$

In SI units $\lambda_0\approx1.56\,T^2$. When $h<\lambda/20$, $\tanh kh\approx kh$ and $c=\sqrt{gh}$ for all periods: no dispersion. Between the limits the relation must be solved for $k$, since $T$ stays fixed when the depth changes and $k$ does not.

Write $y=kh$ and $m=\omega^2h/g$, so that $y\tanh y=m$. A good first guess is $y\approx m/\sqrt{\tanh m}$, which has the right limits at both ends and is never wrong by more than $5$ per cent. Newton's method then converges in two or three steps.

## Group velocity: where the energy goes

Add two waves of equal amplitude and slightly different wavenumber and frequency:

$$
\cos(k_1x-\omega_1t)+\cos(k_2x-\omega_2t) = 2\cos\left(\frac{\Delta k\,x-\Delta\omega\,t}2\right)\cos(\bar kx-\bar\omega t).
$$

The first factor is a slow envelope, which moves at $\Delta\omega/\Delta k$. In the limit this is the [group velocity](../../mechanics/mechanical-waves/phase-and-group-velocity.md). Taking the logarithm of the dispersion relation and differentiating, $2\,\dd\omega/\omega=\dd k/k+2h\,\dd k/\sinh2kh$, hence

$$
c_\text{g} = \frac{\dd\omega}{\dd k} = \frac c2\left(1+\frac{2kh}{\sinh 2kh}\right).
$$

It is $c/2$ in deep water and $c$ in shallow water. At a fixed period the change is not steady: as the depth decreases, $c_\text{g}$ first *rises*, to $1.20$ times its deep-water value near $h=0.16\,\lambda_0$, and then falls. This has a visible effect on [waves approaching a coast](wave-shoaling-refraction-and-breaking.md).

![Left: speed of the crests and of the group at fixed period, in units of the deep-water phase speed; the dashed line is the shallow-water limit. Right: amplitude of the pressure oscillation at each height in water 15 m deep, for four periods. A sensor on the bottom feels the long waves and misses the short ones. Both computed from linear theory](../../../figures/oceanography/waves-and-tides/wave-speeds-and-pressure-with-depth.svg)

## Orbits and pressure under the wave

Each parcel moves round a closed path near its mean position. In deep water the path is a circle of radius $ae^{kz}$, reduced to $e^{-\pi}=4$ per cent at a depth of half a wavelength. In shallower water it is an ellipse that flattens towards the bottom, where the water only slides back and forth.

Integrating Newton's law at any depth, and using the dispersion relation, the pressure oscillation is

$$
p' = \rho ga\,\frac{\cosh k(z+h)}{\cosh kh}\cos(kx-\omega t).
$$

At the bottom the factor is $1/\cosh kh$. This is how pressure gauges measure waves from the sea floor, but each period needs its own correction, and short waves are lost.

To second order in $a$ the orbits do not quite close. The water creeps forward with the **Stokes drift**, $\omega ka^2e^{2kz}$ in deep water.

## Worked examples

**A pressure gauge.** A sensor on the bottom at $15\unit{m}$ records an oscillation of amplitude $8.0\unit{kPa}$ and period $12\unit{s}$. Then $m=0.419$, and solving gives $kh=0.696$, $\lambda=135\unit{m}$, $c=11.3\unit{m/s}$ and $c_\text{g}=9.8\unit{m/s}$. The bottom factor is $1/\cosh0.696=0.80$. With $\rho=1025\unit{kg/m^3}$, $a=8000/(1025\times9.81\times0.80)=1.0\unit{m}$, a wave $2\unit{m}$ high. Ignoring the factor would give $0.80\unit{m}$, too small by a fifth. For a period of $6\unit{s}$ the factor is $0.33$, and the error would be threefold.

*Check:* in deep water this wave would have $\lambda_0=225\unit{m}$ and $c_0=18.7\unit{m/s}$. The shallow formula gives $\sqrt{gh}=12.1\unit{m/s}$. The result is lower than both, as it must be, because $\tanh y$ is smaller than both $1$ and $y$.

**How far was the storm?** In deep water, energy of period $T$ needs a time $t=X/c_\text{g}=4\pi X/(gT)$ to cover a distance $X$. The frequency observed at a fixed point therefore grows linearly in time, $1/T=gt/(4\pi X)$, and its rate of change gives the distance. Suppose that the swell falls from $16$ to $14\unit{s}$ in $24$ hours. Then

$$
X = \frac{g\,\Delta t}{4\pi\,(1/14-1/16)} = \frac{9.81\times86400}{4\pi\times0.00893} = 7.6\times10^6\unit{m},
$$

about $7600\unit{km}$, and the $16\unit{s}$ waves left $7.0$ days earlier. The estimate assumes a brief storm, small compared with $X$, and no currents.

**The drift.** For $T=12\unit{s}$ and $a=1.5\unit{m}$ in deep water, the orbital speed at the surface is $a\omega=0.79\unit{m/s}$ and the Stokes drift $3.3\unit{cm/s}$: small, but always in the same direction.

## Where the theory fails

- **Steep waves.** The neglected terms are of relative size $ka$. Real crests are sharper than the troughs, and slightly faster than linear theory says.
- **High waves in shallow water.** The ratio $a/h$ must be small, and for long waves so must the stricter ratio $a\lambda^2/h^3$. Just before breaking neither is.
- **Uneven bottom or currents.** The formulas can be applied locally if the depth changes little in one wavelength. A current adds a Doppler shift.

Common mistakes are using $c$ in place of $c_\text{g}$ for arrival times, which halves them in deep water, and keeping the wavelength fixed when a wave enters shallower water: it is the period that is preserved.

## Connections

[Wind-wave generation](wind-wave-generation.md) explains where these waves get their energy, and [wave spectra](wave-spectra-and-sea-state.md) describe a real sea as a sum of many of them. The shallow limit governs [tsunamis](tsunamis.md) and [tides](../../mechanics/gravitation-and-central-forces/tides.md). The same method with density varying inside the water leads to [internal waves](internal-waves-in-the-ocean.md).
