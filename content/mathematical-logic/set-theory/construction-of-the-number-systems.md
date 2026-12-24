---
id: mathematical-logic/set-theory/construction-of-the-number-systems
title: "Construction of the number systems"
summary: "Building the naturals, integers, rationals and reals from sets, with Dedekind cuts and Cauchy sequences."
prerequisites: [mathematical-logic/set-theory/zermelo-fraenkel-set-theory, discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders, calculus/functions-and-numbers/real-numbers]
tags: [set-theory, dedekind-cuts, cauchy-sequences, real-numbers, foundations]
aliases: [costruzione dei sistemi numerici, sezioni di Dedekind, costruzione dei numeri reali]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Open Logic Text"
    author: "Open Logic Project"
    url: "https://github.com/OpenLogicProject/OpenLogic"
    license: "CC-BY-4.0"
    note: "Folder sets-functions-relations/arithmetization: integers and rationals as equivalence classes, cuts and their completeness, reals as classes of Cauchy sequences."
---

Each number system repairs a defect of the previous one. Among the natural numbers we cannot always subtract, so we invent the integers. Among the integers we cannot always divide, so we invent the rationals. The rationals have gaps, such as the missing square root of two, so we invent the reals. "Invent" can be made precise. Every new number can be defined as a set made from the old ones, and the rules of arithmetic can then be proved. The recurring trick is to let the *problem* stand for its missing answer: the pair $(2,5)$ stands for "two minus five".

## Natural numbers

In [Zermelo-Fraenkel set theory](zermelo-fraenkel-set-theory.md) put $0=\varnothing$ and $S(n)=n\cup\{n\}$, so that $1=\{0\}$, $2=\{0,1\}$, and so on. The axiom of infinity provides a set that contains $0$ and is closed under $S$. The set $\mathbb N$ is the intersection of all subsets of it with this property. A subset of $\mathbb N$ that contains $0$ and is closed under $S$ is therefore all of $\mathbb N$, and this is the principle of induction. Addition and multiplication are defined by recursion:

$$
m+0=m,\quad m+S(n)=S(m+n),\qquad m\cdot0=0,\quad m\cdot S(n)=m\cdot n+m .
$$

For example $2+1=2+S(0)=S(2+0)=S(2)=3$. The usual laws follow by induction. We take them for granted here, including the cancellation law: $a+c=b+c$ implies $a=b$.

## Integers as classes of pairs

On $\mathbb N\times\mathbb N$ define $(a,b)\sim(c,d)$ when $a+d=c+b$. This says "$a-b=c-d$" without using subtraction. It is an [equivalence relation](../../discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders.md). Reflexivity and symmetry are immediate from the definition. For transitivity, let $a+d=c+b$ and $c+f=e+d$. Adding the two equalities gives

$$
a+f+(c+d)=e+b+(c+d),
$$

and cancellation gives $a+f=e+b$. The set $\mathbb Z$ is the set of classes $[a,b]$, with the operations

$$
[a,b]+[c,d]=[a+c,b+d],\qquad [a,b]\cdot[c,d]=[ac+bd,ad+bc].
$$

These use representatives, so we must check that the result does not depend on them. Take the product and replace $(a,b)$ by $(a',b')$, where $a+b'=a'+b$. Then

$$
(ac+bd)+(a'd+b'c)=(a+b')c+(a'+b)d=(a'+b)c+(a+b')d=(a'c+b'd)+(ad+bc),
$$

which says $(ac+bd,ad+bc)\sim(a'c+b'd,a'd+b'c)$. The product is commutative, so the second factor can be changed in the same way.

A natural number $n$ is identified with $[n,0]$. The opposite of $[a,b]$ is $[b,a]$, since $[a+b,a+b]=[0,0]$. As a check, $(-1)(-1)=[0,1]\cdot[0,1]=[0+1,0+0]=[1,0]=1$: the sign rule is a computation, not a convention.

![Each point is a pair of natural numbers. Pairs on the same diagonal have the same difference and form one integer, written at the end of its line.](../../../figures/mathematical-logic/set-theory/integers-as-classes-of-pairs.svg)

## Rationals

The same idea produces division. On the pairs $(a,b)$ of integers with $b\neq0$, let $(a,b)\sim(c,d)$ mean $ad=bc$. The class of $(a,b)$ is written $a/b$, with

$$
\frac ab+\frac cd=\frac{ad+bc}{bd},\qquad \frac ab\cdot\frac cd=\frac{ac}{bd}.
$$

The condition $b\ne0$ is needed. If $(0,0)$ were admitted, it would be related to every pair, since $0\cdot d=0\cdot c$. Transitivity would fail, because $(1,1)\sim(0,0)\sim(1,2)$ but $(1,1)\not\sim(1,2)$. For $b,d>0$ the order is $a/b<c/d$ when $ad<bc$. The result $\mathbb Q$ is an ordered field, which we state without checking every law: we can add, multiply, compare, and divide by anything except zero.

## Reals as Dedekind cuts

A [real number](../../calculus/functions-and-numbers/real-numbers.md) splits the rationals into those below it and the others. Dedekind's idea is to take the lower part as the number.

**Definition.** A *cut* is a set $\alpha\subseteq\mathbb Q$ such that

1. $\alpha\ne\varnothing$ and $\alpha\neq\mathbb Q$;
2. if $q\in\alpha$ and $p<q$, then $p\in\alpha$;
3. $\alpha$ has no greatest element.

The set of cuts is $\mathbb R$, ordered by $\alpha\le\beta\iff\alpha\subseteq\beta$. A rational $r$ corresponds to the cut $\{q\in\mathbb Q\mid q<r\}$. Condition 3 makes this choice unique: without it, $\{q<r\}$ and $\{q\le r\}$ would be two versions of the same number.

**Theorem.** Every non-empty set $S$ of cuts with an upper bound has a least upper bound.

*Proof.* Let $\lambda=\bigcup S$. First, $\lambda$ is a cut. It is not empty because $S$ contains some cut. If $\beta$ is an upper bound, every $\alpha\in S$ satisfies $\alpha\subseteq\beta$, so $\lambda\subseteq\beta\neq\mathbb Q$. If $p<q\in\lambda$, then $q\in\alpha$ for some $\alpha\in S$, so $p\in\alpha\subseteq\lambda$. That same $\alpha$ contains an element greater than $q$, so $q$ is not the greatest element of $\lambda$. Next, $\lambda$ contains each $\alpha\in S$, so it is an upper bound. We have also seen that $\lambda\subseteq\beta$ for every upper bound $\beta$, so it is the least one. $\square$

The sum is $\alpha+\beta=\{p+q\mid p\in\alpha,\ q\in\beta\}$. For $\alpha,\beta>0$ the product consists of the negative rationals and the products $pq$ with $0\le p\in\alpha$ and $0\le q\in\beta$; the other signs are reduced to this case. Verifying all the field laws is long and routine, and we do not do it here.

## Worked example: the square root of two

Let $\alpha=\{p\in\mathbb Q\mid p<0\text{ or }p^2<2\}$. Conditions 1 and 2 are immediate from the order on $\mathbb Q$. For condition 3, given $p\in\alpha$ with $p\geq0$, set

$$
p'=\frac{2p+2}{p+2},\qquad\text{so that}\qquad p'-p=\frac{2-p^2}{p+2}>0,\qquad 2-p'^2=\frac{2(2-p^2)}{(p+2)^2}>0 .
$$

So $p'$ is a larger element of $\alpha$. Starting from $1$ we find $1,\ \tfrac43,\ \tfrac75,\ \tfrac{24}{17}$, with defects $2-p^2$ equal to $1,\ \tfrac29,\ \tfrac1{25},\ \tfrac2{289}$.

It remains to see that $\alpha\cdot\alpha=2$. If $p,q\ge0$ are in $\alpha$, then $(pq)^2<4$, so $pq<2$. Conversely, let $0<r<2$. Since $2/(p+2)^2\le\tfrac12$ for $p\geq0$, each step above at least halves the defect, so after enough steps $2-p^2<2-r$, that is $p^2>r$. Then $r/p<p$, so $r/p\in\alpha$ and $r=p\cdot(r/p)$ belongs to the product; and $0=0\cdot0$ does too. No rational has square $2$, so $\alpha$ is a new number.

## Reals as Cauchy sequences

The other route starts from approximations. A sequence $(x_n)$ of rationals is *Cauchy* if for every rational $\varepsilon>0$ there is $N$ with $|x_m-x_n|<\varepsilon$ for all $m,n\ge N$. Two Cauchy sequences are equivalent when $x_n-y_n\to0$, and a real number is a class of equivalent sequences. Operations are done term by term. The product, for instance, is well defined because Cauchy sequences are bounded: if $|x_n|\le M$, $|y'_n|\leq M$, $x_n-x'_n\to0$ and $y_n-y'_n\to0$, then

$$
|x_ny_n-x'_ny'_n|\le|x_n|\,|y_n-y'_n|+|y'_n|\,|x_n-x'_n|\le M|y_n-y'_n|+M|x_n-x'_n|\to0 .
$$

The sequence $1,\tfrac43,\tfrac75,\tfrac{24}{17},\dots$ represents $\sqrt2$, and so does $1,\ 1.4,\ 1.41,\ 1.414,\dots$ The two constructions give isomorphic ordered fields, a fact we state without proof. Cuts use the order; Cauchy sequences use only a distance, so they also work in the completion of a *metric space*.

## Common mistakes

- **Forgetting to check independence of representatives.** The rule "$a/b\mapsto a+b$" looks like a function on $\mathbb Q$, but $\tfrac12=\tfrac24$ would give both $3$ and $6$.
- **Defining the cut of $\sqrt2$ as "the rationals below $\sqrt2$".** That uses the number being built. The condition must speak of rationals, as $p^2<2$ does.
- **Asking which construction gives the "true" reals.** What matters is the structure, a complete ordered field, and not the sets used to encode it.

## Where this leads

The least upper bound property is the starting point of analysis. The method of taking pairs modulo an equivalence returns in the *field of fractions* and in the *localisation of rings*. Continuing the natural numbers past the finite, instead of filling the gaps between them, leads to the [ordinal numbers](ordinal-numbers.md).
