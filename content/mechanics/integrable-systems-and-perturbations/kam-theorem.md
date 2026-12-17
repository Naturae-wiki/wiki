---
id: mechanics/integrable-systems-and-perturbations/kam-theorem
title: KAM theorem
summary: Under small analytic perturbations of a non-degenerate integrable Hamiltonian, the invariant tori with Diophantine frequencies survive, slightly deformed, and fill most of phase space.
prerequisites: [mechanics/integrable-systems-and-perturbations/resonances-in-hamiltonian-systems]
tags: [hamiltonian-mechanics, kam-theory, invariant-tori, perturbation-theory]
aliases: [teorema KAM, teorema di Kolmogorov-Arnold-Moser]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The Kolmogorov–Arnold–Moser (KAM) theorem answers the question left open by [canonical perturbation theory](canonical-perturbation-theory.md): when an integrable Hamiltonian system is perturbed slightly, does regular motion on invariant tori survive? The answer is yes for most tori, namely those whose frequencies are far enough from every [resonance](resonances-in-hamiltonian-systems.md). Kolmogorov announced the result in 1954; Arnold gave a proof for analytic systems in 1963 and Moser one for area-preserving maps of finite smoothness in 1962. The proof is long and is not given here.

## Diophantine frequencies

A frequency vector $\vec\omega\in\mathbb{R}^n$ is **Diophantine** with constants $\gamma > 0$ and $\tau > 0$ if

$$
|\vec k\cdot\vec\omega| \ge \frac{\gamma}{|\vec k|^\tau} \qquad \text{for every } \vec k\in\mathbb{Z}^n\setminus\{0\},
$$

where $|\vec k| = \sum_i|k_i|$. Such a vector is badly approximated by resonant ones: the small divisors $\vec k\cdot\vec\omega$ of perturbation theory are bounded below by a power of $|\vec k|$. For $\tau > n-1$ the Diophantine vectors with some $\gamma > 0$ form a set of full measure; the vectors in a bounded region that fail the condition for a fixed $\gamma$ occupy a measure of order $\gamma$. For fixed $(\gamma,\tau)$, however, the Diophantine vectors form a Cantor-like set: closed, of positive measure once $\gamma$ is small enough, but with empty interior, because a small neighbourhood of every resonant plane $\vec k\cdot\vec\omega = 0$ is excluded.

## Statement

Let $D\subset\mathbb{R}^n$ be open and bounded, $n\ge 2$, and let

$$
H(\vec J,\vec\theta) = H_0(\vec J) + \varepsilon H_1(\vec J,\vec\theta)
$$

be real-analytic on a complex neighbourhood of $\bar D\times\mathbb{T}^n$, where $(\vec J,\vec\theta)$ are [action-angle variables](../hamiltonian-mechanics/action-angle-variables.md) and $\mathbb{T}^n$ is the $n$-torus of angles. Assume **Kolmogorov non-degeneracy**:

$$
\det\left(\frac{\partial^2 H_0}{\partial J_i\,\partial J_j}\right) \ne 0 \quad\text{on } D,
$$

so that $\vec J\mapsto\vec\omega(\vec J) = \partial H_0/\partial\vec J$ is a local diffeomorphism. Fix $\tau > n-1$ and $\gamma > 0$. Then there is $\varepsilon_0 > 0$, depending on $H_0$, $H_1$, $\tau$ and $\gamma$, such that for $|\varepsilon| < \varepsilon_0$:

1. every unperturbed torus $\vec J = \vec J_0$ whose frequency $\vec\omega(\vec J_0)$ is $(\gamma,\tau)$-Diophantine, and lies at distance at least $\gamma$ from the boundary of $\vec\omega(D)$, persists as an invariant torus of $H$, analytic and $O(\varepsilon)$-close to the original;
2. the motion on the surviving torus is quasi-periodic with the **same** frequency vector $\vec\omega(\vec J_0)$;
3. the union of the surviving tori has positive measure, and the measure of its complement in $D\times\mathbb{T}^n$ tends to zero as $\varepsilon\to 0$; standard estimates give a complement of order $\sqrt{\varepsilon}$ when $\gamma$ is chosen proportional to $\sqrt\varepsilon$.

A variant due to Arnold replaces Kolmogorov non-degeneracy by **iso-energetic non-degeneracy**, the non-vanishing of the bordered determinant $\det\begin{pmatrix}\partial^2 H_0/\partial\vec J^2 & \vec\omega\\ \vec\omega^{\mathsf T} & 0\end{pmatrix}$; it yields surviving tori on each energy surface, with fixed frequency ratios. Analyticity can be weakened to finite but sufficiently high differentiability. Some non-degeneracy condition is essential: for the linear Hamiltonian $H_0 = \vec\omega\cdot\vec J$ the frequencies cannot be tuned by moving in action space, and the theorem in this form does not apply.

## Why it works, in outline

The proof replaces a single perturbation series by a Newton-type iteration. At each step a canonical transformation removes the angle dependence to the current order on a smaller complex domain; the small divisors cost a factor of order $|\vec k|^\tau/\gamma$, but the error is squared at every step, so the iteration converges superexponentially and wins over the divisors. Only Diophantine tori are kept along the way, which is why the result holds on a Cantor set rather than on an open set.

## Worked example and consequences

For $n = 2$ take $\vec\omega = (1, \alpha)$ with $\alpha = (\sqrt5 - 1)/2 \approx 0.618034$, the inverse golden mean. Its best rational approximations are ratios of Fibonacci numbers, and $|q\alpha - p|$ stays close to $1/(\sqrt5\,q)$: for $p/q = 5/8$, $|8\alpha - 5| = 0.0557$ and $0.0557\times 8 = 0.446\approx 1/\sqrt5$. A direct search over all $|k_1|, |k_2|\le 300$ gives $\min|\vec k\cdot\vec\omega|\,|\vec k| = 0.618$, attained at $\vec k = (0,1)$; since $|q\alpha - p|\,q$ tends to $1/\sqrt5$ for the Fibonacci approximants, larger $\vec k$ do no better, and the condition holds with $\gamma = 0.618$ and $\tau = 1$; since $|\vec k|\ge 1$, it then holds with the same $\gamma$ for every $\tau > 1$. By contrast $\vec\omega = (1, 1/2)$ gives $\vec k\cdot\vec\omega = 0$ for $\vec k = (1,-2)$: that torus is resonant and is generically broken.

For $n = 2$ the surviving two-dimensional tori divide each three-dimensional energy surface, so an orbit trapped between two of them stays trapped forever: KAM gives perpetual stability of the actions. For $n\ge 3$ the tori no longer separate the energy surface, and orbits may drift slowly through the resonance web (Arnold diffusion). The thresholds $\varepsilon_0$ produced by the original proofs are many orders of magnitude smaller than the perturbations of real systems such as the Solar System; computer-assisted proofs have narrowed the gap for some model problems, including the [standard map](../nonlinear-dynamics-and-chaos/standard-map.md).
