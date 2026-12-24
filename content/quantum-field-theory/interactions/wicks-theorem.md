---
id: quantum-field-theory/interactions/wicks-theorem
title: Wick's theorem
summary: Rule that expresses time-ordered products of fields as sums of normal-ordered products with all possible contractions.
prerequisites: [quantum-field-theory/interactions/interaction-picture-in-qft]
tags: [quantum-field-theory, interactions, wick-theorem, normal-ordering, contractions]
aliases: [teorema di Wick]
references:
  - title: Wick's theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Wick%27s_theorem
    license: CC-BY-SA-4.0
    note: "Statement with all single, double and full contractions, proof by induction, vacuum expectation values from two-field ones, Wick's 1950 paper, Isserlis' theorem."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Perturbation theory in the [interaction picture](interaction-picture-in-qft.md) turns every question about an interacting field into vacuum expectation values of long time-ordered products of free fields, such as $\langle0|T\,\phi(x)\phi(y)\phi^4(z)|0\rangle$. Each field is a sum of a creation and an annihilation part, so writing such a product out by hand gives $2^6 = 64$ terms, most of which vanish. **Wick's theorem** does the bookkeeping once and for all. Its content in words: the vacuum expectation value of a time-ordered product of free fields is the sum over all ways of joining the fields in pairs, and each pair contributes one [Feynman propagator](../canonical-quantization/feynman-propagator.md). The picture to keep in mind is a set of dots on a page, connected two by two with lines in every possible way.

The theorem is named after Gian Carlo Wick, who published it in 1950. All fields on this page are free (interaction-picture) fields, and natural units $\hbar = c = 1$ are used.

## Ingredients

Split the free field into its two parts,

$$
\phi^+(x) = \int\frac{\dd^3p}{(2\pi)^3}\frac{a_{\vec p}\,e^{-ip\cdot x}}{\sqrt{2\omega_{\vec p}}}, \qquad \phi^-(x) = \int\frac{\dd^3p}{(2\pi)^3}\frac{a_{\vec p}^\dagger\,e^{ip\cdot x}}{\sqrt{2\omega_{\vec p}}} ,
$$

so that $\phi = \phi^+ + \phi^-$, $\phi^+|0\rangle = 0$ and $\langle0|\phi^- = 0$. The superscripts refer to positive and negative frequency, and $\phi^+$ is the part that annihilates.

- **Normal ordering**, written $:\!\cdots\!:$, places every $\phi^-$ to the left of every $\phi^+$. For example $:\!\phi(x)\phi(y)\!:\; = \phi^-(x)\phi^-(y) + \phi^-(x)\phi^+(y) + \phi^-(y)\phi^+(x) + \phi^+(x)\phi^+(y)$. Any normal-ordered product of one or more fields has zero vacuum expectation value. The order of the factors inside the colons does not matter.
- **Time ordering**, written $T$, places later fields to the left.
- The **contraction** of two fields is the difference between the two orderings, and it is a number:

$$
C(x, y) = T\,\phi(x)\phi(y) - \;:\!\phi(x)\phi(y)\!:\; = D_F(x - y) .
$$

Books usually draw a contraction as a bracket joining the two fields. To check that it equals the propagator, take $x^0 > y^0$. The product $\phi(x)\phi(y)$ differs from its normal-ordered form only in the term $\phi^+(x)\phi^-(y)$, so the difference is $[\phi^+(x), \phi^-(y)]$. Using $[a_{\vec p}, a_{\vec q}^\dagger] = (2\pi)^3\delta^3(\vec p - \vec q)$, this commutator is $\int\frac{\dd^3p}{(2\pi)^3}\frac{1}{2\omega_{\vec p}}e^{-ip\cdot(x-y)} = D(x - y)$. For $y^0 > x^0$ the same argument gives $D(y - x)$. Together these are $D_F(x - y)$.

## Statement

Write $\phi_k$ for $\phi(x_k)$ and $D_{jk}$ for $D_F(x_j - x_k)$. Then

$$
T\,\phi_1\phi_2\cdots\phi_n = \;:\!\phi_1\phi_2\cdots\phi_n\!:\; + \;\text{(all terms with one or more contractions)} ,
$$

where a term with some pairs contracted is the product of the propagators of those pairs, times the normal-ordered product of the remaining fields. For four fields the theorem reads

$$
\begin{aligned}
T\,\phi_1\phi_2\phi_3\phi_4 = {}&:\!\phi_1\phi_2\phi_3\phi_4\!:\\
&+ D_{12}:\!\phi_3\phi_4\!: + D_{13}:\!\phi_2\phi_4\!: + D_{14}:\!\phi_2\phi_3\!: + D_{23}:\!\phi_1\phi_4\!: + D_{24}:\!\phi_1\phi_3\!: + D_{34}:\!\phi_1\phi_2\!:\\
&+ D_{12}D_{34} + D_{13}D_{24} + D_{14}D_{23} .
\end{aligned}
$$

**Vacuum expectation value.** Only the terms with every field contracted survive between vacuum states:

$$
\langle0|T\,\phi_1\cdots\phi_n|0\rangle = \sum_\text{pairings}\ \prod_\text{pairs}D_{jk} .
$$

If $n$ is odd, one field is always left over and the result is zero. If $n = 2k$, the first field can be paired with $2k - 1$ others, the next free one with $2k - 3$, and so on, so there are $(2k-1)!! = (2k-1)(2k-3)\cdots3\cdot1$ pairings: 1, 3, 15, 105 for $n = 2, 4, 6, 8$.

![Top: the three ways to pair four fields at four points. Bottom: the fifteen pairings of fields at x and y with four fields at z; in three of them x is joined to y, in twelve x and y are both joined to z](../../../figures/quantum-field-theory/interactions/wick-pairings.svg)

## Proof by induction

For $n = 2$ the theorem is the definition of the contraction. Suppose it holds for $n - 1$ fields. Both sides of the statement are unchanged when the labels are permuted, so we may name the fields in such a way that $x_1$ is the latest time. Then

$$
T\,\phi_1\phi_2\cdots\phi_n = (\phi_1^+ + \phi_1^-)\;T\,\phi_2\cdots\phi_n ,
$$

and by hypothesis $T\,\phi_2\cdots\phi_n$ is a sum of numbers times normal-ordered products $:\!X\!:$, where $X$ is a product of some of the fields $\phi_2, \dots, \phi_n$.

- The part $\phi_1^-:\!X\!:$ is already normal ordered, because $\phi_1^-$ is on the left.
- The part $\phi_1^+:\!X\!:$ is not. Move $\phi_1^+$ to the right through all the factors. It commutes with every $\phi_k^+$, and passing each $\phi_k^-$ costs the number $[\phi_1^+, \phi_k^-] = D(x_1 - x_k)$. This equals $D_{1k}$ because $x_1$ is later than $x_k$.

Adding the two parts,

$$
\phi_1:\!X\!:\; = \;:\!\phi_1X\!:\; + \sum_{k\text{ in }X}D_{1k}\,:\!X\text{ without }\phi_k\!: .
$$

The first term, summed over all $X$, gives every contraction pattern in which $\phi_1$ is left uncontracted. The second gives every pattern in which $\phi_1$ is contracted with some $\phi_k$. Each pattern of the $n$ fields appears exactly once, which proves the theorem for $n$. The only facts used about the fields are that the $\phi_k^+$ commute with each other, as do the $\phi_k^-$, and that $[\phi_j^+, \phi_k^-]$ is a number. They hold for free fields and fail for interacting ones.

## Worked examples

**Four fields at the corners of a square.** Take four points at one instant, at the corners of a square of side $a = 1/m$, numbered around the square. For a field with $m = 135.0\unit{MeV}$ the side is $1.46\unit{fm}$. At equal times the propagator is $D(r) = \frac{m}{4\pi^2r}K_1(mr)$, where $K_1$ is a modified [Bessel function](../../differential-equations/special-functions/bessel-functions.md), so

$$
D(a) = 0.01525\,m^2, \qquad D(\sqrt2\,a) = 0.00563\,m^2 .
$$

Of the three pairings, two join neighboring corners and one joins the diagonals:

$$
\langle0|\phi_1\phi_2\phi_3\phi_4|0\rangle = 2D(a)^2 + D(\sqrt2\,a)^2 = (4.65 + 0.32)\times10^{-4}\,m^4 = 4.97\times10^{-4}\,m^4 .
$$

The correlation of four fields carries no information beyond that of two. This is a special property of free fields.

**First order in $\phi^4$ theory.** For the interaction $\frac{\lambda}{4!}\phi^4$, the two-point function at first order in $\lambda$ needs

$$
\langle0|T\,\phi(x)\phi(y)\,\phi(z)\phi(z)\phi(z)\phi(z)|0\rangle ,
$$

with six fields and 15 pairings. If $x$ is joined to $y$, the four fields at $z$ pair among themselves in 3 ways. If $x$ is joined to one of the fields at $z$ (4 choices), then $y$ takes one of the remaining 3, and the last two pair with each other: $4\cdot3 = 12$ ways. So the expectation value is

$$
3\,D_F(x - y)\,D_F(0)^2 + 12\,D_F(x - z)\,D_F(y - z)\,D_F(0) .
$$

Multiplying by $-i\lambda/4!$ and integrating over $z$ gives the first-order terms, with coefficients $3/24 = 1/8$ and $12/24 = 1/2$. These are the first *symmetry factors* of the diagrammatic rules.

## Checks

- **Counting.** $3 + 12 = 15 = 5!!$, the number of pairings of six objects.
- **One oscillator.** For a single mode of frequency $\omega$, with position operator $q$, the contraction at equal times is $\langle0|q^2|0\rangle = 1/(2\omega)$, and the theorem gives $\langle0|q^4|0\rangle = 3/(4\omega^2)$. This agrees with the value found from the ladder operators, used on the page on the [interaction picture](interaction-picture-in-qft.md).
- **Gaussian statistics.** The equal-time fields commute, and their joint probability distribution in the vacuum is a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md) with zero mean. For one variable of variance $\sigma^2$ the fourth moment is $3\sigma^4$, the same factor 3. The general statement for Gaussian variables is known as Isserlis' theorem.
- **Dimensions.** Each field has mass dimension 1 and each $D_F$ has dimension 2, so a product of $2k$ fields and one of $k$ propagators both have dimension $2k$.

## Common mistakes and limits

- **Forgetting the partly contracted terms.** They vanish in the vacuum, but between states with incoming and outgoing particles the uncontracted fields absorb and create those particles.
- **Missing or repeating pairings.** Fields at the same point count as distinct objects when pairings are counted. That is where the factors 3 and 12 come from.
- **Contracting fields inside a normal-ordered interaction.** If the interaction is defined as $:\!\phi^4\!:$, contractions between two fields at the same vertex are absent, and all factors $D_F(0)$ disappear. Without the colons they are present and infinite, and must be regularized.
- **Applying the theorem to interacting fields or to other states.** The proof needs free fields, and the formula with full pairings only needs also the vacuum condition $\phi^+|0\rangle = 0$. An extension to thermal states exists, with a different contraction.
- **Ignoring signs for fermions.** Fermion fields anticommute, so each term carries a factor $-1$ for every exchange of neighboring fields needed to bring the contracted pairs together. Otherwise the theorem has the same form.

## Connections

The theorem rests on the commutator algebra of the [free scalar field](../canonical-quantization/free-scalar-field.md) and is applied to the products generated by the [interaction picture](interaction-picture-in-qft.md). Drawing each contraction as a line and each integrated point as a vertex gives *Feynman diagrams*, the subject of the next page. In the path-integral formulation the same combinatorics appears as the moments of a Gaussian integral, on the page on the *generating functional*.
