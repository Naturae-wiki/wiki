---
id: fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification
title: Stratification
summary: "Vertical variation of fluid density, giving buoyancy oscillations and internal gravity waves."
prerequisites: [fluid-dynamics/fluid-statics/hydrostatic-pressure, fluid-dynamics/ideal-fluids/euler-equation]
tags: [fluid-dynamics, stratification, buoyancy, internal-waves, geophysical-flows]
aliases: [stratificazione, fluidi stratificati]
references:
  - title: "Brunt–Väisälä frequency"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Brunt%E2%80%93V%C3%A4is%C3%A4l%C3%A4_frequency"
    license: "CC-BY-SA-4.0"
    note: "Meaning of N; oscillation for N² > 0, overturning or convection for N² < 0. Formulas not legible in the text opened."
  - title: "Internal wave"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Internal_wave"
    license: "CC-BY-SA-4.0"
    note: "N as upper limit of internal wave frequencies; group velocity perpendicular to phase velocity, with opposite vertical components."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A lake in summer has warm water on top and cold water below. The warm water is lighter, so it floats, and the lake can stay layered for months even though the wind stirs its surface. The atmosphere, the ocean and the interiors of stars are layered too. A layered fluid is not just a pile of different fluids at rest: it is springy. Push a bit of it up or down and it comes back, overshoots, and oscillates. Joined together, such oscillations travel through the interior as waves that never need show at the surface.

## The idea in words

Take a parcel of water from its place in the lake and lift it a little. Its new neighbours are lighter than it is, so it sinks back. Push it down instead, and it finds itself among heavier water and is pushed up. The layering acts as a spring, whose stiffness is the rate at which density decreases with height. If the density *increased* with height, the same argument would work in reverse: a lifted parcel would be lighter than its neighbours and would go on rising. A fluid with dense layers above light ones overturns.

## The buoyancy frequency

Let the fluid at rest have density $\bar\rho(z)$, with $z$ upwards, in hydrostatic equilibrium, $\dd\bar p/\dd z = -\bar\rho g$. Assume that

- the fluid is incompressible and exchanges neither heat nor salt, so a parcel keeps its density as it moves;
- the parcel takes on the pressure of its surroundings;
- viscosity is negligible, and so is the motion that the parcel causes in the fluid around it.

Move a parcel from height $z_0$ to $z_0 + \zeta$. Its density is still $\bar\rho(z_0)$. Around it the density is $\bar\rho(z_0 + \zeta) \approx \bar\rho(z_0) + \zeta\,\dd\bar\rho/\dd z$, and the pressure gradient is that of the surroundings. The vertical [Euler equation](../ideal-fluids/euler-equation.md) for the parcel is

$$
\bar\rho(z_0)\,\ddot\zeta = -\frac{\dd\bar p}{\dd z} - \bar\rho(z_0)\,g = \left[\bar\rho(z_0 + \zeta) - \bar\rho(z_0)\right]g = g\,\frac{\dd\bar\rho}{\dd z}\,\zeta .
$$

This is the equation of a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md), $\ddot\zeta = -N^2\zeta$, with

$$
N^2 = -\frac{g}{\bar\rho}\frac{\dd\bar\rho}{\dd z} .
$$

$N$ is the **buoyancy frequency** or **Brunt-Väisälä frequency**, an angular frequency in $\mathrm{rad/s}$. There are three cases.

- $N^2 > 0$ (density falls with height): **stable** stratification. The parcel oscillates with period $2\pi/N$.
- $N^2 = 0$: **neutral**. The parcel stays where it is put.
- $N^2 < 0$: **unstable**. The solutions contain $e^{|N|t}$, and any small displacement grows until the fluid overturns.

**The cost of lifting.** The restoring force per unit mass is $N^2\zeta$, so raising a parcel by $h$ requires the work $\tfrac12N^2h^2$ per unit mass. A stream of speed $U$ can pay with its kinetic energy $\tfrac12U^2$ at most, and so it can climb no more than about

$$
h_\text{max} \approx \frac UN .
$$

Air that meets a much higher mountain tends to go round it instead of over it.

## Compressible fluids

In the deep ocean, and above all in the atmosphere, a parcel also expands as it rises. What counts is not how the density of the surroundings varies in itself, but how it differs from that of a *moved* parcel. On rising by $\zeta$ the parcel's pressure changes by $-\bar\rho g\zeta$. Without heat exchange its density changes by $-\bar\rho g\zeta/c^2$, where $c$ is the speed of sound and $1/c^2 = (\partial\rho/\partial p)_s$ is the density change per unit pressure at constant entropy. Repeating the calculation with this extra term,

$$
N^2 = -\frac{g}{\bar\rho}\frac{\dd\bar\rho}{\dd z} - \frac{g^2}{c^2} .
$$

For an ideal gas, $\bar\rho = \bar pM/(RT)$ gives $\frac{1}{\bar\rho}\frac{\dd\bar\rho}{\dd z} = -\frac{g\bar\rho}{\bar p} - \frac1T\frac{\dd T}{\dd z}$. With $c^2 = \gamma\bar p/\bar\rho$,

$$
N^2 = \frac gT\frac{\dd T}{\dd z} + g^2\,\frac{\bar\rho}{\bar p}\left(1 - \frac1\gamma\right) = \frac gT\left(\frac{\dd T}{\dd z} + \frac{g}{c_p}\right).
$$

The last step uses $\bar\rho/\bar p = M/(RT)$ and $1 - 1/\gamma = R/(Mc_p)$, with $c_p$ the heat capacity per unit mass. Dry air is stable as long as its temperature falls with height by less than $g/c_p = 9.8\unit{K/km}$, the *adiabatic lapse rate* derived in [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md).

![Left: the density of the surroundings falls with height (slanting line). A parcel lifted from its rest level keeps its density, is heavier than the fluid around it and is pushed back down; one pushed down is lighter and is pushed back up. Right: a small body shaken at half the buoyancy frequency sends out waves only along four beams at 60 degrees from the vertical. Energy runs outwards along each beam, while the crests move across it, here downwards where the energy goes up](../../../figures/fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratified-fluid-parcel-and-beams.svg)

## Internal gravity waves

A parcel cannot really move alone. In an incompressible fluid others must make room for it. Let us take whole sheets of fluid that slide past each other along lines tilted at an angle $\theta$ from the vertical. A sheet displaced by $s$ along its line rises by $s\cos\theta$. The buoyancy force on it is $-N^2s\cos\theta$, vertical, and only its component along the line, $-N^2s\cos^2\theta$, moves the sheet: the rest is balanced by pressure. So $\ddot s = -N^2\cos^2\theta\,s$, and the frequency is

$$
\omega = N\cos\theta .
$$

The full equations confirm it. Consider small motions in the $xz$ plane in a fluid with uniform $N$. We assume that the wavelength is short compared with the height over which $\bar\rho$ changes appreciably. Then $\bar\rho$ can be replaced by a constant $\rho_0$ except where it is multiplied by $g$, which is known as the *Boussinesq approximation*. With $\rho'$ and $p'$ the departures from the rest state, and dropping products of small quantities,

$$
\rho_0\frac{\partial v_x}{\partial t} = -\frac{\partial p'}{\partial x},\qquad
\rho_0\frac{\partial v_z}{\partial t} = -\frac{\partial p'}{\partial z} - \rho'g,\qquad
\frac{\partial\rho'}{\partial t} = \frac{\rho_0N^2}{g}v_z,\qquad
\frac{\partial v_x}{\partial x} + \frac{\partial v_z}{\partial z} = 0 .
$$

The third equation says that each parcel keeps its density: where fluid rises, heavier fluid arrives. Take $\partial/\partial z$ of the first minus $\partial/\partial x$ of the second, so that $p'$ cancels, and then a time derivative, using the third:

$$
\frac{\partial^2}{\partial t^2}\left(\frac{\partial v_x}{\partial z} - \frac{\partial v_z}{\partial x}\right) = N^2\,\frac{\partial v_z}{\partial x} .
$$

Finally take $\partial/\partial x$ and replace $\partial v_x/\partial x$ by $-\partial v_z/\partial z$:

$$
\frac{\partial^2}{\partial t^2}\left(\frac{\partial^2v_z}{\partial x^2} + \frac{\partial^2v_z}{\partial z^2}\right) + N^2\,\frac{\partial^2v_z}{\partial x^2} = 0 .
$$

For a plane wave $v_z \propto e^{i(kx + mz - \omega t)}$ this requires $\omega^2(k^2 + m^2) = N^2k^2$, or

$$
\omega = N\,\frac{|k|}{\sqrt{k^2 + m^2}} = N\cos\theta,
$$

where $\theta$ is now the angle of the wavevector from the *horizontal*. Since $kv_x + mv_z = 0$, the fluid moves at right angles to the wavevector, at the same angle $\theta$ from the vertical: the two pictures agree.

**Three odd properties.**

- The frequency depends on the direction of the wave and not on its wavelength. A source of given $\omega$ radiates at one angle only.
- No wave exists with $\omega > N$. A body shaken faster only disturbs the fluid near it.
- The [group velocity](../../mechanics/mechanical-waves/phase-and-group-velocity.md), with which energy travels, has components $\partial\omega/\partial k = Nm^2/(k^2 + m^2)^{3/2}$ and $\partial\omega/\partial m = -Nkm/(k^2 + m^2)^{3/2}$ for $k > 0$. Its scalar product with $(k, m)$ is zero. Energy moves *along* the crests, and when it goes up, the crests go down.

## Worked examples

**A layered tank.** Salt water in a tank has a density that falls evenly from $1050\unit{kg/m^3}$ at the bottom to $1000$ at the top, $0.50\unit{m}$ higher. Then $N^2 = (9.81/1025)\times50/0.50 = 0.957\unit{s^{-2}}$ and $N = 0.98\unit{rad/s}$. A parcel oscillates with a period of $6.4\unit{s}$.

**The upper ocean.** Let the density fall by $2\unit{kg/m^3}$ over $100\unit{m}$ of height, not counting the change due to compression by the water above (the term $g^2/c^2$, which would otherwise have to be subtracted). Then $N = 1.4\times10^{-2}\unit{rad/s}$, and the period is $7.6$ minutes. The restoring acceleration for a displacement of $10\unit{m}$ is $N^2\zeta = 1.9\times10^{-3}\unit{m/s^2}$, some five thousand times weaker than $g$. This is why internal waves are slow, and why modest forces can raise them to heights of tens of metres. A wave of length $1\unit{km}$ with $\theta = 60^\circ$ has a period of $15$ minutes and crests that move at $1.1\unit{m/s}$.

**Wind over a hill.** Air at $288\unit{K}$ cools by $6.5\unit{K}$ per kilometre of height. Then $N^2 = (9.81/288)\times(9.76 - 6.5)\times10^{-3}\unit{s^{-2}}$, so $N = 1.05\times10^{-2}\unit{rad/s}$ and the period is $9.9$ minutes. Air pushed up by a hill in a wind of $10\unit{m/s}$ oscillates as it is carried on, with a wavelength of about $10\unit{m/s}\times596\unit{s} = 6.0\unit{km}$. Clouds may form at each crest, standing still in the wind. The limiting height $U/N$ is about $950\unit{m}$.

## Checks and limiting cases

- **Dimensions.** $(g/\rho)\,\dd\rho/\dd z$ is in $\mathrm{(m\,s^{-2})/m = s^{-2}}$.
- **Uniform density.** $N = 0$ and there are no internal waves.
- **Vertical sheets.** With $\theta = 0$ ($m = 0$) the fluid moves straight up and down and $\omega = N$: this is the case the parcel argument describes exactly.
- **Nearly horizontal motion.** As $\theta \to 90^\circ$, $\omega \to 0$: sliding along the layers costs nothing.
- **Isothermal gas.** With $\dd T/\dd z = 0$, $N^2 = g^2/(c_pT) > 0$: air at uniform temperature is stable, because a parcel that rises cools by expansion and becomes denser than its surroundings.

## Common mistakes and limits

- **Judging the atmosphere by the density alone.** Air is always denser below, or nearly so, even when it is convecting. The comparison is with a parcel moved adiabatically. For the deep ocean the correction matters as well: $g/c = 6.5\times10^{-3}\unit{rad/s}$ is not small beside a typical $N$.
- **Thinking that stable means still.** Stable layers carry waves, and strong differences of wind across them can make them break up.
- **Ignoring rotation.** For periods of many hours the *Coriolis effect* enters, and it sets a *lower* limit to the frequency of internal waves.
- **Forgetting condensation.** Rising moist air releases heat, which weakens its stability.

## Connections

The page uses [hydrostatic pressure](../fluid-statics/hydrostatic-pressure.md) for the state of rest and the [Euler equation](../ideal-fluids/euler-equation.md) for the motion about it. When all the change of density is gathered at the boundary between water and air, the same restoring force gives *surface gravity waves*. The case $N^2 < 0$ leads to *Rayleigh-Taylor instability* and, with viscosity and conduction, to *Rayleigh-Benard convection*. In stars, the sign of $N^2$ decides which layers carry heat by convection.
