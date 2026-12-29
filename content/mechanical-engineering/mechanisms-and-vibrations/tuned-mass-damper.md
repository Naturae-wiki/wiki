---
id: mechanical-engineering/mechanisms-and-vibrations/tuned-mass-damper
title: "Tuned mass damper"
summary: "A small oscillator attached to a large one to absorb its vibration, optimal tuning, and use in towers and machines."
prerequisites: [mechanical-engineering/mechanisms-and-vibrations/vibration-isolation, mechanics/oscillations/coupled-oscillators]
tags: [vibration, damping, resonance, absorber]
aliases: [smorzatore a massa accordata, assorbitore dinamico di vibrazioni]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Tuned mass damper"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Tuned_mass_damper
    license: CC-BY-SA-4.0
    note: "Compared: principle, tuning near the resonance, two peaks, energy turned into heat, use on footbridges and towers, pendulum form. The article does not give the optimal tuning formulas."
---

A lightly damped structure pushed at its natural frequency swings more and more, because every push adds energy and little is lost. Stiffening it or giving it more friction is often expensive. There is another way: hang a small mass on it, on a spring chosen so that the small mass *alone* would oscillate at about the same frequency. When the structure moves, the small mass swings widely and lags behind by about a quarter of a cycle, so its spring pulls against the *velocity* of the structure, as a brake would. A damper between the two then turns the energy into heat. This is the **tuned mass damper**: one or two per cent of extra mass that does the work of several per cent of damping. It is used against the sway of towers and footbridges and, without the damper, on machines that run at one fixed speed.

## The model

The structure is a mass $M$ on a spring $K$, with natural frequency $\Omega = \sqrt{K/M}$. Its own damping is neglected at first. A force $F = \mathrm{Re}\,[\hat F e^{\mathrm j\omega t}]$ acts on it, where $\mathrm j$ is the imaginary unit. The absorber is a mass $m$ joined to $M$ by a spring $k$ and a damper $c$. Masses are in $\mathrm{kg}$, stiffnesses in $\mathrm{N/m}$, $c$ in $\mathrm{N\,s/m}$. With displacements $x$ of $M$ and $y$ of $m$, both measured from the ground, these are two [coupled oscillators](../../mechanics/oscillations/coupled-oscillators.md):

$$
M\ddot x = F - Kx + k(y - x) + c(\dot y - \dot x), \qquad
m\ddot y = -k(y - x) - c(\dot y - \dot x) .
$$

In the steady state $x = \mathrm{Re}\,[Xe^{\mathrm j\omega t}]$ and $y = \mathrm{Re}\,[Ye^{\mathrm j\omega t}]$, and each derivative becomes a factor $\mathrm j\omega$. Write $s = k + \mathrm j\omega c$ for the complex stiffness of the connection:

$$
(K - M\omega^2 + s)X - sY = \hat F, \qquad (s - m\omega^2)Y = sX .
$$

Eliminate $Y = sX/(s - m\omega^2)$. Since $s - s^2/(s - m\omega^2) = -s\,m\omega^2/(s - m\omega^2)$,

$$
X = \hat F\,\frac{s - m\omega^2}{(K - M\omega^2)(s - m\omega^2) - s\,m\omega^2} .
$$

## The undamped absorber

With $c = 0$ the numerator is $k - m\omega^2$. It vanishes when the absorber's own frequency $\omega_a = \sqrt{k/m}$ equals the driving frequency, and then $X = 0$: **the driven mass stands still**. The first equation shows why. With $X = 0$ it gives $kY = -\hat F$, so the absorber moves exactly as much as needed for its spring to cancel the applied force at every moment.

This suits a machine driven at a constant frequency. But the system now has two natural frequencies, one on each side of $\Omega$. For $\omega_a = \Omega$ and a mass ratio $\mu = m/M = 0.02$ they are at $0.932\,\Omega$ and $1.073\,\Omega$. If the frequency drifts to one of them, the vibration is again very large. Wind or footsteps contain many frequencies, so for them the absorber needs damping.

## Optimal tuning

Define the tuning $f = \omega_a/\Omega$, the absorber's damping ratio $\zeta = c/(2m\omega_a)$ and the frequency ratio $r = \omega/\Omega$. Dividing the numerator and denominator above by suitable factors gives the amplification $A = |X|/(\hat F/K)$, with $\hat F$ taken real:

$$
A = \left|\frac{(f^2 - r^2) + 2\mathrm j\zeta fr}{(1 - r^2)(f^2 - r^2) - \mu f^2r^2 + 2\mathrm j\zeta fr\,\left[1 - (1 + \mu)r^2\right]}\right| .
$$

![Left: the structure, mass M on spring K, carries the absorber m on spring k and damper c. Right: amplification of the structure for a mass ratio 0.05, tuned to $f = 1/(1 + \mu)$, with three damping ratios of the absorber; the dotted line is the structure without absorber. All the damped curves pass through the points P and Q. With $\zeta = 0.134$ the two humps are just about at the height of these points.](../../../figures/mechanical-engineering/mechanisms-and-vibrations/tuned-mass-damper-response.svg)

**Two fixed points.** The figure shows that all curves cross at two points $P$ and $Q$, whatever $\zeta$. To find them, compare the two extremes $\zeta = 0$ and $\zeta \to \infty$ (absorber locked to the structure). $A$ is the same for all $\zeta$ where these two agree in size. They agree with equal sign only at $r = 0$, and with opposite signs where

$$
\frac{f^2 - r^2}{(1 - r^2)(f^2 - r^2) - \mu f^2r^2} = -\frac{1}{1 - (1 + \mu)r^2} .
$$

Multiplying out and collecting powers of $r$,

$$
(2 + \mu)\,r^4 - 2\left[1 + (1 + \mu)f^2\right]r^2 + 2f^2 = 0 .
$$

The two roots $r_1^2$ and $r_2^2$ are the points $P$ and $Q$.

**Equal heights.** The curve cannot be brought below either point, so the best tuning makes them equally high. Their heights follow from the locked case, $1/|1 - (1 + \mu)r^2|$. One point lies below the resonance of the locked system and the other above, so equal height means $1 - (1 + \mu)r_1^2 = -[1 - (1 + \mu)r_2^2]$, that is $r_1^2 + r_2^2 = 2/(1 + \mu)$. The quadratic gives the same sum as $2[1 + (1 + \mu)f^2]/(2 + \mu)$. Equating,

$$
1 + (1 + \mu)f^2 = \frac{2 + \mu}{1 + \mu} = 1 + \frac{1}{1 + \mu}
\quad\Longrightarrow\quad \boxed{f = \frac{1}{1 + \mu}} .
$$

The absorber is tuned slightly *below* the structure. The product of the roots is $2f^2/(2 + \mu)$, so half their difference, $d$, satisfies

$$
d^2 = \frac{1}{(1 + \mu)^2} - \frac{2}{(2 + \mu)(1 + \mu)^2} = \frac{\mu}{(2 + \mu)(1 + \mu)^2} .
$$

The height at the points is $1/[(1 + \mu)d]$, which is

$$
A_\text{opt} = \sqrt{1 + \frac2\mu} .
$$

**Damping.** Too little leaves two tall peaks; too much locks the masses together and gives one tall peak again. The best choice puts the maxima close to $P$ and $Q$. Requiring a horizontal tangent at each point gives two slightly different values, and their usual compromise, quoted here without the algebra, is

$$
\zeta_\text{opt} = \sqrt{\frac{3\mu}{8(1 + \mu)}} .
$$

For $\mu = 0.05$ this gives $\zeta = 0.134$ and a maximum of $6.41$, against $A_\text{opt} = 6.40$. For comparison, a single oscillator with the damping ratio $1/(2A_\text{opt})$ would have about the same peak: $7.8\%$ here.

## Worked example: a footbridge

One mode of a footbridge moves an effective mass $M = 40\unit t$ at $2.0\unit{Hz}$, a frequency that walking can excite, and has a damping ratio of $0.5\%$. Then $K = M\Omega^2 = 6.32\times10^6\unit{N/m}$. A force of amplitude $300\unit N$ would shift it statically by $0.0475\unit{mm}$. At resonance the factor is $1/(2\cdot0.005) = 100$, so the amplitude is $4.7\unit{mm}$ and the acceleration $0.75\unit{m/s^2}$.

Add $\mu = 0.02$, that is $m = 800\unit{kg}$. The formulas give:

- $f = 1/1.02 = 0.980$, so the absorber alone has a frequency of $1.96\unit{Hz}$ and $k = m\omega_a^2 = 1.21\times10^5\unit{N/m}$;
- $\zeta_\text{opt} = 0.0857$ and $c = 2\zeta m\omega_a = 1.69\times10^3\unit{N\,s/m}$.

Including the bridge's own damping, the exact solution has a maximum amplification of $9.3$. The amplitude falls to $0.44\unit{mm}$ and the acceleration to $0.075\unit{m/s^2}$, about a tenth. The price is the **stroke**: the absorber moves relative to the bridge by up to $2.3\unit{mm}$, about five times the motion of the bridge, and must have room for it.

For a slow tower a spring would sag too much, so the mass is often hung as a pendulum. At $0.15\unit{Hz}$ the length is $g/\omega_a^2 = 11\unit m$.

## Checks, mistakes and limits

- **No absorber.** For $\mu \to 0$, $A_\text{opt} \to \infty$, the undamped resonance.
- **Diminishing returns.** For small $\mu$ the peak falls as $\sqrt{2/\mu}$: to halve it, the mass must be about four times larger.
- **"The heavier the damper $c$, the better."** Past the optimum the peak grows again, because a locked absorber dissipates nothing.
- **Poor tuning.** In the example a $5\%$ error in $\omega_a$, on either side, raises the peak from $9.3$ to about $14.5$. The frequency of the real structure must be measured, for example by [experimental modal analysis](experimental-modal-analysis.md), and the absorber adjusted.
- **Expecting it to work everywhere.** It treats *one* mode, and only if it is mounted where that mode moves. At a node it does nothing. Against forces far from resonance, or a short shock that ends before the absorber has started to swing, it helps little.

The formulas above hold for a sinusoidal force on an undamped structure. A shaking base, a random load or a criterion based on acceleration changes the optimum slightly. Unlike [vibration isolation](vibration-isolation.md), which blocks the path of the vibration, the tuned mass damper acts on the vibrating body itself.
