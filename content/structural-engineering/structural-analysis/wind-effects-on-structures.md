---
id: structural-engineering/structural-analysis/wind-effects-on-structures
title: "Wind effects on structures"
summary: "Wind pressure on buildings, gusts, vortex shedding, and what brought down the Tacoma Narrows bridge."
prerequisites: [structural-engineering/structural-analysis/structural-loads-and-safety, fluid-dynamics/viscous-fluids/lift-and-drag]
tags: [wind-load, gusts, vortex-shedding, flutter]
aliases: [azione del vento sulle strutture, distacco dei vortici, instabilità aeroelastica]
references:
  - title: "Tacoma Narrows Bridge (1940)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Tacoma_Narrows_Bridge_(1940)
    license: CC-BY-SA-4.0
    note: "Checked: dates, wind of 64 km/h, 853 m span, 2.4 m plate girders, twisting mode at 0.2 Hz, Strouhal number 0.20, shedding near 1 Hz, and flutter rather than resonance as the cause."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Wind loads a structure in three different ways. It pushes and sucks, as on a hand held out of a car window. It pushes unevenly in time, because it comes in gusts and because the wake behind the structure can beat in a regular rhythm. And if the structure moves, the motion changes the wind forces, which may then feed the motion. The first effect decides the strength of most buildings. The second matters for tall and slender ones. The third destroyed the first Tacoma Narrows bridge.

## Pressure on a building

Far from the building the air has density $\rho$, about $1.25\unit{kg/m^3}$, and speed $U$, in $\mathrm{m/s}$. Bringing it to rest raises the pressure by the **dynamic pressure** of [Bernoulli's principle](../../fluid-dynamics/ideal-fluids/bernoullis-principle.md),

$$
q = \tfrac12\rho U^2 ,
$$

in $\mathrm{Pa}$. At $30\unit{m/s}$, $q = 563\unit{Pa}$. The pressure at any point of the surface, measured from that of the undisturbed air, is written $p = C_p\,q$, with $C_p$ a dimensionless **pressure coefficient** found in wind tunnels.

On the windward wall the air is slowed and $C_p$ is positive, about $+0.8$ on average. The flow cannot turn the sharp corners. It separates, and the side walls, the leeward wall and often the roof lie in regions of low pressure with $C_p < 0$. They are **sucked outward**. Along the wind the push and the suction act in the same direction, so for the building in the figure the overall coefficient is $0.8 - (-0.5) = 1.3$. This is the drag coefficient of [lift and drag](../../fluid-dynamics/viscous-fluids/lift-and-drag.md) without the friction, which is small here.

![Left: mean wind speed against height for the same regional wind over open country (roughness length 0.05 m, 25 m/s at 10 m) and over a suburb (0.3 m). Right: typical mean pressure coefficients on the walls of a building seen from above. The windward wall is pushed in and the other three are sucked out.](../../../figures/structural-engineering/structural-analysis/wind-profile-and-pressures.svg)

## Height and gusts

The ground slows the air. In strong winds, up to roughly a hundred metres, the mean speed follows a logarithmic law,

$$
U(z) = \frac{u_*}{\kappa}\ln\frac{z}{z_0}, \qquad \kappa = 0.40 ,
$$

where $z$ is the height, $u_*$ the friction velocity in $\mathrm{m/s}$, and $z_0$ the **roughness length** in metres, larger where there are more obstacles.

Around the mean, taken over about ten minutes, the speed fluctuates. Write $u(t) = U + u'(t)$, and let $\sigma_u$ be the standard deviation of $u'$. The **turbulence intensity** is $I_u = \sigma_u/U$. Over uniform terrain $\sigma_u \approx 2.5u_* = u_*/\kappa$, and dividing by the logarithmic law gives $I_u \approx 1/\ln(z/z_0)$: gusts are relatively stronger near the ground and over rough terrain.

The pressure of a gust is $\tfrac12\rho(U + u')^2$. For $u' \ll U$ the square is about $U^2 + 2Uu'$, so

$$
q_\text{peak} \approx \tfrac12\rho U^2\,(1 + 2g_pI_u) .
$$

The peak factor $g_p$ says how many standard deviations a design gust exceeds the mean. With $g_p = 3.5$ the bracket is $1 + 7I_u$. The factor $2$ comes from the square: a gust that is $10\%$ faster gives about $20\%$ more pressure.

**Example.** A building in a suburb, $60\unit{m}$ high and $30\unit{m}$ wide across the wind, stands where $z_0 = 0.3\unit{m}$ and $U(60\unit{m}) = 28.34\unit{m/s}$, as in the figure. Then

$$
\tfrac12\rho U^2 = 502\unit{Pa}, \qquad I_u = \frac{1}{\ln 200} = 0.189, \qquad q_\text{peak} = 502\times2.32 = 1165\unit{Pa} .
$$

Taking this value over the full height, which is on the safe side, the force is $1.3\times1165\times(60\times30) = 2.7\unit{MN}$. It acts at mid-height and overturns with a moment of $82\unit{MN\,m}$. The mean wind alone would give $1.2\unit{MN}$. Design codes apply further factors, as described in [structural loads and safety](structural-loads-and-safety.md).

A gust does not strike a whole facade at once, which lowers the effective load. A flexible building can respond to the part of the turbulence near its natural frequency, which raises it. For stiff buildings the gust load can be treated as static.

## Vortex shedding

Behind a bluff body, such as a chimney, vortices often leave from the two sides in turn. Each one pulls the body sideways, so the force is **across** the wind and alternates with frequency

$$
f_s = \mathrm{St}\,\frac UD ,
$$

where $D$ is the width across the wind, in metres, and $\mathrm{St}$ is the **Strouhal number**, dimensionless, near $0.2$ for a circular cylinder over a wide range of [Reynolds numbers](../../fluid-dynamics/viscous-fluids/reynolds-number.md). [Resonance](../../mechanics/oscillations/resonance.md) occurs when $f_s$ equals a natural frequency $f_1$, at the critical speed

$$
U_\text{crit} = \frac{f_1D}{\mathrm{St}} .
$$

A steel chimney with $D = 3\unit{m}$ and $f_1 = 0.5\unit{Hz}$ has $U_\text{crit} = 7.5\unit{m/s}$. That is a moderate wind, so the danger is fatigue from very many cycles rather than one great storm. Near this speed the moving body can capture the shedding (**lock-in**), which widens the range. The amplitude is limited, since shedding becomes disorganised when the motion reaches a sizeable fraction of $D$. Helical fins on the upper part spoil the rhythm, and a [tuned mass damper](../../mechanical-engineering/mechanisms-and-vibrations/tuned-mass-damper.md) absorbs the motion.

## Tacoma Narrows: motion that feeds itself

The bridge opened on 1 July 1940 with a main span of $853\unit{m}$. Its deck was stiffened by solid plate girders only $2.4\unit{m}$ deep. On 7 November 1940, in a wind of about $64\unit{km/h}$ ($18\unit{m/s}$), the deck began to twist at $0.2\unit{Hz}$ and the span fell.

The accident is often presented as resonance with vortex shedding. The numbers do not agree. With $\mathrm{St} = 0.20$ and $D = 2.4\unit{m}$, shedding at $18\unit{m/s}$ has $f_s \approx 1.5\unit{Hz}$ (the source cited gives about $1\unit{Hz}$), several times the frequency of the motion. The two would match at $2.4\unit{m/s}$, a light breeze.

The accepted explanation is **flutter** of the twisting mode, with no external rhythm needed. Consider unit length of deck, of width $B$, twisting by a small angle $\theta$. Let $J$ be its moment of inertia per unit length, in $\mathrm{kg\,m}$, $c$ its structural damping and $k_\theta$ its stiffness. The wind moment depends on the motion. In the simplest model its part in phase with the twisting *velocity* is $\tfrac12\rho U^2B^2A\,(B\dot\theta/U)$, with $A$ a dimensionless coefficient that depends on the shape of the deck. Moving it to the left,

$$
J\ddot\theta + \left(c - \tfrac12\rho UB^3A\right)\dot\theta + k_\theta\theta = 0 .
$$

For a streamlined deck $A$ may be negative, and wind then adds damping. For the H-shaped section of Tacoma it was positive in the range that mattered. The bracket vanishes at

$$
U_c = \frac{2c}{\rho AB^3} .
$$

Above $U_c$ the damping is negative, and any small twist grows exponentially **at the natural frequency of the deck**. Energy comes from a steady wind.

![Left: the shedding frequency for a girder depth of 2.4 m grows in proportion to the wind speed and at the collapse wind lies about seven times above the 0.2 Hz twisting motion. Right: free twisting of a deck in the simple flutter model at half the critical speed, where it dies out, and at 1.5 times the critical speed, where it grows. Dashed lines are the envelopes.](../../../figures/structural-engineering/structural-analysis/shedding-frequency-and-flutter.svg)

**An invented deck.** Take $B = 12\unit{m}$, $J = 2.0\times10^5\unit{kg\,m}$, $f = 0.20\unit{Hz}$, damping ratio $\zeta = 0.005$ and $A = 0.2$. Then $c = 2\zeta J(2\pi f) = 2513\unit{kg\,m/s}$ and $U_c = 11.6\unit{m/s}$. At $18\unit{m/s}$ the net damping ratio is $\zeta(1 - U/U_c) = -0.0027$, and the amplitude doubles in $\ln2/(2\pi\times0.0027) \approx 40$ cycles, a little over three minutes. In reality $A$ varies with $U/(fB)$ and with amplitude, so it must be measured on models.

## Checks and common mistakes

- **Dimensions.** $\rho UB^3$ is $\mathrm{kg\,m/s}$, the same as $c$: a moment per unit length divided by an angular velocity.
- **Limiting case.** With $U = 0$ the flutter equation is an ordinary [damped oscillator](../../mechanics/oscillations/damped-oscillator.md).
- **Doubling the speed doubles the load.** It gives four times the pressure.
- **Thinking only of pushing.** Roofs and cladding often fail by suction, which is strongest near edges and corners. Pressure *inside* the building must be added too.
- **Treating flutter as resonance.** Resonance needs a matching frequency and has a peak at one speed. Flutter needs a speed above a threshold and grows worse beyond it. Damping helps against both.

The replacement at Tacoma used a deep, heavy truss. Many later long spans use streamlined box decks, tested in wind tunnels: see [bridges](bridges.md). The aeronautical version of the same instability is treated in [aircraft structures and flutter](../../aerospace-engineering/flight-mechanics/aircraft-structures-and-flutter.md).
