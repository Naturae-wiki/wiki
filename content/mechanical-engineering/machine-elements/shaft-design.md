---
id: mechanical-engineering/machine-elements/shaft-design
title: "Shaft design"
summary: "Combined bending and torsion, fatigue at shoulders and keyways, and critical speeds of rotating shafts."
prerequisites: [structural-engineering/strength-of-materials/torsion-of-shafts, structural-engineering/strength-of-materials/yield-criteria, materials-engineering/mechanical-behaviour/fatigue-of-materials]
tags: [shaft, fatigue, keyway, critical-speed, whirling]
aliases: [progetto degli alberi, alberi di trasmissione, velocità critiche flessionali]
references:
  - title: Critical speed
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Critical_speed
    license: CC-BY-SA-4.0
    note: "Checked in words: resonance at the natural frequency, role of unbalance and static deflection, and running above the first critical speed after passing it quickly."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A shaft carries torque from one machine part to another. A gear or pulley on it also pushes sideways, so the shaft bends while it twists. The torque may be perfectly steady, and the sideways force may always point the same way, but the shaft turns under that force. A point on its surface is stretched when it is on one side and compressed half a turn later. At 1500 revolutions per minute this happens 90 000 times an hour, so a rotating shaft is above all a **fatigue** problem. It has a second enemy, which has nothing to do with strength: at certain speeds a slightly unbalanced shaft bows out and whirls violently. A sound design checks both.

## Loads and stresses

Start with the forces. A shaft that transmits the power $P$ (in $\mathrm{W}$) at angular speed $\omega$ (in $\mathrm{rad/s}$) carries the torque $T = P/\omega$ (in $\mathrm{N\,m}$). A gear of pitch diameter $D$ receives a tangential force $F_\text{t} = 2T/D$. With pressure angle $\alpha$, [spur gear teeth](gears-and-gear-trains.md) also push radially with $F_\text{t}\tan\alpha$. The two are perpendicular, so together they load the shaft with $F = F_\text{t}/\cos\alpha$. Treat the shaft as a beam on its bearings and draw the [bending moment diagram](../../structural-engineering/strength-of-materials/shear-and-moment-diagrams.md) $M(x)$ beside the torque diagram.

At the surface of a solid shaft of diameter $d$, [bending](../../structural-engineering/strength-of-materials/stresses-in-beams.md) and [torsion](../../structural-engineering/strength-of-materials/torsion-of-shafts.md) give

$$
\sigma = \frac{32M}{\pi d^3}, \qquad \tau = \frac{16T}{\pi d^3} .
$$

For a steady state of stress the [von Mises criterion](../../structural-engineering/strength-of-materials/yield-criteria.md) combines them as $\sqrt{\sigma^2 + 3\tau^2}$, to be compared with the yield stress $\sigma_Y$.

![Left: a stepped shaft with a gear midway between two bearings 400 mm apart, and below it the bending moment $M$ and the torque $T$, both in N m, along the distance $x$. Lengths are in proportion. Right: radius $|r|$ of the whirling motion of a disc, divided by the offset $e$ of its centre of mass, against speed. Without damping it grows without limit at the critical speed and approaches $e$ far above it.](../../../figures/mechanical-engineering/machine-elements/shaft-loads-and-whirl.svg)

## Fatigue at the critical sections

Shafts have shoulders to locate the parts and keyways to pass on the torque. Both are [stress concentrations](../../structural-engineering/strength-of-materials/stress-concentrations.md). In fatigue their effect is described by the factors $K_\text{f}$ for bending and $K_\text{fs}$ for torsion. These are pure numbers, usually somewhat smaller than the elastic stress concentration factors, because the material is not fully sensitive to a very sharp peak.

Suppose that $M$ and $T$ are constant in time and the shaft rotates. Then the bending stress is fully reversed: it has an amplitude and no mean. The torsional stress has a mean and no amplitude. Using the von Mises combination separately for each part,

$$
\sigma_a = K_\text{f}\,\frac{32M}{\pi d^3}, \qquad
\sigma_m = \sqrt3\,K_\text{fs}\,\frac{16T}{\pi d^3} .
$$

Let $S_e$ be the fatigue limit in reversed bending of the *actual part*, already reduced for its surface finish and size, and $R_m$ the tensile strength. The Goodman line of [fatigue design](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md) joins $S_e$ on the amplitude axis to $R_m$ on the mean axis. If both stresses are multiplied by the safety factor $n$, the point reaches the line:

$$
\frac{n\sigma_a}{S_e} + \frac{n\sigma_m}{R_m} = 1 .
$$

Insert the stresses, take the common factor $16/(\pi d^3)$ out, and solve for $d$:

$$
d = \left[\frac{16\,n}{\pi}\left(\frac{2K_\text{f}M}{S_e} + \frac{\sqrt3\,K_\text{fs}T}{R_m}\right)\right]^{1/3} .
$$

The unknown $d$ also hides on the right, because $S_e$ and the $K$ factors depend on the size and on the fillet radius. In practice one guesses, computes and repeats. The formula must be applied at every suspicious section, since the largest moment and the sharpest notch need not coincide.

## Critical speed

Now place a disc of mass $m$ at the middle of a light shaft. Its centre of mass $G$ lies a small distance $e$ from the shaft centre $C$, because no part is perfectly balanced. When the shaft turns at $\omega$, let it bow by $r$, with $C$ and $G$ on the same radial line. Then $G$ moves on a circle of radius $r + e$. The shaft pulls the disc back with the force $kr$, where $k$ (in $\mathrm{N/m}$) is its bending stiffness, and this force supplies the centripetal acceleration:

$$
kr = m\omega^2(r + e)
\quad\Rightarrow\quad
r = \frac{e\,\omega^2}{\omega_\text{c}^2 - \omega^2}, \qquad \omega_\text{c} = \sqrt{\frac km} .
$$

At $\omega = \omega_\text{c}$, the **critical speed**, the bow would be infinite without damping. This value is also the natural frequency of the disc vibrating sideways on the shaft, so whirling is a form of [resonance](../../mechanics/oscillations/resonance.md) excited by the unbalance. Above $\omega_\text{c}$ the sign of $r$ changes: $G$ now lies between $C$ and the bearing axis. As $\omega \to \infty$, $r \to -e$, and the disc turns about its own centre of mass while the shaft centre circles around it.

The weight of the disc would bend a horizontal shaft by $\delta = mg/k$, so $\omega_\text{c} = \sqrt{g/\delta}$. For simple supports at distance $L$ and a central load, [beam theory](../../structural-engineering/strength-of-materials/beam-deflections.md) gives $k = 48EI/L^3$ with $I = \pi d^4/64$.

## Worked example

A motor delivers $30\unit{kW}$ at $1500$ revolutions per minute, so $T = 191\unit{N\,m}$. The gear in the figure has $D = 120\unit{mm}$ and $\alpha = 20^\circ$. Then $F_\text{t} = 3183\unit{N}$, $F = 3387\unit{N}$, and midway between the bearings $M = FL/4 = 339\unit{N\,m}$. The gear seat is $45\unit{mm}$ in diameter, the rest $40\unit{mm}$. The left shoulder is $160\unit{mm}$ from the bearing, where $M = 271\unit{N\,m}$. Take a steel with $R_m = 600$, $\sigma_Y = 355$ and $S_e = 220\unit{MPa}$; the $K$ factors below are assumed values.

| | Keyway, 45 mm | Shoulder, 40 mm |
|---|---|---|
| $K_\text{f}$, $K_\text{fs}$ | $2.1$, $2.0$ | $1.7$, $1.5$ |
| nominal $\sigma$, $\tau$ | $37.9$, $10.7\unit{MPa}$ | $43.1$, $15.2\unit{MPa}$ |
| $\sigma_a$, $\sigma_m$ | $79.5$, $37.0\unit{MPa}$ | $73.3$, $39.5\unit{MPa}$ |
| $\sigma_a/S_e + \sigma_m/R_m$ | $0.361 + 0.062$ | $0.333 + 0.066$ |
| $n$ in fatigue | $2.36$ | $2.51$ |

The keyway governs, but by little: the shoulder has a smaller moment and also a smaller diameter. With nominal stresses, the static safety factor at the shoulder is $355/50.5 = 7.0$. A designer who checked only yield would badly overestimate the margin.

**Critical speed.** Let the gear have $m = 10\unit{kg}$ and $E = 206\unit{GPa}$. With $d = 40\unit{mm}$ throughout, $k = 1.94\times10^7\unit{N/m}$ and $\omega_\text{c} = 1393\unit{rad/s}$, or $13\,300$ revolutions per minute. The shaft runs at $11\%$ of this. Compare a slender shaft with the same mass, $d = 25\unit{mm}$ and $L = 1.2\unit{m}$. Now $k = 1.10\times10^5\unit{N/m}$, $\delta = 0.89\unit{mm}$ and the critical speed is $1000$ revolutions per minute. At $1500$ it runs above critical with $r = -1.8\,e$, and it must cross the critical speed each time it starts and stops.

## Checks, mistakes and limits

- **Dimensions.** $M/S_e$ has units $\mathrm{N\,m/(N\,m^{-2})} = \mathrm{m^3}$, and its cube root is a length.
- **Limiting cases.** With $M = 0$ and $K_\text{fs} = 1$ the condition becomes $\sqrt3\,\tau = R_m/n$. As $\omega \to 0$, $r \to 0$: slow rotation does not bow the shaft.
- **"The load is steady, so there is no fatigue."** The force is steady in space. The stress in the rotating metal is not.
- **Choosing stronger steel for a deflection problem.** The modulus $E$ is almost the same for all common steels, so $k$ and $\omega_\text{c}$ hardly change. Diameter and span matter: here $\omega_\text{c} \propto d^2/L^{3/2}$.
- **Confusing whirl with gravity bending.** In the whirl described above the shaft keeps its bowed shape as it turns, so this bending stress does not reverse. Bending by a force fixed in space does.
- **Limits of the fatigue formula.** Frequent starts make the torque vary, and then it also has an amplitude. Press fits and corrosion lower the fatigue strength.
- **Limits of the whirl model.** Flexible bearings lower the critical speed. The mass of the shaft adds further critical speeds, and gyroscopic effects shift them for large discs away from midspan.

Stiffness also sets limits of its own: gears need small deflections and [rolling bearings](rolling-bearings.md) small slopes. The seats that hold these parts are specified with [tolerances and fits](tolerances-and-fits.md). Reducing $e$ is the task of [balancing](../mechanisms-and-vibrations/balancing-of-machines.md).
