---
id: differential-equations/partial-differential-equations/helmholtz-equation
title: Helmholtz equation
summary: The eigenvalue equation for the Laplacian that results from separating time in the wave equation, with plane and spherical wave solutions.
prerequisites: [differential-equations/partial-differential-equations/laplace-and-poisson-equations]
tags: [pde, waves, eigenvalue-problem]
aliases: [equazione di Helmholtz]
references:
  - title: "Helmholtz equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Helmholtz_equation"
    license: "CC-BY-SA-4.0"
    note: "Eigenvalue form for the Laplacian, k = ω/c, Bessel functions for the circular membrane, and the need for a radiation condition at infinity."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Sing a slow scale in a small tiled bathroom and a few notes suddenly boom. The room answers strongly only at certain frequencies, for which a wave fits exactly between its walls. The **Helmholtz equation** is the tool for such questions. It is what remains of the [wave equation](wave-equation.md) when everything oscillates at one frequency: time drops out, and what is left describes the *shape* of the vibration in space. The picture to keep in mind is a long-exposure photograph of a vibrating drum, which shows where the motion is large and where the skin stays still, but not the rapid oscillation itself.

## From the wave equation to a spatial equation

Let $u(\vec x, t)$ obey $u_{tt} = c^2\nabla^2u$ with wave speed $c$ in $\mathrm{m/s}$. Look for solutions that oscillate everywhere at the same angular frequency $\omega$, in $\mathrm{rad/s}$:

$$
u(\vec x, t) = \mathrm{Re}\left[\psi(\vec x)\,e^{-i\omega t}\right].
$$

The complex amplitude $\psi$ holds both the size and the phase of the oscillation at each point. Two time derivatives multiply by $(-i\omega)^2 = -\omega^2$, so $-\omega^2\psi = c^2\nabla^2\psi$, or

$$
\nabla^2\psi + k^2\psi = 0, \qquad k = \frac\omega c .
$$

This is the **Helmholtz equation**. The constant $k$ is the *wave number*, in $\mathrm{rad/m}$, related to the wavelength by $k = 2\pi/\lambda$. Both terms have the units of $\psi$ divided by $\mathrm{m^2}$. With a source oscillating at the same frequency the equation becomes $\nabla^2\psi + k^2\psi = -f(\vec x)$.

Nothing is lost by treating one frequency at a time: the equation is linear, and a general signal is a superposition of frequencies through the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md).

## Closed regions: only certain frequencies fit

In a bounded region $\Omega$ with $\psi = 0$ on the boundary (a clamped drum skin) or $\partial\psi/\partial n = 0$ (sound pressure at a rigid wall), a source-free solution other than zero exists only for special values $k_1^2, k_2^2, \dots$ These are the eigenvalues of the operator $-\nabla^2$, and the corresponding $\psi_n$ are the **normal modes**. The allowed frequencies are $f_n = c\,k_n/(2\pi)$.

Two properties follow from integration by parts.

**The eigenvalues are not negative.** Multiply $-\nabla^2\psi = k^2\psi$ by $\psi$, taken real, and integrate over the region. The [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) gives

$$
k^2\int_\Omega\psi^2\,\dd V = \int_\Omega|\nabla\psi|^2\,\dd V - \oint_{\partial\Omega}\psi\,\frac{\partial\psi}{\partial n}\,\dd A ,
$$

and the boundary term vanishes for either condition. So $k^2 \ge 0$, and the frequencies are real.

**Different modes are orthogonal.** For two modes, form $\int(\psi_m\nabla^2\psi_n - \psi_n\nabla^2\psi_m)\,\dd V$. It is again a boundary integral that vanishes. Using the equation it also equals $(k_m^2 - k_n^2)\int\psi_m\psi_n\,\dd V$. If $k_m \ne k_n$, then $\int\psi_m\psi_n\,\dd V = 0$. This is the many-dimensional version of a [Sturm–Liouville problem](../ordinary-differential-equations/sturm-liouville-problems.md), and it allows any vibration to be split into modes.

![Left: pressure amplitude between two rigid walls 5 m apart, for solutions that start flat at the left wall. At 25 Hz (dashed) and 45 Hz (dotted) the curve arrives tilted at the right wall, which a rigid wall forbids; at 34.3 Hz (solid) it arrives flat and is a mode. Right: four modes on the floor plan of a 5 m by 4 m room, with the nodal lines dashed and the signs of the pressure marked.](../../../figures/differential-equations/partial-differential-equations/helmholtz-room-modes.svg)

The left half of the figure shows the mechanism. The equation $\psi'' + k^2\psi = 0$ can be integrated from the left wall for any $k$; the second wall is what rejects almost all of them.

## Worked example: the low notes of a room

A rectangular room has rigid walls and sides $L_x = 5\unit{m}$, $L_y = 4\unit{m}$, $L_z = 3\unit{m}$. The speed of sound is $c = 343\unit{m/s}$. Try a product of cosines,

$$
\psi = \cos\frac{l\pi x}{L_x}\,\cos\frac{m\pi y}{L_y}\,\cos\frac{n\pi z}{L_z}, \qquad l, m, n = 0, 1, 2, \dots
$$

Each factor has zero slope at both of its walls, so the boundary condition holds. The Laplacian multiplies $\psi$ by $-\pi^2(l^2/L_x^2 + m^2/L_y^2 + n^2/L_z^2)$, which must equal $-k^2$. Since $f = ck/(2\pi)$,

$$
f_{lmn} = \frac c2\sqrt{\frac{l^2}{L_x^2} + \frac{m^2}{L_y^2} + \frac{n^2}{L_z^2}} .
$$

The case $(0,0,0)$ is a uniform pressure, with no oscillation. The lowest frequencies after it are:

| $(l, m, n)$ | $f$ in Hz | description |
|---|---|---|
| $(1,0,0)$ | $34.3$ | along the length |
| $(0,1,0)$ | $42.9$ | across the width |
| $(1,1,0)$ | $54.9$ | diagonal pattern on the floor |
| $(0,0,1)$ | $57.2$ | floor to ceiling |
| $(1,0,1)$ | $66.7$ | length and height |
| $(2,0,0)$ | $68.6$ | two nodal planes along the length |

**Check.** For $(1,0,0)$ the wavelength is $343/34.3 = 10\unit{m}$, so exactly half a wave fits in the $5\unit{m}$ length. Most of the frequencies are not whole-number multiples of the lowest, unlike those of a [string](../../mechanics/mechanical-waves/normal-modes-of-a-string.md). At low frequency they are far apart, so some bass notes are boosted and others are not. A smaller room raises them all: halving every side doubles every frequency.

## Open space: plane and spherical waves

Without walls every $k > 0$ is allowed.

**Plane waves** are $\psi = e^{i\vec k\cdot\vec x}$ for any vector $\vec k$ of length $k$. Each derivative $\partial_x$ brings down $ik_x$, so $\nabla^2\psi = -|\vec k|^2\psi$.

**Spherical waves** depend only on the distance $r$ from a point. Write $\psi = \chi(r)/r$. The radial Laplacian is $\nabla^2\psi = \frac1r\,(r\psi)'' = \chi''/r$, so $\chi'' + k^2\chi = 0$ and $\chi = e^{\pm ikr}$. With the time factor $e^{-i\omega t}$, the phase of $e^{ikr}/r$ is $kr - \omega t$. A point of constant phase moves outwards at speed $\omega/k = c$, so $e^{+ikr}/r$ is the wave leaving a source and $e^{-ikr}/r$ a wave converging on it.

For a unit point source, $\nabla^2\psi + k^2\psi = -\delta(\vec x)$, the outgoing solution is

$$
\psi = \frac{e^{ikr}}{4\pi r}.
$$

The factor $1/(4\pi)$ follows from integrating the equation over a tiny ball. The flux of $\nabla(A/r)$ through its surface is $-4\pi A$, the $k^2$ term vanishes with the volume, and the right side is $-1$. In open space the equation alone does not decide between outgoing and incoming waves. The choice is made by a condition at infinity, the *Sommerfeld radiation condition*, $r\,(\partial\psi/\partial r - ik\psi) \to 0$ as $r \to \infty$.

## Resonance

Drive a closed region with a source $f$ at wave number $k$. Expand $\psi = \sum a_n\psi_n$ and $f = \sum f_n\psi_n$ in modes. Since $\nabla^2\psi_n = -k_n^2\psi_n$, the equation $\nabla^2\psi + k^2\psi = -f$ gives $(k^2 - k_n^2)\,a_n = -f_n$, so

$$
a_n = \frac{f_n}{k_n^2 - k^2}.
$$

As the driving frequency approaches a mode, its amplitude grows without limit in this ideal model. In a real room, absorption keeps it finite. If the source has no overlap with a mode, $f_n = 0$ and that mode is not excited: a loudspeaker on a nodal line of a mode does not drive it.

## Limits and common mistakes

- **$k \to 0$.** The wavelength becomes much larger than the region and the equation reduces to [Laplace's](laplace-and-poisson-equations.md); $e^{ikr}/(4\pi r)$ becomes the static $1/(4\pi r)$.
- **Expecting the behaviour of Laplace's equation.** The $k^2$ term removes the maximum principle, so solutions can peak inside the region. It also removes guaranteed uniqueness: when $k$ equals some $k_n$, a multiple of the mode can always be added.
- **Getting the sign wrong.** $\nabla^2\psi - \kappa^2\psi = 0$, the *modified* Helmholtz equation, has no oscillating radial solutions. Its solution that decays away from a point is $e^{-\kappa r}/r$, a screened potential.
- **Forgetting the time convention.** With $e^{+i\omega t}$, common in engineering, the outgoing wave is $e^{-ikr}/r$.
- **One frequency at a time.** If $c$ depends on frequency or position, $k$ does too, and it must not be treated as a universal constant.

## Connections

In coordinates suited to the region, [separation of variables](separation-of-variables.md) reduces the equation to ordinary ones; for a circular drum these lead to [Bessel functions](../special-functions/bessel-functions.md). The outgoing spherical wave is the frequency-domain form of the [retarded Green's function](../greens-functions/retarded-and-advanced-greens-functions.md) and the building block of the [Huygens–Fresnel principle](../../optics/wave-optics/huygens-fresnel-principle.md). In a region of constant potential $V$, the stationary [Schrödinger equation](schrodinger-equation-as-a-pde.md) for a particle of mass $m$ and energy $E > V$ is a Helmholtz equation with $k^2 = 2m(E - V)/\hbar^2$, and its discrete modes are energy levels.
