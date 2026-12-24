---
id: quantum-mechanics/symmetries/parity
title: Parity
summary: Spatial inversion operator, whose eigenvalues plus or minus one classify states and constrain transitions.
prerequisites:
  - quantum-mechanics/symmetries/translations
tags: [quantum-mechanics, symmetries, parity, selection-rules]
aliases: [parità, inversione spaziale, operatore di parità]
references:
  - title: Parity (physics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Parity_(physics)
    license: CC-BY-SA-4.0
    note: Checked the behaviour of polar and axial vectors, the parity (-1)^l of orbitals, the dipole selection rule and the 1956 work of Lee and Yang.
  - title: Wu experiment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Wu_experiment
    license: CC-BY-SA-4.0
    note: Checked the dates (asymmetry seen in December 1956, published in 1957), the cobalt-60 method and why the result shows parity violation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Some symmetries, such as [translations](translations.md), can be built up from tiny steps. Parity cannot: it replaces every position $\vec r$ by $-\vec r$ in a single jump. Doing it twice brings everything back, so a state with a definite response to it can only stay the same or change sign. This one sign, $+1$ or $-1$, labels energy levels, makes many integrals vanish without any calculation, and decides which light an atom can absorb or emit most easily.

## The idea in words

On a line, parity is reflection in the origin. Some functions look the same after the reflection, and are called even. Others are turned upside down, and are called odd. Most functions are neither, but each is a sum of an even part and an odd part.

If the forces are symmetric about the origin, the reflected version of any possible motion is also possible. States of definite energy can then be chosen to be purely even or purely odd. The rest follows from a remark about areas: the integral of an odd function over a symmetric range is zero, because each contribution on the right is cancelled by one on the left.

![Left: the three lowest states of a box centred on the origin are even, odd and even. Right: the integrand of the matrix element of x between states 1 and 2 is even, so its areas add; between states 1 and 3 it is odd, so its areas cancel](../../../figures/quantum-mechanics/symmetries/parity-selection.svg)

## Precise statement

The **parity operator** $\Pi$ for a spinless particle is the linear operator defined on position eigenkets by

$$
\Pi|\vec r\rangle=|-\vec r\rangle,\qquad\text{so that}\qquad(\Pi\psi)(\vec r)=\psi(-\vec r) .
$$

It is dimensionless and has these properties.

- $\Pi^2=\mathbb 1$, because two inversions restore every point.
- $\Pi$ is unitary, because it permutes the position eigenkets. Together with $\Pi^2=\mathbb 1$ this gives $\Pi^\dagger=\Pi^{-1}=\Pi$, so $\Pi$ is also Hermitian, and parity is an observable.
- Its eigenvalues are $\pi=\pm1$: if $\Pi|\psi\rangle=\pi|\psi\rangle$, applying $\Pi$ again gives $\pi^2=1$. States with $\pi=+1$ are **even** and those with $\pi=-1$ are **odd**.

Every state splits into two orthogonal parts, $|\psi\rangle=\tfrac12(\mathbb 1+\Pi)|\psi\rangle+\tfrac12(\mathbb 1-\Pi)|\psi\rangle$, the first even and the second odd.

## How operators transform

**Position and momentum.** Acting on a position eigenket, $\Pi\,\hat{\vec r}\,\Pi|\vec r\rangle=\Pi\,(-\vec r)|-\vec r\rangle=-\vec r\,|\vec r\rangle$. For momentum use the translation operator $T(\vec a)$. Inverting, shifting by $\vec a$ and inverting again sends $\vec r$ to $-\vec r$, to $-\vec r+\vec a$, and finally to $\vec r-\vec a$, so $\Pi T(\vec a)\Pi=T(-\vec a)$. Since $T(\vec a)=\mathrm e^{-\mathrm i\vec a\cdot\hat{\vec p}/\hbar}$, comparing the terms of first order in $\vec a$ gives the sign of $\hat{\vec p}$. In summary,

$$
\Pi\,\hat{\vec r}\,\Pi=-\hat{\vec r},\qquad \Pi\,\hat{\vec p}\,\Pi=-\hat{\vec p} .
$$

Both are odd operators, and are called **polar vectors**. The canonical commutator $[\hat x,\hat p_x]=\mathrm i\hbar$ contains two of them and keeps its form, as it must for a linear operator $\Pi$.

**Angular momentum.** In $\hat{\vec L}=\hat{\vec r}\times\hat{\vec p}$ the two signs cancel, so $\Pi\hat{\vec L}\Pi=+\hat{\vec L}$. Such a vector is called **axial**. Spin behaves in the same way, because inversion commutes with every rotation: the matrix $-\mathbb 1$ commutes with all matrices.

**Orbital states.** In spherical coordinates inversion means $r\to r$, $\theta\to\pi-\theta$, $\varphi\to\varphi+\pi$. The [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md) then satisfy $Y_\ell^m\to(-1)^\ell\,Y_\ell^m$. To see why, note that $r^\ell Y_\ell^m$ is a polynomial in $x,y,z$ in which every term has degree $\ell$, and each factor changes sign. A particle in a central potential has parity $(-1)^\ell$, where $\ell$ is the orbital quantum number: $s$ and $d$ states are even, $p$ and $f$ states are odd.

## Parity and energy levels

The kinetic energy $\hat p^2/2m$ contains two factors of $\hat p$ and is even. If $V(-\vec r)=V(\vec r)$, the whole Hamiltonian satisfies $\Pi H\Pi=H$, that is $[H,\Pi]=0$. Two results follow.

**Energy eigenstates have definite parity.** Let $H|\psi\rangle=E|\psi\rangle$. Then $H\Pi|\psi\rangle=\Pi H|\psi\rangle=E\,\Pi|\psi\rangle$, so $\Pi|\psi\rangle$ has the same energy. If the level is not degenerate, $\Pi|\psi\rangle$ must be a multiple of $|\psi\rangle$, and the multiple is $\pm1$. If the level is degenerate, a given eigenstate need not have definite parity, but its even and odd parts are both solutions with energy $E$ (when not zero), so a basis of definite parity can always be chosen.

**Parity is conserved.** Since $\Pi$ commutes with $H$, it commutes with the evolution operator $\mathrm e^{-\mathrm iHt/\hbar}$. A state that starts even remains even. The probabilities of the two parities do not change with time.

## The selection rule

Let $A$ be an operator with $\Pi A\Pi=\eta A$, where $\eta=+1$ for an even operator and $-1$ for an odd one. Let $|a\rangle$ and $|b\rangle$ have parities $\pi_a$ and $\pi_b$. Insert $\Pi^2=\mathbb 1$ on both sides of $A$:

$$
\langle b|A|a\rangle=\langle b|\Pi\,(\Pi A\Pi)\,\Pi|a\rangle=\pi_a\pi_b\,\eta\,\langle b|A|a\rangle .
$$

If $\pi_a\pi_b\,\eta=-1$, the matrix element equals its own negative and must be zero. An even operator connects only states of equal parity, and an odd operator only states of opposite parity.

The strongest transitions between atomic levels are caused by the electric dipole operator $\hat{\vec d}=-e\hat{\vec r}$ of the electron, with $e$ the elementary charge. It is odd, so an electric dipole transition must change parity. Setting $|a\rangle=|b\rangle$ in the rule gives another result: a state of definite parity has $\langle\hat{\vec d}\,\rangle=0$, so it has no permanent electric dipole moment.

## Worked example: an electron in a centred box

An electron moves between walls at $x=\pm L/2$ with $L=1.00\unit{nm}$. The normalized states with energies $E_n=0.376\,n^2\unit{eV}$ are

$$
\phi_n(x)=\sqrt{\tfrac2L}\cos\frac{n\pi x}{L}\ (n\ \text{odd}),\qquad \phi_n(x)=\sqrt{\tfrac2L}\sin\frac{n\pi x}{L}\ (n\ \text{even}),
$$

with parity $(-1)^{n+1}$. By the selection rule, $\langle\phi_1|\hat x|\phi_1\rangle=\langle\phi_1|\hat x|\phi_3\rangle=0$. The matrix element between the first two states is allowed. The integral gives

$$
\langle\phi_1|\hat x|\phi_2\rangle=\frac{16L}{9\pi^2}=0.180\unit{nm} ,
$$

which corresponds to a dipole matrix element of size $e\cdot0.180\unit{nm}=2.89\times10^{-29}\unit{C\,m}$. The electron can therefore absorb a photon of energy $E_2-E_1=1.13\unit{eV}$ (wavelength $1.10\unit{\mu m}$) with a field along $x$. A photon of $E_3-E_1=3.01\unit{eV}$ does not excite it from state 1 to state 3 through the dipole interaction, however well the energy matches.

In hydrogen the same rule allows $2p\to1s$, from odd to even, where the matrix element of $z$ for $m=0$ is $128\sqrt2/243=0.745$ Bohr radii. It forbids $2s\to1s$ by a single electric dipole photon, since both states are even.

## Checks

**Moving the origin.** The box from $0$ to $L$ is the same physical system, but $V(-x)\ne V(x)$ there. Its symmetry is reflection about $L/2$. The allowed matrix element has the same magnitude, $16L/9\pi^2$, as found on the page on the [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md).

**Breaking the symmetry.** Add a uniform electric field, with energy $e\mathcal Ex$ where $\mathcal E$ is the field strength in $\mathrm{V/m}$. This term is odd, so $[H,\Pi]\neq0$. The states become mixtures of even and odd ones, and $\langle\hat x\rangle$ is no longer zero: the field induces a dipole. When $\mathcal E\to0$ the mixing disappears.

**Mixtures move.** The state $(\phi_1+\phi_2)/\sqrt2$ has equal probabilities for the two parities and $\langle\hat x\rangle=0.180\unit{nm}$ at $t=0$. A non-zero mean position always requires both parities.

## Common mistakes and limits

- **Confusing inversion with reflection in a plane.** In three dimensions a mirror reverses one coordinate. Inversion reverses three, and equals a mirror reflection followed by a turn of $180^\circ$ about the axis perpendicular to the mirror. In two dimensions reversing both coordinates is only a rotation by $180^\circ$.
- **Assuming that every state has a parity.** Superpositions of even and odd states have none, and neither does a plane wave, which $\Pi$ sends to the wave of opposite momentum.
- **Reading an allowed transition as a strong one.** The rule says which matrix elements vanish. It does not give the size of the others. Conversely, "forbidden" transitions can occur through weaker processes, such as the emission of two photons.
- **Forgetting intrinsic parity.** When particles are created or destroyed, each kind of particle also carries a sign of its own, which multiplies the spatial one. For a fixed set of particles this is a constant factor and can be ignored.
- **Taking parity as a law of nature.** It is an excellent symmetry of the electromagnetic interaction, but the weak interaction violates it. In 1956 Tsung-Dao Lee and Chen-Ning Yang noted that it had not been tested there. Chien-Shiung Wu and collaborators then aligned the spins of cobalt-60 nuclei at very low temperature and found, in results published in 1957, that the beta electrons come out preferentially opposite to the nuclear spin. Under inversion the spin stays and the electron velocity reverses, so a parity-symmetric law would give equal rates in both directions.

## Connections

Parity completes the set of basic spatial symmetries with [translations](translations.md) and *Rotations*. It halves the work in symmetric problems: the *Finite square well* and the *Quantum harmonic oscillator* are solved by treating even and odd states separately. Combined with the rules for angular momentum on the page on [tensor operators](../angular-momentum/tensor-operators.md), it gives $\Delta\ell=\pm1$ for dipole transitions of one electron. *Time reversal* is the other important discrete symmetry, and it differs in being antiunitary. In mathematical terms $\{\mathbb 1,\Pi\}$ is a [finite group](../../algebra/group-theory/finite-groups.md) with two elements, and the two parities are its two irreducible representations.
