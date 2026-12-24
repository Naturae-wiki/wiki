---
id: quantum-mechanics/one-dimensional-problems/ladder-operators
title: Ladder operators for the harmonic oscillator
summary: Creation and annihilation operators that raise and lower the oscillator energy and solve it algebraically.
prerequisites:
  - quantum-mechanics/one-dimensional-problems/quantum-harmonic-oscillator
  - quantum-mechanics/postulates-and-formalism/commutators
tags: [quantum-mechanics, harmonic-oscillator, ladder-operators, commutators]
aliases: [operatori di creazione e distruzione, operatori a scala]
references:
  - title: Quantum harmonic oscillator
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_harmonic_oscillator
    license: CC-BY-SA-4.0
    note: Checked the outline of the ladder method, the attribution to Dirac, the Gaussian ground state from a|0⟩ = 0 and the zero-point energy.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The energy levels of the [quantum harmonic oscillator](quantum-harmonic-oscillator.md) are equally spaced, $E_n = \hbar\omega(n+\tfrac12)$. Solving the Schrödinger equation as a differential equation gives this result after some work with series and polynomials, but it does not make the regular spacing look inevitable. Ladder operators do. They are two operators, one of which moves any energy state up by exactly one step while the other moves it down by one step. The whole spectrum then follows from a single commutator, and most averages can be computed without an integral.

## The idea in words

Classically, the energy of an oscillator is a sum of two squares, one for position and one for momentum. A sum of squares can be factored with complex numbers: $u^2+v^2=(u-\mathrm iv)(u+\mathrm iv)$. In quantum mechanics the same factorization almost works. Position and momentum do not commute, so the product of the two factors differs from the energy by a constant. That constant is the zero-point energy, and the two factors are the ladder operators.

The picture to keep in mind is a ladder with a lowest rung and no highest one. The **raising** operator $a^\dagger$ climbs one rung and adds the energy $\hbar\omega$. The **lowering** operator $a$ descends one rung and removes the same amount. On the lowest rung, $a$ gives zero, and the descent stops.

![Left: the first four oscillator wave functions, each drawn at its own energy, inside the dashed parabolic potential. Right: the same levels as rungs of a ladder; solid arrows show the raising operator and dashed arrows the lowering operator, with the factor each one produces](../../../figures/quantum-mechanics/one-dimensional-problems/oscillator-ladder.svg)

The method is usually credited to Paul Dirac. The operators are also called **creation** and **annihilation** operators, because each step can be read as adding or removing one quantum of energy $\hbar\omega$.

## Precise statement

Consider a particle of mass $m$ (kg) in the potential $\tfrac12 m\omega^2x^2$, where $\omega$ is the angular frequency (rad/s). Its Hamiltonian, the energy operator, is

$$
H=\frac{p^2}{2m}+\frac12m\omega^2x^2,\qquad [x,p]=\mathrm i\hbar .
$$

Here $x$ and $p$ are the position and momentum operators and $\hbar$ is the reduced Planck constant (J s). Define the length and momentum scales

$$
x_0=\sqrt{\frac{\hbar}{m\omega}},\qquad p_0=\frac{\hbar}{x_0}=\sqrt{\hbar m\omega}.
$$

The ladder operators are the dimensionless combinations

$$
a=\frac{1}{\sqrt2}\left(\frac{x}{x_0}+\mathrm i\,\frac{p}{p_0}\right),\qquad
a^\dagger=\frac{1}{\sqrt2}\left(\frac{x}{x_0}-\mathrm i\,\frac{p}{p_0}\right).
$$

Each is the adjoint of the other, because $x$ and $p$ are self-adjoint and the dagger changes the sign of $\mathrm i$. They satisfy

$$
[a,a^\dagger]=1,\qquad H=\hbar\omega\left(a^\dagger a+\tfrac12\right).
$$

The operator $N=a^\dagger a$ is the **number operator**. Its eigenvalues are $n=0,1,2,\dots$, and on its normalized eigenstates $|n\rangle$

$$
a\,|n\rangle=\sqrt n\,|n-1\rangle,\qquad a^\dagger|n\rangle=\sqrt{n+1}\,|n+1\rangle .
$$

## Derivation of the spectrum

**The commutator.** An operator commutes with itself, so only the mixed terms survive:

$$
[a,a^\dagger]=\frac12\left(-\frac{\mathrm i}{x_0p_0}[x,p]+\frac{\mathrm i}{x_0p_0}[p,x]\right)=\frac12\cdot\frac{2\hbar}{x_0p_0}=1 .
$$

**The Hamiltonian.** Multiply the factors, keeping their order:

$$
a^\dagger a=\frac12\left(\frac{x^2}{x_0^2}+\frac{p^2}{p_0^2}+\frac{\mathrm i}{x_0p_0}[x,p]\right)=\frac{m\omega x^2}{2\hbar}+\frac{p^2}{2m\hbar\omega}-\frac12 .
$$

Multiplying by $\hbar\omega$ gives $\hbar\omega\,a^\dagger a=H-\tfrac12\hbar\omega$, which is the stated result. The extra $\tfrac12$ comes entirely from $[x,p]\neq0$.

**One step up, one step down.** The product rule for [commutators](../postulates-and-formalism/commutators.md) gives $[N,a]=[a^\dagger,a]\,a=-a$ and $[N,a^\dagger]=a^\dagger[a,a^\dagger]=a^\dagger$. Suppose $N|\nu\rangle=\nu|\nu\rangle$, where $\nu$ is a real number about which nothing else is assumed. Then

$$
N\,a|\nu\rangle=(aN-a)|\nu\rangle=(\nu-1)\,a|\nu\rangle,\qquad N\,a^\dagger|\nu\rangle=(\nu+1)\,a^\dagger|\nu\rangle .
$$

So $a|\nu\rangle$ is either zero or an eigenvector with eigenvalue $\nu-1$, and $a^\dagger|\nu\rangle$ has eigenvalue $\nu+1$.

**The ladder has a bottom.** For normalized $|\nu\rangle$, the squared norm of $a|\nu\rangle$ is $\langle\nu|a^\dagger a|\nu\rangle=\nu$. A squared norm cannot be negative, so $\nu\ge0$. Apply $a$ again and again: the eigenvalues $\nu,\nu-1,\nu-2,\dots$ would eventually become negative unless some step gives the zero vector. The norm formula says that this happens only when the current eigenvalue is exactly $0$. Therefore $\nu$ must be a non-negative integer, which we call $n$.

**The factors.** The squared norm of $a|n\rangle$ is $n$, and that of $a^\dagger|n\rangle$ is $\langle n|aa^\dagger|n\rangle=\langle n|(N+1)|n\rangle=n+1$. Choosing the phases of the states so that the factors are positive gives $\sqrt n$ and $\sqrt{n+1}$. Repeated climbing yields

$$
|n\rangle=\frac{(a^\dagger)^n}{\sqrt{n!}}\,|0\rangle .
$$

**The lowest state exists and is unique.** In the position representation $p=-\mathrm i\hbar\,\dd/\dd x$, and $\hbar/p_0=x_0$, so $a|0\rangle=0$ becomes a first-order equation:

$$
\frac{x}{x_0}\psi_0+x_0\frac{\dd\psi_0}{\dd x}=0\quad\Rightarrow\quad
\psi_0(x)=\frac{1}{(\pi x_0^2)^{1/4}}\,\mathrm e^{-x^2/2x_0^2}.
$$

It has one solution up to a constant, and that solution can be normalized. Any state with eigenvalue $n$, lowered $n$ times, becomes a multiple of this $|0\rangle$, and since $a^\dagger a=N$ multiplies each state by its eigenvalue, climbing back $n$ steps returns the original state times a nonzero number. So every state with eigenvalue $n$ is a multiple of $(a^\dagger)^n|0\rangle$: there is a single ladder and no degeneracy. The probability density $|\psi_0|^2$ is a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md) with standard deviation $x_0/\sqrt2$. Applying $a^\dagger$ to it produces the higher wave functions, with their [Hermite polynomials](../../differential-equations/special-functions/hermite-polynomials.md).

## Worked example: a vibrating molecule

Take the carbon monoxide molecule of the [harmonic oscillator page](quantum-harmonic-oscillator.md): its stretching is an oscillator with the reduced mass of $^{12}\mathrm C$ and $^{16}\mathrm O$, $m=1.139\times10^{-26}\unit{kg}$, and $\omega=4.037\times10^{14}\unit{rad/s}$, from the absorption at $2143\unit{cm^{-1}}$. Here $x$ is the change in bond length from equilibrium.

- One rung is $\hbar\omega=4.26\times10^{-20}\unit{J}=0.266\unit{eV}$, and the ground state lies at $0.133\unit{eV}$.
- The length scale is $x_0=4.79\times10^{-12}\unit{m}=4.79\unit{pm}$.

To find the spread of the bond length in the state $n=2$, invert the definitions: $x=x_0(a+a^\dagger)/\sqrt2$ and $p=-\mathrm ip_0(a-a^\dagger)/\sqrt2$. Then

$$
\langle n|x^2|n\rangle=\frac{x_0^2}{2}\,\langle n|\left(a^2+aa^\dagger+a^\dagger a+(a^\dagger)^2\right)|n\rangle=\left(n+\tfrac12\right)x_0^2 .
$$

The terms $a^2$ and $(a^\dagger)^2$ change $n$ by two, so they give states orthogonal to $|n\rangle$ and contribute nothing. Since $\langle x\rangle=0$ for the same reason, $\Delta x=x_0\sqrt{n+\tfrac12}=4.79\sqrt{2.5}=7.57\unit{pm}$ for $n=2$. The classical amplitude at the same energy is $\sqrt{2E/m\omega^2}=x_0\sqrt{2n+1}=10.7\unit{pm}$, and the root-mean-square displacement of a classical oscillation, amplitude over $\sqrt2$, is again $7.57\unit{pm}$.

## Checks

**Dimensions.** $x/x_0$ and $p/p_0$ are pure numbers, so $a$ is dimensionless and $\hbar\omega\,a^\dagger a$ is an energy. The product $x_0p_0$ has the units of $\hbar$, as the commutator requires.

**Uncertainty.** The same calculation for momentum gives $\Delta p=p_0\sqrt{n+\tfrac12}$, hence $\Delta x\,\Delta p=(n+\tfrac12)\hbar$. The ground state reaches the minimum $\hbar/2$ allowed by the uncertainty principle, and no state falls below it.

**Large $n$.** The relative spacing $(E_{n+1}-E_n)/E_n=1/(n+\tfrac12)$ tends to zero, so the energy looks continuous for a macroscopic oscillator, as in [classical mechanics](../../mechanics/oscillations/harmonic-oscillator.md).

**When the assumption fails.** Equal spacing depends on the potential being exactly quadratic. A term in $x^4$ shifts each level by an amount which, to first order, is proportional to $\langle x^4\rangle=\tfrac34(2n^2+2n+1)x_0^4$. This grows with $n$, so the rungs are no longer equally spaced. Real molecules show such deviations, and a molecule also has only finitely many bound levels before it breaks apart.

## Common mistakes

- **Swapping the order.** $aa^\dagger=N+1$, not $N$. Each exchange of $a$ and $a^\dagger$ costs a term from the commutator.
- **Forgetting the factors.** $a^\dagger|n\rangle$ is not normalized. Its length is $\sqrt{n+1}$, and the factor matters in every matrix element.
- **Confusing $a|0\rangle=0$ with $|0\rangle$.** The right-hand side is the zero vector, which is not a state. The ket $|0\rangle$ is a normalized state with energy $\tfrac12\hbar\omega$.
- **Treating $a$ as an observable.** It is not self-adjoint. Measurable quantities are combinations such as $x\propto a+a^\dagger$ and $N$.
- **Reading "creation" as creating a particle.** For one oscillator, $a^\dagger$ creates a quantum of excitation. The mass on the spring is the same as before.

## Connections

The strategy of finding operators that shift an eigenvalue by a fixed step, then using a positive norm to end the ladder, returns in *angular momentum algebra*, where the ladder has a top as well as a bottom. In *second quantization*, $a^\dagger$ and $a$ add and remove identical particles. In quantum field theory every mode of a [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md) is one of these oscillators, and its quanta are the particles.
