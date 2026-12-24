---
id: statistical-mechanics/stochastic-and-nonequilibrium-processes/linear-response
title: Linear response
summary: The response of a system to a weak perturbation, expressed through susceptibilities.
prerequisites: [statistical-mechanics/stochastic-and-nonequilibrium-processes/langevin-equation]
tags: [statistical-mechanics, linear-response, susceptibility, causality, nonequilibrium]
aliases: [risposta lineare, teoria della risposta lineare]
references:
  - title: Linear response function
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Linear_response_function
    license: CC-BY-SA-4.0
    note: Checked the meaning and names of the response function, the poles in the lower half-plane, the Kramers-Kronig link and the 1957 article by Kubo.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

We learn about a system by disturbing it gently and watching what happens: we pull on a bead, apply a voltage, shine light, switch on a magnetic field. If the disturbance is weak, the reaction is proportional to it, and a single function describes the reaction to every possible weak disturbance. This function is the response function, and its frequency-dependent form is the susceptibility. This page defines both, computes them for a trapped Brownian particle, and shows that they are already determined by the fluctuations of the undisturbed system.

## The idea in words

Give the system a brief tap at time $t'$ and record the average of some quantity afterwards. The record rises, perhaps oscillates, and dies away as the system forgets. Any force that varies in time can be regarded as a sequence of small taps, one after the other. If the response is linear, the taps do not influence each other. The total effect at time $t$ is the sum of the records of all earlier taps, each weighted with its strength.

Two properties follow from the picture. The system cannot react before it is tapped, which is **causality**. And in a system at rest in equilibrium only the time elapsed since a tap matters, not the date.

The word *average* is important. A microscopic bead jitters all the time, and the effect of a weak force may be invisible in a single record. Linear response describes the mean over many repetitions.

## Precise statement

Let a system in equilibrium at temperature $T$ have the energy $H$, and let an external force $F(t)$ change it to $H-F(t)A$. The quantity $A$ is said to be **conjugate** to $F$: a displacement for a mechanical force, a magnetic moment for a magnetic field. For an observable $B$, let $\Delta B(t) = \langle B(t)\rangle-\langle B\rangle_\text{eq}$ be the change of its average. To first order in $F$,

$$
\Delta B(t) = \int_{-\infty}^t\chi_{BA}(t-t')\,F(t')\,\dd t'
$$

The function $\chi_{BA}(t)$ is the **response function**, with $\chi_{BA}(t) = 0$ for $t<0$. Its unit is that of $B$ divided by that of $F$ and by a second. For a displacement and a force it is $\mathrm{m/(N\,s)}$. The **susceptibility** is its [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md)

$$
\chi_{BA}(\omega) = \int_0^\infty\chi_{BA}(t)\,e^{\mathrm i\omega t}\,\dd t = \chi'(\omega)+\mathrm i\chi''(\omega)
$$

where $\omega$ is the angular frequency. It is distinguished from the response function by its argument.

**Why the susceptibility is useful.** Insert $F(t) = F_0\cos\omega t = \mathrm{Re}(F_0e^{-\mathrm i\omega t})$ and substitute $s = t-t'$. The integral becomes $F_0e^{-\mathrm i\omega t}\int_0^\infty\chi(s)e^{\mathrm i\omega s}\,\dd s$, so

$$
\Delta B(t) = F_0\,\mathrm{Re}\left[\chi(\omega)\,e^{-\mathrm i\omega t}\right] = F_0\left[\chi'(\omega)\cos\omega t+\chi''(\omega)\sin\omega t\right]
$$

The response has the frequency of the force. The part $\chi'$ is in phase with it, and $\chi''$ lags by a quarter period. At $\omega = 0$ we obtain the static susceptibility $\chi(0) = \int_0^\infty\chi(t)\,\dd t$.

**Dissipation.** For $B = A = x$, a displacement, the force does work at the rate $F\dot x$. With $\dot x = F_0\omega(-\chi'\sin\omega t+\chi''\cos\omega t)$, the average over a period keeps only the $\cos^2$ term:

$$
\bar P = \tfrac12\,\omega\,\chi''(\omega)\,F_0^2
$$

The imaginary part measures the absorbed power. In equilibrium it cannot be negative for $\omega>0$.

## Example: a trapped Brownian particle

Take a bead obeying the [Langevin equation](langevin-equation.md) with friction coefficient $\gamma$, in a trap of stiffness $k$. In the overdamped limit

$$
\gamma\,\frac{\dd x}{\dd t} = -kx+F(t)+\xi(t)
$$

The random force $\xi$ has zero mean, so averaging removes it: $\gamma\,\dd\langle x\rangle/\dd t = -k\langle x\rangle+F(t)$. Using the integrating factor $e^{kt/\gamma}$, for a bead with $\langle x\rangle = 0$ in the distant past,

$$
\langle x(t)\rangle = \int_{-\infty}^t\frac1\gamma\,e^{-k(t-t')/\gamma}\,F(t')\,\dd t'
$$

This has the required form, with

$$
\chi(t) = \frac1\gamma\,e^{-t/\tau_\text{r}}\quad(t>0),\qquad \tau_\text{r} = \frac\gamma k,\qquad \chi(\omega) = \frac{1}{k-\mathrm i\omega\gamma}
$$

where $\tau_\text{r}$ is the relaxation time of the position. Separating the parts,

$$
\chi' = \frac1k\,\frac{1}{1+\omega^2\tau_\text{r}^2},\qquad \chi'' = \frac1k\,\frac{\omega\tau_\text{r}}{1+\omega^2\tau_\text{r}^2}
$$

At low frequency the bead follows the force as a spring would, $\chi\to1/k$. At high frequency it cannot keep up. Dissipation $\chi''$ peaks at $\omega\tau_\text{r} = 1$. Keeping the mass $m$ gives $\chi(\omega) = 1/(k-m\omega^2-\mathrm i\omega\gamma)$, the resonance curve of the [driven oscillator](../../mechanics/oscillations/driven-oscillator.md).

## Worked example with numbers

Use the bead in water of the Langevin equation page: radius $0.50\unit{\mu m}$, $\gamma = 8.4\times10^{-9}\unit{kg/s}$, $T = 298\unit K$. Let the trap have $k = 1.0\times10^{-5}\unit{N/m}$.

- **Relaxation time:** $\tau_\text{r} = \gamma/k = 0.84\unit{ms}$. The peak of $\chi''$ is at $1/(2\pi\tau_\text{r}) = 190\unit{Hz}$. The velocity relaxes in $m/\gamma = 6.6\times10^{-8}\unit s$, so neglecting inertia is justified.
- **Static response:** a constant force $F_0 = 50\unit{fN}$ shifts the mean by $F_0/k = 5.0\unit{nm}$. The thermal jitter is $\sqrt{k_\text{B}T/k} = 20\unit{nm}$, with $k_\text{B}$ the Boltzmann constant. The shift is hidden in a single snapshot but clear in the mean.
- **Force lasting** $3.0\unit{ms}$: at its end the mean displacement is $5.0\,(1-e^{-3.0/0.84})\unit{nm} = 4.9\unit{nm}$, and afterwards it decays with the time constant $\tau_\text{r}$.
- **Absorbed power** for an oscillating force of amplitude $50\unit{fN}$ at $190\unit{Hz}$: $\omega = 1192\unit{s^{-1}}$ and $\chi'' = 1/2k$, so $\bar P = 7.5\times10^{-20}\unit W$, about $18\,k_\text{B}T$ per second.

![Left: mean displacement of the trapped bead when a force of 50 fN acts for 3 ms (shaded); the line is the linear response integral, the circles are averages over 100000 simulated noisy beads. Right: real part (solid) and imaginary part (dashed) of the susceptibility times the trap stiffness against frequency; the dissipative part peaks at 190 Hz (dotted line)](../../../figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/trapped-bead-response.svg)

## The response from equilibrium fluctuations

The response function can be found without applying any force. We show this for a classical system.

Let a small constant force $F$ act for a very long time and be switched off at $t = 0$. Until then the system is in equilibrium with energy $H-FA$. With $\beta = 1/k_\text{B}T$, the probability of a microscopic state is proportional to $e^{-\beta(H-FA)}\simeq e^{-\beta H}(1+\beta FA)$. After $t = 0$ each state evolves under $H$ alone, and $B(t)$ denotes the value reached at time $t$ from a given initial state. Averages with the weight $e^{-\beta H}$ are written $\langle\cdot\rangle$. To first order in $F$,

$$
\frac{\langle B(t)\,(1+\beta FA)\rangle}{\langle1+\beta FA\rangle}\simeq\langle B\rangle+\beta F\left[\langle B(t)A(0)\rangle-\langle B\rangle\langle A\rangle\right]
$$

The bracket is the equilibrium correlation function $C_{BA}(t) = \langle\delta B(t)\,\delta A(0)\rangle$, where $\delta$ marks the deviation from the mean. Therefore $\Delta B(t) = \beta F\,C_{BA}(t)$.

The definition of the response function gives for the same experiment $\Delta B(t) = F\int_{-\infty}^0\chi_{BA}(t-t')\,\dd t' = F\int_t^\infty\chi_{BA}(s)\,\dd s$. Equating the two and differentiating with respect to $t$,

$$
\chi_{BA}(t) = -\frac{1}{k_\text{B}T}\,\frac{\dd C_{BA}(t)}{\dd t}\qquad(t>0)
$$

A system pushed out of equilibrium by a weak force returns in the same way as it does, on average, from a spontaneous fluctuation. This is the classical form of the *fluctuation-dissipation theorem*. In quantum mechanics operators at different times do not commute, and the corresponding expression for the response function is the Kubo formula, after Kubo's article of 1957.

**Test.** For the trapped bead without force, multiply the solution $x(t) = x(0)e^{-t/\tau_\text{r}}+(\text{noise after }0)$ by $x(0)$ and average. The equipartition theorem gives $\langle x^2\rangle = k_\text{B}T/k$, so $C(t) = (k_\text{B}T/k)\,e^{-t/\tau_\text{r}}$. The formula yields $\chi(t) = e^{-t/\tau_\text{r}}/(k\tau_\text{r}) = e^{-t/\tau_\text{r}}/\gamma$, the result found above by solving the equation.

## Checks

**Dimensions.** $C/k_\text{B}T$ is $\mathrm{m^2/J} = \mathrm{m/N}$, and its time derivative is $\mathrm{m/(N\,s)}$, as required.

**Static limit.** Integrating the formula from $0$ to $\infty$ gives $\chi_{AA}(0) = \langle\delta A^2\rangle/k_\text{B}T$, provided the correlation vanishes at long times. For the bead this is $1/k$. The static susceptibility is a measure of equilibrium fluctuations and cannot be negative.

**Causality.** Because $\chi(t) = 0$ for $t<0$, the function $\chi(\omega)$ has no singularity in the upper half of the complex $\omega$ plane. The pole of $1/(k-\mathrm i\omega\gamma)$ is at $\omega = -\mathrm ik/\gamma$, in the lower half. It follows that $\chi'$ and $\chi''$ determine each other through the [Kramers-Kronig relations](../../analysis/complex-analysis/kramers-kronig-relations.md).

## Common mistakes and limits

- **Forgetting that "weak" needs a scale.** The derivation expands $e^{\beta FA}$, so $F$ times the typical fluctuation of $A$ must be small compared with $k_\text{B}T$; in the example it is $0.25\,k_\text{B}T$. The harmonic bead is special, since its mean response is linear for any force. A magnetic moment in a strong field, by contrast, saturates.
- **Mixing sign conventions.** With $e^{+\mathrm i\omega t}$ for the time dependence, as is common in engineering, $\chi''$ changes sign and the poles move to the other half-plane.
- **Reading $\chi(\omega)F(\omega)$ as a product in time.** In time the relation is a [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md). The response at $t$ depends on the whole past.
- **Using the correlation formula away from equilibrium.** The definition of $\chi$ applies to any stable steady state, but the link with $C$ used the canonical distribution. It fails in general for driven or living systems.
- **Trusting linearity near a critical point.** There fluctuations grow, $\chi(0)$ becomes very large, and the range of forces that count as weak shrinks.

## Connections

The page builds on the [Langevin equation](langevin-equation.md) and its velocity correlations. The *fluctuation-dissipation theorem* expresses the last formula in terms of frequencies and extends it to quantum systems, and the *Green-Kubo relations* apply it to viscosity, conductivity and diffusion. When several forces and responses are present, the symmetry between $\chi_{BA}$ and $\chi_{AB}$ leads to the [Onsager relations](../../thermodynamics/irreversible-thermodynamics/onsager-relations.md).
