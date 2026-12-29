---
id: mathematical-logic/model-theory/hyperreal-numbers
title: "Hyperreal numbers"
summary: "A number system with true infinitesimals, built with ultrafilters, and calculus done without limits."
prerequisites: [mathematical-logic/model-theory/compactness-theorem, calculus/derivatives/derivative]
tags: [nonstandard-analysis, ultrafilters, infinitesimals]
aliases: [numeri iperreali, analisi non standard]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Hyperreal number"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hyperreal_number"
    license: "CC-BY-SA-4.0"
    note: "Transfer principle, construction from sequences with a free ultrafilter, standard part, derivative as a standard part, dependence on the ultrafilter. Proofs on this page are our own write-up."
---

To find the slope of $x^2$ one can divide $(x+h)^2-x^2$ by $h$, obtain $2x+h$, and then discard $h$ because it is "infinitely small". But if $h$ is zero the division is illegal, and if it is not zero, discarding it seems to be a mistake. Limits avoid the difficulty by never mentioning infinitely small numbers. The hyperreal numbers face it instead: they are a field that contains the real numbers and also positive numbers smaller than every positive real, and the act of discarding becomes a well-defined operation, rounding to the nearest real number.

## From compactness to a construction

Existence can be had cheaply. Take all first-order sentences true in $\mathbb R$, add a constant $\varepsilon$ and the sentences $0<\varepsilon$, $\varepsilon<1$, $\varepsilon<\frac12$, $\varepsilon<\frac13,\dots$ Any finite number of them hold in $\mathbb R$ if $\varepsilon$ is small enough, so by the [compactness theorem](compactness-theorem.md) they have a model together. The construction below is more concrete.

A hyperreal number will be represented by a sequence $a=(a_1,a_2,a_3,\dots)$ of real numbers, and operations are done term by term. The sequence $(1,\frac12,\frac13,\dots)$ should be an infinitesimal. There is an obstacle: the product of $(0,1,0,1,\dots)$ and $(1,0,1,0,\dots)$ is the zero sequence, although neither factor is. One of the two must be declared equal to zero. An ultrafilter takes all such decisions consistently.

**Definition.** A **free ultrafilter** on $\mathbb N^+=\{1,2,3,\dots\}$ is a family $U$ of subsets such that

1. if $A,B\in U$ then $A\cap B\in U$; if $A\in U$ and $A\subseteq B\subseteq\mathbb N^+$ then $B\in U$;
2. for each $A\subseteq\mathbb N^+$, exactly one of $A$ and its complement is in $U$;
3. no finite set is in $U$.

Think of the sets in $U$ as "almost all indices". By 2 and 3 every set with finite complement is in $U$. The existence of such a family follows from Zorn's lemma, equivalent to the [axiom of choice](../set-theory/axiom-of-choice.md); we use it without proof, and no explicit example can be written down. Fix one $U$.

Call $a$ and $b$ equivalent if $\{n:a_n=b_n\}\in U$. This is an equivalence relation: it is reflexive because $\mathbb N^+\in U$, and transitive by property 1. The class of $a$ is written $[a_n]$, and ${}^*\mathbb R$ is the set of classes. A real number $r$ is identified with the class of the constant sequence $r$. Every function $f:\mathbb R\to\mathbb R$ extends by ${}^*f([a_n])=[f(a_n)]$, and relations extend by

$$
[a_n]<[b_n]\quad\text{when}\quad\{n:a_n<b_n\}\in U,
$$

and similarly for functions and relations of several variables, such as $+$ and $\cdot$. Property 1 shows that the results do not depend on the sequences chosen.

## The transfer principle

Let $L$ be the language with a symbol for every real number and for every function and relation on $\mathbb R$.

**Theorem.** For each formula $\varphi(x,\dots,z)$ of $L$ and hyperreals $[a_n],\dots,[c_n]$,

$$
{}^*\mathbb R\models\varphi([a_n],\dots,[c_n])\iff\{n:\mathbb R\models\varphi(a_n,\dots,c_n)\}\in U.
$$

In particular a sentence of $L$ is true in ${}^*\mathbb R$ if and only if it is true in $\mathbb R$.

*Proof.* We write one variable, the others being treated alike, and use induction on the formula. For atomic formulas the statement is the definition of the operations and relations. For a formula $\varphi$ write $\|\varphi(a)\|=\{n:\mathbb R\models\varphi(a_n)\}$.

*Negation.* $\neg\varphi$ holds at $[a_n]$ if and only if $\|\varphi(a)\|\notin U$, by induction, that is, if and only if its complement $\|\neg\varphi(a)\|$ is in $U$, by property 2.

*Conjunction.* $\|\varphi\land\psi\|=\|\varphi\|\cap\|\psi\|$, which is in $U$ if and only if both sets are, by property 1.

*Existence.* Suppose $\exists x\,\varphi(x,[a_n])$ holds in ${}^*\mathbb R$, with witness $[b_n]$. By induction $\{n:\varphi(b_n,a_n)\}\in U$, and the larger set $\{n:\exists x\,\varphi(x,a_n)\}$ is in $U$ too. Conversely let $A=\{n:\exists x\,\varphi(x,a_n)\}\in U$. For $n\in A$ choose $b_n$ with $\varphi(b_n,a_n)$, and put $b_n=0$ for the other $n$. Then $\{n:\varphi(b_n,a_n)\}$ contains $A$, so it is in $U$, and $[b_n]$ is a witness by induction.

The other connectives and $\forall$ are expressed through these. For a sentence, the set of indices is $\mathbb N^+$ or empty. $\square$

The axioms of ordered fields are first-order sentences. So ${}^*\mathbb R$ is an ordered field, and identities such as $\sin^2x+\cos^2x=1$ hold for all hyperreal $x$.

## Infinitesimals and the standard part

A hyperreal $x$ is **infinitesimal** if $|x|<r$ for every real $r>0$, and **finite** if $|x|<r$ for some real $r$. Write $x\approx y$ if $x-y$ is infinitesimal. The number $\varepsilon=[1/n]$ is a positive infinitesimal: $\frac1n<r$ fails for finitely many $n$. Its inverse $\omega=[n]$ is larger than every real. There are different orders of smallness: $\varepsilon^2=[1/n^2]<\varepsilon=[1/n]<[1/\sqrt n]$, because the inequalities hold for all $n\ge2$.

![Three sequences that represent infinitesimals, on logarithmic scales. Each falls below any positive constant, here $0.1$, from some index on, and from $n=2$ on their order does not change.](../../../figures/mathematical-logic/model-theory/sequences-as-infinitesimals.svg)

**Proposition.** Each finite hyperreal $x$ is infinitely close to exactly one real number, its **standard part** $\operatorname{st}(x)$.

*Proof.* Let $s$ be the least upper bound in $\mathbb R$ of the set of reals $r$ with $r<x$; the set is non-empty and bounded because $x$ is finite. For real $t>0$, $s+t$ is not in the set, so $x\le s+t$; and some $r>s-t$ is in the set, so $x>s-t$. Hence $|x-s|\le t$ for each real $t>0$, and $x\approx s$. If also $x\approx s'$ with $s'$ real, then $|s-s'|$ is a real number smaller than each positive real, so $s=s'$. $\square$

Sums and products of finite numbers respect standard parts: $\operatorname{st}(x+y)=\operatorname{st}(x)+\operatorname{st}(y)$ and $\operatorname{st}(xy)=\operatorname{st}(x)\operatorname{st}(y)$. For the product, if $x=s+\alpha$ and $y=t+\beta$ with $\alpha,\beta$ infinitesimal, then $xy-st=s\beta+t\alpha+\alpha\beta$, which is infinitesimal.

## Calculus without limits

**Theorem.** Let $f:\mathbb R\to\mathbb R$ and let $a,\ell$ be real. Then $f$ has [derivative](../../calculus/derivatives/derivative.md) $\ell$ at $a$ if and only if

$$
\frac{{}^*f(a+h)-f(a)}h\approx\ell\qquad\text{for every infinitesimal }h\ne0.
$$

*Proof.* Let $q(h)$ be the quotient. Suppose $f'(a)=\ell$. Given a real $r>0$ there is a real $\delta>0$ such that the sentence $\forall h\,(0<|h|<\delta\to|q(h)-\ell|<r)$ is true in $\mathbb R$. By transfer it is true in ${}^*\mathbb R$. A non-zero infinitesimal $h$ satisfies $0<|h|<\delta$, so $|q(h)-\ell|<r$. As $r$ was arbitrary, $q(h)\approx\ell$.

Suppose instead that $\ell$ is not the derivative. Then for some real $r>0$ and each $n\ge1$ there is $h_n$ with $0<|h_n|<\frac1n$ and $|q(h_n)-\ell|\ge r$. The number $h=[h_n]$ is a non-zero infinitesimal with $|q(h)-\ell|\ge r$, so the condition fails. $\square$

**Worked example.** For $f(x)=x^3$ at $a=2$,

$$
\frac{(2+h)^3-8}h=\frac{12h+6h^2+h^3}h=12+6h+h^2,
$$

and the standard part is $12=3\cdot2^2$. With the ordinary number $h=0.001$ the quotient is $12.006001$, close to $12$ but not infinitely close.

For $|x|$ at $0$ the quotient is $1$ when $h>0$ and $-1$ when $h<0$. Different infinitesimals give different standard parts, so there is no derivative. This is why the theorem says *every* infinitesimal.

## Common mistakes and limits

- **Transferring statements about sets.** "Every non-empty bounded set has a least upper bound" is not a sentence of $L$, and it fails in ${}^*\mathbb R$. Suppose the set of infinitesimals had a least upper bound $s$; clearly $s>0$. If $s$ is infinitesimal, so is $2s>s$. If it is not, $s/2$ is not infinitesimal either, and is a smaller upper bound. Both are impossible.
- **Calling $\varepsilon$ "the" smallest positive number.** There is none: $\varepsilon/2$ is smaller.
- **Writing that $h$ equals zero.** The derivative is the standard part of the quotient, not the quotient.
- **Speaking of one definite field.** The construction depends on $U$, and whether different choices give isomorphic fields is tied to the [continuum hypothesis](../set-theory/continuum-hypothesis.md).

By transfer, the theorems about real functions that can be stated in $L$ are the same as before; what changes is the way to prove them. The same construction applied to the natural numbers gives a nonstandard model of [Peano arithmetic](peano-arithmetic.md). Further topics are *nonstandard analysis* of integrals and *ultraproducts* of arbitrary structures.
