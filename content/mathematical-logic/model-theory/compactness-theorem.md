---
id: mathematical-logic/model-theory/compactness-theorem
title: "Compactness theorem"
summary: "If every finite part of a theory has a model so does the whole, with surprising models as a result."
prerequisites: [mathematical-logic/model-theory/completeness-theorem]
tags: [logic, model-theory]
aliases: [teorema di compattezza, compattezza della logica del primo ordine]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Open Logic Text: The compactness theorem"
    author: "Open Logic Project"
    url: "https://github.com/OpenLogicProject/OpenLogic"
    license: "CC-BY-4.0"
    note: "content/first-order-logic/completeness/compactness.tex: both forms, proof from completeness, finitude not expressible, nonstandard arithmetic as a problem."
---

Suppose we write infinitely many demands on a structure, and every finite list chosen among them can be met. Each list may be met by a different structure. Can one structure meet all the demands at once? Outside logic the answer is often no: for each finite list of natural numbers there is a number larger than all of them, but no natural number is larger than all the others. For demands written as first-order sentences the answer is yes, provided we let the structure be whatever it has to be. The result is a machine that produces unexpected structures, such as a "copy" of the natural numbers with infinitely large elements.

## Statement and proof

Let $\Gamma$ be a set of sentences of a first-order language. A model of $\Gamma$ is a [structure](first-order-structures.md) in which all of them are true. Call $\Gamma$ **finitely satisfiable** if every finite subset of $\Gamma$ has a model.

**Theorem (compactness).**

1. $\Gamma$ has a model if and only if it is finitely satisfiable.
2. If $\Gamma\models\varphi$, then $\Gamma_0\models\varphi$ for some finite $\Gamma_0\subseteq\Gamma$.

*Proof of 1.* A model of $\Gamma$ is a model of each of its subsets, which gives one direction. For the other, suppose that $\Gamma$ has no model. By the [completeness theorem](completeness-theorem.md) $\Gamma$ is inconsistent: there is a derivation of a contradiction from $\Gamma$. A [derivation](natural-deduction.md) is finite, so it uses the sentences of a finite set $\Gamma_0\subseteq\Gamma$. By soundness every model of $\Gamma_0$ would satisfy the contradiction, so $\Gamma_0$ has no model. Hence $\Gamma$ is not finitely satisfiable.

*Proof of 2.* If $\Gamma\models\varphi$, then $\Gamma\cup\{\neg\varphi\}$ has no model. By part 1 some finite subset of it has none. Adding $\neg\varphi$ to that subset, if it is missing, we may write it as $\Gamma_0\cup\{\neg\varphi\}$ with $\Gamma_0\subseteq\Gamma$ finite. No model of $\Gamma_0$ makes $\varphi$ false, that is, $\Gamma_0\models\varphi$. $\square$

The statement does not mention proofs, although the argument goes through them. We proved completeness for countable languages, so what follows is fully justified for those; the theorem holds for languages of any size.

## Finiteness cannot be expressed

For $n\ge2$ let $\lambda_n$ be the sentence "there are at least $n$ elements". For example,

$$
\lambda_3=\exists x\exists y\exists z\,(x\ne y\land x\ne z\land y\ne z).
$$

The set $\Lambda=\{\lambda_2,\lambda_3,\dots\}$ is true exactly in the infinite structures. So infinity can be expressed, at the price of infinitely many sentences. Finiteness cannot be expressed at any price.

**Corollary.** If a theory $T$ has finite models with arbitrarily many elements, then it has an infinite model.

*Proof.* Take a finite subset of $T\cup\Lambda$, and let $N$ be the largest index of a $\lambda_n$ in it (or $N=2$ if there is none). By hypothesis $T$ has a finite model with at least $N$ elements, and this satisfies the subset. By compactness $T\cup\Lambda$ has a model, which is a model of $T$ and is infinite. $\square$

Consequently no set of first-order sentences has as its models exactly the finite sets, or exactly the finite [groups](../../algebra/group-theory/finite-groups.md): there are finite groups of every order, so any sentences true in all finite groups are also true in some infinite group.

The hypothesis "arbitrarily many elements" is needed. The theory with the single axiom $\neg\lambda_3$ has models with one and two elements, and none infinite.

This also shows that compactness fails if we admit finite structures only. Each finite part of $\Lambda$ is true in a large enough finite set, while no finite set satisfies the whole.

## A number larger than every number

Let $\mathbb N$ be the structure of natural numbers in the language $\{0,1,+,\cdot,<\}$, and let $T$ be the set of *all* sentences of this language that are true in $\mathbb N$. For $n\ge1$ write $\underline n$ for the term $1+1+\dots+1$ with $n$ ones, and let $\underline 0$ be $0$. Add one new constant $c$ and consider

$$
T_c=T\cup\{\underline n<c : n\in\mathbb N\}.
$$

A finite subset of $T_c$ contains finitely many of the new sentences. If they are, say, $\underline 3<c$, $\underline 5<c$ and $\underline{17}<c$, we use $\mathbb N$ itself and interpret $c$ as $18$. In general any number larger than the finitely many $n$ involved will do. So $T_c$ is finitely satisfiable, and by compactness it has a model $M$.

![Each finite set of demands on $c$ is met inside the natural numbers by moving $c$ to the right. The model of all the demands together must contain elements beyond every ordinary number.](../../../figures/mathematical-logic/model-theory/nonstandard-element.svg)

The structure $M$ satisfies every first-order sentence true in $\mathbb N$, yet it contains an element $c^M$ greater than the values of $\underline0,\underline1,\underline2,\dots$. It is therefore not isomorphic to $\mathbb N$: an isomorphism would send the value of $\underline n$ to $n$ for each $n$ and preserve $<$, so the image of $c^M$ would be a natural number greater than all natural numbers.

We can explore $M$ using true sentences of arithmetic. In $\mathbb N$ every number except $0$ has the form $y+1$. The same is true in $M$, so $c^M=c_1+1$ for some $c_1$. This $c_1$ is not the value of any $\underline n$, since otherwise $c^M$ would be the value of $\underline{n+1}$, against $\underline{n+1}<c$. Repeating the step gives

$$
c^M>c_1>c_2>c_3>\cdots,
$$

a strictly descending sequence without end. In $\mathbb N$ every non-empty set has a least element; in $M$ the set $\{c^M,c_1,c_2,\dots\}$ has none. There is no contradiction. The least element principle speaks of all subsets, so it is not among the first-order sentences in $T$, and this argument shows that no set of them can replace it.

## From finite graphs to infinite graphs

Compactness also carries results from finite objects to infinite ones. A [graph](../../discrete-mathematics/graph-theory/graphs.md) is $k$-colourable if its vertices can receive $k$ [colours](../../discrete-mathematics/graph-theory/graph-colouring.md) so that adjacent vertices differ.

**Theorem.** Let $G$ be a graph with countably many vertices. If every finite subgraph of $G$ is $k$-colourable, so is $G$.

*Proof.* Take a constant for each vertex $v$, denoted again by $v$, and one-place predicates $C_1,\dots,C_k$. Let $\Gamma$ contain, for each vertex $v$, the sentence $C_1(v)\lor\dots\lor C_k(v)$ and the sentences $\neg(C_i(v)\land C_j(v))$ with $i<j$; and for each edge $uv$ and each $i$, the sentence $\neg(C_i(u)\land C_i(v))$. A finite subset of $\Gamma$ mentions finitely many vertices. Colour the finite subgraph on these vertices, take the vertices of $G$ as domain, and let $C_i$ hold for those of colour $i$: the subset is satisfied. By compactness $\Gamma$ has a model $M$. Give $v$ the one colour $i$ for which $M\models C_i(v)$. Adjacent vertices get different colours. $\square$

For a concrete case, take the integers as vertices and join $m$ to $n$ when $|m-n|$ is $1$ or $2$. The remainder of $n$ modulo $3$ is a colouring with three colours, because neither $1$ nor $2$ is a multiple of $3$. With two colours the theory $\Gamma$ must have no model, since $0,1,2$ are mutually adjacent. Then, as the theorem predicts, a finite part already fails: the three sentences $C_1(v)\lor C_2(v)$ for $v=0,1,2$ and the $3\cdot2=6$ sentences for the edges among them cannot be true together, because two of the three vertices would share a colour.

## Common mistakes and what comes next

- **Expecting the model of the whole to be one of the finite stages.** In the arithmetic example each finite part holds in $\mathbb N$ with a suitable $c$, but no choice of $c$ in $\mathbb N$ works for all of $T_c$.
- **Checking single sentences instead of finite sets.** The three sentences $p\lor q$, $\neg p$, $\neg q$ are satisfiable two at a time, but not together.
- **Applying it beyond first-order logic.** With quantifiers over subsets, or infinitely long disjunctions, it can fail. The infinite disjunction "$c=\underline0$ or $c=\underline1$ or …", added to $T_c$, gives a finitely satisfiable set without a model.

The same trick with a constant that is positive and smaller than every $1/n$ leads to the *hyperreal numbers*, and adding many new constants instead of one gives the large models of the *Löwenheim-Skolem theorem*. Structures like $M$ are studied as nonstandard models of *Peano arithmetic*.
