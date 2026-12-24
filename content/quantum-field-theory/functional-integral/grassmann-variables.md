---
id: quantum-field-theory/functional-integral/grassmann-variables
title: Grassmann variables
summary: Anticommuting numbers used to write path integrals for fermionic fields.
prerequisites: [quantum-field-theory/functional-integral/generating-functional]
tags: [quantum-field-theory, functional-integral, grassmann-variables, fermions, path-integral]
aliases: [variabili di Grassmann, numeri di Grassmann]
references:
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 8: rules of the Grassmann algebra, derivative equal to integral, determinant in the numerator of the Gaussian integral, fermion sources (other sign conventions)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [generating functional](generating-functional.md) sums over all histories of a scalar field, and at each point the field is an ordinary number. This cannot work unchanged for electrons. Fermion fields anticommute: exchanging two of them under the time ordering changes the sign of a correlation function, whereas a product of ordinary numbers does not care about order. **Grassmann variables** repair this. They are symbols that behave like numbers in sums but change sign when two of them are exchanged. No measurement ever returns a Grassmann variable. They are a bookkeeping device that puts the minus signs of fermions into the integral, and they disappear once the integral is done.

Natural units $\hbar = c = 1$ and the metric $\operatorname{diag}(1,-1,-1,-1)$ are used.

## The algebra

Take $n$ generators $\theta_1, \dots, \theta_n$ with

$$
\theta_i\theta_j = -\theta_j\theta_i ,
$$

which commute with ordinary complex numbers. Setting $i = j$ gives $\theta_i^2 = 0$. A product can therefore contain each generator at most once, and every function is a polynomial with at most $2^n$ terms. With one generator the most general function is

$$
f(\theta) = a + \theta b ,
$$

so, for example, $e^{c\theta} = 1 + c\theta$ exactly. Products of an even number of generators commute with everything, and products of an odd number anticommute with each other. The left panel of the figure gives the multiplication table for $n = 2$.

**Why fermions need them.** Let $b_1$, $b_2$ be annihilation operators of two fermion modes, so that $b_1b_2 = -b_2b_1$. Suppose a state $|\Theta\rangle$ is an eigenstate of both, with eigenvalues $\theta_1$ and $\theta_2$. Then the eigenvalues must anticommute as well, and if they are ordinary numbers they can only have $\theta_1\theta_2 = 0$ and $\theta_i^2 = 0$, that is both zero. With Grassmann eigenvalues such states exist. For one mode, if $\theta$ also anticommutes with $b$ and $b^\dagger$, the state $|\theta\rangle = |0\rangle - \theta b^\dagger|0\rangle$ satisfies $b|\theta\rangle = \theta\,bb^\dagger|0\rangle = \theta|0\rangle = \theta|\theta\rangle$, where the last step uses $\theta^2 = 0$. Path integrals for fermions are sums over these eigenvalues.

## Derivative and integral

The derivative is linear, with $\frac{\partial}{\partial\theta}\theta = 1$ and $\frac{\partial}{\partial\theta}1 = 0$. It anticommutes with other generators, so a variable is first moved to the left and then removed: $\frac{\partial}{\partial\theta_2}\theta_1\theta_2 = -\theta_1$.

The integral cannot be an area under a curve, because $\theta$ takes no numerical values. It is defined by the two properties of $\int_{-\infty}^\infty\dd x$ that the path integral uses: linearity, and invariance under a shift $\theta \to \theta + \xi$. For $f = a + \theta b$ the shift adds $\xi b$, a term without $\theta$. The integral stays unchanged for every $b$ and $\xi$ only if $\int\dd\theta\,1 = 0$. The remaining value is a choice of normalization:

$$
\int\dd\theta\;1 = 0, \qquad \int\dd\theta\;\theta = 1 , \qquad \int\dd\theta\,f(\theta) = b .
$$

This is the **Berezin integral**. It gives the same result as the derivative. The symbols $\dd\theta_i$ anticommute, and in a multiple integral the innermost one acts first: $\int\dd\theta_1\dd\theta_2\,\theta_2\theta_1 = 1$.

**Change of variables.** Let $\theta = c\,\theta'$ with $c$ a number. Since both $\int\dd\theta\,\theta$ and $\int\dd\theta'\,\theta'$ equal 1, we need $\dd\theta = c^{-1}\dd\theta'$. For ordinary variables the factor would be $c$. For $\theta_i = \sum_jM_{ij}\theta'_j$, the product $\theta_1\cdots\theta_n$ equals $\det M\;\theta'_1\cdots\theta'_n$: only terms with all the $\theta'_j$ different survive, and reordering them gives each term the sign of its permutation, which is the definition of the determinant. The measure therefore acquires $(\det M)^{-1}$, the inverse of the usual Jacobian.

## The Gaussian integral

Take $2n$ independent generators $\theta_i$ and $\bar\theta_i$. The bar is part of the name and does not indicate an operation. For any $n\times n$ matrix $A$ of numbers,

$$
\int\prod_i\dd\bar\theta_i\dd\theta_i\;\exp\Big(-\sum_{ij}\bar\theta_iA_{ij}\theta_j\Big) = \det A .
$$

**Proof.** For invertible $A$, put $\chi_i = \sum_jA_{ij}\theta_j$, so $\theta = A^{-1}\chi$. The measure gets the factor $(\det A^{-1})^{-1} = \det A$. What remains is a product of $n$ equal integrals, $\int\dd\bar\theta\,\dd\chi\,(1 - \bar\theta\chi) = \int\dd\bar\theta\,\dd\chi\,\chi\bar\theta = 1$. Both sides are polynomials in the $A_{ij}$, so the result also holds when $\det A = 0$.

For complex ordinary variables $z_i$, when the integral converges, $\int\prod_i\frac{\dd^2z_i}{\pi}\,e^{-z^\dagger Az} = 1/\det A$. The determinant has moved from the denominator to the numerator. No convergence condition is needed in the Grassmann case.

![Left: multiplication table of the Grassmann algebra with two generators, row element times column element; exchanging the two generators changes the sign, and any product with a repeated generator is zero. Right: the Gaussian integral for one pair of variables against its coefficient a; it equals a for a Grassmann pair, solid line, and 1/a for a complex ordinary variable, dashed line](../../../figures/quantum-field-theory/functional-integral/grassmann-algebra-and-gaussian.svg)

**Correlation functions.** Add anticommuting sources $\bar J_i$ and $J_i$. Shifting $\theta \to \theta + A^{-1}J$ and $\bar\theta \to \bar\theta + \bar JA^{-1}$ completes the square:

$$
\int\prod_i\dd\bar\theta_i\dd\theta_i\;e^{-\bar\theta A\theta + \bar J\theta + \bar\theta J} = \det A\;e^{\bar JA^{-1}J} .
$$

Comparing the terms with one $\bar J$ and one $J$ gives, for averages with the weight $e^{-\bar\theta A\theta}/\det A$,

$$
\langle\theta_i\bar\theta_j\rangle = (A^{-1})_{ij}, \qquad
\langle\theta_i\theta_j\bar\theta_k\bar\theta_l\rangle = (A^{-1})_{il}(A^{-1})_{jk} - (A^{-1})_{ik}(A^{-1})_{jl} .
$$

The second formula is [Wick's theorem](../interactions/wicks-theorem.md) with a minus sign for each exchange.

## Fermion fields

For the *Dirac field*, whose Lagrangian density is $\bar\psi(i\gamma^\mu\partial_\mu - m)\psi$ with $\gamma^\mu$ the $4\times4$ Dirac matrices and $m$ the mass, the index $i$ becomes a point $x$ together with a component $a = 1, \dots, 4$. The fields $\psi_a(x)$ and $\bar\psi_a(x)$ are independent Grassmann variables, and so are the sources $\eta$ and $\bar\eta$:

$$
Z_0[\eta, \bar\eta] = \frac{1}{\mathcal N}\int\mathcal D\bar\psi\,\mathcal D\psi\;\exp\left(i\int\dd^4x\,[\bar\psi(i\gamma^\mu\partial_\mu - m)\psi + \bar\eta\psi + \bar\psi\eta]\right) .
$$

The constant $\mathcal N$ makes $Z_0[0, 0] = 1$. Here $A = -i(i\gamma^\mu\partial_\mu - m)$, $\bar J = i\bar\eta$ and $J = i\eta$. The inverse of $A$ is the function $S_F$ that solves $(i\gamma^\mu\partial_\mu - m)S_F(x - y) = i\delta^4(x - y)$, so

$$
Z_0 = \exp\left(-\int\dd^4x\,\dd^4y\;\bar\eta(x)S_F(x - y)\eta(y)\right), \qquad S_F(p) = \frac{i(\gamma^\mu p_\mu + m)}{p^2 - m^2 + i\epsilon} ,
$$

where $S_F(p)$ is the Fourier transform. This is the propagator found by quantizing the field with anticommutators, $\langle0|T\,\psi\bar\psi|0\rangle$.

**Closed loops.** Suppose fermions run from $x$ to $y$ and back. The average of $\bar\theta_x\theta_x\bar\theta_y\theta_y$ contains the pairing of $\theta_x$ with $\bar\theta_y$ and of $\theta_y$ with $\bar\theta_x$. Moving $\bar\theta_x$ from the first to the last place passes three variables, so this pairing gives $-\langle\theta_x\bar\theta_y\rangle\langle\theta_y\bar\theta_x\rangle$. The same holds for a loop with any number of vertices, which is the Feynman rule of **a factor $-1$ for every closed fermion loop**.

## Worked examples

**A $2\times2$ matrix.** Let $A = \begin{pmatrix}2&1\\1&3\end{pmatrix}$, with $\det A = 5$. In the expansion of $e^{-\bar\theta A\theta}$ only terms with all four variables contribute:

$$
\tfrac12(\bar\theta A\theta)^2 = (A_{11}A_{22} - A_{12}A_{21})\,\bar\theta_1\theta_1\bar\theta_2\theta_2 = 5\,\bar\theta_1\theta_1\bar\theta_2\theta_2 .
$$

Each pair gives $\int\dd\bar\theta\,\dd\theta\,\bar\theta\theta = -1$, and the product of the two is $+1$. The integral is 5. With $\theta_1\bar\theta_1$ inserted, the only surviving term of the exponential is $-A_{22}\bar\theta_2\theta_2$, and the integral is $A_{22} = 3$. So $\langle\theta_1\bar\theta_1\rangle = 3/5$, which is $(A^{-1})_{11}$.

**The loop sign in a solvable model.** Let an ordinary variable $q$ interact with $N$ Grassmann pairs, through the weight $e^{-q^2/2 - \sum_k\bar\theta_k(M + gq)\theta_k}$. Integrating over the pairs leaves

$$
Z = \int_{-\infty}^\infty\dd q\;(M + gq)^N\,e^{-q^2/2} .
$$

For $N = 2$, using $\langle q^2\rangle_0 = 1$ and $\langle q^4\rangle_0 = 3$ for the pure Gaussian weight,

$$
\langle q^2\rangle = \frac{M^2 + 3g^2}{M^2 + g^2} = 1 + \frac{2g^2}{M^2} - \cdots
$$

Compare with diagrams. Each vertex is $-g$ and each fermion line $1/M$. The propagator of $q$ corrected by one loop with two vertices gives $-Ng^2/M^2$, with $-1$ from the loop. Two separate loops, each joined to one $q$, give $(-1)^2N^2g^2/M^2$. The sum is $(N^2 - N)g^2/M^2$, which is $2g^2/M^2$ for $N = 2$. With a plus sign for the loops it would be $6g^2/M^2$, which is wrong. For $M = 1$ and $g = 0.1$ the exact value is $1.0198$, and the expansion gives $1.02$. For $N = 1$ the two contributions cancel, and the exact answer is indeed 1.

## Checks

- **Dimensions.** $\int\dd\theta\,\theta = 1$ requires $\dd\theta$ to have the inverse dimension of $\theta$. This agrees with the inverse Jacobian. In the field theory $\psi$ has mass dimension $\tfrac32$ and $\eta$ has $\tfrac52$, so that $\bar\eta\psi$ has 4. In $Z_0$ the powers are $-8 + \tfrac52 + 3 + \tfrac52 = 0$.
- **Diagonal matrix.** If $A$ is diagonal the integral factorizes into $n$ integrals, each equal to $A_{ii}$, and the product is $\det A$.
- **Exclusion principle.** $\psi_a(x)\psi_a(x) = 0$. Two identical fermions cannot be put at one point in the same component of the field.

## Common mistakes and limits

- **Using the ordinary Jacobian.** For Grassmann variables the determinant appears inverted.
- **Changing the order of variables or differentials without the sign.** Books differ in the order of $\dd\bar\theta\,\dd\theta$ and in the sign in the exponent, and formulas can be compared only after checking both.
- **Treating $\bar\psi$ as determined by $\psi$.** In the integral they are independent variables.
- **Looking for the size of a Grassmann number.** Statements such as "$\theta$ is small" or "$\theta > 0$" have no meaning, and the weight cannot be read as a probability. Computer simulations therefore integrate the fermions out first and work with $\det A$.
- **Fermions that are their own antiparticles.** They have no separate $\bar\theta$. For an antisymmetric matrix $B$ of even size, the integral of $e^{-\frac12\theta^TB\theta}$ is, up to a sign fixed by the order of the measure, a square root of $\det B$, called the Pfaffian.

## Connections

This page extends the [generating functional](generating-functional.md) to fermions, and with it the perturbative rules of the [Feynman diagrams](../interactions/feynman-diagrams.md) page. A determinant in the numerator can also be written backwards, as an integral over Grassmann fields. This is how *Faddeev–Popov ghosts* enter non-abelian gauge theories. The Jacobian of the fermion measure is the origin of *chiral anomalies*, and in *lattice QCD* the quark fields are integrated out as described above.
