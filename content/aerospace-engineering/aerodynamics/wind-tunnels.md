---
id: aerospace-engineering/aerodynamics/wind-tunnels
title: Wind tunnels
summary: Testing models at the right Reynolds and Mach numbers, tunnel types, and the corrections the walls require.
prerequisites: [aerospace-engineering/aerodynamics/airfoils, fluid-dynamics/viscous-fluids/reynolds-number]
tags: [wind-tunnel, similarity, reynolds-number, wall-interference, aerodynamics]
aliases: [gallerie del vento, galleria del vento, galleria aerodinamica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Wind tunnel
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Wind_tunnel
    license: CC-BY-SA-4.0
    note: "Checked: need to match Reynolds and Mach numbers, difficulty of the first with scale models, pressurised and cryogenic tunnels, open and closed return. Wall corrections are not covered there."
---

Only the relative motion of body and air matters for the forces. Instead of moving a wing through still air, we can hold it at rest and blow air past it, where instruments are easy to connect and the test can be repeated. This is a **wind tunnel**. Two difficulties make it more than a fan and a box. The model is usually smaller than the aircraft, so we must know when a small flow is a faithful copy of a large one. And the tunnel has walls, while the sky has none, so the measurements must be corrected.

## When a model tells the truth

Dimensional analysis answers the first question. The lift on a body of given shape depends on its size $L$, the speed $V$, the density $\rho$ and dynamic viscosity $\mu$ of the gas, the speed of sound $a$ and the angle of attack $\alpha$. In dimensionless form (steady flow, smooth surface, no gravity effects) the coefficients depend on only three numbers:

$$
C_L = f(\alpha, \mathrm{Re}, M), \qquad \mathrm{Re} = \frac{\rho VL}{\mu}, \qquad M = \frac Va .
$$

The same holds for the drag and moment coefficients. If the model has the same shape, the same $\alpha$, the same [Reynolds number](../../fluid-dynamics/viscous-fluids/reynolds-number.md) and the same Mach number $M$ as the aircraft, then the coefficients are equal, whatever the size. The forces follow from the coefficients, each with its own dynamic pressure $q = \tfrac12\rho V^2$ and area.

The two conditions pull in opposite directions. Take an ideal gas at pressure $p$ and temperature $T$, with gas constant $R$ and heat capacity ratio $\gamma$. Then $\rho = p/(RT)$ and $V = Ma = M\sqrt{\gamma RT}$, so

$$
\mathrm{Re} = \frac{p}{RT}\cdot\frac{M\sqrt{\gamma RT}\,L}{\mu(T)} = \sqrt{\frac{\gamma}{RT}}\;\frac{p\,M\,L}{\mu(T)}, \qquad
q = \tfrac12\,\frac{p}{RT}\,M^2\gamma RT = \tfrac\gamma2\,pM^2 .
$$

With $M$ fixed, a model twenty times smaller loses a factor of twenty in $\mathrm{Re}$. It can be recovered in two ways: raise the pressure, or lower the temperature. Cooling helps twice, since the viscosity of a gas also falls. And $q$ contains no temperature, so cooling leaves the loads on the model unchanged, while pressure increases them in proportion.

## Parts and types of tunnel

A low-speed tunnel is a duct of varying section. Air enters a wide **settling chamber**, where screens and honeycombs remove swirl and eddies. A **contraction** speeds it up. The model stands in the **test section**, and a slowly widening **diffuser** recovers pressure before the fan.

![An open-return tunnel to scale in outline, with the air entering from the left, and the ideal speed and static pressure along it. The pressure is measured from that of the room and divided by the dynamic pressure of the test section. The square ducts have an area ratio of 9 between inlet and test section. The model is held on a strut.](../../../figures/aerospace-engineering/aerodynamics/wind-tunnel-speed-and-pressure.svg)

At low speed the density is nearly constant. If the settling chamber has area $A_1$ and the test section $A$, continuity gives $V_1 = VA/A_1$ and Bernoulli's principle gives

$$
p_1 - p = \tfrac12\rho(V^2 - V_1^2) = q\left[1 - \left(\frac A{A_1}\right)^2\right] .
$$

So a pressure difference between two holes in the walls measures $q$ without placing a probe in front of the model. For $A_1/A = 9$ the bracket is $0.988$. At $V = 60\unit{m/s}$ in air of density $1.225\unit{kg/m^3}$, $q = 2205\unit{Pa}$ and the difference is $2178\unit{Pa}$.

- **Return.** An *open-return* tunnel takes air from the room and releases it. A *closed-return* tunnel sends the same air round a loop. It is larger and needs cooling, but it isolates the flow from outside and allows another pressure or gas.
- **Test section.** It may have solid walls or be an open jet.
- **Speed range.** A supersonic tunnel needs a converging-diverging nozzle before the test section, and its shape sets the Mach number. Transonic test sections often have walls with slots or holes, so that air can pass through and the flow does not choke around the model.
- **Pressurised and cryogenic tunnels** raise the Reynolds number as described above.

## Worked example: an airliner wing at 1:20

The wing has a mean chord of $4.0\unit{m}$ and flies at $M = 0.78$ at $11\unit{km}$, where $p = 22.6\unit{kPa}$ and $T = 216.65\unit{K}$. The model chord is $0.20\unit{m}$. We take $\mu = 1.458\times10^{-6}\,T^{3/2}/(T + 110.4)$ in $\mathrm{Pa\,s}$, with $T$ in kelvins (Sutherland's formula for air), and treat the gas as ideal.

| | $p$ | $T$ | $V$ | $q$ | $\mathrm{Re}$ |
|---|---|---|---|---|---|
| flight | $22.6\unit{kPa}$ | $217\unit{K}$ | $230\unit{m/s}$ | $9.6\unit{kPa}$ | $23.6\times10^6$ |
| tunnel, 1 atm | $101\unit{kPa}$ | $300\unit{K}$ | $271\unit{m/s}$ | $43\unit{kPa}$ | $3.5\times10^6$ |
| tunnel, 4 atm | $405\unit{kPa}$ | $300\unit{K}$ | $271\unit{m/s}$ | $173\unit{kPa}$ | $13.8\times10^6$ |
| tunnel, 4 atm, cold | $405\unit{kPa}$ | $120\unit{K}$ | $171\unit{m/s}$ | $173\unit{kPa}$ | $48.5\times10^6$ |

An ordinary tunnel reaches only $15\,\%$ of the flight Reynolds number. Pressure alone would match it at $6.8\unit{atm}$, but then $q = 295\unit{kPa}$, about $31$ times the flight value, and the model would bend. At $120\unit{K}$ the match needs $1.95\unit{atm}$ and $q = 84\unit{kPa}$.

The power given to the air is proportional to $\tfrac12\rho V^3A = qVA$. At fixed $p$ and $M$ it varies as $V \propto \sqrt T$, so cooling from $300$ to $120\unit{K}$ reduces it to $63\,\%$, although removing heat at low temperature has its own cost.

At low speed the trade is easier. If $M$ stays below about $0.3$, compressibility matters little and only $\mathrm{Re}$ needs matching. When it cannot be matched, engineers often glue a narrow strip of roughness near the leading edge, so that the boundary layer becomes turbulent where it would in flight.

## What the walls do

**Blockage.** The model fills part of the section, so the air speeds up around it more than it would in open air. If the mean speed at the model is $V(1 + \varepsilon)$, the true dynamic pressure is $q(1 + \varepsilon)^2 \approx q(1 + 2\varepsilon)$, and coefficients computed with $q$ are too large by the same factor. A rough rule for closed test sections is that $\varepsilon$ is a quarter of the ratio of frontal area to test-section area. In an open jet the stream can spread, and the effect is smaller and of opposite sign.

**Lift interference.** A lifting wing sends air downwards, and solid walls stop it. Take a small wing in a circular test section of radius $r$, area $C = \pi r^2$. Its wake is a pair of trailing vortices of circulation $\Gamma$ at distances $s$ on either side of the axis. The wall is a streamline of the crosswise flow if we add an *image* vortex of opposite sign at distance $r^2/s$ on each side. (The further images on the axis cancel for a symmetric pair.) At the wing each image is a half-infinite vortex and gives a speed $\Gamma/(4\pi d)$ with $d = r^2/s$. Both push *upwards* at the centre:

$$
w = 2\cdot\frac{\Gamma s}{4\pi r^2} = \frac{\Gamma\,(2s)}{4C} .
$$

The lift is $\rho V\Gamma(2s) = \tfrac12\rho V^2SC_L$, with $S$ the wing area, so $\Gamma(2s) = \tfrac12VSC_L$. The wing therefore works at an angle larger by $w/V$:

$$
\Delta\alpha = \frac18\,\frac SC\,C_L, \qquad \Delta C_D = C_L\,\Delta\alpha .
$$

![Left: a wing in a circular test section, seen from behind. The image vortices outside the wall turn opposite to the nearby tip vortices and push the air up at the wing. Right: effect of cooling the gas at fixed Mach number and pressure. The Reynolds number rises, the dynamic pressure stays the same, and the power given to the air falls.](../../../figures/aerospace-engineering/aerodynamics/wall-images-and-cryogenic-gain.svg)

The lift vector is tilted forwards, so the measured drag is too *low*. Both corrections are **added** to the readings in a closed test section, and in an open jet their sign is reversed.

For example, with $r = 1.0\unit{m}$, $S = 0.25\unit{m^2}$ and $C_L = 0.80$, $S/C = 0.0796$. Then $\Delta\alpha = 0.00796\unit{rad} = 0.46^\circ$ and $\Delta C_D = 0.0064$. If the balance reads $C_D = 0.045$ at $4.0^\circ$, the free-air values are $0.051$ at $4.46^\circ$, a change of $14\,\%$ in drag. With a frontal area of $0.05\unit{m^2}$ the blockage is $\varepsilon = 0.004$, and $q$ changes by $0.8\,\%$.

## Checks, mistakes and connections

- **Dimensions.** $\Gamma s/r^2$ is $\mathrm{(m^2/s)(m)/m^2 = m/s}$, a speed.
- **Limit.** For $S/C \to 0$ both corrections vanish: a small model does not feel the walls. But its Reynolds number is small, so model size is a compromise.
- **"Same speed means same flow."** What must agree are $\mathrm{Re}$ and $M$. In the example the cold tunnel copies the flight Mach number at $171\unit{m/s}$ instead of $230\unit{m/s}$.
- **Scaling the forces with the area only.** Different dynamic pressures must be included as well.
- **Forgetting the support.** Struts and stings have drag and disturb the flow. They are measured separately or estimated.
- **Trusting results at low $\mathrm{Re}$.** Stall and friction drag are the most sensitive, because they depend on the boundary layer.

Tunnel data supply the coefficients of [airfoils](airfoils.md) and the maximum lift of [wings with flaps and slats](high-lift-devices.md). The image argument uses the same trailing vortices as [finite wings and induced drag](finite-wings-and-induced-drag.md). Tests of [transonic flight](transonic-flight.md) are among the hardest, since they need both numbers right and the walls disturb them most.
