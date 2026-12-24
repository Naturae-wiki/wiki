---
id: quantum-mechanics/one-dimensional-problems/finite-square-well
title: Finite square well
summary: A particle in a well of finite depth, with a finite number of bound states and wave function leaking into the walls.
prerequisites:
  - quantum-mechanics/one-dimensional-problems/infinite-square-well
tags: [quantum-mechanics, bound-states, matching-conditions, parity]
aliases: [buca di potenziale finita, buca quadrata finita]
references:
  - title: Finite potential well
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Finite_potential_well
    license: CC-BY-SA-4.0
    note: Checked the matching of wave function and slope, the even and odd solutions, the counting by circle radius and the claim that one bound state always exists.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A finite square well is a region of low potential energy between two walls of finite height. It keeps the main lesson of the [infinite square well](infinite-square-well.md), that confinement makes energies discrete, and corrects its two unrealistic features. The wave function does not stop at the walls but extends into them, and only a limited number of states is bound. Above the top of the walls the particle is no longer bound and any energy is allowed.

## The idea in words

Consider a particle whose energy $E$ is lower than the wall height $V_0$. A classical particle would turn back exactly at the wall, because entering it would require a negative kinetic energy. The quantum wave function has no reason to stop there. The Schrödinger equation fixes its curvature: where $E$ exceeds the potential the function bends towards the axis and oscillates, and where $E$ is lower it bends away from the axis and grows or decays exponentially.

A bound state must decay on both sides, since otherwise it could not be normalized. The oscillating piece inside must therefore join two decaying pieces with the same value and the same slope at each wall. For most energies this is impossible: starting from a decaying tail on the left, one arrives on the right with some growing exponential. Only special energies give a perfect join, and they are the bound levels.

## Precise statement

A particle of mass $m$ moves in

$$
V(x)=\begin{cases}0 & |x|<L/2\\ V_0 & |x|>L/2\end{cases}
$$

with width $L$ (metres) and depth $V_0>0$ (joules). For $0<E<V_0$ define two positive quantities in $\mathrm{m^{-1}}$: the wavenumber inside and the decay constant outside,

$$
k=\frac{\sqrt{2mE}}{\hbar},\qquad \kappa=\frac{\sqrt{2m(V_0-E)}}{\hbar}
$$

With the dimensionless variable $z=kL/2$ and the **well strength** $z_0=\dfrac{L}{2\hbar}\sqrt{2mV_0}$, the bound levels are the solutions of

$$
z\tan z=\sqrt{z_0^2-z^2}\ \ \text{(even)},\qquad -z\cot z=\sqrt{z_0^2-z^2}\ \ \text{(odd)}
$$

and their energies are $E=V_0\,z^2/z_0^2$. The number of bound states is $N=\lceil 2z_0/\pi\rceil$, the smallest integer not less than $2z_0/\pi$. It is finite, and at least one.

## Derivation

**Matching conditions.** Integrate the Schrödinger equation $\psi''=\frac{2m}{\hbar^2}(V-E)\psi$ over a short interval of length $2\epsilon$ around a wall. The left side gives the change of $\psi'$. The right side is the integral of a bounded function over a vanishing interval, so it tends to zero with $\epsilon$. Hence $\psi'$ is continuous, and so is $\psi$. This argument fails for infinite walls, where $V$ is not bounded.

**Even and odd states.** The potential is symmetric, $V(-x)=V(x)$. If $\psi(x)$ solves the equation with energy $E$, so does $\psi(-x)$, and therefore so do the sum and difference $\psi(x)\pm\psi(-x)$. The first is even and the second is odd. A bound level has only one independent wave function: on the far right it must be a multiple of the decaying exponential $e^{-\kappa x}$, defined above, and its value and slope there fix it everywhere. So each bound state is itself even or odd. This lets us impose the conditions at $x=L/2$ only; the other wall follows by symmetry.

**Even states.** Inside, $\psi=A\cos kx$. Outside, for $x>L/2$, the solutions are $e^{\pm\kappa x}$, and the growing one is discarded, leaving $\psi=B\,e^{-\kappa(x-L/2)}$. Continuity of $\psi$ and $\psi'$ at $x=L/2$ gives

$$
A\cos z=B,\qquad -kA\sin z=-\kappa B
$$

Dividing the second by the first, $k\tan z=\kappa$. Multiply by $L/2$. The definitions of $k$ and $\kappa$ give $k^2+\kappa^2=2mV_0/\hbar^2$, that is $(\kappa L/2)^2=z_0^2-z^2$, and the even condition follows.

**Odd states.** Inside, $\psi=A\sin kx$. The same steps give $A\sin z=B$ and $kA\cos z=-\kappa B$, hence $-k\cot z=\kappa$.

**Counting.** Plot both sides against $z$. The right side is a quarter circle of radius $z_0$, falling from $z_0$ to zero. The function $z\tan z$ rises from zero to infinity on $[0,\pi/2)$, and $-z\cot z$ does so on $[\pi/2,\pi)$; the pattern repeats with period $\pi$. A new branch therefore starts at every multiple of $\pi/2$, and the arc crosses a branch exactly once if that branch starts before $z_0$. The number of starting points $0,\pi/2,\pi,\dots$ below $z_0$ is $\lceil2z_0/\pi\rceil$. The first branch starts at zero, so there is always one crossing, and levels alternate even, odd, even as the energy rises.

![Left: graphical solution for an electron in a well 1 nm wide and 1 eV deep; the circle arc meets the solid even branch and the dashed odd branch once each, so there are two bound states. Right: the two wave functions drawn on their levels, with exponential tails in the shaded walls](../../../figures/quantum-mechanics/one-dimensional-problems/finite-square-well-states.svg)

## Worked example: electron, 1 nm wide, 1 eV deep

For an electron $\sqrt{2m(1\unit{eV})}/\hbar=5.123\unit{nm^{-1}}$, so $z_0=2.562$ and $2z_0/\pi=1.63$. There are $N=2$ bound states. Solving the two conditions numerically (bisection works well) gives this table. The last two columns contain the penetration depth $1/\kappa$ and the probability $P_\text{out}$ of finding the electron in the walls.

| State | $z$ | $E$ (eV) | infinite well (eV) | $1/\kappa$ (nm) | $P_\text{out}$ |
|---|---|---|---|---|---|
| even | $1.119$ | $0.191$ | $0.376$ | $0.217$ | $5.8\%$ |
| odd | $2.147$ | $0.703$ | $1.504$ | $0.358$ | $29.3\%$ |

As a check of the first row, $1.119\tan1.119=2.31$ and $\sqrt{2.562^2-1.119^2}=2.30$, equal within rounding.

Both energies are about half the infinite-well values. The tails let the wave spread over a region wider than $L$, so its wavelength is longer and its kinetic energy smaller. The state closer to the top has the longer tail.

The probability outside has a closed form for even states. The two tails contribute $2B^2/(2\kappa)=A^2\cos^2z/\kappa$. The inside contributes $A^2\left(\frac L2+\frac{\sin z\cos z}{k}\right)$, and with $\tan z=\kappa/k$ the last term equals $\sin^2z/\kappa$. The total is $A^2(L/2+1/\kappa)$, so

$$
P_\text{out}=\frac{\cos^2z}{1+\kappa L/2}
$$

Here $\cos^2(1.119)=0.191$ and $\kappa L/2=2.304$ give $0.058$, as in the table. For odd states $\sin^2z$ replaces $\cos^2z$.

## Checks

**Dimensions.** $\sqrt{2mV_0}$ is a momentum and $\hbar/L$ is a momentum, so $z_0$ is a pure number, as the argument of a trigonometric function must be.

**Deep well.** When $z_0\to\infty$ with $n$ fixed, the arc is high above the axis and crosses each branch close to its vertical asymptote at $z=n\pi/2$. Then $kL=n\pi$ and the infinite-well levels return. The approach is slow: the first correction is $E_n\approx E_n^{\infty}(1+1/z_0)^{-2}$. For an electron and $L=1\unit{nm}$, even $V_0=10^4\unit{eV}$ still leaves the ground level $0.8\%$ lower than $0.376\unit{eV}$.

**Shallow well.** When $z_0\ll1$ there is one even state, with $z\tan z\approx z^2$. Since $z\approx z_0$, the condition gives $\kappa L/2\approx z_0^2$, and the binding energy is

$$
V_0-E=\frac{\hbar^2\kappa^2}{2m}\approx\frac{mV_0^2L^2}{2\hbar^2}
$$

It is much smaller than $V_0$ but never zero. For $V_0=0.01\unit{eV}$ and $L=1\unit{nm}$ this estimate gives $6.6\times10^{-4}\unit{eV}$, and the exact condition gives $6.0\times10^{-4}\unit{eV}$.

## Common mistakes

- **Taking the tail as a violation of energy conservation.** The energy of the state is exactly $E$. Kinetic energy and position do not have definite values together, so a "negative kinetic energy at a point in the wall" is not a measurable quantity. Locating the particle within a tail of length $1/\kappa$ disturbs its momentum enough to change its energy.
- **Generalizing the guaranteed bound state.** It holds for this symmetric well in one dimension. A one-dimensional well with walls of unequal height can have no bound state, and neither can a shallow spherical well in three dimensions.
- **Matching only the function.** Continuity of $\psi$ alone can be arranged at any energy by choosing $B$. The slope condition selects the levels.
- **Mixing conventions.** Some texts use a well of width $2a$, or set $V=0$ outside and $-V_0$ inside. The binding energy $V_0-E$ is the same in all of them, but $E$ and $z_0$ look different.

## Limits and connections

Sharp edges and flat bottoms are idealizations. In a layered semiconductor the wall is close to abrupt, but the electron has a different effective mass in each material, and the slope condition must be modified. For $E>V_0$ the solutions oscillate everywhere and form a [continuous spectrum](../../analysis/distributions-and-function-spaces/continuous-spectrum.md) of states that cannot be normalized.

The method used here, solving in each region and matching at the edges, is the standard tool for piecewise constant potentials. Turning the well upside down leads to *Potential barrier and tunneling*, where the exponential tail reaches the far side of a wall. Shrinking the width while keeping $V_0L$ fixed leads to the *Delta potential*, whose single bound state is the shallow-well result above. A well with a smooth, parabolic bottom is the *Quantum harmonic oscillator*.
