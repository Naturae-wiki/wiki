---
id: mathematical-logic/model-theory/completeness-theorem
title: "Gödel's completeness theorem"
summary: "Whatever is true in every model of the axioms can be proved from them, by building a model out of syntax."
prerequisites: [mathematical-logic/model-theory/natural-deduction]
tags: [logic, model-theory, proof-theory]
aliases: [teorema di completezza di Gödel, teorema di completezza]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Open Logic Text: The completeness theorem"
    author: "Open Logic Project"
    url: "https://github.com/OpenLogicProject/OpenLogic"
    license: "CC-BY-4.0"
    note: "content/first-order-logic/completeness: henkin-expansions, lindenbaums-lemma, construction-of-model, identity. Checked the steps of the Henkin proof."
---

There are two ways to say that a statement follows from some axioms. One is about truth: the statement holds in every structure where the axioms hold. The other is about proof: a finite chain of rules leads from the axioms to the statement. The first speaks of all possible structures, including enormous ones; the second of a text that fits on paper. The completeness theorem says that they coincide. If no proof exists, there is a reason: some structure satisfies the axioms and violates the statement. The proof builds that structure from the only material at hand, the symbols themselves.

## Two forms of the statement

Let $\Gamma$ be a set of sentences in a language $L$, which we take to be countable. Write $\Gamma\models\varphi$ if every model of $\Gamma$ satisfies $\varphi$, and $\Gamma\vdash\varphi$ if $\varphi$ has a derivation from $\Gamma$ in [natural deduction](natural-deduction.md). Call $\Gamma$ **consistent** if $\Gamma\not\vdash\bot$.

**Theorem.** (a) If $\Gamma\models\varphi$, then $\Gamma\vdash\varphi$. (b) If $\Gamma$ is consistent, then $\Gamma$ has a model.

The two forms are equivalent. Suppose (b), and let $\Gamma\models\varphi$. Then $\Gamma\cup\{\neg\varphi\}$ has no model, so by (b) it is inconsistent, and proof by contradiction gives $\Gamma\vdash\varphi$. Conversely suppose (a), and let $\Gamma$ have no model. Then $\Gamma\models\bot$, because there is no model to check, so $\Gamma\vdash\bot$ and $\Gamma$ is not consistent.

The converse implications are *soundness*, proved with the rules of natural deduction. We now prove (b), with a method due to Henkin. The plan has three steps: give a name to a witness of every true existential sentence; decide every sentence; read a [structure](first-order-structures.md) off the result.

![The Henkin construction. A consistent set is enlarged twice without losing consistency, and the model is then read off the closed terms of the enlarged language.](../../../figures/mathematical-logic/model-theory/henkin-construction.svg)

## Step 1: a witness for every existential sentence

Add to $L$ countably many new constants $d_0,d_1,\dots$ and call the result $L'$. They are taken from the parameters that derivations may use anyway, leaving infinitely many of these unused, so $\Gamma$ remains consistent. List as $A_0(x),A_1(x),\dots$ all pairs made of a formula of $L'$ and a variable, called $x$ each time, such that no other variable is free in the formula; $x$ itself may be absent, as a sentence can also be preceded by $\exists x$. For each $n$ let $c_n$ be the first new constant that occurs neither in $A_n$ nor in the sentences $D_0,\dots,D_{n-1}$ already defined, and set

$$
D_n=\bigl(\exists x\,A_n(x)\to A_n(c_n)\bigr).
$$

Let $\Gamma_0=\Gamma$ and $\Gamma_{n+1}=\Gamma_n\cup\{D_n\}$.

**Each $\Gamma_n$ is consistent.** Suppose $\Gamma_n$ is consistent and $\Gamma_{n+1}$ is not. Then $\Gamma_n\vdash\neg D_n$. The negation of an implication yields its premise and the negation of its conclusion, so

$$
\Gamma_n\vdash\exists x\,A_n(x)\qquad\text{and}\qquad\Gamma_n\vdash\neg A_n(c_n).
$$

The constant $c_n$ does not occur in $\Gamma_n$ or in $A_n(x)$, so the introduction of $\forall$ applies and $\Gamma_n\vdash\forall x\,\neg A_n(x)$. Assume $A_n(a)$ for a fresh $a$: with $\neg A_n(a)$ we get $\bot$, and the elimination of $\exists$ gives $\Gamma_n\vdash\bot$, a contradiction.

The union $\Gamma'=\bigcup_n\Gamma_n$ is consistent as well: a derivation of $\bot$ would use finitely many sentences, all contained in one $\Gamma_n$.

## Step 2: deciding every sentence

List all sentences of $L'$ as $\varphi_0,\varphi_1,\dots$. Start from $\Delta_0=\Gamma'$ and let $\Delta_{n+1}$ be $\Delta_n\cup\{\varphi_n\}$ if this is consistent, and $\Delta_n\cup\{\neg\varphi_n\}$ otherwise.

In the second case consistency is preserved. If both $\Delta_n\cup\{\varphi_n\}$ and $\Delta_n\cup\{\neg\varphi_n\}$ were inconsistent, then $\Delta_n\vdash\neg\varphi_n$ and $\Delta_n\vdash\varphi_n$, so $\Delta_n$ would already be inconsistent. As before, the union $\Gamma^*$ of all $\Delta_n$ is consistent. It contains $\varphi$ or $\neg\varphi$ for every sentence $\varphi$ of $L'$. This step is known as *Lindenbaum's lemma*. One consequence is used repeatedly:

> If $\Gamma^*\vdash\varphi$, then $\varphi\in\Gamma^*$.

Otherwise $\neg\varphi\in\Gamma^*$, and $\Gamma^*$ would be inconsistent.

## Step 3: the model made of terms

On the closed terms of $L'$ (terms without variables) define $t\sim u$ when the sentence $t=u$ belongs to $\Gamma^*$. By the equality rules this is an [equivalence relation](../../discrete-mathematics/logic-and-proof/equivalence-relations-and-partial-orders.md), and replacing a term by an equivalent one inside a function or relation symbol leads to equivalent terms or to equally provable sentences. So the following structure $M$ is well defined. Its domain is the set of classes $[t]$, non-empty because $L'$ has constants, and

$$
c^M=[c],\qquad f^M([t_1],\dots,[t_n])=[f(t_1,\dots,t_n)],
$$

$$
([t_1],\dots,[t_n])\in R^M\iff R(t_1,\dots,t_n)\in\Gamma^*.
$$

By induction on its length, each closed term $t$ has value $[t]$ in $M$.

**Truth lemma.** For every sentence $\varphi$ of $L'$: $M\models\varphi$ if and only if $\varphi\in\Gamma^*$.

*Proof.* Every formula is provably equivalent, and equivalent in every structure, to one written with $\neg,\land,\exists$ alone, so we consider those, by induction on the number of logical symbols.

- *Atomic sentences.* This is the definition of $R^M$ and of $\sim$.
- *Negation.* $M\models\neg\varphi$ if and only if $\varphi\notin\Gamma^*$ (by induction), if and only if $\neg\varphi\in\Gamma^*$, because $\Gamma^*$ contains exactly one of the two.
- *Conjunction.* If $\varphi\land\psi\in\Gamma^*$, both parts are derivable, hence in $\Gamma^*$; if both parts are in $\Gamma^*$, so is the conjunction. The same holds for truth in $M$.
- *Existence.* Let $\exists x\,A(x)\in\Gamma^*$. By Step 1 some $\exists x\,A(x)\to A(c)$ is in $\Gamma^*$, so $A(c)\in\Gamma^*$, and $M\models A(c)$ by induction. Hence $M\models\exists x\,A(x)$. Conversely, if $M\models\exists x\,A(x)$, the witness is some class $[t]$, the value of $t$, so $M\models A(t)$. By induction $A(t)\in\Gamma^*$, and the introduction of $\exists$ gives $\exists x\,A(x)\in\Gamma^*$. $\square$

Since $\Gamma\subseteq\Gamma^*$, the structure $M$ is a model of $\Gamma$, once we forget the values of the new constants. This proves (b), hence (a). For uncountable languages the theorem remains true; the listings must be replaced by an argument with the [axiom of choice](../set-theory/axiom-of-choice.md), which we do not give.

## A small example, and why witnesses matter

Take one constant $a$, one predicate $P$ and

$$
\Gamma=\{\exists x\,P(x),\ \neg P(a)\}.
$$

The original language has one closed term, $a$. A structure with domain $\{a\}$ must make $P$ false at $a$, so it cannot satisfy $\exists x\,P(x)$. Step 1 supplies a constant $c$ with $P(c)\in\Gamma^*$. Then $a=c$ is not in $\Gamma^*$, for otherwise $P(a)$ would be derivable. So $[a]\neq[c]$, and the model has at least two elements.

How many exactly depends on the order in which Step 2 lists the sentences. If $\forall x\,(x=a\lor x=c)$ comes first, it is accepted, because the structure with two elements shows it consistent; every other new constant is then identified with $a$ or $c$, and $M$ has exactly two elements. If "there are at least three elements" comes first, that is accepted instead. The construction yields *a* model, not a privileged one.

As a check that Step 1 cannot be skipped, let $\Sigma$ consist of $\exists x\,P(x)$ and $\neg P(t)$ for every closed term $t$ of a language. It is consistent, having a model with one extra, unnamed element. But a structure in which every element is the value of a closed term cannot satisfy it.

## Common mistakes and what comes next

- **Confusing completeness with incompleteness.** This theorem concerns the *rules of logic*: they derive every consequence of any axioms. *Gödel's incompleteness theorems* concern *particular axioms*, such as those of arithmetic, which leave some sentences undecided. There is no conflict: an undecided sentence is true in some models of the axioms and false in others.
- **Expecting a decision method.** A proof of each consequence exists, but the theorem gives no bound on the search when $\varphi$ is not a consequence.
- **Assuming that consistent axioms describe the intended structure.** The model may be quite different from the one we had in mind.

The last point becomes a tool in the [compactness theorem](compactness-theorem.md). Moreover, the domain of $M$ is countable, since $L'$ has countably many terms; from this comes the *Löwenheim-Skolem theorem*.
