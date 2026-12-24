---
id: quantum-field-theory/functional-integral/generating-functional
title: Generating functional
summary: The functional of a source whose derivatives produce all correlation functions of a field theory.
prerequisites: [quantum-field-theory/interactions/feynman-diagrams]
tags: [quantum-field-theory, functional-integral, path-integral, generating-functional, correlation-functions]
aliases: [funzionale generatore]
references:
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 7: source derivatives, interaction as derivatives acting on the free functional, W as the logarithm that keeps connected diagrams."
  - title: How I Learned to Stop Worrying and Love QFT
    author: R. C. Helling, notes by C. Sluka and M. Flory
    url: https://arxiv.org/abs/1201.2714
    license: public-domain
    note: "Section 2: completing the square, one-variable quartic integral as a toy model, zero radius of convergence of the coupling expansion."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A field theory has infinitely many correlation functions, one for each number of points. The **generating functional** stores all of them in a single object. The idea is to push the field with an adjustable external source $J(x)$, as one tests a machine by pushing it at different places, and to record how the vacuum responds. If the response is known for every possible $J$, then differentiating with respect to $J(x)$ asks what a small push at $x$ does, and each further derivative inserts one more field. Probability theory uses the same device: the average of $e^{Jq}$ contains all the moments of a random variable $q$.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used, and the field is a real scalar field $\phi$ as on the page on [Feynman diagrams](../interactions/feynman-diagrams.md).

## Definition

Add the term $J(x)\phi(x)$ to the Lagrangian density, where $J$ is an ordinary function that vanishes far away in space and time. The generating functional is

$$
Z[J] = \langle\Omega|\,T\exp\left(i\int\dd^4x\,J(x)\phi(x)\right)|\Omega\rangle ,
$$

with $\phi$ the Heisenberg field of the theory without source and $|\Omega\rangle$ its vacuum. It is the amplitude for the vacuum to remain the vacuum while the source acts. It assigns a complex number to each function $J$, and $Z[0] = 1$. The square brackets are a reminder that the argument is a function.

The **functional derivative** $\delta/\delta J(x)$ extends the partial derivative to a continuous set of variables. It is linear, obeys the product and chain rules, and satisfies

$$
\frac{\delta J(y)}{\delta J(x)} = \delta^4(x - y), \qquad\text{so}\qquad \frac{\delta}{\delta J(x)}\int\dd^4y\,J(y)\phi(y) = \phi(x) .
$$

Each derivative of $Z$ brings down one factor $i\phi$ under the time ordering. Therefore

$$
\langle\Omega|T\,\phi(x_1)\cdots\phi(x_n)|\Omega\rangle = \left.\frac{1}{i}\frac{\delta}{\delta J(x_1)}\cdots\frac{1}{i}\frac{\delta}{\delta J(x_n)}\,Z[J]\right|_{J=0} .
$$

**As a functional integral.** The *Feynman path integral* writes an amplitude as a sum over histories with weight $e^{iS}$, where $S$ is the action. For a field a history is a function $\phi(x)$ on all spacetime, and

$$
Z[J] = \frac{\int\mathcal D\phi\;\exp\left(i\int\dd^4x\,[\mathcal L(\phi) + J\phi]\right)}{\int\mathcal D\phi\;\exp\left(i\int\dd^4x\,\mathcal L(\phi)\right)} .
$$

The symbol $\mathcal D\phi$ stands for one integration over the value of $\phi$ at each point. It is given meaning by a lattice of points with a finite spacing, which is shrunk to zero at the end. Inside the integral $\phi$ is an ordinary function, not an operator, and the integral produces time-ordered products automatically.

## The free field

For the free field the integral can be done exactly, and the result is

$$
Z_0[J] = \exp\left(-\frac12\int\dd^4x\,\dd^4y\,J(x)\,D_F(x - y)\,J(y)\right),
$$

with $D_F$ the [Feynman propagator](../canonical-quantization/feynman-propagator.md).

**Derivation by completing the square.** Integrating by parts, the free action with source is

$$
S_0 + \int J\phi = \int\dd^4x\left[-\tfrac12\,\phi\,(\partial_\mu\partial^\mu + m^2 - i\epsilon)\,\phi + J\phi\right].
$$

The small term $+\tfrac i2\epsilon\phi^2$ gives the integrand a factor $e^{-\epsilon\int\phi^2/2}$, which makes the integral converge. The exponent is stationary at the solution $\phi_J$ of $(\partial_\mu\partial^\mu + m^2)\phi_J = J$. Since $(\partial_\mu\partial^\mu + m^2)D_F(x - y) = -i\delta^4(x - y)$, and the $-i\epsilon$ selects $D_F$ among the Green's functions of this operator, the solution is

$$
\phi_J(x) = i\int\dd^4y\,D_F(x - y)\,J(y) .
$$

Substitute $\phi = \phi_J + \chi$, a shift of the integration variable that does not change $\mathcal D\phi$. The terms linear in $\chi$ cancel because $\phi_J$ is stationary. The terms quadratic in $\chi$ are the free action without source, and their integral cancels the denominator. What remains is the value at $\phi_J$, which is $-\tfrac12\int\phi_JJ + \int J\phi_J = \tfrac12\int J\phi_J$. Multiplying by $i$,

$$
\frac i2\int\dd^4x\,J\phi_J = \frac{i^2}{2}\int\dd^4x\,\dd^4y\,J(x)D_F(x - y)J(y) .
$$

**The same result from operators.** Expand the time-ordered exponential in the definition. Odd terms vanish. In the term of order $2k$, [Wick's theorem](../interactions/wicks-theorem.md) gives $(2k-1)!!$ pairings with equal integrals, so

$$
Z_0[J] = \sum_k\frac{i^{2k}}{(2k)!}\,(2k-1)!!\left(\int JD_FJ\right)^k = \sum_k\frac{1}{k!}\left(-\frac12\int JD_FJ\right)^k ,
$$

because $(2k)! = 2^kk!\,(2k-1)!!$. The two derivations agree. Wick's theorem is the statement that the free field is Gaussian.

## Interactions and connected functions

Write $\mathcal L = \mathcal L_0 + \mathcal L_\text{int}(\phi)$. Under the integral, every $\phi(x)$ can be replaced by $\frac1i\frac{\delta}{\delta J(x)}$ acting on the source term. The interaction can then be taken out of the integral:

$$
Z[J] = \frac{1}{\mathcal N}\exp\left(i\int\dd^4z\,\mathcal L_\text{int}\Big(\frac1i\frac{\delta}{\delta J(z)}\Big)\right)Z_0[J] ,
$$

where the constant $\mathcal N$ makes $Z[0] = 1$. Expanding both exponentials gives all Feynman diagrams. Each vertex takes derivatives, each derivative removes a source from the end of a propagator, and $\mathcal N$ removes the vacuum bubbles.

**The functional $W$.** Define $Z[J] = e^{iW[J]}$. While $Z$ generates all diagrams, $iW$ generates only the *connected* ones. To see why, let $C_1, C_2, \dots$ be the values of the distinct connected diagrams, with sources at their ends and symmetry factors included. A general diagram contains $n_1$ copies of the first, $n_2$ of the second, and so on. Exchanging identical copies is an extra symmetry, so its value is $\prod_iC_i^{n_i}/n_i!$. The sum over all $n_i$ is

$$
Z = \prod_i\sum_{n_i}\frac{C_i^{n_i}}{n_i!} = \exp\Big(\sum_iC_i\Big), \qquad iW = \sum_iC_i .
$$

In probability the logarithm turns moments into cumulants in the same way. The connected $n$-point function is $\frac1i\frac{\delta}{\delta J(x_1)}\cdots\frac1i\frac{\delta}{\delta J(x_n)}\,iW$ at $J = 0$. For $n = 1$ and $J$ not set to zero, $\delta W/\delta J(x)$ is the mean value of the field in the presence of the source, with the weight of the functional integral.

## Worked example 1: two static sources

Take $J(x) = g_1\delta^3(\vec x - \vec a) + g_2\delta^3(\vec x - \vec b)$, two point sources at a distance $r$ that act for a long time $\mathcal T$; $g_1$ and $g_2$ are pure numbers. A state of energy $E$ acquires the phase $e^{-iE\mathcal T}$, so $W = -E\mathcal T$. The cross terms in $-\tfrac12\int JD_FJ$ give $-g_1g_2\mathcal T\int\dd z^0\,D_F$. The static limit on the propagator page is $\int\dd z^0D_F = -\frac{i}{4\pi r}e^{-mr}$, so $iW = \frac{i\,g_1g_2\mathcal T}{4\pi r}e^{-mr}$ and

$$
E(r) = -\frac{g_1g_2}{4\pi r}\,e^{-mr} .
$$

This is the Yukawa potential. Like sources attract through a scalar field. For $g_1 = g_2 = 1$ and $m = 135.0\unit{MeV}$ at $r = 1.00\unit{fm}$, $mr = 0.684$ and

$$
E = -\frac{197.3\unit{MeV\,fm}}{4\pi\times1.00\unit{fm}}\,e^{-0.684} = -7.92\unit{MeV} .
$$

The self-energy terms, with $g_1^2$ and $g_2^2$, are infinite but do not depend on $r$.

## Worked example 2: one variable

Replace the field by a single real variable $q$ and the oscillating weight by a real one. The structure of sources, vertices and connected parts survives, and everything can be computed:

$$
Z(J) = \frac{1}{\mathcal N}\int_{-\infty}^\infty\dd q\;e^{-\frac12q^2 - \frac{g}{4!}q^4 + Jq} = \frac{1}{\mathcal N}\,\exp\left(-\frac{g}{4!}\frac{\dd^4}{\dd J^4}\right)e^{J^2/2} .
$$

The second form is understood as a power series in $g$. The propagator is 1 and each vertex is $-g$, so a diagram equals $(-g)^V/S$. The second moment, from two derivatives at $J = 0$, is

$$
\langle q^2\rangle = 1 - \frac g2 + \left(\frac14 + \frac14 + \frac16\right)g^2 - \cdots = 1 - \frac g2 + \frac{2g^2}{3} - \cdots
$$

The fractions are the symmetry factors of the tadpole, chain, double loop and sunset. For $g = 0.1$ the three terms give $0.9567$, and numerical integration gives $0.9556$. The connected fourth moment, from $\ln Z$, is

$$
\langle q^4\rangle - 3\langle q^2\rangle^2 = -g + \frac{7g^2}{2} - \cdots, \qquad \frac72 = 3\cdot\frac12 + 4\cdot\frac12 ,
$$

which counts the three versions of the one-loop four-point diagram and a tadpole on each of the four legs. For $g = 0.1$ these two terms give $-0.065$. The exact value is $-0.0740$.

![Left: logarithm of the generating function of one variable against the source, a parabola without interaction (dashed) and a flatter curve with coupling 1 (solid). Right: error of the partial sums of the expansion of the second moment; for coupling 0.4, squares, it is smallest at third order and then grows; for coupling 0.1, circles, it is still falling at order 12](../../../figures/quantum-field-theory/functional-integral/generating-function-one-variable.svg)

## Checks

- **Two-point function.** Two derivatives of $Z_0$ give $\frac{1}{i^2}\cdot(-D_F) = D_F$, as they must.
- **Dimensions.** $J\phi$ has mass dimension 4, so $J$ has 3. In $\int\dd^4x\,\dd^4y\,JD_FJ$ the powers are $-8 + 3 + 2 + 3 = 0$.
- **Zero coupling.** For $g = 0$, $\ln Z = J^2/2$ is exactly quadratic, and all connected functions beyond the second vanish.

## Common mistakes and limits

- **Forgetting the factors $1/i$,** or setting $J = 0$ before differentiating.
- **Confusing $Z[J]$ with the field-strength factor $Z$** of the *LSZ reduction formula*. The letter is the same and the objects are unrelated.
- **Expecting the series in the coupling to converge.** In the one-variable model the integral diverges for any $g < 0$, so an expansion around $g = 0$ cannot converge. It is asymptotic: as the figure shows, the partial sums first approach the exact value and then leave it.
- **Taking the functional integral as an ordinary one.** In real time it is an oscillating integral over infinitely many variables. In calculations it is defined through perturbation theory or on a lattice, usually in imaginary time, where the weight is real.
- **Conventions.** Some books define $Z = e^{-W}$ or $e^{W}$, or leave $Z[0] \neq 1$.

## Connections

The functional repackages the [Gell-Mann–Low formula](../interactions/interaction-picture-in-qft.md) and [Wick's theorem](../interactions/wicks-theorem.md) in one expression. A Legendre transformation of $W$ leads to the *effective action*. Fermion fields need *Grassmann variables* as integration variables. In imaginary time $Z$ becomes a partition function of statistical mechanics, which is the basis of the *Matsubara formalism* and of *lattice QCD*.
