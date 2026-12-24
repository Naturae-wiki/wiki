---
id: quantum-mechanics/postulates-and-formalism/schrodinger-equation
title: Schrodinger equation
summary: The equation governing the time evolution of a quantum state, in time-dependent and stationary form.
prerequisites: [quantum-mechanics/postulates-and-formalism/position-and-momentum-representations]
tags: [quantum-mechanics, time-evolution, hamiltonian, stationary-states]
aliases: [equazione di Schrödinger]
references:
  - title: Schrödinger equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Schr%C3%B6dinger_equation
    license: CC-BY-SA-4.0
    note: Checked the 1926 publication, linearity, unitarity of time evolution, the condition for using the stationary form and the non-relativistic limit.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

If we know the state of a quantum system now, what will it be later? The Schrödinger equation answers this question. It plays the part that Newton's second law plays in mechanics: put in the forces, here through the energy operator, and the initial state, and the equation fixes the state at every later time until a measurement is made. It is one of the postulates of the theory, published by Erwin Schrödinger in 1926, and its authority rests on the agreement of its consequences with experiment.

## The idea in words

A state of definite energy $E$ does very little: its wave function is multiplied by a phase that turns like the hand of a clock, with angular frequency $\omega = E/\hbar$. A global phase cannot be observed, so nothing measurable changes, and the state is called **stationary**. If the energy operator does not change with time, any other state is a sum of stationary states. Their clock hands turn at different rates, so the way in which the terms add up or cancel at each point changes with time. All motion in such a system is this changing interference.

The equation therefore has two forms. The time-dependent form gives the evolution of any state. The stationary, or time-independent, form is an eigenvalue problem that finds the states of definite energy and the allowed energies.

## Precise statement

Let $|\psi(t)\rangle$ be the state at time $t$, in [Dirac notation](dirac-notation.md), and let $H$ be the **Hamiltonian**, the self-adjoint operator that represents the total energy, in joules. The **time-dependent Schrödinger equation** is
$$
\mathrm i\hbar\,\frac{\dd}{\dd t}|\psi(t)\rangle = H\,|\psi(t)\rangle
$$
where $\hbar = 1.0546\times10^{-34}\unit{J\,s}$ is the reduced Planck constant.

For a particle of mass $m$ on a line with potential energy $V(x)$, the Hamiltonian is $H = \hat p^2/2m + V(\hat x)$. In the [position representation](position-and-momentum-representations.md) $\hat p$ acts as $-\mathrm i\hbar\,\partial/\partial x$, so the wave function $\psi(x,t) = \langle x|\psi(t)\rangle$ obeys
$$
\mathrm i\hbar\,\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\frac{\partial^2\psi}{\partial x^2} + V(x)\,\psi
$$
In three dimensions the second derivative becomes the Laplacian $\nabla^2$.

When $H$ does not depend on time, the **stationary Schrödinger equation** is the eigenvalue equation
$$
H|E\rangle = E|E\rangle,\qquad\text{or}\qquad -\frac{\hbar^2}{2m}\frac{\dd^2\phi}{\dd x^2} + V(x)\,\phi = E\,\phi
$$
for the function $\phi(x) = \langle x|E\rangle$.

## Where the equation comes from

A postulate cannot be proved, but two simple requirements almost determine its form.

**Linearity and conserved probability.** Suppose that the state at time $t$ depends linearly on the initial one, $|\psi(t)\rangle = U(t)|\psi(0)\rangle$, and that the total probability $\langle\psi|\psi\rangle$ stays equal to $1$ for every initial state. Then $U^\dagger U = \mathbb 1$, and since the evolution can also be run backwards, $U$ is unitary. For a very short time $\delta t$ it must be close to the identity, so write $U(\delta t) = \mathbb 1 - \mathrm iG\,\delta t$ with some operator $G$. To first order in $\delta t$,
$$
U^\dagger U = \mathbb 1 + \mathrm i(G^\dagger-G)\,\delta t = \mathbb 1
$$
which forces $G^\dagger = G$. The same argument applies to a short step starting at any time $t$, so $|\psi(t+\delta t)\rangle-|\psi(t)\rangle = -\mathrm iG\,\delta t\,|\psi(t)\rangle$. Hence $\mathrm i\,\dd|\psi\rangle/\dd t = G|\psi\rangle$, with $G$ self-adjoint and measured in $\mathrm{s^{-1}}$.

**Identifying $G$ with energy.** The relation $E = \hbar\omega$ says that a state of energy $E$ oscillates as $e^{-\mathrm iEt/\hbar}$. For such a state $G$ must give $E/\hbar$, so $G = H/\hbar$. For a free particle with momentum $p$ this produces the plane wave $e^{\mathrm i(px-Et)/\hbar}$. Substituting it in the wave equation with $V=0$ gives $E = p^2/2m$, the classical kinetic energy. This is the physical input that no symmetry argument about probability can supply.

## Stationary states and the general solution

Look for solutions of the product form $\psi(x,t) = \phi(x)f(t)$. Substituting and dividing by $\phi f$,
$$
\mathrm i\hbar\,\frac{1}{f}\frac{\dd f}{\dd t} = \frac{1}{\phi}\Big[-\frac{\hbar^2}{2m}\frac{\dd^2\phi}{\dd x^2}+V\phi\Big]
$$
The left side depends only on $t$ and the right side only on $x$, so both equal the same constant, which we call $E$. The right side gives the stationary equation, and the left side gives $f(t) = e^{-\mathrm iEt/\hbar}$. In a stationary state $|\psi|^2 = |\phi|^2$ does not depend on time.

Suppose the energies are discrete, $E_n$, with orthonormal eigenkets $|E_n\rangle$. These form a basis, so the initial state can be expanded with coefficients $c_n = \langle E_n|\psi(0)\rangle$. Because the equation is linear, each term evolves independently:
$$
|\psi(t)\rangle = \sum_n c_n\,e^{-\mathrm iE_nt/\hbar}\,|E_n\rangle
$$
Solving a problem with constant $H$ thus takes three steps: find the $E_n$ and $|E_n\rangle$, compute the $c_n$, attach the phases. If part of the energy spectrum is continuous, an integral over it is added to the sum.

## Conservation of probability

Let $\rho = |\psi|^2 = \psi^*\psi$ be the probability density. Its time derivative is $\psi^*\partial_t\psi + \psi\,\partial_t\psi^*$. Insert the equation and its complex conjugate. With $V$ real, the two terms containing $V$ cancel, and what remains is
$$
\frac{\partial\rho}{\partial t} = \frac{\mathrm i\hbar}{2m}\Big(\psi^*\frac{\partial^2\psi}{\partial x^2}-\psi\frac{\partial^2\psi^*}{\partial x^2}\Big) = -\frac{\partial j}{\partial x},\qquad j = \frac{\hbar}{m}\,\mathrm{Im}\Big(\psi^*\frac{\partial\psi}{\partial x}\Big)
$$
The last step uses $\psi^*\psi''-\psi\,\psi^{*\prime\prime} = (\psi^*\psi'-\psi\,\psi^{*\prime})'$. The quantity $j$ is the **probability current**, in $\mathrm{s^{-1}}$ on a line. Probability never vanishes in one place and appears in another: it flows. Integrating over the whole line, with $\psi$ vanishing at infinity, shows that $\int\rho\,\dd x$ is constant.

## Worked example: an electron moving in a box

An electron is confined between impenetrable walls at $x=0$ and $x=L$, with $L = 1\unit{nm}$ and $V=0$ inside. The wave function must vanish at the walls. The functions
$$
\phi_n(x) = \sqrt{\frac2L}\,\sin\frac{n\pi x}{L},\qquad n = 1,2,3,\dots
$$
do so, and differentiating twice gives $-(\hbar^2/2m)\phi_n'' = E_n\phi_n$ with $E_n = n^2\pi^2\hbar^2/2mL^2$. For the electron, $E_1 = 0.376\unit{eV}$ and $E_2 = 4E_1 = 1.504\unit{eV}$.

Let the initial state be the equal superposition $(\phi_1+\phi_2)/\sqrt2$. Attaching the phases and taking the squared modulus,
$$
|\psi(x,t)|^2 = \tfrac12\phi_1^2+\tfrac12\phi_2^2+\phi_1\phi_2\cos\omega t,\qquad \omega = \frac{E_2-E_1}{\hbar}
$$
Only the energy difference, $1.128\unit{eV}$, appears. The period is $T = h/(E_2-E_1) = 3.67\unit{fs}$.

![Probability density of the superposition at times 0, T/4 and T/2 in a box of width L. The solid curve starts as a peak on the left, becomes symmetric with two humps while the current points right, and ends as a peak on the right. The dashed curve is the average over time and triangles mark the mean position](../../../figures/quantum-mechanics/postulates-and-formalism/two-level-sloshing.svg)

Using $\int_0^Lx\,\phi_1\phi_2\,\dd x = -16L/9\pi^2$, the mean position is
$$
\langle x\rangle = \frac L2-\frac{16L}{9\pi^2}\cos\omega t
$$
It swings between $0.320\unit{nm}$ and $0.680\unit{nm}$. The probability of finding the electron in the left half is $\tfrac12+\tfrac{4}{3\pi}\cos\omega t$, which falls from $0.924$ at $t=0$ to $0.076$ at $t=T/2$.

## Checks

**Dimensions.** Both $\hbar\,\partial_t$ and $\hbar^2\partial_x^2/m$ are energies: $\mathrm{J\,s/s} = \mathrm J$ and $\mathrm{J^2\,s^2/(kg\,m^2)} = \mathrm J$.

**Current against density.** At $t=T/4$ the example gives a current $j = 2\pi\hbar/mL^2 = 7.27\times10^{14}\unit{s^{-1}}$ at the centre of the box. The rate at which the left half loses probability is $4\omega/3\pi$ at that instant. With $\omega = 1.714\times10^{15}\unit{s^{-1}}$ it is also $7.27\times10^{14}\unit{s^{-1}}$, as the continuity equation demands.

**Limiting case.** If one of the two coefficients is zero, the cosine term disappears and the density stands still: we are back to a stationary state.

## Common mistakes and limits

- **Using the stationary equation for every problem.** It holds only for states of definite energy and for a Hamiltonian without explicit time dependence. A superposition of different energies does not satisfy it.
- **Attaching one phase to the whole sum.** Each term needs its own $E_n$. A common factor $e^{-\mathrm iEt/\hbar}$ would freeze all motion.
- **Thinking that "stationary" means at rest.** The mean kinetic energy of $\phi_1$ in the box is $0.376\unit{eV}$. It is the probability distributions that do not change.
- **Worrying about the zero of energy.** Adding a constant $V_0$ to $V$ multiplies every state by the same phase $e^{-\mathrm iV_0t/\hbar}$ and has no observable effect.
- **Applying it outside its range.** The Hamiltonian used here is non-relativistic: it needs speeds far below that of light and a fixed number of particles. The equation also describes undisturbed evolution only; the change of state in a measurement follows a separate rule.

## Connections

The equation joins the [operators](observables-and-operators.md) of the formalism to dynamics. Its mathematical side, including the spreading of free packets, is treated in [the Schrödinger equation as a PDE](../../differential-equations/partial-differential-equations/schrodinger-equation-as-a-pde.md), and the splitting used above is [separation of variables](../../differential-equations/partial-differential-equations/separation-of-variables.md). The *Infinite square well*, *Finite square well* and *Quantum harmonic oscillator* solve the stationary form for specific potentials. The page *Schrodinger and Heisenberg pictures* moves the time dependence from the state to the operators, and *Time-independent perturbation theory* finds approximate energies when no exact solution exists.
