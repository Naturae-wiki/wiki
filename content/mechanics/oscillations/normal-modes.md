---
id: mechanics/oscillations/normal-modes
title: Normal modes
summary: Independent collective patterns of oscillation, each with its own frequency, that diagonalise a coupled system.
prerequisites: [mechanics/oscillations/coupled-oscillators, mechanics/oscillations/small-oscillations]
tags: [oscillations, normal-modes, eigenvalues]
aliases: [modi normali]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Shake a system of masses and springs at random and each mass follows a jumble with no obvious period. Yet a few special ways of starting it give a perfectly regular motion, in which every part oscillates at the same frequency and all pass through equilibrium together. Such a motion is a **normal mode**. The jumble is nothing more than several modes going on at once, each unaware of the others. Finding the modes turns one complicated problem in $n$ variables into $n$ copies of the simplest problem there is, the [harmonic oscillator](harmonic-oscillator.md). For two equal [coupled oscillators](coupled-oscillators.md) the modes can be guessed from symmetry. This page gives the method that works for any system.

## The eigenvalue problem

Let a system have $n$ coordinates $q_1, \dots, q_n$ measured from a stable equilibrium, collected in a column $\vec q$. For [small oscillations](small-oscillations.md) its kinetic and potential energies are quadratic,

$$
T = \tfrac12\,\dot{\vec q}^{\,\mathsf T}M\,\dot{\vec q}, \qquad V = \tfrac12\,\vec q^{\,\mathsf T}K\,\vec q .
$$

$M$ is the **mass matrix** and $K$ the **stiffness matrix**, with $K_{ij} = \partial^2V/\partial q_i\partial q_j$ at equilibrium. If the coordinates are lengths, their entries are in $\mathrm{kg}$ and $\mathrm{N/m}$. Both are real and symmetric. $M$ is positive definite, because any motion has positive kinetic energy, and so is $K$ if every displacement costs energy. Lagrange's equations give

$$
M\ddot{\vec q} = -K\vec q .
$$

In a normal mode all coordinates share one time dependence, $\vec q(t) = \vec a\cos(\omega t + \varphi)$, with a constant column $\vec a$, the **mode shape**. Then $\ddot{\vec q} = -\omega^2\vec q$, and the cosine cancels:

$$
(K - \omega^2M)\,\vec a = 0 .
$$

A solution $\vec a \ne 0$ exists only if the matrix is singular,

$$
\det(K - \omega^2M) = 0 .
$$

This is an equation of degree $n$ in $\omega^2$, a generalized form of the problem of [eigenvalues and eigenvectors](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md). Its roots $\omega_\alpha^2$ are the squared **normal frequencies**, and each root fixes a mode shape $\vec a_\alpha$ up to an overall factor.

## Why there are always enough modes

Write $\vec b = M^{1/2}\vec a$, where $M^{1/2}$ is the positive symmetric square root of $M$. Multiplying the eigenvalue equation on the left by $M^{-1/2}$,

$$
\tilde K\,\vec b = \omega^2\,\vec b, \qquad \tilde K = M^{-1/2}KM^{-1/2} .
$$

$\tilde K$ is an ordinary real symmetric matrix, so by the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) it has $n$ real eigenvalues and $n$ mutually orthogonal eigenvectors that span the whole space. There are therefore exactly as many modes as degrees of freedom. The eigenvalues are positive because $K$ is: multiplying the original equation by $\vec a^{\,\mathsf T}$ gives

$$
\omega^2 = \frac{\vec a^{\,\mathsf T}K\,\vec a}{\vec a^{\,\mathsf T}M\,\vec a} > 0 .
$$

Orthogonality of the $\vec b_\alpha$ means, in terms of the mode shapes, $\vec b_\alpha^{\,\mathsf T}\vec b_\beta = \vec a_\alpha^{\,\mathsf T}M\,\vec a_\beta = 0$ for $\alpha \ne \beta$. The mode shapes are orthogonal *with the masses as weights*.

## Normal coordinates

Since the modes span the space, any configuration can be written as $\vec q(t) = \sum_\alpha Q_\alpha(t)\,\vec a_\alpha$. The amounts $Q_\alpha$ of each mode are the **normal coordinates**. Scale the shapes so that $\vec a_\alpha^{\,\mathsf T}M\,\vec a_\alpha = 1$. In $T$ and $V$ all products of different modes vanish, because $\vec a_\alpha^{\,\mathsf T}K\,\vec a_\beta = \omega_\beta^2\,\vec a_\alpha^{\,\mathsf T}M\,\vec a_\beta$, and

$$
T = \tfrac12\sum_\alpha\dot Q_\alpha^2, \qquad V = \tfrac12\sum_\alpha\omega_\alpha^2Q_\alpha^2 .
$$

Each normal coordinate obeys $\ddot Q_\alpha = -\omega_\alpha^2Q_\alpha$ and keeps its own energy for ever. The solution $Q_\alpha = C_\alpha\cos(\omega_\alpha t + \varphi_\alpha)$ has $2n$ constants in all, matching the $n$ initial positions and $n$ initial velocities. To find how much of mode $\alpha$ an initial configuration contains, multiply by $\vec a_\alpha^{\,\mathsf T}M$. For shapes of any normalization,

$$
Q_\alpha(0) = \frac{\vec a_\alpha^{\,\mathsf T}M\,\vec q(0)}{\vec a_\alpha^{\,\mathsf T}M\,\vec a_\alpha} .
$$

## Worked example: two unequal masses

A mass $m$ is joined to a wall by a spring $k$ and to a second mass $2m$ by another spring $k$; the second mass has a free end. The springs are stretched by $x_1$ and $x_2 - x_1$, so $V = \tfrac12kx_1^2 + \tfrac12k(x_2 - x_1)^2$ and

$$
M = \begin{pmatrix} m & 0 \\ 0 & 2m \end{pmatrix}, \qquad K = \begin{pmatrix} 2k & -k \\ -k & k \end{pmatrix} .
$$

**Frequencies.** With $\lambda = m\omega^2/k$,

$$
(2 - \lambda)(1 - 2\lambda) - 1 = 2\lambda^2 - 5\lambda + 1 = 0 \quad\Longrightarrow\quad \lambda = \frac{5 \mp \sqrt{17}}{4} = 0.2192,\ 2.2808 .
$$

So $\omega_1 = 0.468\sqrt{k/m}$ and $\omega_2 = 1.510\sqrt{k/m}$. For $m = 1\unit{kg}$ and $k = 100\unit{N/m}$ these are $4.68$ and $15.10\unit{rad/s}$.

**Shapes.** The first row of the eigenvalue equation, $(2 - \lambda)a_1 = a_2$, gives $\vec a_1 = (1,\ 1.781)$ and $\vec a_2 = (1,\ -0.281)$. In the slow mode both masses move the same way. In the fast one they move against each other, the heavy mass much less. Orthogonality holds: $1\cdot1 + 2\,(1.781)(-0.281) = 0$ to rounding.

**A release.** Pull mass 1 to $x_1 = A$, hold mass 2 at zero, and let go. The projection formula gives $Q_1(0) = A/(1 + 2\cdot1.781^2) = 0.136A$ and $Q_2(0) = A/(1 + 2\cdot0.281^2) = 0.864A$, so

$$
x_1(t) = A\,(0.136\cos\omega_1t + 0.864\cos\omega_2t), \qquad x_2(t) = 0.243A\,(\cos\omega_1t - \cos\omega_2t) .
$$

At $t = 0$ these give $A$ and $0$, as they should. The initial energy is $V = kA^2$, and $98.5\,\%$ of it sits in the fast mode, permanently.

![Left: the two modes of the example at one extreme of the swing; dotted lines mark the equilibrium positions and arrows the displacements. Right: the irregular motion of mass 1 after it alone is released is the sum of two pure sinusoids, one for each mode.](../../../figures/mechanics/oscillations/normal-modes-decomposition.svg)

The method is always the same four steps: write $T$ and $V$ to second order and read off $M$ and $K$; solve the determinant for the frequencies; find a shape for each; project the initial conditions on the shapes. For more than three or four coordinates the second and third steps are left to a computer, but the interpretation does not change. As a rule, the more a mode pulls neighbouring parts against each other, the more its springs are strained and the higher its frequency.

## Checks

- **Sum and product.** The two values of $\lambda$ must add up to the trace of $(m/k)M^{-1}K$, $2 + \tfrac12 = 2.5$, and multiply to its determinant, $\tfrac12$. They do.
- **Very heavy second mass.** Replace $2m$ by $M_2 \to \infty$. One mode tends to $\omega = \sqrt{2k/m}$: mass 1 vibrates between two fixed points. The other tends to $\sqrt{k/2M_2}$: the heavy mass moves slowly on two springs in series.
- **Dimensions.** $K/M$ is $[M][T]^{-2}/[M] = [T]^{-2}$.

## Common mistakes and special cases

- **Using ordinary orthogonality.** $\vec a_1\cdot\vec a_2 = 0$ is guaranteed only for equal masses. In the example $\vec a_1\cdot\vec a_2 = 0.5$.
- **"The sum of modes is periodic."** It repeats only if the ratios of the frequencies are rational. In the example the ratio is $3.23$, irrational, and the motion never repeats exactly.
- **Equal frequencies.** If two modes have the same frequency, any combination of them is also a mode. The shapes are then a matter of choice, and orthogonal ones can always be chosen.
- **Zero frequency.** If some displacement costs no energy, as when a free molecule drifts or turns as a whole, $K$ is not positive definite and that mode has $\omega = 0$: uniform motion, not oscillation.
- **Forgetting the assumptions.** Exact independence needs quadratic energies and no friction. Anharmonic terms let modes exchange energy, and general damping couples them.

## Where it is used

A driven system has one [resonance](resonance.md) for each mode, which is why engineers compute the modes of bridges, buildings and engines. In molecules the modes are the vibrations that infrared and Raman spectra reveal. With infinitely many degrees of freedom, the modes of a string are its [standing waves](../mechanical-waves/normal-modes-of-a-string.md). Quantizing each mode as a separate oscillator gives phonons in crystals, and for fields it gives particles ([free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md)).
