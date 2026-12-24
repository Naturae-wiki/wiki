---
id: algebra/lie-groups-and-lie-algebras/spinors
title: Spinors
summary: Objects transforming under spinor representations of rotation and Lorentz groups.
prerequisites: [algebra/lie-groups-and-lie-algebras/su2-group, algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups]
tags: [spinors, spin, dirac, weyl]
aliases: [spinori, spinori di Weyl, spinore di Dirac]
references:
  - title: "Spinor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Spinor"
    license: "CC-BY-SA-4.0"
    note: "Spinors as representations of the double cover (spin groups), sign change under 360° and return after 720°, spinors as square roots of vectors, Cartan (1913), Ehrenfest."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A spinor is an object that transforms under a representation of the double cover of the rotation group or of the Lorentz group, a representation that has no counterpart among ordinary vectors and tensors. The defining feature is a sign: rotating a spinor by a full turn, $360^\circ$, multiplies it by $-1$, and only a double turn, $720^\circ$, brings it back. A useful picture is that a spinor is a "square root" of a vector: from two spinor components one can build a vector, but not the other way round, and the half-angles of the spinor become whole angles in the vector. Élie Cartan introduced spinors in geometry in 1913, and the name was coined by Paul Ehrenfest in quantum physics. Spinors are needed to describe fermions. Electrons, quarks and neutrinos have half-integer spin, and their wave functions and fields are spinors.

## Pauli spinors

Under a rotation by angle $\theta$ about the unit vector $\vers n$, a vector transforms with a $3\times3$ matrix from [SO(3)](so3-group.md), while a two-component Pauli spinor $\chi=(\chi_1,\chi_2)^T$, with complex components, transforms with the [SU(2)](su2-group.md) matrix

$$
\chi\to U\chi,\qquad U=\exp\!\left(-\mathrm i\,\tfrac\theta2\,\vers n\cdot\vec\sigma\right)=\mathbb 1\cos\tfrac\theta2-\mathrm i\,(\vers n\cdot\vec\sigma)\sin\tfrac\theta2 ,
$$

where $\vec\sigma$ are the Pauli matrices. A spin-$\tfrac12$ particle has spin operator $\vec S=\tfrac\hbar2\vec\sigma$, so $U=\exp(-\mathrm i\theta\,\vers n\cdot\vec S/\hbar)$ is the usual rotation operator of quantum mechanics. The components are dimensionless amplitudes normalised by $\chi^\dagger\chi=|\chi_1|^2+|\chi_2|^2=1$.

**The vector inside a spinor.** The three numbers $\vec s=\chi^\dagger\vec\sigma\chi$ (the expectation of $\vec\sigma$) form an ordinary vector. Writing a normalised spinor, up to an overall phase, as $\chi=(\cos\tfrac\vartheta2,\ e^{\mathrm i\varphi}\sin\tfrac\vartheta2)^T$, a short calculation gives

$$
\vec s=(\sin\vartheta\cos\varphi,\ \sin\vartheta\sin\varphi,\ \cos\vartheta),
$$

a unit vector with polar angles $\vartheta,\varphi$: the direction in which the spin points. The spinor uses the half-angle $\vartheta/2$, the vector the full angle $\vartheta$. Rotating $\chi$ by $U$ rotates $\vec s$ by the corresponding rotation matrix, because $U^\dagger\sigma_iU=R_{ij}\sigma_j$ with $R$ the $\mathrm{SO}(3)$ matrix of the same rotation.

## The sign under a full turn

For $\theta=2\pi$, $U=\mathbb 1\cos\pi-\mathrm i\,\vers n\cdot\vec\sigma\sin\pi=-\mathbb 1$, whatever the axis: a $360^\circ$ rotation reverses the sign of every spinor, and only $\theta=4\pi$ gives $\cos2\pi=1$ and restores it. The vector $\vec s$ is quadratic in $\chi$, so it does not see the sign, and neither does any expectation value. This is why $\chi$ and $-\chi$ describe the same physical state, and why spinors carry a representation of the double cover $\mathrm{SU}(2)$, not of $\mathrm{SO}(3)$ itself: two matrices, $U$ and $-U$, map to every rotation.

![Components of a spin-up spinor rotated by an angle θ about the y axis, cos(θ/2) and sin(θ/2), compared with the z component of the spin vector, cos θ; the spinor returns to itself only after 4π](../../../figures/algebra/lie-groups-and-lie-algebras/spinor-sign-under-rotation.svg)

The figure follows spin up, $\chi=(1,0)^T$, rotated about $y$ by an angle $\theta$, for which $U\chi=(\cos\tfrac\theta2,\sin\tfrac\theta2)^T$. The vector component $s_z=\cos\theta$ repeats every $2\pi$, the spinor components only every $4\pi$; at $\theta=2\pi$ the spinor is $(-1,0)^T$. The sign is not a mathematical curiosity: it has been seen in neutron interferometry, where one beam is rotated by a magnetic field relative to the other and the interference pattern shifts as the relative phase predicts.

## Worked example: rotating a spinor

Take a spin pointing at $\vartheta=60^\circ$ from $z$ in the $yz$ plane ($\varphi=90^\circ$):

$$
\chi=\begin{pmatrix}\cos30^\circ\\ \mathrm i\sin30^\circ\end{pmatrix}=\begin{pmatrix}0.8660\\ 0.5000\,\mathrm i\end{pmatrix},\qquad \vec s=(0,\ 0.8660,\ 0.5000).
$$

Rotate by $90^\circ$ about $x$: $U=\mathbb 1\cos45^\circ-\mathrm i\sigma_x\sin45^\circ=\tfrac{1}{\sqrt2}\begin{pmatrix}1&-\mathrm i\\-\mathrm i&1\end{pmatrix}$. Multiplying out,

$$
U\chi=\frac1{\sqrt2}\begin{pmatrix}0.8660+0.5000\\ -0.8660\,\mathrm i+0.5000\,\mathrm i\end{pmatrix}=\begin{pmatrix}0.9659\\-0.2588\,\mathrm i\end{pmatrix},
$$

which is $(\cos15^\circ,\ -\mathrm i\sin15^\circ)^T$: polar angle $30^\circ$ and $\varphi=-90^\circ$, so $\vec s'=(0,-0.5000,0.8660)$. A $90^\circ$ rotation about $x$ sends $(0,s_y,s_z)$ to $(0,-s_z,s_y)=(0,-0.5,0.866)$, the same vector. The norm stays $0.9659^2+0.2588^2=1.0000$ because $U$ is unitary.

## Lorentz spinors

The Lorentz algebra is, over the complex numbers, two copies of $\mathfrak{su}(2)$ (see [Lorentz and Poincare groups](lorentz-and-poincare-groups.md)), so its irreducible representations are labelled by a pair $(j_A,j_B)$. The two smallest nontrivial ones are two-component Weyl spinors:

- left-handed $(\tfrac12,0)$: $\psi_L\to M_L\psi_L$, $M_L=\exp\!\left[-\tfrac{\mathrm i}{2}\vec\theta\cdot\vec\sigma-\tfrac12\vec\varphi\cdot\vec\sigma\right]$,
- right-handed $(0,\tfrac12)$: $\psi_R\to M_R\psi_R$, $M_R=\exp\!\left[-\tfrac{\mathrm i}{2}\vec\theta\cdot\vec\sigma+\tfrac12\vec\varphi\cdot\vec\sigma\right]$,

where $\vec\theta$ is the rotation vector and $\vec\varphi$ the rapidity vector of a boost (sign conventions for boosts vary between books). The matrices have unit determinant and form $\mathrm{SL}(2,\mathbb C)$, the double cover of the proper orthochronous Lorentz group. For a pure rotation $M_L=M_R$, the Pauli case. Under a boost they differ: since $\sigma_i$ is Hermitian, $M_R=(M_L^\dagger)^{-1}$. Two consequences follow.

1. **A Dirac mass term needs both chiralities.** The product $\psi_R^\dagger\psi_L$ transforms to $\psi_R^\dagger M_R^\dagger M_L\psi_L=\psi_R^\dagger M_L^{-1}M_L\psi_L=\psi_R^\dagger\psi_L$: it is a Lorentz scalar, while $\psi_L^\dagger\psi_L$ is not. Such a mass couples $\psi_L$ to $\psi_R$.
2. **Conjugation swaps chirality.** From $\sigma_2\vec\sigma^*\sigma_2=-\vec\sigma$ one finds $\sigma_2M_L^*\sigma_2=M_R$, so $\sigma_2\psi_L^*$ transforms as a right-handed spinor. This is how antiparticles of left-handed fermions come out right-handed.

**Boosting a Weyl spinor.** For a boost along $z$ with $\beta=0.6$, the rapidity is $\varphi=\operatorname{artanh}0.6=\ln2$. The spin-up components scale as $e^{\mp\varphi/2}$: $\psi_L$ by $1/\sqrt2\approx0.707$ and $\psi_R$ by $\sqrt2\approx1.414$, while the spin-down components scale the opposite way. The product of the two spin-up components, $\psi_{R\uparrow}^*\psi_{L\uparrow}$, is unchanged ($\sqrt2\cdot1/\sqrt2=1$), as consequence 1 requires.

A massive charged particle such as the electron therefore uses both: the Dirac spinor is the four-component object $\Psi=(\psi_L,\psi_R)^T$ in the chiral basis, obeying the Dirac equation $(\mathrm i\hbar\gamma^\mu\partial_\mu-mc)\Psi=0$, whose matrices $\gamma^\mu$ come from [Clifford algebras](clifford-algebras.md). In the Standard Model neutrinos are described by left-handed Weyl spinors, and only left-handed fermions (and right-handed antifermions) couple to the $W$ boson.

## Checks and common mistakes

- **Limit of no rotation.** For $\theta\to0$, $U\to\mathbb 1-\tfrac{\mathrm i}{2}\theta\,\vers n\cdot\vec\sigma$, the infinitesimal generator $\vec S/\hbar=\vec\sigma/2$; the factor $\tfrac12$ is the spin.
- **"A spinor is a vector with two components."** It is not: a vector of $\mathbb R^3$ or $\mathbb C^2$ under $\mathrm{SO}(3)$ never changes sign under a full turn. The transformation law, not the number of components, defines a spinor.
- **Forgetting that the sign is global.** $-\chi$ is the same state as $\chi$; the sign becomes observable only as a relative phase between two parts of one state, as in interferometry.
- **Confusing chirality with helicity.** Chirality labels the representation, $(\tfrac12,0)$ or $(0,\tfrac12)$; helicity is the spin along the momentum. They coincide only for massless particles.

## Connections

Spinors rest on [SU(2)](su2-group.md) as the double cover of [SO(3)](so3-group.md), and on $\mathrm{SL}(2,\mathbb C)$ for the [Lorentz group](lorentz-and-poincare-groups.md). Combining spinors uses [Clebsch-Gordan coefficients](clebsch-gordan-coefficients.md): two spins one half give a triplet and a singlet. In the language of [roots and weights](roots-and-weights.md), a spinor representation is one whose weights are half-integers, and the spin-statistics connection of quantum field theory ties these representations to fermions. In curved spacetime, spinors require a choice of local frame and a spin connection, an application of [connections](../../geometry/differential-geometry/connections-and-covariant-derivative.md).
