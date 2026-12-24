---
id: mechanics/integrable-systems-and-perturbations/kam-theorem
title: KAM theorem
summary: Under small analytic perturbations of a non-degenerate integrable Hamiltonian, the invariant tori with Diophantine frequencies survive, slightly deformed, and fill most of phase space.
prerequisites: [mechanics/integrable-systems-and-perturbations/resonances-in-hamiltonian-systems]
tags: [hamiltonian-mechanics, kam-theory, invariant-tori, perturbation-theory]
aliases: [teorema KAM, teorema di Kolmogorov-Arnold-Moser]
references:
  - title: "Kolmogorov–Arnold–Moser theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kolmogorov%E2%80%93Arnold%E2%80%93Moser_theorem"
    license: "CC-BY-SA-4.0"
    note: "Kolmogorov 1954, Moser 1962 (twist maps), Arnold 1963 (analytic Hamiltonian systems); Diophantine and non-degeneracy conditions."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Will the planets keep their orderly paths for ever, or will their small mutual tugs eventually add up and wreck the system? Mathematicians met this question through a series that refused to converge. The Kolmogorov–Arnold–Moser (KAM) theorem gave the first general answer: **if an integrable system is disturbed weakly enough, most of its regular motions survive for all time**, only slightly bent. The ones that survive are those whose frequencies are "irrational enough". The picture to keep in mind is a sponge: solid matter almost everywhere, yet pierced by a hole at every rational frequency ratio, with the holes shrinking quickly as the fractions get more complicated.

Kolmogorov announced the result in 1954. Moser proved a version for area-preserving maps in 1962 and Arnold one for analytic Hamiltonians in 1963. The full proof is long; this page states the theorem, explains the condition on the frequencies and sketches why the proof works.

## Irrational enough: the Diophantine condition

Let $\vec\omega = (\omega_1,\dots,\omega_n)$ be the frequencies of an unperturbed torus. [Resonances](resonances-in-hamiltonian-systems.md) sit where $\vec k\cdot\vec\omega = 0$ for some non-zero vector $\vec k$ of integers, and perturbation theory divides by $\vec k\cdot\vec\omega$. Merely avoiding zero is not enough, because these divisors can come arbitrarily close to it. We need them not to shrink too fast. The vector $\vec\omega$ is **Diophantine** with constants $\gamma>0$ and $\tau>0$ if

$$
|\vec k\cdot\vec\omega| \ge \frac{\gamma}{|\vec k|^\tau}\qquad\text{for every integer vector } \vec k\ne0, \qquad |\vec k| = \sum_i|k_i| .
$$

Here $\gamma$ has the units of a frequency and $\tau$ is a pure number. The Fourier coefficients of an analytic perturbation decrease exponentially with $|\vec k|$, so they beat a divisor that falls only as a power.

**Do such frequencies exist?** Take $n = 2$, $\vec\omega = (1,\alpha)$ with $\alpha$ between $0$ and $1$, and write the condition, up to a constant factor in $\gamma$, as $|\alpha - p/q|\ge\gamma/q^{\tau+1}$ for every fraction $p/q$. Around each fraction we cut out a strip of length $2\gamma/q^{\tau+1}$. There are at most $q$ fractions with denominator $q$ (counting the half-strips at the two ends as one), so the total length removed is at most

$$
\sum_{q=1}^\infty q\cdot\frac{2\gamma}{q^{\tau+1}} = 2\gamma\sum_{q=1}^\infty\frac1{q^\tau},
$$

which is finite for $\tau>1$ and tends to zero with $\gamma$. A strip has been cut around every rational number, yet for small $\gamma$ most of the interval is still there. For $\tau = 1.5$ the sum is $2.61$, so $\gamma = 0.01$ removes less than $5.3\%$. For general $n$ the same argument works when $\tau>n-1$. What remains is a closed set of positive measure that contains no interval at all, since every interval contains rational numbers.

![Left: the ratios between 0 and 1 that remain (dark) when a strip of half-width $0.1/q^{2.5}$ is cut out around every fraction with denominator up to 1, 2, 3, 5, 10 and 40, with the share that is left. The inverse golden mean, 0.618 (dashed), is never cut. Right: the size of $q|q\alpha - p|$ for the best fractions. For the golden mean (dots) it settles near $1/\sqrt5$ (dotted line); for $\pi - 3$ (squares) the fractions 1/7 and 16/113 fit far better.](../../../figures/mechanics/integrable-systems-and-perturbations/diophantine-gaps.svg)

## Statement of the theorem

Let $H(\vec J,\vec\theta) = H_0(\vec J) + \varepsilon H_1(\vec J,\vec\theta)$, where $(\vec J,\vec\theta)$ are [action-angle variables](../hamiltonian-mechanics/action-angle-variables.md) of $n\ge2$ degrees of freedom, $\vec J$ lies in a bounded open region $D$, and $\varepsilon$ is dimensionless. Assume that $H$ is real-analytic, and that $H_0$ satisfies **Kolmogorov's non-degeneracy condition**

$$
\det\left(\frac{\partial^2H_0}{\partial J_i\,\partial J_j}\right)\ne0\quad\text{on } D,
$$

so that the frequencies $\vec\omega(\vec J) = \partial H_0/\partial\vec J$ really change from torus to torus. For simplicity, let $\vec J\mapsto\vec\omega$ be one-to-one on $D$.

**Theorem (KAM).** Fix $\tau>n-1$ and $\gamma>0$. There is an $\varepsilon_0>0$, depending on $H_0$, $H_1$, $\gamma$ and $\tau$, such that for $|\varepsilon|<\varepsilon_0$:

1. every torus of $H_0$ whose frequency vector is Diophantine with constants $\gamma$, $\tau$, and not too close to the edge of the region, continues to an invariant torus of $H$, slightly deformed;
2. the motion on the deformed torus is quasi-periodic with the **same** frequencies;
3. the part of phase space not covered by these tori has a measure of order $\gamma$. Since $\gamma$ may be taken smaller as $\varepsilon$ decreases, roughly as $\sqrt\varepsilon$, the uncovered part shrinks to zero as $\varepsilon\to0$, at a rate of order $\sqrt\varepsilon$.

The rate $\sqrt\varepsilon$ is also the width of a resonant island, which is no coincidence: the islands occupy the gaps between surviving tori.

Non-degeneracy cannot simply be dropped. If $H_0 = \vec\omega\cdot\vec J$, as for harmonic oscillators, all tori share the same frequencies. A perturbation can shift them all, and there is no neighbouring torus with the right frequency to take over. A variant due to Arnold requires that the *ratios* of the frequencies change along each energy surface; this gives surviving tori on every energy surface.

## Why the proof works

[Canonical perturbation theory](canonical-perturbation-theory.md) removes the perturbation one power of $\varepsilon$ at a time, and the small divisors accumulate faster than the powers can compensate. Kolmogorov's idea has two parts.

- **Fix the frequency, not the action.** At each step the torus is allowed to move slightly in action space so that its frequency stays equal to the chosen Diophantine vector. The divisors are then the same at every step and always under control. Non-degeneracy is what makes this adjustment possible.
- **Use Newton's method.** Each step is taken around the torus found so far, so the error is roughly squared: $\varepsilon$, $\varepsilon^2$, $\varepsilon^4$, $\varepsilon^8$. The divisors cost a factor that grows from step to step, say $C^m$ at step $m$.

A small calculation shows who wins. With $\varepsilon_{m+1} = C^m\varepsilon_m^2$, $C = 10$ and $\varepsilon_0 = 10^{-3}$, the errors are $10^{-3}$, $10^{-6}$, $10^{-11}$, $10^{-20}$: the squaring overwhelms the growing factor. If $\varepsilon_0$ is too large, the same recursion runs away, which is why the theorem needs a threshold.

## Worked example: the golden torus

Take $\vec\omega = (1,\alpha)$ in some unit of frequency, with $\alpha = (\sqrt5-1)/2 = 0.618034$, the inverse golden mean. We show that it is Diophantine with $\tau = 1$ and find $\gamma$. Let $\alpha' = -(\sqrt5+1)/2 = -1.618$. Then $\alpha+\alpha' = -1$ and $\alpha\alpha' = -1$, so for integers $k_1,k_2$

$$
(k_1 + k_2\alpha)(k_1 + k_2\alpha') = k_1^2 - k_1k_2 - k_2^2 .
$$

The right-hand side is an integer. It is not zero unless $k_1 = k_2 = 0$, because $\alpha$ and $\alpha'$ are irrational, so its size is at least $1$. Since $|k_1+k_2\alpha'|\le1.618\,|\vec k|$,

$$
|k_1+k_2\alpha| \ge \frac{1}{1.618\,|\vec k|} = \frac{0.618}{|\vec k|} .
$$

So $\gamma = 0.618$, and the bound is reached at $\vec k = (0,1)$. Since $|\vec k|\ge1$, the same $\gamma$ works for every $\tau>1$, as the theorem requires. For comparison, the best fractions for $\alpha$ are ratios of Fibonacci numbers: $5/8$ gives $|8\alpha-5| = 0.0557$, and $8\times0.0557 = 0.446$, close to $1/\sqrt5 = 0.447$. The number $\pi-3$ is approximated far better: $16/113$ gives $113\times|113(\pi-3)-16| = 0.0034$. In this sense no number is harder to approximate than the golden mean. In the [standard map](../nonlinear-dynamics-and-chaos/standard-map.md) the last invariant curve to break has, according to all numerical evidence, a golden-mean frequency ratio. By contrast $\vec\omega = (1,\tfrac12)$ has $\vec k\cdot\vec\omega = 0$ for $\vec k = (1,-2)$, and its torus is generically destroyed by any perturbation, however weak.

## What it means for stability

With $n = 2$ (and Arnold's condition) the energy surface has three dimensions and each torus has two, so a torus separates inside from outside as a tyre tube separates the air from the street. An orbit that starts between two surviving tori stays between them for ever, even if it is chaotic. With $n\ge3$ this fails: an $n$-dimensional torus in a surface of $2n-1$ dimensions is no more a barrier than a closed loop of string is in a room. Orbits outside the tori may then drift slowly along the web of resonances, a process called *Arnold diffusion*.

## Common mistakes

- **"All tori survive a small perturbation."** Resonant ones are generically destroyed at once, and they are dense.
- **"Orbits off the tori are chaotic."** They may lie on regular islands. KAM says nothing about them.
- **"KAM proves the Solar System stable."** The thresholds $\varepsilon_0$ of the original proofs are far smaller than the real planetary perturbations, planetary motion has more than two degrees of freedom, and the unperturbed Kepler problem is degenerate, so the theorem as stated here does not apply to it. Computer-assisted proofs do reach realistic values in some model problems.
- **Looking for a border.** Around a typical surviving torus, however closely one looks, gaps and other surviving tori are interleaved.

## Connections

The theorem completes the story begun with [integrable systems](integrable-systems.md) and [resonances](resonances-in-hamiltonian-systems.md). What happens in the gaps is the subject of [Hamiltonian chaos](../nonlinear-dynamics-and-chaos/hamiltonian-chaos.md).
