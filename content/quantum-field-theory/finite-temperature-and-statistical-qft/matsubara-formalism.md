---
id: quantum-field-theory/finite-temperature-and-statistical-qft/matsubara-formalism
title: Matsubara formalism
summary: Imaginary-time method to compute thermal field theory by compactifying Euclidean time with discrete frequencies.
prerequisites: [quantum-field-theory/functional-integral/generating-functional]
tags: [quantum-field-theory, finite-temperature, matsubara-frequencies, imaginary-time, thermal-mass]
aliases: [formalismo di Matsubara, formalismo a tempo immaginario, frequenze di Matsubara]
references:
  - title: "Introduction to Thermal Field Theory: From First Principles to Applications"
    author: Alberto Salvio
    url: https://arxiv.org/abs/2411.02498
    license: CC-BY-4.0
    note: "Attribution to Matsubara (1955) and the Kubo-Martin-Schwinger relation, with its minus sign for fermions."
  - title: An introduction to Thermal Field Theory and Some of its Application
    author: Munshi G. Mustafa
    url: https://arxiv.org/abs/2207.00534
    license: CC-BY-4.0
    note: "Section 5: one-loop thermal mass squared equal to coupling times T squared over 24, and the infrared problem of the zero mode; continuation to real energies."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The methods of quantum field theory were developed for the vacuum. A hot plasma or a metal at room temperature is not in its vacuum: it is a statistical mixture of all its states, weighted by the Boltzmann factor. The **Matsubara formalism**, introduced by Takeo Matsubara in 1955, shows that almost no new machinery is needed. The Boltzmann operator $e^{-\beta H}$ has the form of the evolution operator $e^{-iHt}$ for the imaginary time $t = -i\beta$. A system at temperature $T$ is therefore a field theory in which time is imaginary and lasts only for a finite interval, of length $\beta = 1/k_\text{B}T$.

The picture to keep in mind is a cylinder. Space extends along it as usual, and imaginary time runs around it. The circumference is $\beta$: a hot system lives on a thin cylinder, and at zero temperature the cylinder opens into a plane. A wave on a circle must close on itself, so its frequencies are discrete, like the harmonics of a ring.

Natural units $\hbar = c = 1$ are used, and $k_\text{B}$ is kept. The field is the real scalar field of the page on the [generating functional](../functional-integral/generating-functional.md).

## Precise statement

The thermal average of an operator is $\langle X\rangle = \operatorname{Tr}(e^{-\beta H}X)/Z$, with $Z = \operatorname{Tr}e^{-\beta H}$ the partition function. (If a conserved number $N$ has a chemical potential $\mu$, replace $H$ by $H - \mu N$.) The field at imaginary time $\tau$ is

$$
\phi(\tau, \vec x) = e^{\tau H}\phi(\vec x)e^{-\tau H}, \qquad 0 \le \tau \le \beta ,
$$

and the **thermal correlation function** is $\Delta(\tau, \vec x) = \langle T_\tau\,\phi(\tau, \vec x)\phi(0, \vec0)\rangle$, where $T_\tau$ puts the operator with larger $\tau$ on the left. The formalism consists of three statements.

1. Bosonic correlation functions are periodic in $\tau$ with period $\beta$. Fermionic ones change sign after $\beta$.
2. Their Fourier series therefore contain only the **Matsubara frequencies**
$$
\omega_n = \frac{2\pi n}{\beta}\ \text{(bosons)}, \qquad \omega_n = \frac{(2n+1)\pi}{\beta}\ \text{(fermions)}, \qquad n = 0, \pm1, \pm2, \dots
$$
3. Feynman diagrams keep their form. The energy $p^0$ is replaced by $i\omega_n$, and $\int\dd p^0/2\pi$ by $i\,\beta^{-1}\sum_n$. The free scalar propagator, with $\omega_{\vec p} = \sqrt{|\vec p|^2 + m^2}$, becomes
$$
\Delta(i\omega_n, \vec p) = \frac{1}{\omega_n^2 + \omega_{\vec p}^2} .
$$

## Derivation

**Periodicity.** Take $0 < \tau < \beta$. Then $\tau - \beta$ is negative, and $\phi(0)$ stands on the left:

$$
Z\,\Delta(\tau - \beta) = \operatorname{Tr}\left[e^{-\beta H}\phi(0)\,e^{-\beta H}\phi(\tau)e^{\beta H}\right] = \operatorname{Tr}\left[\phi(0)\,e^{-\beta H}\phi(\tau)\right] = \operatorname{Tr}\left[e^{-\beta H}\phi(\tau)\phi(0)\right] = Z\,\Delta(\tau) .
$$

The trace is unchanged when its last factor is moved to the front, which was used twice. This is the **Kubo–Martin–Schwinger relation**. For two fermionic operators the ordering $T_\tau$ includes a minus sign for the exchange, so the same steps give $-1$ times the function.

**The functional integral.** A trace sums over states that return to themselves. Writing $e^{-\beta H}$ as a path integral over imaginary time, with $t = -i\tau$, turns the weight $e^{iS}$ into a real one:

$$
Z = \int_{\phi(\beta,\vec x) = \phi(0,\vec x)}\mathcal D\phi\;e^{-S_\text{E}}, \qquad S_\text{E} = \int_0^\beta\dd\tau\int\dd^3x\left[\tfrac12(\partial_\tau\phi)^2 + \tfrac12|\nabla\phi|^2 + \tfrac12m^2\phi^2 - \mathcal L_\text{int}(\phi)\right].
$$

All four gradient terms now have the same sign, so $S_\text{E}$ is called the **Euclidean action**.

**The propagator.** By the Gaussian integral of the prerequisite page, the free correlation function is the inverse of the operator in the quadratic part, $(-\partial_\tau^2 - \nabla^2 + m^2)\Delta = \delta(\tau)\delta^3(\vec x)$. On functions of period $\beta$ this is solved by

$$
\Delta(\tau, \vec x) = \frac1\beta\sum_n\int\frac{\dd^3p}{(2\pi)^3}\,\frac{e^{-i\omega_n\tau + i\vec p\cdot\vec x}}{\omega_n^2 + \omega_{\vec p}^2} ,
$$

which is the Feynman form $i/(p^2 - m^2)$ at $p^0 = i\omega_n$, apart from the factor $-i$ that belongs to the change of time variable.

## Summing over frequencies

Loop diagrams contain sums over $n$. The function $n_\text{B}(z) = 1/(e^{\beta z} - 1)$ has poles exactly at $z = i\omega_n$, each with residue $1/\beta$. By the [residue theorem](../../analysis/complex-analysis/residue-theorem.md), the sum of $g(i\omega_n)$ divided by $\beta$ equals the integral of $g(z)n_\text{B}(z)/2\pi i$ along the dashed contour of the figure. If $g$ falls faster than $1/|z|$, the contour can be opened until it surrounds the poles of $g$ instead, clockwise. The sum is then minus the sum of the residues there.

![Left: plane of the complex energy z; bosonic frequencies, filled circles, and fermionic ones, open squares, alternate on the imaginary axis, and the propagator has poles, crosses, at plus and minus omega on the real axis; a dashed contour surrounds the imaginary axis. Right: correlation functions in imaginary time for beta omega = 2; the boson curve, solid, repeats after beta, and the fermion curve, dashed, changes sign](../../../figures/quantum-field-theory/finite-temperature-and-statistical-qft/matsubara-frequencies.svg)

For one mode, $g(z) = 1/(\omega^2 - z^2)$ has residues $\mp1/2\omega$ at $z = \pm\omega$. With $n_\text{B}(-\omega) = -1 - n_\text{B}(\omega)$,

$$
\frac1\beta\sum_n\frac{1}{\omega_n^2 + \omega^2} = \frac{n_\text{B}(\omega) - n_\text{B}(-\omega)}{2\omega} = \frac{1 + 2n_\text{B}(\omega)}{2\omega} .
$$

The 1 is the vacuum fluctuation of the mode, and $2n_\text{B}$ is the contribution of the thermal quanta, in the numbers given by Bose–Einstein statistics. For fermionic frequencies the function $n_\text{F}(z) = 1/(e^{\beta z} + 1)$ has the poles, with residue $-1/\beta$, and the result is $[1 - 2n_\text{F}(\omega)]/2\omega$.

## Worked example: thermal mass

Let massless particles interact through $\mathcal L_\text{int} = -\lambda\phi^4/4!$. In the lowest-order correction a line closes on itself. Replacing two of the four fields by their average, in 6 possible ways, gives $\frac{6\lambda}{4!}\langle\phi^2\rangle\phi^2 = \frac12\cdot\frac\lambda2\langle\phi^2\rangle\,\phi^2$, which is a mass term with

$$
\delta m^2 = \frac\lambda2\langle\phi^2\rangle = \frac\lambda2\int\frac{\dd^3p}{(2\pi)^3}\,\frac{1 + 2n_\text{B}(|\vec p|)}{2|\vec p|} .
$$

The first term is infinite but does not depend on $T$. It is the vacuum correction, absorbed in the definition of the mass at $T = 0$, here chosen to be zero. The second is finite:

$$
m_\text{th}^2 = \frac\lambda2\cdot\frac{1}{2\pi^2}\int_0^\infty\frac{p\,\dd p}{e^{\beta p} - 1} = \frac\lambda2\cdot\frac{1}{2\pi^2}\cdot\frac{\pi^2(k_\text{B}T)^2}{6} = \frac{\lambda(k_\text{B}T)^2}{24} .
$$

Particles that are massless in vacuum acquire a mass by moving through the thermal bath. For $\lambda = 1$ and $k_\text{B}T = 150\unit{MeV}$, $m_\text{th} = 150/\sqrt{24} = 30.6\unit{MeV}$.

**How good is this?** The particles in the loop should themselves have the thermal mass. Solving the equation again with $\omega_{\vec p} = \sqrt{|\vec p|^2 + m_\text{th}^2}$ in the thermal term gives $28.1\unit{MeV}$, which is $8\%$ less. For small $\lambda$ this change comes from the frequency $n = 0$, whose term $k_\text{B}T/(|\vec p|^2 + m^2)$ is sensitive to small masses. It contributes $-k_\text{B}T\,m_\text{th}/4\pi$ to $\langle\phi^2\rangle$, so the correction to $m_\text{th}^2$ is of order $\lambda^{3/2}$ and not $\lambda^2$. Thermal perturbation theory for massless bosons is not a plain power series in $\lambda$.

## Returning to real time

An experiment measures the response at real energies $E$, while the formalism gives values at the points $i\omega_n$. The two are values of one analytic function. The retarded function, which describes the response after a disturbance, is obtained from the points with $\omega_n > 0$ by continuing to $i\omega_n \to E + i0^+$. For the free field,

$$
\frac{1}{\omega_n^2 + \omega_{\vec p}^2} \;\longrightarrow\; \frac{1}{\omega_{\vec p}^2 - (E + i0^+)^2} ,
$$

with poles at the particle energies $E = \pm\omega_{\vec p}$. The continuation is unique if one requires that the function be analytic in the upper half-plane and decrease at infinity. The substitution must be made after the frequency sums, with factors such as $e^{i\beta\omega_n} = 1$ already simplified.

## Checks

- **A number.** For $\beta = \omega = 1$ in some unit, the exact sum is $\frac12\coth\frac12 = 1.0820$. The term $n = 0$ gives $1$, and the terms with $|n| \le 10$ give $1.0772$.
- **Partition function of a mode.** Since $\partial\ln Z/\partial(\omega^2) = -\frac12\int_0^\beta\dd\tau\langle\phi^2\rangle$, the sum gives $\partial\ln Z/\partial\omega = -\beta(\frac12 + n_\text{B})$. This is the derivative of $\ln Z = -\frac12\beta\omega - \ln(1 - e^{-\beta\omega})$, the logarithm of $\sum_ne^{-\beta\omega(n+1/2)}$ for a harmonic oscillator.
- **Low temperature.** As $\beta \to \infty$ the spacing $2\pi/\beta$ goes to zero, the sum becomes $\int\dd\omega_n/2\pi$, and the vacuum value $1/2\omega$ returns.
- **High temperature.** For $k_\text{B}T \gg \omega$ the term $n = 0$ dominates and gives $k_\text{B}T/\omega^2$, the classical equipartition value of $\langle\phi^2\rangle$.
- **Units.** Restoring $\hbar$, the circumference is $\hbar\beta$. At $T = 300\unit K$ it is $25.5\unit{fs}$, and the lowest fermionic frequency corresponds to $\pi k_\text{B}T = 81.2\unit{meV}$.

## Common mistakes and limits

- **Taking $\omega_n$ for energies of particles.** They are the labels of a Fourier series. The spectrum appears only after the continuation.
- **Using bosonic frequencies for fermions.** The fermionic set does not contain zero, so at high temperature every fermionic mode has at least the "energy" $\pi k_\text{B}T$.
- **Forgetting the convergence condition.** For $g = 1/(z - \xi)$, which falls only as $1/|z|$, the sum depends on the order of the operators at equal times and needs a factor $e^{i\omega_n0^+}$.
- **Continuing numerical data carelessly.** Small errors at the points $i\omega_n$ are strongly amplified at real energies.
- **Applying it out of equilibrium.** The trick rests on $e^{-\beta H}$. A system driven away from equilibrium needs a formalism in real time.

## Connections

The method combines the [generating functional](../functional-integral/generating-functional.md) with [Feynman diagrams](../interactions/feynman-diagrams.md) and [analytic continuation](../../analysis/complex-analysis/analytic-continuation.md). The next page, *QFT in condensed matter*, uses the fermionic sum to derive the superconducting transition. *Lattice QCD* evaluates the same periodic functional integral numerically.
