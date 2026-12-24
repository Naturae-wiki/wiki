---
id: quantum-mechanics/relativistic-quantum-mechanics/dirac-equation
title: Dirac equation
summary: Relativistic wave equation for spin one half particles, using four-component spinors and gamma matrices.
prerequisites:
  - quantum-mechanics/relativistic-quantum-mechanics/klein-gordon-equation
  - quantum-mechanics/angular-momentum/pauli-matrices
tags: [quantum-mechanics, relativistic-quantum-mechanics, dirac-equation, gamma-matrices, spinors]
aliases: [equazione di Dirac]
references:
  - title: Dirac equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Dirac_equation
    license: CC-BY-SA-4.0
    note: Checked the 1928 date, the anticommutation conditions, the mostly-minus metric, the density as time component of the current, the Pauli limit and the sea and positron history.
  - title: Klein paradox
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Klein_paradox
    license: CC-BY-SA-4.0
    note: Used only for the date of Anderson's positron observation (1932).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Dirac equation describes electrons, and the other charged elementary particles of spin one-half, at any speed. Paul Dirac published it in 1928 while looking for a relativistic equation with a positive probability density. He obtained more than he had asked for: the electron's spin, its magnetic moment and, after some years of puzzlement, the existence of antimatter.

## The idea in words

The [Klein-Gordon equation](klein-gordon-equation.md) comes from $E^2=c^2p^2+m^2c^4$. Its second time derivative is what spoils the density. Dirac wanted an equation of first order in time, like Schrödinger's. Relativity treats time and space alike, so it must also be of first order in the space derivatives. We therefore need a "square root" of $c^2p^2+m^2c^4$ that is linear in $\vec p$.

With ordinary numbers this is impossible, because the square of a sum contains cross terms. With matrices it can be done: if two matrices anticommute, their cross terms cancel. The price is that the wave function becomes a column. The smallest matrices that work are $4\times4$, so $\psi$ has four components, which are two spin states for each of the two signs of the energy.

## Precise statement

Let $\psi(\vec r,t)$ be a column of four complex functions, called a **Dirac spinor**, and let $\hat{\vec p}=-\mathrm i\hbar\nabla$. For a free particle of mass $m$,

$$
\mathrm i\hbar\frac{\partial\psi}{\partial t}=H\psi,\qquad H=c\,\vec\alpha\cdot\hat{\vec p}+\beta mc^2 .
$$

The four matrices $\alpha_x,\alpha_y,\alpha_z,\beta$ are Hermitian and dimensionless. We use the **Dirac representation**, in $2\times2$ blocks made of the [Pauli matrices](../angular-momentum/pauli-matrices.md):

$$
\alpha_i=\begin{pmatrix}0&\sigma_i\\\sigma_i&0\end{pmatrix},\qquad
\beta=\begin{pmatrix}\mathbb 1&0\\0&-\mathbb 1\end{pmatrix}.
$$

In covariant form, with metric $\eta=\operatorname{diag}(1,-1,-1,-1)$, define the **gamma matrices** $\gamma^0=\beta$ and $\gamma^i=\beta\alpha_i$. Multiplying the equation by $\beta/c$ gives

$$
(\mathrm i\hbar\,\gamma^\mu\partial_\mu-mc)\,\psi=0,\qquad \gamma^\mu\gamma^\nu+\gamma^\nu\gamma^\mu=2\eta^{\mu\nu}\,\mathbb 1 .
$$

The second relation defines a [Clifford algebra](../../algebra/lie-groups-and-lie-algebras/clifford-algebras.md). Other sets of matrices that satisfy it are equally good and give the same physics.

## Derivation

**Conditions on the matrices.** Start from $H=c\,\vec\alpha\cdot\hat{\vec p}+\beta mc^2$ with unknown matrices and square it:

$$
H^2=c^2\sum_{i,j}\tfrac12(\alpha_i\alpha_j+\alpha_j\alpha_i)\,\hat p_i\hat p_j+mc^3\sum_i(\alpha_i\beta+\beta\alpha_i)\,\hat p_i+\beta^2m^2c^4 .
$$

This equals $c^2\hat p^2+m^2c^4$ if

$$
\alpha_i\alpha_j+\alpha_j\alpha_i=2\delta_{ij}\mathbb 1,\qquad \alpha_i\beta+\beta\alpha_i=0,\qquad \beta^2=\mathbb 1 .
$$

Every component of $\psi$ then satisfies the Klein-Gordon equation, so $E=\pm\sqrt{c^2p^2+m^2c^4}$ again.

**Why four components.** Each matrix is Hermitian with square $\mathbb 1$, so its eigenvalues are $\pm1$. From $\alpha_i=-\beta\alpha_i\beta$ and the cyclic property of the trace, $\operatorname{tr}\alpha_i=-\operatorname{tr}\alpha_i=0$, and in the same way $\operatorname{tr}\beta=0$. Equal numbers of $+1$ and $-1$ require an even size. Size 2 is too small. Three anticommuting matrices exist, the Pauli matrices, but a fourth would be some $M=c_0\mathbb 1+\sum_jc_j\sigma_j$ with $\sigma_iM+M\sigma_i=2c_0\sigma_i+2c_i\mathbb 1=0$ for every $i$, which forces $M=0$. The next even size is 4, and multiplying the blocks shows that the matrices above work.

**A positive density.** Let $\psi^\dagger$ be the conjugate row. Multiply the equation by $\psi^\dagger$ from the left, and subtract its adjoint multiplied by $\psi$ from the right. The mass terms cancel because $\beta$ is Hermitian, and the rest is $\partial_t\rho+\nabla\cdot\vec j=0$ with

$$
\rho=\psi^\dagger\psi=\sum_{a=1}^4|\psi_a|^2\ge0,\qquad \vec j=c\,\psi^\dagger\vec\alpha\,\psi .
$$

**Spin.** The orbital angular momentum $\vec L=\vec r\times\hat{\vec p}$ is not conserved by itself. The commutator of $x$ with $\hat p_x$ gives $[H,\vec L]=-\mathrm i\hbar c\,\vec\alpha\times\hat{\vec p}$. Now define

$$
\vec S=\frac\hbar2\begin{pmatrix}\vec\sigma&0\\0&\vec\sigma\end{pmatrix}.
$$

The Pauli product rule gives $[H,\vec S]=+\mathrm i\hbar c\,\vec\alpha\times\hat{\vec p}$. The sum $\vec J=\vec L+\vec S$ is conserved. The particle carries an intrinsic angular momentum with eigenvalues $\pm\hbar/2$ along any axis, and nobody had to insert it by hand.

## Plane waves: a worked example

Write $\psi=(\varphi,\chi)\,e^{\mathrm i(\vec p\cdot\vec r-Et)/\hbar}$, where $\varphi$ and $\chi$ are the upper and lower pairs of components. The equation splits into

$$
(E-mc^2)\,\varphi=c\,(\vec\sigma\cdot\vec p)\,\chi,\qquad (E+mc^2)\,\chi=c\,(\vec\sigma\cdot\vec p)\,\varphi .
$$

For $E>0$ we may choose $\varphi$ freely, which gives two spin states, and $\chi$ follows. Since $(\vec\sigma\cdot\vec p)^2=p^2$, the ratio of sizes is

$$
\frac{|\chi|}{|\varphi|}=\frac{cp}{E+mc^2} .
$$

Take an electron, $mc^2=0.5110\unit{MeV}$, with $pc=1.000\unit{MeV}$. Then $E=\sqrt{1.000^2+0.5110^2}=1.123\unit{MeV}$ and the ratio is $1.000/1.634=0.612$. The lower pair holds $0.612^2/(1+0.612^2)=27\%$ of the density. For motion along $z$ with spin up, the velocity is $\vec j/\rho$:

$$
\frac{j_z}{\rho}=c\,\frac{2|\varphi||\chi|}{|\varphi|^2+|\chi|^2}=c\,\frac{2\times0.612}{1+0.3745}=0.890\,c .
$$

It agrees with the classical relativistic value $c^2p/E=c/1.123=0.890\,c$. These two results are the markers in the figure.

![Left: Dirac's picture of filled negative-energy states; a photon with more than twice the rest energy lifts one electron and leaves a hole. Right: speed of a plane wave, solid, and share of the density in the lower two components, dashed, against momentum; the circle and the square are the worked example](../../../figures/quantum-mechanics/relativistic-quantum-mechanics/dirac-sea-and-small-components.svg)

## Checks: slow electrons and the magnetic moment

**Dimensions.** $c\hat p$ and $mc^2$ are energies, and $\alpha_i$, $\beta$ are pure numbers.

**Non-relativistic limit.** For a charge $q$ in a potential $\Phi$ and a vector potential $\vec A$, replace $\hat{\vec p}$ by $\vec\pi=\hat{\vec p}-q\vec A$ and add $q\Phi$ to $H$. Factor out $e^{-\mathrm imc^2t/\hbar}$. The equations for the two pairs become

$$
\mathrm i\hbar\dot\varphi=c\,(\vec\sigma\cdot\vec\pi)\chi+q\Phi\varphi,\qquad
\mathrm i\hbar\dot\chi=c\,(\vec\sigma\cdot\vec\pi)\varphi+(q\Phi-2mc^2)\chi .
$$

For a slow particle in a weak potential, $2mc^2$ is by far the largest energy in the second equation. Hence $\chi\approx(\vec\sigma\cdot\vec\pi)\varphi/2mc$, smaller than $\varphi$ by about $v/2c$. The first equation then contains $(\vec\sigma\cdot\vec\pi)^2=\pi^2+\mathrm i\vec\sigma\cdot(\vec\pi\times\vec\pi)$. The components of $\vec\pi$ do not commute, and $\vec\pi\times\vec\pi=\mathrm i\hbar q\vec B$ with $\vec B=\nabla\times\vec A$. The result is the **Pauli equation**

$$
\mathrm i\hbar\frac{\partial\varphi}{\partial t}=\left[\frac{\pi^2}{2m}+q\Phi-\frac{q\hbar}{2m}\,\vec\sigma\cdot\vec B\right]\varphi .
$$

The last term is the energy $-\vec\mu\cdot\vec B$ of a magnetic moment $\vec\mu=g\,\frac{q}{2m}\vec S$ with $\vec S=\tfrac\hbar2\vec\sigma$ and $g=2$. Orbital motion has $g=1$. The measured electron value is about $0.1\%$ above 2, an effect of quantum electrodynamics.

## Negative energies and the positron

The solutions with $E<0$ remain. Nothing in the equation prevents an electron from radiating its way down for ever. Dirac proposed that all negative-energy states are normally occupied, so that the *Pauli exclusion principle* blocks the fall. A photon with energy above $2mc^2$ can lift an electron out of this "sea", close to a nucleus that takes up the excess momentum. The hole left behind behaves like a particle with the electron's mass and the opposite charge. Dirac predicted it in 1931, and Carl Anderson observed the positron in 1932.

The sea is a useful picture and not the final theory. It cannot work for bosons, which obey no exclusion principle. Quantum field theory describes electrons and positrons on an equal footing, both with positive energy, and needs no sea.

## Common mistakes and limits

- **Taking the four components for four space-time components.** A spinor is not a four-vector. A boost or a rotation mixes its components with its own $4\times4$ matrix, and a rotation by $2\pi$ changes its sign, as explained on the page about [spinors](../../algebra/lie-groups-and-lie-algebras/spinors.md).
- **Calling the lower pair "the antiparticle part".** A positive-energy electron in motion has lower components too, $27\%$ of the density in the example.
- **Reading $c\,\alpha_i$ as the average velocity.** It is the velocity operator $\mathrm i[H,x_i]/\hbar$, and its eigenvalues are $\pm c$. The average in a positive-energy plane wave is $c^2p_i/E$.
- **Forgetting that $\gamma^i$ is not Hermitian.** $(\gamma^i)^2=-\mathbb 1$ with our metric.
- **Applying it to the proton as it stands.** The proton has spin one-half, but its $g$ factor is about $5.6$, because it is made of quarks.

As a one-particle equation it holds while the fields are too weak to create pairs.

## Connections

The equation rests on the algebra of the Pauli matrices and on the energy relation of the Klein-Gordon page. *Fine structure from Dirac theory* solves it for hydrogen, where it reproduces the [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md) with no separate correction terms. The *Klein paradox* follows a Dirac electron into a strong potential step, where the one-particle reading breaks down.
