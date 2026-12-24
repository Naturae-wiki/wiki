---
id: fluid-dynamics/ideal-fluids/sound-waves
title: Sound waves
summary: "Longitudinal pressure waves propagating through a compressible fluid at the speed of sound."
prerequisites: [fluid-dynamics/ideal-fluids/euler-equation]
tags: [fluid-dynamics, sound, compressible-flow, speed-of-sound, waves]
aliases: [onde sonore, onde acustiche]
references:
  - title: "Speed of sound"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Speed_of_sound"
    license: "CC-BY-SA-4.0"
    note: "Checked the speeds in air (0 and 20 C) and water, Newton's value and that it is too low, Laplace's heat capacity ratio, and the independence of pressure at fixed temperature."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Push the air at one end of a long tube, and the air at the other end does not move at once. The first layer is squeezed, pushes the second, which is squeezed in its turn, and so on. The push travels as a pulse of compression, while each bit of air moves only a little way. Sound is a series of such pushes and pulls. That it takes time to arrive is a sign that fluids can be compressed: in a perfectly incompressible fluid the whole column would have to move together.

## The idea in words

Two properties of the fluid compete. Its *stiffness*, how much the pressure rises when it is squeezed, drives each layer to push on the next. Its *density*, how much mass there is to set in motion, slows the response. A stiff, light fluid carries sound fast. So the speed must grow with the first property and fall with the second.

Three speeds should be kept apart from the start: the speed $c$ at which the disturbance travels, the much smaller speed $v$ of the fluid itself, and the speed of the molecules, whose random motion goes on in still air as well.

![Left: a piston moves a little to the right and stops; four successive instants. The lines are layers of air that were equally spaced. The compressed region travels down the tube at speed c, while the thick red layer moves only as far as the piston did, and only while the pulse passes. Right: pressure of air against density, near equilibrium. Without heat flow the curve is steeper than at constant temperature, so the air is stiffer and sound is faster](../../../figures/fluid-dynamics/ideal-fluids/sound-pulse-and-stiffness.svg)

## From the Euler equation to a wave equation

Let the fluid at rest have uniform density $\rho_0$ and pressure $p_0$. A disturbance changes them to $\rho_0 + \rho'$ and $p_0 + p'$ and gives the fluid a velocity $\vec v$. We assume that

- the disturbance is small: $|\rho'| \ll \rho_0$ and $|\vec v| \ll c$;
- viscosity, heat conduction and gravity can be neglected.

Terms containing products of $\rho'$, $p'$ and $\vec v$ are then dropped. In the [continuity equation](continuity-equation.md), $\nabla\cdot[(\rho_0 + \rho')\vec v]$ becomes $\rho_0\nabla\cdot\vec v$. In the [Euler equation](euler-equation.md), $(\vec v\cdot\nabla)\vec v$ disappears and $\rho$ in front of the acceleration becomes $\rho_0$:

$$
\frac{\partial\rho'}{\partial t} + \rho_0\,\nabla\cdot\vec v = 0,\qquad
\rho_0\,\frac{\partial\vec v}{\partial t} = -\nabla p' .
$$

A relation between $p'$ and $\rho'$ is still missing. If no heat passes between neighbouring parcels, each keeps its entropy $s$, and for small changes

$$
p' = c^2\rho',\qquad c^2 = \left(\frac{\partial p}{\partial\rho}\right)_s .
$$

At this stage $c^2$ is just a name for the stiffness: the slope of the pressure-density curve at equilibrium. It is positive, since pressure rises on compression. Take the time derivative of the first equation, and use the second to eliminate $\vec v$:

$$
\frac{\partial^2\rho'}{\partial t^2} = -\nabla\cdot\left(\rho_0\frac{\partial\vec v}{\partial t}\right) = \nabla^2p' .
$$

With $\rho' = p'/c^2$ this is the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md),

$$
\frac{\partial^2p'}{\partial t^2} = c^2\,\nabla^2p',
$$

and $c$ turns out to be the speed of the wave, the **speed of sound**.

## The speed of sound

For an ideal gas without heat exchange $p/\rho^\gamma$ is constant, where $\gamma$ is the ratio of the heat capacities at constant pressure and at constant volume. Then $\partial p/\partial\rho = \gamma p/\rho$, and with the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) $p = \rho RT/M$,

$$
c = \sqrt{\frac{\gamma p_0}{\rho_0}} = \sqrt{\frac{\gamma RT}{M}} ,
$$

where $R = 8.314\unit{J/(mol\,K)}$, $T$ is the absolute temperature and $M$ the molar mass in $\mathrm{kg/mol}$. For dry air, with $\gamma = 1.40$ and $M = 0.02897\unit{kg/mol}$, this gives $331\unit{m/s}$ at $0\,^\circ\mathrm{C}$ and $343\unit{m/s}$ at $20\,^\circ\mathrm{C}$. Pressure does not appear in the last form: a higher pressure at the same temperature makes the gas stiffer and denser in the same proportion.

For a liquid one uses the measured adiabatic **bulk modulus** $K_s = \rho_0(\partial p/\partial\rho)_s$, and $c = \sqrt{K_s/\rho_0}$. In water at $20\,^\circ\mathrm{C}$ the speed is about $1481\unit{m/s}$. Water is some 800 times denser than air, but its stiffness is about fifteen thousand times greater.

**Newton's value and Laplace's correction.** In the *Principia* Newton in effect took the compression to be at constant temperature. Then $p \propto \rho$, the factor $\gamma$ is missing, and the speed is smaller by $1/\sqrt{1.40} = 0.845$. He found about $298\unit{m/s}$, well below the measured speed. Laplace explained the difference: air that is compressed quickly warms up, and is therefore stiffer.

**Is there really no time for heat to flow?** Heat spreads over a distance of about $\sqrt{D/f}$ in one period, where $f$ is the frequency and $D \approx 2\times10^{-5}\unit{m^2/s}$ is the thermal diffusivity of air. It would have to cross half a wavelength, of order $c/f$. At $1\unit{kHz}$ the two lengths are $0.14\unit{mm}$ and $0.34\unit{m}$. The process is adiabatic if $\sqrt{D/f} \ll c/f$, that is

$$
f \ll \frac{c^2}{D} \approx 6\times10^9\unit{Hz}.
$$

It is thus *low* frequencies that satisfy the condition best. A slow wave gives heat more time, but the distance to cover grows faster still.

## Plane waves: how the fluid moves

Let everything depend on $x$ and $t$ only. A wave of any shape $F$ travelling towards positive $x$ is $p' = F(x - ct)$. The linear Euler equation reads $\rho_0\,\partial v_x/\partial t = -F'(x - ct)$. It is satisfied by $v_x = F(x - ct)/(\rho_0c)$, because the time derivative of $F(x - ct)$ is $-cF'$. Therefore

$$
v_x = \frac{p'}{\rho_0c},\qquad \frac{\rho'}{\rho_0} = \frac{v_x}{c} .
$$

The fluid moves *along* the direction of propagation, so sound in a fluid is a **longitudinal** wave. It moves forwards where the fluid is compressed and backwards where it is rarefied. The components $v_y$ and $v_z$ are not driven by any force, because pressure does not vary across the wave and an ideal fluid does not resist shear. That is why there are no transverse sound waves in it.

The second relation also shows what "small" means: the ratio $v/c$ must be small.

## Energy carried by the wave

Multiply the linear continuity equation by $p'/\rho_0$, with $\rho' = p'/c^2$, take the scalar product of the linear Euler equation with $\vec v$, and add:

$$
\frac{\partial}{\partial t}\left(\frac{\rho_0v^2}{2} + \frac{p'^2}{2\rho_0c^2}\right) + \nabla\cdot(p'\vec v) = 0,
$$

because $p'\,\nabla\cdot\vec v + \vec v\cdot\nabla p' = \nabla\cdot(p'\vec v)$. This has the form of a conservation law. The bracket is the energy per unit volume, kinetic plus elastic, and $p'\vec v$ is the energy crossing a unit area per second. In a travelling plane wave its time average, the **intensity**, is

$$
I = \frac{\langle p'^2\rangle}{\rho_0c} ,
$$

in $\mathrm{W/m^2}$.

## Worked examples

**A conversation.** Speech at about 60 decibels has a root-mean-square pressure of $0.020\unit{Pa}$. With $\rho_0 = 1.204\unit{kg/m^3}$ and $c = 343\unit{m/s}$, the fluid velocity is $p'/(\rho_0c) = 4.8\times10^{-5}\unit{m/s}$, and $v/c = 1.4\times10^{-7}$. The pressure changes by two parts in ten million of the atmospheric value. The intensity is $9.7\times10^{-7}\unit{W/m^2}$.

**When is a gas incompressible?** Consider air flowing steadily around an obstacle at speed $v$. The pressure changes by about $\tfrac12\rho v^2$, and so the density by about $\tfrac12\rho v^2/c^2$. The relative change is

$$
\frac{\Delta\rho}{\rho} \approx \frac12\left(\frac vc\right)^2 .
$$

The ratio $v/c$ is the **Mach number**. At $0.3$ the density changes by about $4.5$ per cent. This is where the usual rule comes from, that air can be treated as incompressible below that value.

## Checks

- **Dimensions.** $p/\rho$ is in $\mathrm{(kg\,m^{-1}\,s^{-2})/(kg\,m^{-3}) = m^2/s^2}$.
- **Incompressible limit.** If the stiffness grows without bound, $c \to \infty$ and the wave equation reduces to $\nabla^2p' = 0$: the fluid responds everywhere at once.
- **Heavy gas.** At equal $T$ and $\gamma$, $c \propto 1/\sqrt M$.

## Common mistakes and limits

- **Confusing the speed of sound with that of the air.** Sound is not a wind. In a periodic sound each bit of air swings about a fixed place.
- **Saying that sound is faster in water because water is denser.** Density alone would make it slower.
- **Thinking that sound speeds up at high pressure.** In an ideal gas only temperature, $\gamma$ and $M$ count. In the atmosphere sound is slower at the height where airliners fly because the air there is colder.
- **Using the linear theory for strong waves.** Where the gas is compressed it is warmer, and it also moves forwards. For an ideal gas the crests travel at $c + \tfrac12(\gamma + 1)v$, faster than the troughs. They catch up, the front steepens, and a *shock wave* can form. In weak sounds, friction and heat conduction usually win first.
- **Extending the theory to any frequency.** Near $c^2/D$ the wavelength in air is less than $0.1\unit{\mu m}$, comparable with the distance between molecular collisions, and air no longer behaves as a continuous fluid.

## Connections

The page takes the [Euler equation](euler-equation.md) and the [continuity equation](continuity-equation.md) for small disturbances. The same wave seen from the side of solids and strings is treated in [longitudinal waves](../../mechanics/mechanical-waves/longitudinal-waves-in-solids-and-fluids.md). Spherical waves and sources are treated with the [acoustic wave equation](../../acoustics/acoustics/acoustic-wave-equation.md), and reflection at walls and interfaces with [acoustic impedance](../../acoustics/acoustics/acoustic-impedance.md). The speed of sound sets the scale for all *compressible flow*: *shock waves* and *supersonic flow* begin where the fluid moves as fast as its own signals.
