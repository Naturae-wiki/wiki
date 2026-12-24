---
id: quantum-mechanics/path-integral/semiclassical-limit-of-path-integral
title: Semiclassical limit of the path integral
summary: Stationary phase evaluation of the path integral, dominated by classical paths as Planck's constant becomes small.
prerequisites:
  - quantum-mechanics/path-integral/feynman-path-integral
tags: [quantum-mechanics, path-integral, semiclassical, stationary-phase, classical-limit]
aliases: [limite semiclassico dell'integrale sui cammini, approssimazione di fase stazionaria]
references:
  - title: Path integral formulation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Path_integral_formulation
    license: CC-BY-SA-4.0
    note: Checked the stationary action argument for small Planck's constant and the split of the oscillator path into classical path and fluctuation.
  - title: Quantum chaos
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_chaos
    license: CC-BY-SA-4.0
    note: Checked the name Van Vleck propagator, its use as starting point of Gutzwiller's trace formula, the 1971 paper and the extra phases at caustics.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [Feynman path integral](feynman-path-integral.md) adds the contributions of all paths between two points. When the action is large compared with $\hbar$, almost all of them cancel, and what survives comes from the neighbourhood of the classical paths. Working this out gives a formula for the [propagator](propagator.md) made only of classical quantities, the action and how neighbouring trajectories spread. The formula shows how classical mechanics sits inside quantum mechanics, and also what remains quantum in this limit: interference between different classical paths.

## The idea in words

Light offers the best comparison. Waves spread everywhere, but when the wavelength is small we see rays. Rays obey geometrical rules, and where two rays meet there may still be interference fringes. In mechanics the paths play the role of the rays and $\hbar$ plays the role of the wavelength.

For each classical path the semiclassical amplitude needs two numbers. The phase is the action of the path divided by $\hbar$. The size tells how densely the classical trajectories that leave the starting point, with all possible momenta, arrive around the end point. If several classical paths join the same two points in the same time, each contributes its own term, and the terms are added before squaring.

## Precise statement

A particle of mass $m$ moves on a line in a smooth potential energy $V(x)$. Let $S(x,x',t)$ be the [action](../../mechanics/lagrangian-mechanics/principle-of-least-action.md), in $\mathrm{J\,s}$, of a classical path from $x'$ to $x$ in the time $t$. The semiclassical or **Van Vleck propagator** is

$$
K_\text{sc}(x,t;x') = \sum_\text{paths}\sqrt{\frac{1}{2\pi\hbar}\Big|\frac{\partial^2S}{\partial x\,\partial x'}\Big|}\;\exp\Big[\frac{\mathrm i}{\hbar}S(x,x',t)-\frac{\mathrm i\pi}{4}-\frac{\mathrm i\pi}{2}\mu\Big]
$$

The sum runs over all classical paths with these end points. The integer $\mu$ (the **Maslov index**) counts the points along the path where neighbouring trajectories from $x'$ come together again. It is zero for short times. The formula is the leading term for small $\hbar$, with relative corrections of order $\hbar$.

"Small $\hbar$" is a manner of speaking, since $\hbar$ is a constant. What must be large is the ratio of the actions of the problem to $\hbar$, as happens for heavy particles, long distances or high energies.

## Derivation

**Step 1: expand around a classical path.** Write a general path as $x_\text{cl}(t)+\eta(t)$, where the deviation $\eta$ vanishes at both ends. The classical path makes the action stationary, so there is no term linear in $\eta$:

$$
S[x_\text{cl}+\eta] = S(x,x',t)+\frac12\int_0^t\big[m\dot\eta^2-V''(x_\text{cl})\,\eta^2\big]\dd\tau-\frac16\int_0^tV'''(x_\text{cl})\,\eta^3\,\dd\tau-\dots
$$

**Step 2: count powers of $\hbar$.** The quadratic term matters when it is of order $\hbar$, so typical deviations are of order $\sqrt\hbar$. Put $\eta = \sqrt\hbar\,\xi$. In $S/\hbar$ the quadratic term no longer contains $\hbar$, the cubic one is multiplied by $\hbar^{1/2}$ and the quartic one by $\hbar$. At leading order only the quadratic term is kept. The cubic term, being odd in $\xi$, averages to zero at first order, so the first correction is of order $\hbar$.

**Step 3: do the Gaussian integral.** This is the calculation done for the oscillator on the previous page, with $\omega^2$ replaced by $V''(x_\text{cl}(\tau))/m$, which now depends on time. The same recursion gives, for short times,

$$
K_\text{sc} = \sqrt{\frac{m}{2\pi\mathrm i\hbar D(t)}}\;e^{\mathrm iS/\hbar},\qquad m\ddot D+V''(x_\text{cl})\,D = 0,\quad D(0) = 0,\ \dot D(0) = 1
$$

**Step 4: recognize the classical meaning of $D$.** Two trajectories that leave $x'$ with velocities differing by a small $\delta v$ separate by $\delta x(\tau)$. Subtracting Newton's equations of the two gives $m\,\delta\ddot x = -V''(x_\text{cl})\,\delta x$, with $\delta x(0) = 0$ and $\delta\dot x(0) = \delta v$. So $\delta x = D\,\delta v$, or $D = m\,\partial x/\partial p'$, where $p'$ is the initial momentum. The action of [Hamilton-Jacobi](../../mechanics/hamiltonian-mechanics/hamilton-jacobi-equation.md) theory is a [generating function](../../mechanics/hamiltonian-mechanics/generating-functions.md) of the two end points $x$ and $x'$, so it satisfies $p' = -\partial S/\partial x'$. Hence

$$
\frac mD = \frac{\partial p'}{\partial x} = -\frac{\partial^2S}{\partial x\,\partial x'}
$$

which gives the stated prefactor.

**Step 5: follow the sign of $D$.** When trajectories refocus, $D$ passes through zero and changes sign. One of the Gaussian integrals then has its exponent reversed, and its phase changes from $+\pi/4$ to $-\pi/4$. Each such zero, a **conjugate point**, costs a factor $e^{-\mathrm i\pi/2}$, and $\mu$ counts them.

**Classical content.** For a single path,

$$
|K_\text{sc}|^2\,\dd x = \frac{1}{2\pi\hbar}\Big|\frac{\partial p'}{\partial x}\Big|\,\dd x = \frac{|\dd p'|}{2\pi\hbar}
$$

This is the density of classical particles that leave $x'$ with momenta uniformly distributed, with the constant density $1/2\pi\hbar$ in $p'$. The quantum state $|x'\rangle$ has just this spread of momenta, since $|\langle p'|x'\rangle|^2=1/2\pi\hbar$.

## Worked example: two paths near a wall

A particle moves freely at $x>0$ in front of a hard wall at $x = 0$. Two classical paths lead from $x'$ to $x$ in the time $t$. The direct one has action $m(x-x')^2/2t$. The other bounces off the wall and has the same length as a straight path from the mirror point $-x'$, so its action is $m(x+x')^2/2t$. Both have $|\partial^2S/\partial x\partial x'| = m/t$. The wave function must vanish at the wall, so the reflection has to contribute a factor $-1$:

$$
K = \sqrt{\frac{m}{2\pi\mathrm i\hbar t}}\Big[e^{\mathrm im(x-x')^2/2\hbar t}-e^{\mathrm im(x+x')^2/2\hbar t}\Big]
$$

This sum over two paths is even exact: it solves the free equation, vanishes at $x = 0$, and tends to $\delta(x-x')$ for $t\to0$ in the region $x>0$. The two actions differ by $2mxx'/t$, and the squared modulus is

$$
|K|^2 = \frac{m}{2\pi\hbar t}\cdot4\sin^2\Big(\frac{mxx'}{\hbar t}\Big)
$$

Take an electron with $x' = 5\unit{nm}$ and $t = 10\unit{fs}$.

- At $x = 3\unit{nm}$ the phases of the two paths are $1.73\unit{rad}$ and $27.64\unit{rad}$. They differ by $25.91\unit{rad}$, so $|K|^2$ is $4\sin^2(12.96) = 0.58$ times the free value.
- The fringes have spacing $\pi\hbar t/mx' = 0.727\unit{nm}$.
- For a proton the spacing is $0.40\unit{pm}$, smaller by the mass ratio $1836$.

A detector that cannot resolve the fringes measures their average, and the average of $4\sin^2$ is $2$. This is the sum of two equal classical densities, one for each path. Classical mechanics is recovered after averaging over unresolved fringes, not by the fringes becoming weaker.

![Left: the direct and the reflected classical path from 5 nm to 3 nm in front of a wall. Right: squared modulus of the propagator divided by the free value, for an electron and for a particle five times heavier; the fringes get finer but not lower, and their average is the classical sum of the two paths, drawn dashed](../../../figures/quantum-mechanics/path-integral/two-paths-near-a-wall.svg)

## Checks

**Dimensions.** $\partial^2S/\partial x\partial x'$ has units $\mathrm{J\,s/m^2}$. Divided by $\hbar$ it is in $\mathrm{m^{-2}}$, and the square root gives $\mathrm{m^{-1}}$.

**Quadratic potentials.** If $V$ has no powers above the second, the expansion in Step 1 stops, and the formula is exact. For the oscillator $V = \tfrac12m\omega^2x^2$

$$
S = \frac{m\omega}{2\sin\omega t}\Big[(x^2+x'^2)\cos\omega t-2xx'\Big],\qquad -\frac{\partial^2S}{\partial x\,\partial x'} = \frac{m\omega}{\sin\omega t}
$$

For $\omega\to0$ these become the free action and $m/t$. After a full period $2\pi/\omega$, trajectories have refocused twice, so $\mu = 2$ and every state is multiplied by $e^{-\mathrm i\pi} = -1$. The energies $\hbar\omega(n+\tfrac12)$ give the same: $e^{-2\pi\mathrm i(n+1/2)} = -1$.

**Size of the error.** Add a quartic term, $V = \tfrac12x^2+\tfrac14x^4$ in units with $m = \omega = 1$. A clean numerical test uses imaginary time, $t = -\mathrm i\tau$ with $\tau = 1$, and $x = x' = 0$. The classical path is $x = 0$ with $S = 0$, and the semiclassical value is $1/\sqrt{2\pi\hbar\sinh1}$. Dividing the value obtained from the numerically computed energies and eigenfunctions by it gives

| $\hbar$ | 0.4 | 0.2 | 0.1 | 0.05 |
|---|---|---|---|---|
| exact / semiclassical | 0.9915 | 0.9957 | 0.9978 | 0.9989 |

Halving $\hbar$ halves the error, as Step 2 predicts.

## Common mistakes and limits

- **Keeping only the path of least action.** Every classical path counts, including those for which the action is only stationary, not minimal.
- **Expecting interference to vanish smoothly as $\hbar\to0$.** The fringes become finer without losing contrast. The limit makes sense for averages.
- **Using the formula at a caustic.** Where $D = 0$ the amplitude diverges. For an oscillator at $\omega t = \pi$ all trajectories from $x'$ meet at $-x'$. Near such points the quadratic approximation fails, unless the potential is quadratic. At a simple caustic, where two classical paths merge, an [Airy function](../../differential-equations/special-functions/airy-functions.md) replaces the divergence.
- **Looking for real paths where none exist.** Behind a barrier that is too high there may be no classical path at the energy considered. Tunnelling requires paths in complex or imaginary time.
- **Trusting it for arbitrarily long times.** Neglected corrections accumulate, and in chaotic systems the number of classical paths grows exponentially with time.

## Connections

The calculation is the [stationary phase method](../../analysis/complex-analysis/saddle-point-and-stationary-phase-methods.md) with $1/\hbar$ as the large parameter, applied to infinitely many variables. Passing from fixed time to fixed energy with a further stationary phase integral leads to the [WKB approximation](../../analysis/variational-and-asymptotic-methods/wkb-approximation.md), whose amplitude $1/\sqrt p$ has the same classical origin. Martin Gutzwiller's trace formula of 1971 starts from the Van Vleck propagator and expresses the density of energy levels through the periodic orbits of the classical system. In quantum field theory the expansion around a stationary configuration in imaginary time underlies the *Instantons* page.
