---
id: quantum-mechanics/one-dimensional-problems/delta-potential
title: Delta potential
summary: A point-like attractive or repulsive potential, the simplest model with a single bound state or a discontinuous derivative.
prerequisites:
  - quantum-mechanics/one-dimensional-problems/finite-square-well
tags: [quantum-mechanics, bound-states, scattering, dirac-delta]
aliases: [potenziale delta, buca di potenziale a delta]
references:
  - title: Delta potential
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Delta_potential
    license: CC-BY-SA-4.0
    note: Checked that the derivative jumps, that only the attractive case binds, that reflection does not depend on the sign, and the two-well symmetry.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Sometimes the range of a force is much shorter than the wavelength of the particle that feels it. The shape of the potential then hardly matters, and only its total strength does. The delta potential keeps this strength and shrinks the range to a single point. It can be solved in a few lines, has exactly one bound state when it attracts and none when it repels, and shows what happens to a wave function at an infinitely sharp spike of the potential.

## The idea in words

Take a [finite square well](finite-square-well.md) and make it narrower and deeper while keeping the product of width and depth fixed. The wave function inside has less and less room to bend, but it must bend more and more sharply. In the limit the whole bend happens at one point: the wave function has a **kink**. On both sides it is the solution for a free particle.

An attractive spike bends the wave function towards the axis, so that a growing exponential on the left can join a decaying one on the right. This is the bound state. A repulsive spike bends it the other way and cannot join two tails that vanish at infinity.

## Precise statement

A particle of mass $m$ moves in
$$
V(x) = -\alpha\,\delta(x)
$$
where $\delta$ is the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md) and $\alpha$ is the **strength**. Since $\delta(x)$ has units of $\mathrm{m^{-1}}$, $\alpha$ is measured in $\mathrm{J\,m}$. The potential attracts for $\alpha>0$ and repels for $\alpha<0$. Define
$$
\kappa_0 = \frac{m|\alpha|}{\hbar^2},\qquad E_0 = \frac{\hbar^2\kappa_0^2}{2m} = \frac{m\alpha^2}{2\hbar^2}
$$
an inverse length and an energy. The results are:

- **Matching.** At $x=0$ the function $\psi$ is continuous, and its derivative jumps by
$$
\psi'(0^+)-\psi'(0^-) = -\frac{2m\alpha}{\hbar^2}\,\psi(0)
$$
- **Bound state.** For $\alpha>0$ there is exactly one, $\psi(x) = \sqrt{\kappa_0}\,e^{-\kappa_0|x|}$, with energy $E = -E_0$. For $\alpha<0$ there is none.
- **Transmission.** For either sign and energy $E>0$,
$$
T = \frac{E}{E+E_0}
$$

## Derivation

**The jump.** Integrate the stationary Schrödinger equation $-\tfrac{\hbar^2}{2m}\psi''-\alpha\,\delta(x)\,\psi = E\psi$ from $-\epsilon$ to $\epsilon$. The first term gives the change of $\psi'$. The delta selects the value $\psi(0)$. The right side is $E$ times the integral of a bounded function over a vanishing interval, so it tends to zero with $\epsilon$. What remains is
$$
-\frac{\hbar^2}{2m}\big[\psi'(0^+)-\psi'(0^-)\big]-\alpha\,\psi(0) = 0
$$
which is the matching condition. The function itself is continuous: a jump in $\psi$ would put the derivative of a delta in $\psi''$, and no other term could cancel it.

**Bound state.** For $E<0$ let $\kappa = \sqrt{-2mE}/\hbar$. Away from the origin $\psi'' = \kappa^2\psi$, and normalization leaves $\psi = Ae^{\kappa x}$ on the left and $Be^{-\kappa x}$ on the right. Continuity gives $A=B$. The slopes at the origin are $+\kappa A$ and $-\kappa A$, so the jump condition reads
$$
-2\kappa A = -\frac{2m\alpha}{\hbar^2}A
$$
Hence $\kappa = m\alpha/\hbar^2$. As $\kappa$ must be positive, there is one solution for $\alpha>0$ and none for $\alpha<0$. Since $\int A^2e^{-2\kappa|x|}\,\dd x = A^2/\kappa$, normalization gives $A = \sqrt{\kappa_0}$.

**Scattering.** For $E>0$ let $k = \sqrt{2mE}/\hbar$, and send a wave of unit amplitude from the left: $\psi = e^{\mathrm ikx}+r\,e^{-\mathrm ikx}$ for $x<0$ and $\psi = t\,e^{\mathrm ikx}$ for $x>0$. The numbers $r$ and $t$ are the reflected and transmitted amplitudes. Continuity gives $1+r = t$. The jump condition gives
$$
\mathrm ikt-\mathrm ik(1-r) = -\frac{2m\alpha}{\hbar^2}\,t
$$
Substitute $r = t-1$. The left side becomes $2\mathrm ik(t-1)$, and solving for $t$,
$$
t = \frac{1}{1-\mathrm i\,m\alpha/(\hbar^2k)}
$$
The wavenumber is the same on both sides, so the transmission probability is
$$
T = |t|^2 = \frac{1}{1+\kappa_0^2/k^2} = \frac{E}{E+E_0}
$$
The reflection probability is $R = |t-1|^2 = E_0/(E+E_0)$, and $R+T = 1$. The sign of $\alpha$ affects the phase of $t$ but not $T$.

## Worked example: an electron and a strength of 0.5 eV nm

For an electron $\hbar^2/2m = 0.03810\unit{eV\,nm^2}$. With $\alpha = 0.5\unit{eV\,nm}$,
$$
\kappa_0 = \frac{0.5}{2\times0.03810} = 6.56\unit{nm^{-1}},\qquad E_0 = 0.03810\times6.56^2 = 1.64\unit{eV}
$$
The wave function falls by a factor $e$ in $1/\kappa_0 = 0.152\unit{nm}$. The probability of finding the electron within this distance of the origin is $1-e^{-2} = 0.865$. An electron of energy $1.64\unit{eV}$ arriving from outside is transmitted with probability one half, and at $5\unit{eV}$ with probability $0.753$.

How narrow must a real well be for the model to work? Square wells with the same product of depth and width have one bound state each, with these binding energies.

| Width (nm) | Depth (eV) | Binding energy (eV) |
|---|---|---|
| $0.4$ | $1.25$ | $0.642$ |
| $0.1$ | $5$ | $1.158$ |
| $0.02$ | $25$ | $1.510$ |
| $0$ (delta) | infinite | $1.640$ |

The width must be small compared with $1/\kappa_0$. At $0.1\unit{nm}$ it is not, and the delta model overestimates the binding by $42\%$.

![Left: bound state of the delta well, with a kink at the origin, and dashed the smooth bound state of a well 0.2 nm wide, shaded, with the same strength. Right: transmission against energy for the delta potential, equal to one half at 1.64 eV, compared with a dashed well and a dotted barrier 0.1 nm wide of the same strength](../../../figures/quantum-mechanics/one-dimensional-problems/delta-potential-states.svg)

## Two delta wells

Place two attractive deltas of the same strength at $x = \pm d/2$. The potential is symmetric, so bound states are even or odd. Outside, $\psi$ decays as $e^{-\kappa|x|}$. Between the wells the even solution is $\cosh\kappa x$ and the odd one is $\sinh\kappa x$. The jump condition at $x=d/2$, divided by $\psi(d/2)$, gives for the even state
$$
-\kappa-\kappa\tanh\frac{\kappa d}{2} = -2\kappa_0
$$
Since $1+\tanh u = 2/(1+e^{-2u})$, this can be rearranged. The odd state has $\coth$ in place of $\tanh$, with $1+\coth u = 2/(1-e^{-2u})$. The two conditions are
$$
\kappa = \kappa_0\,(1+e^{-\kappa d})\ \ \text{(even)},\qquad \kappa = \kappa_0\,(1-e^{-\kappa d})\ \ \text{(odd)}
$$
The even condition always has a solution, with $\kappa>\kappa_0$. The odd one has a positive solution only if $\kappa_0d>1$, because its right side starts at $\kappa=0$ with slope $\kappa_0d$ and then bends down. For the strength above and $d = 0.3\unit{nm}$ the energies are $-2.03\unit{eV}$ and $-1.02\unit{eV}$, on either side of the single-well value $-1.64\unit{eV}$. At $d = 1\unit{nm}$ they are $-1.645$ and $-1.636\unit{eV}$, almost equal. This splitting, which grows as the wells approach, is a simple picture of how one electron shared by two atoms can bind them.

## Checks

**Dimensions.** $m\alpha/\hbar^2$ has units $\mathrm{kg\cdot J\,m/(J\,s)^2} = \mathrm{m^{-1}}$, using $\mathrm J = \mathrm{kg\,m^2/s^2}$.

**Against the finite well.** The shallow-well formula of the [finite square well](finite-square-well.md) page is $mV_0^2L^2/2\hbar^2$, for depth $V_0$ and width $L$. With $V_0L = \alpha$ this is $E_0$.

**Energy balance.** The mean potential energy is $-\alpha|\psi(0)|^2 = -\alpha\kappa_0 = -2E_0$. The mean kinetic energy is $\tfrac{\hbar^2}{2m}\int|\psi'|^2\dd x = E_0$. The sum is $-E_0$.

**Uncertainty.** In the bound state $\Delta x = 1/(\sqrt2\,\kappa_0)$ and $\Delta p = \hbar\kappa_0$. The product is $0.71\hbar$, above the minimum $\hbar/2$.

**Limiting energies.** As $E\to\infty$, $T\to1$. As $E\to0$, $T\to0$: slow particles are always reflected, even by an attractive spike.

**Two wells.** As $d\to0$ the even condition gives $\kappa = 2\kappa_0$, one well of strength $2\alpha$.

## Common mistakes and limits

- **Requiring $\psi'$ to be continuous.** That rule assumes a potential without infinite spikes. Imposing it here would remove the delta from the problem.
- **Losing the delta in $\psi''$.** Computing the kinetic energy as $-\tfrac{\hbar^2}{2m}\int\psi\,\psi''\dd x$ over the two sides only gives $-E_0$, a negative number. The kink contributes $+2E_0$.
- **Reading $\alpha$ as an energy.** It is an energy times a length. "Infinitely deep" does not mean infinitely bound: $E_0$ is finite.
- **Using the model at high energy.** A real potential of width $a$ looks like a point only if $ka\ll1$ and $\kappa_0a\ll1$.
- **Carrying the results to more dimensions.** In two and three dimensions an attractive delta with a fixed finite strength does not define a sensible problem, and the strength must be redefined by a limiting procedure.

## Connections

The method is the matching of the [finite square well](finite-square-well.md) with a new slope condition. *Potential barrier and tunneling* treats the repulsive case with finite width. A regular row of deltas is a common simplification of *Periodic potentials*, where the splitting found for two wells becomes a band of levels. Point-like interactions return in three-dimensional scattering, at wavelengths much longer than the range of the force. Note that $t$, seen as a function of complex $k$, becomes infinite at $k = \mathrm i\kappa_0$ for $\alpha>0$, exactly at the bound state. This link between bound states and scattering amplitudes reappears in the study of the *S-matrix*.
