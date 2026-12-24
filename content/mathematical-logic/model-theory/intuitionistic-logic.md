---
id: mathematical-logic/model-theory/intuitionistic-logic
title: "Intuitionistic logic"
summary: "Logic without the law of excluded middle, its meaning in terms of constructions, and Kripke models."
prerequisites: [mathematical-logic/model-theory/natural-deduction]
tags: [logic, constructive-mathematics, kripke-models]
aliases: [logica intuizionista, logica costruttiva, modelli di Kripke]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Open Logic Text"
    author: "Open Logic Project"
    url: "https://github.com/OpenLogicProject/OpenLogic"
    license: "CC-BY-4.0"
    note: "Part Intuitionistic logic: BHK interpretation, natural deduction, relational models (definition, monotonicity), soundness, completeness."
---

In ordinary mathematics a statement is true or false, whether or not anybody knows which. Intuitionistic logic changes the question: instead of asking whether a statement is true, it asks whether we have a construction that establishes it. To assert "one of these two things holds" we must then be able to say which one. Under this reading some familiar laws are no longer automatic, first of all the law of excluded middle, "every statement is true or its negation is". The logic that remains is weaker, but its proofs carry more information.

## A proof that does not tell

*Claim: there are irrational numbers $a,b$ with $a^b$ rational.* Look at $u=\sqrt2^{\sqrt2}$. If $u$ is rational, take $a=b=\sqrt2$. If $u$ is irrational, take $a=u$ and $b=\sqrt2$: then $a^b=\sqrt2^{\,2}=2$.

The argument is classically perfect, yet at the end we do not hold a pair $a,b$; we hold two candidates. The step that caused this is "$u$ is rational or it is not". (A direct example is $a=\sqrt2$, $b=2\log_23$, with $a^b=3$. Here $b$ is irrational, because $2\log_23=m/n$ with positive integers $m,n$ would give $9^n=2^m$, an odd number equal to an even one. It proves the claim constructively, by naming the pair.)

## Meaning as construction

The *Brouwer–Heyting–Kolmogorov interpretation* explains each connective by saying what counts as a construction of it:

- a construction of $A\land B$ is a pair: one of $A$ and one of $B$;
- a construction of $A\lor B$ is a choice of one side together with a construction of that side;
- a construction of $A\to B$ is a function turning any construction of $A$ into a construction of $B$;
- there is no construction of the absurdity $\bot$;
- $\lnot A$ abbreviates $A\to\bot$.

This is an informal explanation, since "construction" is left undefined, but it is a good guide. For instance $A\to\lnot\lnot A$ is acceptable: given $a$ for $A$, and given a function $h$ from $A$ to $\bot$, return $h(a)$. The converse $\lnot\lnot A\to A$ asks us to produce something of type $A$ out of the mere knowledge that $A$ cannot be refuted, and no general method is in sight.

Excluded middle itself cannot be refuted, however: $\lnot\lnot(A\lor\lnot A)$ has a construction. Let $g$ turn any construction of $A\lor\lnot A$ into absurdity. Then $k(a)=g(\text{left},a)$ is a construction of $\lnot A$, and $g(\text{right},k)$ is a construction of $\bot$.

## The formal system

In [natural deduction](natural-deduction.md) one obtains intuitionistic propositional logic by keeping the introduction and elimination rules of all connectives and the rule "from $\bot$ infer anything", and by removing the rule of proof by contradiction, which infers $A$ from a derivation of $\bot$ under the assumption $\lnot A$.

Assuming $A$, deriving $\bot$ and concluding $\lnot A$ is still allowed: it is the introduction rule for $\to$. So the usual proof that $\sqrt2$ is irrational remains valid, because irrationality *is* a negation.

Every intuitionistic derivation is also a classical one. To show that something classical is *not* derivable, one needs models of a new kind, in which all the remaining rules are correct and excluded middle fails.

## Kripke models

A **Kripke model** consists of a non-empty set $W$ with a partial order $\le$, and for each propositional variable $p$ a set $V(p)\subseteq W$ that is closed upwards: if $w\in V(p)$ and $w\le v$, then $v\in V(p)$. The elements of $W$ are thought of as states of knowledge, and $w\le v$ means that $v$ is a possible later state. What has been established stays established.

The relation $w\Vdash A$, "$w$ forces $A$", is defined by recursion:

- $w\Vdash p$ when $w\in V(p)$, and $w\Vdash\bot$ never holds;
- $w\Vdash A\land B$ when $w\Vdash A$ and $w\Vdash B$;
- $w\Vdash A\lor B$ when $w\Vdash A$ or $w\Vdash B$;
- $w\Vdash A\to B$ when, for every $v\ge w$, if $v\Vdash A$ then $v\Vdash B$.

Hence $w\Vdash\lnot A$ when no $v\ge w$ forces $A$: a negation is a prediction about all later states.

**Monotonicity.** If $w\Vdash A$ and $w\le v$, then $v\Vdash A$.

*Proof.* By induction on $A$. For variables it is the condition on $V$; for $\bot$ there is nothing to prove; for $\land$ and $\lor$ it follows from the parts. Let $w\Vdash A\to B$ and $w\le v$. If $u\ge v$, then $u\ge w$ by transitivity, so $u\Vdash A$ implies $u\Vdash B$. Hence $v\Vdash A\to B$. $\blacksquare$

**Soundness.** If $A$ is derivable intuitionistically from the assumptions $\Gamma$, then in every Kripke model each $w$ that forces all of $\Gamma$ forces $A$.

*Proof.* By induction on the derivation. The rules for $\land$ and the introductions of $\lor$ repeat the definition. The others are as follows.

*Introduction of $\to$.* The derivation ends with $B$ obtained from $\Gamma$ and $A$. Let $w$ force $\Gamma$, and let $v\ge w$ force $A$. By monotonicity $v$ forces $\Gamma$, so by induction $v\Vdash B$. Thus $w\Vdash A\to B$.

*Elimination of $\to$.* If $w\Vdash A\to B$ and $w\Vdash A$, use the definition with $v=w$: then $w\Vdash B$.

*Elimination of $\lor$.* If $w\Vdash A\lor B$, then $w$ forces $A$ or $B$. In either case the corresponding sub-derivation of $C$ applies at $w$, and $w\Vdash C$.

*From $\bot$.* If $w$ forces $\Gamma$ then by induction $w\Vdash\bot$, which is impossible. So no such $w$ exists and the claim holds vacuously. $\blacksquare$

The converse also holds: a formula forced at every state of every Kripke model is derivable. We use this *completeness theorem* below without proving it.

## Worked example: a fork with three states

![A model with three states. The variable $p$ is established at $v$, while at $u$ it never will be; at $w$ the matter is open.](../../../figures/mathematical-logic/model-theory/kripke-fork.svg)

Let $W=\{w,v,u\}$ with $w\le v$ and $w\le u$, and let $V(p)=\{v\}$, which is closed upwards.

- $w\nVdash p$, because $w\notin V(p)$.
- $w\nVdash\lnot p$, because the later state $v$ forces $p$. So $w\nVdash p\lor\lnot p$: by soundness, **excluded middle is not derivable**.
- $u\Vdash\lnot p$, since $u$ is the only state above $u$. Hence $w\nVdash\lnot\lnot p$, and $w$ does not force $\lnot p\lor\lnot\lnot p$ either. Even this weaker law is not derivable.

Now remove $u$ and keep the chain $w\le v$. No state forces $\lnot p$, so $w\Vdash\lnot\lnot p$, and still $w\nVdash p$. So $\lnot\lnot p\to p$ fails at $w$.

As a check, take a model with a single state. The clause for $\to$ looks at that state alone, forcing becomes the ordinary truth table, and $p\lor\lnot p$ is forced again. Classical logic is the case in which nothing remains to be discovered.

## The disjunction property

**Proposition.** If $A\lor B$ is derivable without assumptions, then $A$ is derivable or $B$ is derivable.

*Proof.* Suppose neither is. By completeness there are a model with a state $a\nVdash A$ and a model with a state $b\nVdash B$. Keep in each the states above $a$ and above $b$ respectively; forcing at a state depends only on the states above it, so nothing changes. Put the two models side by side and add a new state $r$ below everything, where no variable holds. Upward closure is preserved. If $r\Vdash A$, then $a\Vdash A$ by monotonicity, which is false; so $r\nVdash A$, and likewise $r\nVdash B$. Hence $r\nVdash A\lor B$, and by soundness $A\lor B$ is not derivable. $\blacksquare$

Classically this fails: $p\lor\lnot p$ is a tautology, and neither side is one.

## Common mistakes and where it leads

- *Believing that excluded middle is declared false.* It is not assumed. Its negation is contradictory, as shown above, and particular instances are often provable: for two given integers, $m=n$ or $m\ne n$ is settled by computing.
- *Reading $w\nVdash A$ as $w\Vdash\lnot A$.* The first says that $A$ is not established yet, the second that it never will be.
- *Rejecting every proof that reaches a contradiction.* Only the passage from $\lnot\lnot A$ to $A$ is lost.

Reading proofs as functions leads to the *Curry–Howard correspondence* and to proof assistants. For the classical side, compare the [completeness theorem](completeness-theorem.md) for [first-order structures](first-order-structures.md).
