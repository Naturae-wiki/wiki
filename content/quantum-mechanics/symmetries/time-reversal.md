---
id: quantum-mechanics/symmetries/time-reversal
title: Time reversal
summary: Antiunitary operation reversing the direction of motion, with consequences such as Kramers degeneracy.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/schrodinger-equation
tags: [quantum-mechanics, symmetries, time-reversal, antiunitary-operators, kramers-degeneracy]
aliases: [inversione temporale, degenerazione di Kramers]
references:
  - title: T-symmetry
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/T-symmetry
    license: CC-BY-SA-4.0
    note: Checked which quantities change sign, why the operator is antiunitary, that its square is plus or minus one, and the violation of the symmetry in weak decays.
  - title: Kramers' theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Kramers%27_theorem
    license: CC-BY-SA-4.0
    note: Checked the statement and proof of the theorem, its validity in electric but not external magnetic fields, and the dates 1930 (Kramers) and 1932 (Wigner).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Film a planet going around the Sun and play the film backwards. The reversed motion is also a possible motion of a planet, because Newton's second law contains the acceleration, which does not change when the direction of time is reversed. The same is true of an isolated atom, but the operator that produces the reversed state is of a kind not found among translations or rotations. It is antiunitary, and this has consequences that no unitary symmetry has.

## The idea in words

Time reversal does not make clocks run backwards. It is an operation on a state at one instant: keep every position, and reverse every velocity. A better name would be reversal of motion. A system is symmetric under it if the reversed state, left to evolve in the ordinary way, retraces the history of the original.

For a wave function, velocity is in the phase. The wave $\mathrm e^{\mathrm ipx/\hbar}$ moves to the right and its complex conjugate $\mathrm e^{-\mathrm ipx/\hbar}$ moves to the left, with the same density. Reversing the motion of a particle without spin is therefore complex conjugation.

## Precise statement

The **time reversal operator** $\Theta$ is **antiunitary**. This means that for all states $|\psi\rangle,|\phi\rangle$ and complex numbers $a,b$

$$
\Theta\big(a|\psi\rangle+b|\phi\rangle\big)=a^*\,\Theta|\psi\rangle+b^*\,\Theta|\phi\rangle,\qquad
\langle\Theta\phi|\Theta\psi\rangle=\langle\phi|\psi\rangle^* ,
$$

where $|\Theta\psi\rangle$ stands for $\Theta|\psi\rangle$. Probabilities $|\langle\phi|\psi\rangle|^2$ are preserved, as for a unitary operator. $\Theta$ is dimensionless, and it acts on position, momentum and angular momentum as

$$
\Theta\,\hat x\,\Theta^{-1}=\hat x,\qquad \Theta\,\hat p\,\Theta^{-1}=-\hat p,\qquad \Theta\,\hat{\vec J}\,\Theta^{-1}=-\hat{\vec J} .
$$

For one particle without spin, $(\Theta\psi)(\vec r)=\psi^*(\vec r)$. A system with Hamiltonian $H$ is **time reversal invariant** if $\Theta H=H\Theta$.

## Why the operator must be antiunitary

**From the commutator.** Apply $\Theta$ to $[\hat x,\hat p]=\mathrm i\hbar$. Since $\hat x$ keeps its sign and $\hat p$ changes it, the left side becomes $-[\hat x,\hat p]=-\mathrm i\hbar$. The right side becomes $\Theta\,\mathrm i\hbar\,\Theta^{-1}$. A linear operator would leave the number $\mathrm i\hbar$ alone and give a contradiction. An antilinear one gives $-\mathrm i\hbar$, as required.

**From the dynamics.** The symmetry demands that reversing the motion and evolving for a time $t$ gives the reverse of the state at time $-t$:

$$
\mathrm e^{-\mathrm iHt/\hbar}\,\Theta|\psi\rangle=\Theta\,\mathrm e^{+\mathrm iHt/\hbar}|\psi\rangle .
$$

To first order in $t$ this reads $-\mathrm iH\Theta=\Theta\,\mathrm iH$. If $\Theta$ were linear we would get $H\Theta=-\Theta H$. Then every state of energy $E$ would have a partner of energy $-E$. For a free particle, whose energies have a lowest value but no highest one, this is impossible. If $\Theta$ is antilinear, $\Theta\,\mathrm i=-\mathrm i\,\Theta$ and we get $H\Theta=\Theta H$.

**On the Schrödinger equation.** For $H=-\frac{\hbar^2}{2m}\nabla^2+V(\vec r)$ with real $V$, take the complex conjugate of $\mathrm i\hbar\,\partial_t\psi=H\psi$ and replace $t$ by $-t$. The two sign changes on the left cancel, so if $\psi(\vec r,t)$ is a solution, $\psi^*(\vec r,-t)$ is also a solution.

## Consequences for a particle without spin

Let $\phi$ be a stationary state of energy $E$, with $H$ time reversal invariant. Then $H\Theta\phi=\Theta H\phi=E\,\Theta\phi$, so $\phi^*$ has the same energy. If the level is not degenerate, $\phi^*=c\,\phi$ with $|c|=1$, and multiplying $\phi$ by a suitable constant phase makes it real. A real wave function has no probability current and $\langle\hat{\vec p}\rangle=0$. Stationary currents therefore need a degenerate level, or a Hamiltonian that is not invariant.

## Spin one-half and Kramers' theorem

An electron has an internal angular momentum, the spin. Along any axis its component is $+\hbar/2$ or $-\hbar/2$, and its state has two complex components. The spin operators are $\hat{\vec S}=\tfrac\hbar2\vec\sigma$ with the Pauli matrices

$$
\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad\sigma_y=\begin{pmatrix}0&-\mathrm i\\ \mathrm i&0\end{pmatrix},\quad\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix} .
$$

Reversal must change the sign of all three. Conjugation $K$ of the components alone changes only $\sigma_y$, the imaginary one. Write $\Theta=UK$ with $U$ a unitary matrix. We need $U$ to change the sign of $\sigma_x$ and $\sigma_z$ and to leave $\sigma_y$ alone. The matrix $\sigma_y$ does this, because different Pauli matrices anticommute. Up to an arbitrary phase,

$$
\Theta=-\mathrm i\sigma_yK,\qquad \Theta\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}-b^*\\a^*\end{pmatrix} .
$$

Applying it twice gives $(a,b)\to(-a,-b)$, so $\Theta^2=-\mathbb 1$. The sign does not depend on the phase chosen: if $\Theta$ is multiplied by $\mathrm e^{\mathrm i\alpha}$, then $\Theta^2$ is multiplied by $\mathrm e^{\mathrm i\alpha}\mathrm e^{-\mathrm i\alpha}=1$. For $N$ electrons each contributes a factor $-1$, so $\Theta^2=(-1)^N$. In general $\Theta^2=+1$ for integer and $-1$ for half-integer total spin.

**Kramers' theorem.** If $H$ is time reversal invariant and $\Theta^2=-\mathbb 1$, every energy level is at least twofold degenerate.

*Proof.* Let $H|\psi\rangle=E|\psi\rangle$. As above, $\Theta|\psi\rangle$ has the same energy. Put $|\phi\rangle=\Theta|\psi\rangle$ in the antiunitary rule:

$$
\langle\Theta^2\psi|\Theta\psi\rangle=\langle\Theta\psi|\psi\rangle^*=\langle\psi|\Theta\psi\rangle .
$$

The left side is $-\langle\psi|\Theta\psi\rangle$. Hence $\langle\psi|\Theta\psi\rangle=0$: the two states are orthogonal, so they are different. Applying $\Theta$ again returns to $|\psi\rangle$ up to a sign, so the states come in pairs.

Hendrik Kramers found the result in 1930, and Eugene Wigner connected it with time reversal in 1932.

## Worked examples

**A packet that returns.** A free electron is described by a Gaussian packet of spread $\sigma_0=1.00\unit{nm}$ and mean velocity $1.00\times10^5\unit{m/s}$. Its spread grows as $\sigma_0\sqrt{1+(t/\tau)^2}$ with $\tau=2m\sigma_0^2/\hbar=17.3\unit{fs}$. At $t=2\tau=34.6\unit{fs}$ it has moved $3.46\unit{nm}$ and its spread is $2.24\unit{nm}$. Now replace $\psi$ by $\psi^*$. After another $34.6\unit{fs}$ the packet is back at the origin with spread $1.00\unit{nm}$ and velocity $-1.00\times10^5\unit{m/s}$. The spreading of a packet is not irreversible.

![Left: mean position and spread of a free electron packet; when Θ is applied at 34.6 fs the packet turns back and contracts to its initial spread. Right: levels of a spin 1 and of a spin 3/2 in a crystal field; the spin 1 levels (dashed) are three single states, the spin 3/2 levels (solid) remain pairs](../../../figures/quantum-mechanics/symmetries/time-reversal-packet-and-kramers.svg)

**A magnetic ion in a crystal.** The electric field of the neighbouring atoms can split the levels of an ion whose total spin quantum number is $s$. The spin operators $\hat S_x,\hat S_y,\hat S_z$, measured here in units of $\hbar$, are matrices of size $2s+1$, and a common model is

$$
H=D\hat S_z^2+E(\hat S_x^2-\hat S_y^2)
$$

with $D$ and $E$ constant energies. It is quadratic in the spin and so invariant. For $s=1$ the energies are $0$, $D-E$ and $D+E$: with $E=0.2D$ they are $0$, $0.8D$ and $1.2D$, three separate levels. For $s=\tfrac32$ the states with $m=\tfrac32,-\tfrac12$ mix only with each other, through the matrix

$$
\begin{pmatrix}\tfrac94D&\sqrt3E\\ \sqrt3E&\tfrac14D\end{pmatrix}\quad\Rightarrow\quad\tfrac54D\pm\sqrt{D^2+3E^2} .
$$

The states with $m=-\tfrac32,\tfrac12$ give the same matrix. With $E=0.2D$ the energies are $0.192D$ and $2.308D$, each twice. No choice of $D$ and $E$ can split the pairs. A magnetic field along $z$ adds a term linear in $\hat S_z$, which changes sign under $\Theta$. With a term $0.1D\,\hat S_z$ the four energies become $0.147D$, $0.236D$, $2.164D$ and $2.453D$.

## Checks

**Classical limit.** The mean values satisfy $\langle\hat x\rangle\to\langle\hat x\rangle$ and $\langle\hat p\rangle\to-\langle\hat p\rangle$, which is the classical rule.

**Momentum representation.** Conjugating $\psi(x)$ sends the momentum amplitude $\tilde\psi(p)$ to $\tilde\psi^*(-p)$, not to $\tilde\psi^*(p)$. Conjugation means "conjugate the components" only in a stated basis.

**Magnetic field.** For a charge $q$ the Hamiltonian contains $(\hat{\vec p}-q\vec A)^2$, with $\vec A$ the vector potential. Reversal turns it into $(\hat{\vec p}+q\vec A)^2$, the Hamiltonian in the opposite field. An external field breaks the symmetry unless its sources are reversed as well.

## Common mistakes and limits

- **Treating $\Theta$ as an observable.** For $\Theta^2=+1$ a state with $\Theta|\psi\rangle=|\psi\rangle$ becomes one with eigenvalue $-1$ when multiplied by $\mathrm i$. The eigenvalue has no meaning, and there is no quantum number like parity.
- **Moving $\Theta$ inside a bracket like a linear operator.** The bracket must be conjugated.
- **Applying Kramers' theorem to an even number of electrons**, or in an external magnetic field. It covers neither case.
- **Seeing a contradiction with the second law.** The equations are symmetric, but the reversed state of a gas is an extraordinarily special one. The arrow of time comes from the initial conditions.
- **Assuming exact invariance.** Electromagnetism has this symmetry. The weak interaction violates it slightly.

## Connections

$\Theta$ completes the set formed by *Translations*, *Rotations* and *Parity*. Together with [charge conjugation](../../particle-physics/symmetries/charge-conjugation.md) and parity it enters the *CPT theorem* of quantum field theory. The sign of $\Theta^2$ reflects the behaviour of [spinors](../../algebra/lie-groups-and-lie-algebras/spinors.md). The reversibility of the microscopic laws is the basis of the [Onsager relations](../../thermodynamics/irreversible-thermodynamics/onsager-relations.md) in thermodynamics, and Kramers pairs are essential in the theory of superconductors and of topological insulators. *Degeneracy and symmetry* treats the degeneracies due to unitary symmetries.
