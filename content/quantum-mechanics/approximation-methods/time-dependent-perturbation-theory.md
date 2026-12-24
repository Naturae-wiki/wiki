---
id: quantum-mechanics/approximation-methods/time-dependent-perturbation-theory
title: Time-dependent perturbation theory
summary: Transition amplitudes between states under a time-varying perturbation, computed order by order.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/interaction-picture
tags: [quantum-mechanics, perturbation-theory, transitions, resonance]
aliases: [teoria delle perturbazioni dipendenti dal tempo]
references:
  - title: Perturbation theory (quantum mechanics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Perturbation_theory_(quantum_mechanics)
    license: CC-BY-SA-4.0
    note: "Checked the exact coupled equations for the amplitudes, their solution by iteration, the first-order term and the link with the Dyson series and the golden rule."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An isolated system in a state of definite energy stays there. If something acts on it for a while, such as a light wave, a passing charged particle or a voltage pulse, it may later be found in a different energy state. Time-dependent perturbation theory computes the probability of such a **transition** when the action is weak. It is the basis of the theory of absorption and emission of light, and of most calculations of rates in atomic, nuclear and solid-state physics.

## The idea in words

Without the perturbation each energy state only turns its phase, like the hand of a clock. A weak perturbation continually transfers a little amplitude from the initial state to the others. The contributions sent to a given final state at different moments arrive with different phases, because the two clocks run at different rates.

If the perturbation is steady, these contributions soon point in all directions and cancel. If it oscillates at the difference between the two clock rates, every new contribution points the same way and the amplitude keeps growing. This is **resonance**, like pushing a swing in time with its motion. The first-order result is exactly this sum of contributions. Higher orders describe amplitude transferred more than once.

## Precise statement

Let the Hamiltonian be $H = H_0+V(t)$, where $H_0$ does not depend on time and has orthonormal eigenkets $|n\rangle$ with energies $E_n$, in joules. The perturbation $V(t)$ is a self-adjoint operator, also in joules, that acts from $t=0$. Define
$$
\omega_{fn} = \frac{E_f-E_n}{\hbar},\qquad V_{fn}(t) = \langle f|V(t)|n\rangle
$$
the transition angular frequency, in $\mathrm{s^{-1}}$, and the matrix element. The system starts in $|i\rangle$. At time $t$ the amplitude to find it in $|f\rangle\ne|i\rangle$ is, to first order,
$$
c_f^{(1)}(t) = -\frac{\mathrm i}{\hbar}\int_0^te^{\mathrm i\omega_{fi}t'}\,V_{fi}(t')\,\dd t'
$$
and the transition probability is $P_{i\to f}(t)\approx|c_f^{(1)}(t)|^2$. The approximation needs $P_{i\to f}\ll1$.

## Derivation

In the [interaction picture](../postulates-and-formalism/interaction-picture.md) the known motion due to $H_0$ is removed from the state. With $|\psi_\text{S}\rangle$ the state in the Schrödinger picture,
$$
|\psi_\text{I}(t)\rangle = e^{\mathrm iH_0t/\hbar}|\psi_\text{S}(t)\rangle,\qquad V_\text{I}(t) = e^{\mathrm iH_0t/\hbar}\,V(t)\,e^{-\mathrm iH_0t/\hbar},\qquad \mathrm i\hbar\frac{\dd}{\dd t}|\psi_\text{I}\rangle = V_\text{I}(t)|\psi_\text{I}\rangle
$$
Expand $|\psi_\text{I}(t)\rangle = \sum_nc_n(t)|n\rangle$. The coefficient $c_n$ differs from the ordinary amplitude $\langle n|\psi_\text{S}\rangle$ only by a phase, so $|c_n|^2$ is the probability of finding the energy $E_n$. Apply $\langle f|$ to the equation of motion. Since $\langle f|V_\text{I}|n\rangle = e^{\mathrm iE_ft/\hbar}V_{fn}e^{-\mathrm iE_nt/\hbar}$,
$$
\mathrm i\hbar\,\dot c_f = \sum_nV_{fn}(t)\,e^{\mathrm i\omega_{fn}t}\,c_n(t)
$$
These coupled equations are still exact. Integrating from $0$, with $c_n(0) = \delta_{ni}$,
$$
c_f(t) = \delta_{fi}-\frac{\mathrm i}{\hbar}\sum_n\int_0^tV_{fn}(t')\,e^{\mathrm i\omega_{fn}t'}\,c_n(t')\,\dd t'
$$
The unknown is still inside the integral, but multiplied by $V$. To lowest order replace $c_n(t')$ by its initial value $\delta_{ni}$. Only the term $n=i$ survives, which is the first-order formula.

**Second order.** Insert the first-order coefficients in the integral instead:
$$
c_f^{(2)}(t) = \Big(-\frac{\mathrm i}{\hbar}\Big)^2\sum_n\int_0^t\dd t'\int_0^{t'}\dd t''\,e^{\mathrm i\omega_{fn}t'}V_{fn}(t')\,e^{\mathrm i\omega_{ni}t''}V_{ni}(t'')
$$
Read it from right to left: the system goes from $i$ to an **intermediate state** $n$ at time $t''$, then from $n$ to $f$ at the later time $t'$. All intermediate states and all times are summed, before taking the squared modulus. Repeating the substitution produces the full series, called the *Dyson series*.

## Constant and oscillating perturbations

**Constant.** If $V$ is switched on at $t=0$ and then stays constant, the integral of the exponential gives
$$
P_{i\to f}(t) = \frac{|V_{fi}|^2}{\hbar^2}\left[\frac{\sin(\omega_{fi}t/2)}{\omega_{fi}/2}\right]^2
$$
For $\omega_{fi}\neq0$ the probability oscillates and never exceeds $4|V_{fi}|^2/(\hbar\omega_{fi})^2$. A constant perturbation causes large transitions only between states of nearly equal energy.

**Oscillating.** Let $V(t) = V\cos\omega t$ with $\omega>0$. Writing the cosine as two exponentials gives two integrals, containing the frequencies $\omega_{fi}-\omega$ and $\omega_{fi}+\omega$. For $E_f>E_i$ and $\omega$ near $\omega_{fi}$, the second keeps oscillating and stays small, while the first grows. Keeping only the first, and calling $\Delta = \omega_{fi}-\omega$ the **detuning**,
$$
P_{i\to f}(t)\approx\frac{|V_{fi}|^2}{4\hbar^2}\left[\frac{\sin(\Delta\,t/2)}{\Delta/2}\right]^2
$$
The system absorbs the energy $\hbar\omega\approx E_f-E_i$. If $E_f<E_i$ the other term is resonant and the system gives up energy $\hbar\omega$: this is stimulated emission. As a function of $\omega$ the probability is a peak of height $|V_{fi}|^2t^2/4\hbar^2$. It falls to zero at $\Delta = \pm2\pi/t$, so it becomes narrower as the perturbation lasts longer.

## Worked example: an electron in a well driven by light

An electron occupies the ground state of an infinite well of width $L = 1\unit{nm}$. The first two levels are $0.376$ and $1.504\unit{eV}$, so $\hbar\omega_{21} = 1.128\unit{eV}$ and $\omega_{21} = 1.714\times10^{15}\unit{s^{-1}}$. An oscillating electric field of amplitude $F = 10^7\unit{V/m}$ along the well adds $V(t) = eF(x-L/2)\cos\omega t$.

**Matrix element.** With the well functions $\sqrt{2/L}\sin(n\pi x/L)$, the integral gives $\langle2|x-L/2|1\rangle = -16L/9\pi^2 = -0.180\unit{nm}$. Hence $|V_{21}| = 1.80\unit{meV}$, much smaller than $\hbar\omega_{21}$.

**On resonance.** For $\omega = \omega_{21}$ the probability is $P = (|V_{21}|t/2\hbar)^2$. After $t = 100\unit{fs}$ it is $(1.80\unit{meV}\times100\unit{fs}/(2\times658.2\unit{meV\,fs}))^2 = 0.0187$. Integrating the coupled equations numerically with twelve levels gives $0.0186$.

**Off resonance.** At the same time the peak falls to zero for a photon energy that differs from $1.128\unit{eV}$ by $2\pi\hbar/t = 41.4\unit{meV}$. For a difference of $20\unit{meV}$ the formula gives $0.0081$ and the numerical solution $0.0080$.

**A forbidden transition.** The third state is even about the centre, like the first, so $V_{31} = 0$ and the transition $1\to3$ does not occur at first order. It appears at second order, mainly through $1\to2\to3$. Zeros of this kind are called **selection rules**.

![Left: first-order probability of the transition 1 to 2 against photon energy; after 100 fs the peak is four times higher and half as wide as after 50 fs. Right: probability against time. On resonance the first-order parabola leaves the numerical curve after about 300 fs and exceeds 1, while the numerical curve turns back at 1; with 2 meV detuning first order also overestimates the maximum](../../../figures/quantum-mechanics/approximation-methods/driven-transition-probability.svg)

## Checks

**Dimensions.** $V_{fi}\,t/\hbar$ is $\mathrm{J\,s/(J\,s)}$, so the amplitude is a pure number.

**Where it fails.** On resonance the first-order probability grows as $t^2$ and reaches $1$ at $t = 2\hbar/|V_{21}| = 731\unit{fs}$, which cannot be right for longer times. At $300\unit{fs}$ it gives $0.169$ against the numerical $0.159$. At $800\unit{fs}$ it gives $1.20$ against $0.790$. The true probability oscillates between $0$ and $1$ because the amplitude returns to the initial state, an effect of higher order.

**Slow perturbations.** Take a pulse $V(t) = V e^{-t^2/\tau^2}$ of duration $\tau$, acting from $-\infty$ to $+\infty$. The first-order integral is a Gaussian [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md):
$$
P_{i\to f} = \frac{\pi|V_{fi}|^2\tau^2}{\hbar^2}\,e^{-\omega_{fi}^2\tau^2/2}
$$
For $\omega_{fi}\tau\gg1$ it is exponentially small. A slow pulse leaves the system in its original level, in agreement with the *adiabatic approximation*.

## Common mistakes and limits

- **Judging validity by the size of $V$ alone.** What matters is the transferred probability. On resonance even a tiny $V$ gives a large effect if it acts long enough.
- **Adding probabilities of different paths.** The amplitudes through different intermediate states are added first, then squared.
- **Saying that energy must be conserved exactly.** For a perturbation lasting a time $t$, transitions occur within a range of about $2\pi\hbar/t$ around resonance. A time-dependent $V$ exchanges energy with the system.
- **Reading $P/t$ as a constant rate.** For a single final state on resonance the probability grows as $t^2$. A constant rate appears only after summing over many closely spaced final states, which leads to *Fermi's golden rule*.
- **Forgetting the initial state.** At second order the probability of remaining in $|i\rangle$ is $1-\sum_{f\ne i}|c_f^{(1)}|^2$. First-order amplitudes alone do not preserve the norm.
- **Forgetting that the field is classical here.** The applied field is a given function of time. Spontaneous emission, which happens without any applied field, requires a quantum theory of light.

## Connections

The derivation is the [interaction picture](../postulates-and-formalism/interaction-picture.md) solved by repeated substitution, starting from the [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md). *Fermi's golden rule* applies the first-order result to a continuum of final states. The *Adiabatic approximation* and the *Sudden approximation* treat very slow and very fast changes, even when they are large. The same expansion in time-ordered integrals leads in quantum field theory to the scattering matrix and to Feynman diagrams.
