---
id: quantum-mechanics/angular-momentum/angular-momentum-algebra
title: Angular momentum algebra
summary: Commutation relations of angular momentum operators and the resulting quantized eigenvalues, including half-integers.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/commutators
tags: [quantum-mechanics, angular-momentum, commutators, ladder-operators]
aliases: [algebra del momento angolare, momento angolare in meccanica quantistica]
references:
  - title: Angular momentum operator
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Angular_momentum_operator
    license: CC-BY-SA-4.0
    note: Checked the table of allowed values of j and m, the outline of the ladder derivation, the cone picture and why orbital values are integers.
  - title: Ladder operator
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ladder_operator
    license: CC-BY-SA-4.0
    note: Checked that the coefficients follow from norms and are taken real and positive (Condon-Shortley phase convention).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In classical mechanics the [angular momentum](../../mechanics/angular-momentum/angular-momentum.md) of a particle is a vector that can have any length and any direction. In quantum mechanics its three components are operators that do not commute with one another, and this fact alone limits what a measurement can give. The component along any chosen axis can only take values separated by whole steps of $\hbar$, and the squared length can only be $\hbar^2j(j+1)$ with $j=0,\tfrac12,1,\tfrac32,\dots$. This page derives these rules from the commutators, without solving a differential equation.

## The idea in words

Because the components do not commute, a state cannot in general have definite values of two of them at once. The squared length, however, commutes with every component. The most detailed description available is therefore the length together with *one* component, by convention the one along $z$.

The picture to keep in mind is a finite ladder. For a given length, the possible values of the $z$ component form equally spaced rungs. Two operators move the state up and down by one rung. The $z$ component cannot exceed the length, so the ladder must stop at the top and, by symmetry, at the bottom. A ladder with whole steps that is symmetric about zero can have a rung at zero or can straddle it. These two options are the integer and half-integer values of $j$.

![Allowed values of the z component for j from 0 to 2. Each column has 2j + 1 rungs, solid for integer j and dashed for half-integer j; arrows carry the factor produced by the raising operator, and triangles mark the length of the angular momentum, beyond the outermost rung whenever j is not zero](../../../figures/quantum-mechanics/angular-momentum/angular-momentum-ladders.svg)

## Precise statement

An **angular momentum** is a set of three self-adjoint operators $J_x,J_y,J_z$, with units of $\hbar$ (J s), that obey

$$
[J_x,J_y]=\mathrm i\hbar J_z,\qquad [J_y,J_z]=\mathrm i\hbar J_x,\qquad [J_z,J_x]=\mathrm i\hbar J_y .
$$

Define the squared length $J^2=J_x^2+J_y^2+J_z^2$ and the **ladder operators** $J_\pm=J_x\pm\mathrm iJ_y$, which are adjoints of each other. The common eigenstates of $J^2$ and $J_z$ are labelled $|j,m\rangle$ and satisfy

$$
J^2|j,m\rangle=\hbar^2j(j+1)\,|j,m\rangle,\qquad J_z|j,m\rangle=\hbar m\,|j,m\rangle,
$$

where $j$ is one of $0,\tfrac12,1,\tfrac32,\dots$ and, for each $j$, $m$ runs over the $2j+1$ values $-j,-j+1,\dots,j$. The ladder operators act as

$$
J_\pm|j,m\rangle=\hbar\sqrt{j(j+1)-m(m\pm1)}\;|j,m\pm1\rangle .
$$

The labels $j$ and $m$ are pure numbers. A system may contain only some of the allowed $j$; the algebra says which values are possible, not which ones occur.

## Where the commutators come from

For the orbital angular momentum $\vec L=\vec r\times\vec p$, the components are $L_x=yp_z-zp_y$, $L_y=zp_x-xp_z$ and $L_z=xp_y-yp_x$. Use $[x,p_x]=[y,p_y]=[z,p_z]=\mathrm i\hbar$, with all other pairs commuting. In $[L_x,L_y]$ only the pairs containing both $z$ and $p_z$ survive:

$$
[L_x,L_y]=[yp_z,zp_x]+[zp_y,xp_z]=yp_x[p_z,z]+xp_y[z,p_z]=\mathrm i\hbar(xp_y-yp_x)=\mathrm i\hbar L_z .
$$

The other two relations follow by relabelling the axes cyclically. The same relations also express how rotations about different axes fail to commute, and this is why they are used as the general definition. They apply to spin too, which has no $\vec r\times\vec p$ behind it.

## Derivation of the eigenvalues

**The length commutes with each component.** By the product rule, $[J_x^2,J_z]=J_x[J_x,J_z]+[J_x,J_z]J_x=-\mathrm i\hbar(J_xJ_y+J_yJ_x)$. In the same way, $[J_y^2,J_z]=+\mathrm i\hbar(J_yJ_x+J_xJ_y)$. The two cancel and $[J_z^2,J_z]=0$, so $[J^2,J_z]=0$. No axis is special, so $J^2$ also commutes with $J_x$ and $J_y$, and hence with $J_\pm$.

**The ladder step.** From the basic relations,

$$
[J_z,J_\pm]=\mathrm i\hbar J_y\pm\mathrm i(-\mathrm i\hbar J_x)=\pm\hbar J_\pm .
$$

Let $|\lambda,m\rangle$ be a normalized state with $J^2=\hbar^2\lambda$ and $J_z=\hbar m$, where $\lambda$ and $m$ are real numbers still to be determined. Then $J_zJ_\pm|\lambda,m\rangle=(J_\pm J_z\pm\hbar J_\pm)|\lambda,m\rangle=\hbar(m\pm1)J_\pm|\lambda,m\rangle$. So $J_\pm$ shifts $m$ by one, or gives zero, and leaves $\lambda$ unchanged.

**The norms.** Multiplying out the definitions gives

$$
J_\mp J_\pm=J_x^2+J_y^2\pm\mathrm i[J_x,J_y]=J^2-J_z^2\mp\hbar J_z .
$$

The squared norm of $J_\pm|\lambda,m\rangle$ is the average of $J_\mp J_\pm$, namely $\hbar^2\left(\lambda-m(m\pm1)\right)$. A squared norm cannot be negative, so $\lambda\ge m(m\pm1)$ for every $m$ that occurs.

**The two ends.** For fixed $\lambda$ this inequality bounds $|m|$. Climbing must therefore end at some highest value, called $j$, where $J_+$ gives zero. Its norm vanishes there, so $\lambda=j(j+1)$. Descending must end at some lowest value $m_\text{min}$ with $\lambda=m_\text{min}(m_\text{min}-1)$. Equating the two,

$$
j(j+1)=m_\text{min}(m_\text{min}-1)\quad\Rightarrow\quad m_\text{min}=-j\ \text{ or }\ m_\text{min}=j+1 .
$$

The second root lies above the highest value and is excluded. The descent from $j$ to $-j$ is made of whole steps, so $2j$ must be a non-negative integer, and this gives the list $j=0,\tfrac12,1,\tfrac32,\dots$. Putting $\lambda=j(j+1)$ into the norms and choosing the factors real and positive (the Condon-Shortley convention) gives the formula for $J_\pm$.

## Worked example: the matrices for j = 1

Take the ordered basis $m=1,0,-1$. The factors are $\sqrt{1\cdot2-0\cdot1}=\sqrt2$ for $0\to1$ and $\sqrt{1\cdot2-(-1)\cdot0}=\sqrt2$ for $-1\to0$. Since $J_x=(J_++J_-)/2$ and $J_y=(J_+-J_-)/2\mathrm i$,

$$
J_x=\frac{\hbar}{\sqrt2}\begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix},\quad
J_y=\frac{\hbar}{\sqrt2}\begin{pmatrix}0&-\mathrm i&0\\\mathrm i&0&-\mathrm i\\0&\mathrm i&0\end{pmatrix},\quad
J_z=\hbar\begin{pmatrix}1&0&0\\0&0&0\\0&0&-1\end{pmatrix}.
$$

Squaring and adding gives $J^2=2\hbar^2\,\mathbb 1$, as expected from $j(j+1)=2$. The length is $\sqrt2\,\hbar=1.49\times10^{-34}\unit{J\,s}$, while the largest $z$ component is $\hbar=1.05\times10^{-34}\unit{J\,s}$.

Suppose the system is in $|1,1\rangle$ and $J_x$ is measured. The eigenvalues of the matrix $J_x$ are $\hbar,0,-\hbar$, the same as for $J_z$, because the choice of axis is arbitrary. The corresponding normalized eigenvectors are $\tfrac12(1,\sqrt2,1)$, $\tfrac1{\sqrt2}(1,0,-1)$ and $\tfrac12(1,-\sqrt2,1)$. The squared first components give the probabilities $\tfrac14,\tfrac12,\tfrac14$. The mean is $0$, and $\langle J_x^2\rangle=\tfrac14\hbar^2+\tfrac14\hbar^2=\tfrac12\hbar^2$.

The method works for any $j$. For $j=\tfrac32$ the three factors, from the bottom rung to the top, are $\sqrt3$, $2$ and $\sqrt3$, as marked in the figure. They are largest in the middle of the ladder and fall to zero beyond its ends, whereas the factors of the harmonic oscillator, whose ladder has no top, keep growing.

## Checks

**Uncertainty.** In $|j,m\rangle$ the averages of $J_x$ and $J_y$ vanish, since $J_\pm$ change $m$. By symmetry $\langle J_x^2\rangle=\langle J_y^2\rangle=\tfrac12\hbar^2\left(j(j+1)-m^2\right)$. For $j=m=1$ this is $\tfrac12\hbar^2$, in agreement with the example. The uncertainty relation asks for $\Delta J_x\,\Delta J_y\ge\tfrac{\hbar}{2}|\langle J_z\rangle|=\tfrac12\hbar^2$, and here it holds with equality.

**Classical limit.** The ratio of the largest component to the length is $j/\sqrt{j(j+1)}$. It is $0.577$ for $j=\tfrac12$, $0.707$ for $j=1$ and $0.995$ for $j=100$. For large $j$ the vector can point almost exactly along $z$, and the step $\hbar$ becomes negligible compared with $\hbar j$.

**Dimensions.** Both sides of $[J_x,J_y]=\mathrm i\hbar J_z$ have units of $(\mathrm{J\,s})^2$.

## Common mistakes

- **Taking the length to be $\hbar j$.** It is $\hbar\sqrt{j(j+1)}$. If it were $\hbar j$, the state $m=j$ would have $J_x=J_y=0$ exactly, against the uncertainty relation.
- **Taking the cone picture literally.** The state $|j,m\rangle$ is often drawn as a vector somewhere on a cone around $z$. The drawing gives the correct length and $z$ component, but there is no hidden direction on the cone: $J_x$ and $J_y$ simply have no definite values.
- **Expecting half-integers in orbital motion.** The algebra allows them, but an orbital wave function depends on the azimuth as $\mathrm e^{\mathrm im\varphi}$ and must return to itself after a full turn, so $m$ and $\ell$ are integers. The functions are the [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md). Half-integer values belong to spin and to sums that include spin.
- **Treating the $z$ axis as special.** Nothing physical singles it out. Any axis may be chosen, and a measurement along it gives the same list of values. A state with definite $J_z$ is a superposition when written in terms of the eigenstates of $J_x$.
- **Saying that no two components can ever be definite together.** In the special case $j=0$ all three are exactly zero.

## Connections

The argument uses only [commutators](../postulates-and-formalism/commutators.md) and positive norms. In mathematical terms it finds the finite-dimensional unitary representations of the Lie algebra shared by [SU(2)](../../algebra/lie-groups-and-lie-algebras/su2-group.md) and [SO(3)](../../algebra/lie-groups-and-lie-algebras/so3-group.md), and $J^2$ is its [Casimir operator](../../algebra/lie-groups-and-lie-algebras/casimir-operators.md). The case $j=\tfrac12$ is developed in *spin*. *Addition of angular momenta* combines two ladders into new ones through the [Clebsch-Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md), and [tensor operators](tensor-operators.md) extend the same commutators from states to operators.
