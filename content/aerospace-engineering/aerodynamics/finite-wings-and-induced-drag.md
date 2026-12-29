---
id: aerospace-engineering/aerodynamics/finite-wings-and-induced-drag
title: Finite wings and induced drag
summary: Wing-tip vortices, downwash, Prandtl's lifting line, and why gliders have long narrow wings.
prerequisites: [aerospace-engineering/aerodynamics/thin-airfoil-theory]
tags: [finite-wing, induced-drag, lifting-line, aspect-ratio, aerodynamics]
aliases: [ali di allungamento finito, resistenza indotta, linea portante di Prandtl]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Lift-induced drag"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lift-induced_drag
    license: CC-BY-SA-4.0
    note: "Checked: induced drag from lift, span and dynamic pressure, its coefficient with span efficiency, fall as 1/V^2, tip vortices from the pressure difference, elliptic loading best for a planar wing."
  - title: "Lifting-line theory"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lifting-line_theory
    license: CC-BY-SA-4.0
    note: "Checked: downwash integral, equation for the circulation, lift integral, lift slope with factor 1/(1+2/AR), limits for sweep, low aspect ratio and compressibility."
---

A wing section in ideal flow has lift and no drag. A real wing has ends, and the ends change this. The pressure below a lifting wing is higher than above it, so near the tips air is drawn round from the lower to the upper surface. Behind the wing this sideways motion leaves a sheet of swirling air that rolls up into two strong **wing-tip vortices**. Between them the air moves down. The wing flies in this downward motion, called **downwash**, and it meets the air at a smaller angle than the one at which it is set. Its force is tilted slightly backwards, and the backward part is **induced drag**. It is present even without friction: it is the price of making lift with a wing of limited span.

## The wing as a line of circulation

Let $b$ be the span in $\mathrm{m}$ (tip to tip), $S$ the wing area in $\mathrm{m^2}$, $V$ the flight speed and $\rho$ the air density. The **aspect ratio** is

$$
A\!R = \frac{b^2}{S} ,
$$

which equals $b/c$ for a rectangular wing of chord $c$. Long, narrow wings have a large aspect ratio.

[Thin airfoil theory](thin-airfoil-theory.md) replaces a section by vortices with total circulation $\Gamma$, and the lift per unit span is $L' = \rho V\Gamma$ (see [airfoils](airfoils.md)). Prandtl's **lifting line** places all this circulation on one straight line along the span, with a value $\Gamma(y)$ in $\mathrm{m^2/s}$ that varies from $y = -b/2$ to $y = b/2$ and is zero at the tips.

A vortex line cannot end in the fluid. Where $\Gamma$ changes by $\dd\Gamma$, a vortex of that strength must leave the line and trail downstream. A straight vortex that starts at the wing and extends far downstream is half of an infinite one, so at a distance $r$ from its starting point, across the stream, it induces half the usual speed: $\dd\Gamma/(4\pi r)$. Adding all the trailing vortices, the downwash at the station $y_0$, positive downwards, is

$$
w(y_0) = \frac{1}{4\pi}\int_{-b/2}^{b/2}\frac{\dd\Gamma/\dd y}{y_0 - y}\,\dd y ,
$$

where the integral is a principal value. The sign is right: on the outer right wing $\Gamma$ falls and $y > y_0$, so both factors are negative and the contribution is downwards.

## From downwash to drag

The stream $V$ and the downwash $w$ add up to a local stream inclined downwards by the **induced angle** $\alpha_\mathrm{i}$. Since $w$ is much smaller than $V$, $\alpha_\mathrm{i} \approx w/V$ in radians. The section produces its force perpendicular to the local stream.

![Velocities and forces at a wing section, with the induced angle enlarged to 14 degrees. The downwash inclines the local stream, and the section force is perpendicular to that stream. Its component along the free stream is the induced drag.](../../../figures/aerospace-engineering/aerodynamics/downwash-tilts-lift.svg)

The section therefore works at the effective angle $\alpha - \alpha_\mathrm{i}$, and its drag per unit span is $D'_\mathrm{i} = L'\alpha_\mathrm{i} = \rho w\Gamma$. If each section behaves like a thin airfoil with zero-lift angle $\alpha_0$, then $c_l = 2\Gamma/(Vc) = 2\pi(\alpha - \alpha_0 - \alpha_\mathrm{i})$, or

$$
\Gamma(y) = \pi Vc(y)\left[\alpha(y) - \alpha_0(y) - \frac{w(y)}{V}\right] .
$$

This is Prandtl's equation. The unknown $\Gamma$ appears on both sides, because $w$ depends on the whole distribution.

## Solving it: the elliptic loading is best

Replace $y$ by an angle, $y = \tfrac b2\cos\theta$ with $0 \le \theta \le \pi$, and write the circulation as a sine series, which is zero at both tips:

$$
\Gamma = 2bV\sum_{n=1}^{\infty}A_n\sin n\theta .
$$

**Downwash.** Here $(\dd\Gamma/\dd y)\,\dd y = 2bV\sum nA_n\cos n\theta\,\dd\theta$ and $y_0 - y = \tfrac b2(\cos\theta_0 - \cos\theta)$. As $y$ increases, $\theta$ goes from $\pi$ to $0$; swapping the limits changes the sign, so

$$
w = \frac{V}{\pi}\sum_n nA_n\int_0^{\pi}\frac{\cos n\theta}{\cos\theta - \cos\theta_0}\,\dd\theta = V\sum_n nA_n\frac{\sin n\theta_0}{\sin\theta_0} .
$$

The last step uses the standard Glauert integral, whose value is $\pi\sin n\theta_0/\sin\theta_0$.

**Lift.** With $|\dd y| = \tfrac b2\sin\theta\,\dd\theta$,

$$
L = \rho V\int\Gamma\,\dd y = \rho V^2b^2\int_0^{\pi}\sum_n A_n\sin n\theta\,\sin\theta\,\dd\theta = \frac{\pi}{2}\rho V^2b^2A_1 ,
$$

because $\int_0^\pi\sin n\theta\sin m\theta\,\dd\theta$ is $\pi/2$ for $n = m$ and zero otherwise. Dividing by $\tfrac12\rho V^2S$ gives $C_L = \pi A\!R\,A_1$.

**Drag.** In $D_\mathrm{i} = \rho\int w\Gamma\,\dd y$ the factor $\sin\theta$ cancels, and the same integral leaves

$$
D_\mathrm{i} = \rho V^2b^2\cdot\frac{\pi}{2}\sum_n nA_n^2 , \qquad C_{D\mathrm{i}} = \pi A\!R\sum_n nA_n^2 .
$$

Taking $A_1^2$ out of the sum and using $A_1 = C_L/(\pi A\!R)$,

$$
C_{D\mathrm{i}} = \frac{C_L^2}{\pi e A\!R}, \qquad \frac1e = 1 + \sum_{n\ge2}n\left(\frac{A_n}{A_1}\right)^2 .
$$

The number $e$ is the **span efficiency**. Each term in the sum is positive or zero, so $e \le 1$: for given lift, speed and span, drag is least when only $A_1$ is present. Then $\Gamma = \Gamma_0\sin\theta = \Gamma_0\sqrt{1 - (2y/b)^2}$, an **elliptic loading**, and $w = VA_1$ is the same all along the span.

![Lifting-line results for the same lift and span. Solid: elliptic loading, with uniform downwash. Dashed: an untwisted rectangular wing of aspect ratio 8, which carries more lift near the tips and has weaker downwash at the centre and stronger downwash at the tips. Both are scaled by the elliptic values at mid-span.](../../../figures/aerospace-engineering/aerodynamics/lifting-line-loadings.svg)

The optimum is flat. For the rectangular wing in the figure the computed efficiency is $e = 0.937$, so its induced drag is only $6.8\,\%$ above the minimum.

Downwash also lowers the lift slope. With elliptic loading of an untwisted wing, $C_L = 2\pi(\alpha - \alpha_0 - C_L/(\pi A\!R))$. Collecting $C_L$,

$$
C_L = \frac{2\pi}{1 + 2/A\!R}\,(\alpha - \alpha_0) .
$$

## Worked example: why gliders have long wings

A glider of mass $500\unit{kg}$ has $S = 10.8\unit{m^2}$ and flies level with its weight, $L = 4903\unit{N}$, at $V = 30\unit{m/s}$ in air of density $1.225\unit{kg/m^3}$. Compare a span of $18\unit{m}$ with one of $9\unit{m}$ at the same area, both with elliptic loading. The dynamic pressure is $q = 551\unit{Pa}$ and $C_L = 4903/(551\cdot10.8) = 0.824$ in both cases.

| | $b = 18\unit{m}$ | $b = 9\unit{m}$ |
|---|---|---|
| mean chord $S/b$ | $0.6\unit{m}$ | $1.2\unit{m}$ |
| aspect ratio | $30$ | $7.5$ |
| induced angle $C_L/(\pi A\!R)$ | $0.50^\circ$ | $2.00^\circ$ |
| downwash $w$ | $0.26\unit{m/s}$ | $1.05\unit{m/s}$ |
| $C_{D\mathrm{i}}$ | $0.0072$ | $0.0288$ |
| induced drag | $43\unit{N}$ | $171\unit{N}$ |
| angle $\alpha - \alpha_0$ needed | $8.0^\circ$ | $9.5^\circ$ |

Halving the span multiplies the induced drag by four. If friction and pressure drag add, say, $0.010$ to the coefficient in both cases, the lift-to-drag ratio is $48$ for the long wing and $21$ for the short one.

## Checks, mistakes and connections

Writing the drag with forces instead of coefficients makes its meaning clearer:

$$
D_\mathrm{i} = \frac{1}{\pi e\,\tfrac12\rho V^2}\left(\frac Lb\right)^2 .
$$

- **Dimensions.** $(\mathrm{N/m})^2$ divided by $\mathrm{N/m^2}$ gives $\mathrm{N}$.
- **Limit.** For $A\!R \to \infty$ at fixed $C_L$ the induced drag coefficient vanishes and the lift slope returns to $2\pi$, the result for a section.
- **"Aspect ratio sets the drag force."** At given lift, speed and density, the *span* does. Reducing the chord at the same span raises $A\!R$ but leaves $D_\mathrm{i}$ unchanged for the same $e$, because $C_L$ rises too.
- **"Induced drag grows with speed."** At fixed lift it falls as $1/V^2$. It matters most in slow flight.
- **"Induced drag is friction in the tip vortices."** It appears in a theory without viscosity. The work done against it becomes kinetic energy of the air left moving behind the wing.
- **Limits of the theory.** The lifting line assumes attached flow, low Mach number, little sweep and a moderate to large aspect ratio. Short or strongly swept wings need a theory that spreads the vortices over the surface.
- **Why not an unlimited span?** Longer wings suffer larger bending moments at the root and need a heavier structure, and narrow chords lower the Reynolds number. Real designs are compromises.

The formula for $C_{D\mathrm{i}}$ supplies the lift-dependent part of the drag polar in [steady flight performance](../flight-mechanics/steady-level-flight.md). The effect of sweep and of high Mach number is treated in [transonic flight](transonic-flight.md).
