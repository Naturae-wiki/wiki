---
id: acoustics/acoustics/acoustic-wave-equation
title: "Acoustic wave equation"
summary: "The linearized equation governing small pressure disturbances propagating through a fluid."
prerequisites: []
tags: [acoustics, sound, waves, fluids, pde]
references:
  - title: "Acoustic wave equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Acoustic_wave_equation"
    license: "CC-BY-SA-4.0"
    note: "Linearization of the mass and momentum equations, c^2 = K/rho0, velocity potential, plane and spherical solutions."
  - title: "Speed of sound"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Speed_of_sound"
    license: "CC-BY-SA-4.0"
    note: "c^2 = (dp/drho) at constant entropy, gamma = 1.40 for air, 343 m/s in air and 1481 m/s in water at 20 C."
  - title: "Sound pressure"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sound_pressure"
    license: "CC-BY-SA-4.0"
    note: "Reference pressure 20 uPa and 1 Pa = 94 dB SPL, used in the numerical example."
aliases: [equazione delle onde acustiche]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Sound in a gas or a liquid is a small disturbance of a fluid that is otherwise at rest: the pressure, the density and the velocity of the fluid change by tiny amounts around their equilibrium values. Keeping only the terms of first order in these changes turns the equations of fluid motion into the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md), with a speed $c$ fixed by the compressibility of the fluid. This page derives that equation, states what it assumes, and gives its plane and spherical solutions.

## Linearizing the equations of a fluid

Take a fluid with uniform equilibrium pressure $p_0$ and density $\rho_0$, at rest. A sound wave changes them to

$$
p = p_0 + p', \qquad \rho = \rho_0 + \rho', \qquad \vec v = \vec v\,',
$$

where $\vec v$ is the velocity of the fluid itself (the **particle velocity**, not the speed of the wave). The **acoustic pressure** $p'$ and the density change $\rho'$ are assumed small, $|p'| \ll \rho_0 c^2$ and $|\rho'| \ll \rho_0$, and $|\vec v|$ is assumed small compared with $c$. Viscosity, heat conduction and gravity are neglected. Three relations then describe the fluid.

**Conservation of mass.** The mass flowing out of a small volume equals the decrease of the mass inside it: $\partial\rho/\partial t + \nabla\cdot(\rho\vec v) = 0$. The product $\rho'\vec v$ is of second order, so

$$
\frac{\partial \rho'}{\partial t} + \rho_0\,\nabla\cdot\vec v = 0 .
$$

**Newton's law for a fluid element.** A pressure that varies in space pushes an element from high to low pressure: $\rho\,(\partial\vec v/\partial t + (\vec v\cdot\nabla)\vec v) = -\nabla p$. The term $(\vec v\cdot\nabla)\vec v$ and the product $\rho'\,\partial\vec v/\partial t$ are of second order, and $\nabla p_0 = 0$, so

$$
\rho_0\,\frac{\partial \vec v}{\partial t} = -\nabla p' .
$$

**Equation of state.** Compressions and rarefactions are too fast for heat to flow between them, so each element is compressed [adiabatically](../../thermodynamics/first-law/adiabatic-process.md): the pressure depends only on the density at fixed entropy $s$. Expanding to first order around $\rho_0$,

$$
p' = \left(\frac{\partial p}{\partial \rho}\right)_s \rho' \equiv c^2\,\rho' ,
$$

where the derivative is taken at the equilibrium state, so $c^2$ is a positive constant for a uniform fluid.

## The wave equation for the acoustic pressure

Differentiate the mass equation with respect to time and use the momentum equation to replace $\partial\vec v/\partial t$:

$$
\frac{\partial^2 \rho'}{\partial t^2} = -\rho_0\,\nabla\cdot\frac{\partial \vec v}{\partial t} = \nabla\cdot\nabla p' = \nabla^2 p' .
$$

With $\rho' = p'/c^2$ from the equation of state, this is the **acoustic wave equation**

$$
\nabla^2 p' - \frac{1}{c^2}\,\frac{\partial^2 p'}{\partial t^2} = 0, \qquad c^2 = \left(\frac{\partial p}{\partial \rho}\right)_s = \frac{K_s}{\rho_0},
$$

with $K_s = \rho_0\,(\partial p/\partial\rho)_s$ the adiabatic bulk modulus. Because $\rho'$ is proportional to $p'$, the density change obeys the same equation. Dimensional check: $[\partial p/\partial\rho] = [M][L]^{-1}[T]^{-2}\,/\,[M][L]^{-3} = [L]^2[T]^{-2}$, so $c$ is a speed.

For an ideal gas the adiabatic law $p \propto \rho^\gamma$ gives $c^2 = \gamma p_0/\rho_0$, the result found for [longitudinal waves in fluids](../../mechanics/mechanical-waves/longitudinal-waves-in-solids-and-fluids.md). For air at $20^\circ\mathrm{C}$ it gives $c \approx 343\unit{m/s}$; for water at the same temperature the measured value is about $1481\unit{m/s}$.

**Velocity potential.** Taking the curl of the momentum equation gives $\partial(\nabla\times\vec v)/\partial t = 0$: sound neither creates nor destroys vorticity. For a wave that starts in a fluid at rest, $\nabla\times\vec v = 0$ and the velocity can be written as $\vec v = \nabla\phi$. The momentum equation then gives $p' = -\rho_0\,\partial\phi/\partial t$, and the mass equation with $\rho' = p'/c^2$ gives $\nabla^2\phi = c^{-2}\,\partial^2\phi/\partial t^2$. One scalar field $\phi$ obeying the wave equation thus describes both the pressure and the particle velocity.

## Plane waves and the ratio of pressure to velocity

If $p'$ depends only on $x$ and $t$, the equation is the one-dimensional wave equation, with d'Alembert's general solution

$$
p'(x,t) = f(x - ct) + g(x + ct),
$$

a profile $f$ travelling towards $+x$ and a profile $g$ travelling towards $-x$, both at speed $c$. For the forward wave alone the momentum equation reads $\rho_0\,\partial v_x/\partial t = -f'(x - ct)$, which is satisfied by $v_x = f(x - ct)/(\rho_0 c)$, since $\partial f(x-ct)/\partial t = -c\,f'$. So, in a plane wave travelling towards $+x$,

$$
v_x = \frac{p'}{\rho_0 c}, \qquad \frac{\rho'}{\rho_0} = \frac{p'}{\rho_0 c^2} = \frac{v_x}{c},
$$

and $v_x = -p'/(\rho_0 c)$ in a wave travelling towards $-x$. The fluid moves forwards in a compression and backwards in a rarefaction. The product $\rho_0 c$, a property of the medium alone, is the **characteristic impedance**; it is the starting point for the acoustic impedance of pipes, walls and interfaces. The displacement $\xi$ of a fluid element, with $v_x = \partial\xi/\partial t$, is a quarter of a cycle out of phase with the pressure in a harmonic wave.

![A harmonic sound wave travelling to the right at speed $c$, at one instant. Top: fluid parcels that were equally spaced, with their displacement exaggerated; they crowd together in compressions (C) and spread apart in rarefactions (R). Bottom: the acoustic pressure $p'$ (solid), which in this wave is proportional to the particle velocity, $v = p'/(\rho_0 c)$, and the displacement $\xi$ (dashed), a quarter of a wavelength away.](../../../figures/acoustics/acoustics/acoustic-wave-equation.svg)

**Example.** A loud tone with an rms acoustic pressure of $1\unit{Pa}$ ($94$ dB SPL) in air at $20^\circ\mathrm{C}$, with $p_0 = 101\,325\unit{Pa}$ and $\rho_0 = p_0 M/(RT) = 101\,325 \cdot 0.029/(8.314 \cdot 293) \approx 1.21\unit{kg/m^3}$, so $\rho_0 c \approx 1.21 \cdot 343 \approx 415\unit{kg/(m^2\,s)}$:

- particle velocity $v = 1/415 \approx 2.4 \times 10^{-3}\unit{m/s}$;
- relative density change $\rho'/\rho_0 = v/c \approx 7.0 \times 10^{-6}$, which agrees with $p'/(\gamma p_0) = 1/(1.40 \cdot 101\,325)$;
- at $1\unit{kHz}$, displacement $\xi = v/\omega = 2.4 \times 10^{-3}/(2\pi \cdot 1000) \approx 0.4\unit{\mu m}$.

At the threshold of hearing, $p' = 20\unit{\mu Pa}$, the same steps give $v \approx 5 \times 10^{-8}\unit{m/s}$ and, at $1\unit{kHz}$, a displacement of about $8 \times 10^{-12}\unit{m}$. All these numbers are tiny compared with $c$, $\rho_0$ and $p_0$, which is why the linear equation describes everyday sound so well.

## Spherical waves

For a disturbance that depends only on the distance $r$ from a point source, the Laplacian can be written $\nabla^2 p' = \frac{1}{r}\,\frac{\partial^2 (r p')}{\partial r^2}$, so the product $r p'$ obeys the one-dimensional wave equation in $r$. The outgoing solution is

$$
p'(r,t) = \frac{f(r - ct)}{r} ,
$$

a profile that travels outwards at speed $c$ while its amplitude falls as $1/r$. The [intensity](../../mechanics/mechanical-waves/energy-transport-by-waves.md) then falls as $1/r^2$, so the power through a sphere around the source is the same at every radius.

For a harmonic wave, $p' = \frac{A}{r}\cos(kr - \omega t)$ with $k = \omega/c$, the momentum equation gives a radial velocity whose ratio to the pressure, written with complex amplitudes and the time dependence $e^{-i\omega t}$, is

$$
\frac{v_r}{p'} = \frac{1}{\rho_0 c}\left(1 + \frac{i}{kr}\right).
$$

Far from the source ($kr \gg 1$) the wavefront is nearly flat and the plane-wave relation $v_r = p'/(\rho_0 c)$ returns: a limiting case that checks the result. Close to the source ($kr \lesssim 1$) the velocity has an extra part a quarter-cycle out of phase with the pressure; its product with the pressure averages to zero over a cycle, so it carries no energy away from the source. Separating the time dependence $e^{-i\omega t}$ from either kind of wave leads to the [Helmholtz equation](../../differential-equations/partial-differential-equations/helmholtz-equation.md) $\nabla^2 p + k^2 p = 0$ for the complex amplitude.

## Limits of validity

The derivation dropped every product of small quantities, which is justified as long as $|v| \ll c$, equivalently $|p'| \ll \rho_0 c^2$ (for air, $\rho_0 c^2 = \gamma p_0 \approx 1.4 \times 10^5\unit{Pa}$). When the amplitude is no longer small, the neglected terms make the high-pressure parts of a wave travel slightly faster than the low-pressure parts, so a waveform steepens as it travels and can turn into a shock: this is the subject of nonlinear acoustics. Viscosity and heat conduction, also neglected here, attenuate the wave, more strongly at high frequency. If the fluid moves uniformly (a steady wind), the same equation holds in the frame moving with the fluid. Within these limits the equation is linear, so solutions can be added: the [superposition principle](../../mechanics/mechanical-waves/superposition-of-waves.md) holds for sound.
