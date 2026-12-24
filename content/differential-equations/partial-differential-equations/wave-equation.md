---
id: differential-equations/partial-differential-equations/wave-equation
title: Wave equation
summary: The hyperbolic equation describing waves propagating at finite speed, with d'Alembert's solution in one dimension.
prerequisites: [differential-equations/partial-differential-equations/classification-of-pdes]
tags: [pde, hyperbolic, waves]
aliases: [equazione delle onde, "equazione di d'Alembert"]
references:
  - title: "d'Alembert's formula"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/D%27Alembert%27s_formula"
    license: "CC-BY-SA-4.0"
    note: "Date (1747) and the steps of the derivation: characteristic variables, two arbitrary functions, fit to the Cauchy data."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Flick one end of a long rope and a hump runs along it. Each piece of rope only moves up and down, yet the shape travels, at a speed that depends on the rope and not on how you flicked it. The **wave equation** captures this in one statement: *the acceleration of the medium at a point is proportional to the curvature of its shape there.* Where the rope is bent like a hilltop it is pulled down, and where it is bent like a valley it is pulled up. The same law governs small sound waves, light in vacuum and ripples in many other media. This page solves the equation in one dimension for any starting shape and reads off its most important consequence, that signals travel at finite speed.

## The equation

For a field $u(\vec x, t)$ and a constant wave speed $c$, in $\mathrm{m/s}$,

$$
\frac{\partial^2u}{\partial t^2} = c^2\,\nabla^2u ,
\qquad\text{in one dimension}\qquad u_{tt} = c^2\,u_{xx},
$$

where subscripts denote partial derivatives. The field $u$ can be a displacement in metres, a pressure in pascals or a component of the electric field; since it appears once in each term, its units cancel. What remains is $[T]^{-2} = [c]^2[L]^{-2}$, so $c$ is a velocity.

The medium enters only through $c$. For a string of tension $\mathcal T$ and mass per unit length $\mu$, Newton's law for a short piece gives $c = \sqrt{\mathcal T/\mu}$, as derived in [waves on a string](../../mechanics/mechanical-waves/waves-on-a-string.md). For sound, the [acoustic wave equation](../../acoustics/acoustics/acoustic-wave-equation.md) plays the same role.

The equation is linear, so a sum of solutions is a solution: two waves cross and emerge unchanged. It is also unchanged when $t$ is replaced by $-t$, because the time derivative appears twice. A film of an ideal wave run backwards shows another possible wave.

## d'Alembert's solution

**Step 1: change variables.** Since shapes appear to move at speed $c$, use coordinates that move with them: $\xi = x - ct$ and $\eta = x + ct$. The chain rule gives $\partial_x = \partial_\xi + \partial_\eta$ and $\partial_t = -c\,\partial_\xi + c\,\partial_\eta$. Applying each twice,

$$
u_{xx} = u_{\xi\xi} + 2u_{\xi\eta} + u_{\eta\eta}, \qquad u_{tt} = c^2\,(u_{\xi\xi} - 2u_{\xi\eta} + u_{\eta\eta}).
$$

Subtracting, $u_{tt} - c^2u_{xx} = -4c^2\,u_{\xi\eta}$, so the wave equation is simply $u_{\xi\eta} = 0$.

**Step 2: integrate twice.** The equation says that $u_\eta$ does not depend on $\xi$, so it is a function of $\eta$ alone. Integrating over $\eta$ gives a function of $\eta$ plus a "constant" that may still depend on $\xi$:

$$
u(x,t) = f(x - ct) + g(x + ct).
$$

The graph of $f(x - ct)$ is the graph of $f$ shifted to the right by $ct$; that of $g(x + ct)$ is shifted to the left. Every solution on the line is one wave going each way.

**Step 3: fit the initial data.** Let $u(x,0) = \varphi(x)$ and $u_t(x,0) = \psi(x)$. Then $f + g = \varphi$ and $c\,(g' - f') = \psi$. Integrating the second from a fixed point $x_0$, $g - f = \frac1c\int_{x_0}^x\psi(s)\,\dd s + K$. Half the sum and half the difference of the two relations are

$$
g(x) = \frac{\varphi(x)}{2} + \frac{1}{2c}\int_{x_0}^{x}\psi\,\dd s + \frac K2, \qquad
f(x) = \frac{\varphi(x)}{2} - \frac{1}{2c}\int_{x_0}^{x}\psi\,\dd s - \frac K2 .
$$

Evaluate $f$ at $x - ct$ and $g$ at $x + ct$ and add. The constant $K$ cancels and the two integrals join into one:

$$
u(x,t) = \frac{\varphi(x - ct) + \varphi(x + ct)}{2} + \frac{1}{2c}\int_{x-ct}^{x+ct}\psi(s)\,\dd s .
$$

This is **d'Alembert's formula**, found in 1747 for the vibrating string. It also proves uniqueness, since each step was forced.

## Finite propagation speed

The formula shows which initial data matter at a point $x$ and time $t$: the starting shape at the two points $x \pm ct$, and the starting velocity on the interval between them. This interval is the **domain of dependence**. A disturbance outside it has not had time to arrive. Conversely, a disturbance at $x_0$ can be felt only where $|x - x_0| \le ct$.

![Left: a Gaussian bump released from rest at t = 0, and at 5 ms and 10 ms, for a wave speed of 100 m/s. It splits into two bumps of half the height moving apart. Right: the plane of position and time. The two characteristics through the point P, one solid and one dashed, cut the axis at x − ct and x + ct; only initial data on the thick segment between them can influence P.](../../../figures/differential-equations/partial-differential-equations/dalembert-split-and-domain.svg)

In the right half of the figure, the two lines $x \pm ct = \text{const}$ through a point are its **characteristics**. Having two real families of them is what makes the equation [hyperbolic](classification-of-pdes.md). Even a kink in the initial shape survives and travels along a characteristic. In the [heat equation](heat-equation.md), by contrast, kinks are smoothed out at once.

## Worked example: pluck and strike

**Released from rest.** Let $c = 100\unit{m/s}$, $\psi = 0$ and $\varphi(x) = A\,e^{-x^2/a^2}$ with $a = 0.5\unit{m}$, as in the left half of the figure. After $t = 0.01\unit{s}$ the shift is $ct = 1\unit{m}$ and

$$
u(x,t) = \frac A2\left[e^{-(x - ct)^2/a^2} + e^{-(x + ct)^2/a^2}\right].
$$

At $x = 1\unit{m}$ this is $\frac A2\,(1 + e^{-16})$. Since $e^{-16} = 1.1\times10^{-7}$, the left-moving half contributes practically nothing there, and the height is $0.5\,A$. At $t = 0$ the two halves coincide and restore the full bump.

**Struck while flat.** Now let $\varphi = 0$, and let a hammer give the points with $|x| < b = 0.1\unit{m}$ the velocity $V = 2\unit{m/s}$. Once the domain of dependence of a point covers the whole struck zone, the integral equals $V\cdot2b$, so

$$
u = \frac{2bV}{2c} = \frac{bV}{c} = \frac{0.1\times2}{100}\unit{m} = 2\unit{mm}.
$$

The string is left raised by $2\unit{mm}$ on a plateau whose edges spread out at $100\unit{m/s}$. An initial velocity whose integral over the string is not zero therefore leaves a lasting displacement on an infinite string, while an initial shape passes by and leaves nothing. On a real string, reflections from the ends eventually bring it back.

## Boundaries and more dimensions

**A fixed end.** Suppose the string occupies $x > 0$ with $u(0,t) = 0$. Extend the initial data to $x < 0$ as odd functions, $\varphi(-x) = -\varphi(x)$ and likewise for $\psi$, and use d'Alembert's formula on the whole line. At $x = 0$ the two shape terms cancel, and so does the integral over a symmetric interval, so the condition holds at all times. The physical meaning is that an inverted mirror pulse emerges from the wall: a wave [reflects upside down](../../mechanics/mechanical-waves/reflection-and-transmission-of-waves.md) at a fixed end.

**Spherical waves.** In three dimensions a wave that depends only on the distance $r$ satisfies $u_{tt} = c^2\,\frac1r\,(ru)_{rr}$. Multiplying by $r$ shows that $ru$ obeys the one-dimensional equation, so $u = f(r - ct)/r$ is an outgoing solution. Its amplitude falls as $1/r$. The energy per unit area falls as $1/r^2$, which balances the growing area $4\pi r^2$ of the sphere.

## Common mistakes and limits

- **Confusing the two speeds.** $c$ is the speed of the pattern. The medium itself moves at $u_t$, which for the pulse $f(x - ct)$ is $-c\,f'$, usually much smaller.
- **"Waves always keep their shape."** That is special to one dimension, and to plane waves, with constant $c$. Spherical waves weaken, and in a *dispersive* medium, where the speed depends on wavelength, pulses spread out.
- **Giving only the initial shape.** The equation is second order in time, so the initial velocity is needed too.
- **Large amplitudes.** The equation is a linear approximation. For a string it needs slopes $|u_x| \ll 1$; for sound, pressure changes small compared with the ambient pressure.

## Connections

This page builds on the [classification of PDEs](classification-of-pdes.md) and uses [initial data](boundary-and-initial-conditions.md) in their simplest form. For a string of finite length, [separation of variables](separation-of-variables.md) gives the same motion as a sum of [standing waves](../../mechanics/mechanical-waves/standing-waves.md). A wave of a single frequency obeys the [Helmholtz equation](helmholtz-equation.md). Sources are treated with [retarded Green's functions](../greens-functions/retarded-and-advanced-greens-functions.md), and the idea of following characteristics is developed in the [method of characteristics](method-of-characteristics.md).
