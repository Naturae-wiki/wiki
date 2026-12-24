---
id: mathematical-logic/model-theory/natural-deduction
title: "Natural deduction"
summary: "A formal system of proof with rules to introduce and eliminate each connective and quantifier."
prerequisites: [mathematical-logic/model-theory/first-order-structures]
tags: [logic, proof-theory]
aliases: [deduzione naturale, calcolo della deduzione naturale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Open Logic Text: Natural deduction"
    author: "Open Logic Project"
    url: "https://github.com/OpenLogicProject/OpenLogic"
    license: "CC-BY-4.0"
    note: "content/first-order-logic/natural-deduction: propositional-rules, quantifier-rules, identity, soundness. Checked every rule, the eigenvariable condition, soundness."
---

When mathematicians prove "if $A$ then $B$", they say "suppose $A$", argue until they reach $B$, and then stop supposing $A$. When they prove something for all $x$, they say "let $a$ be arbitrary", and are careful to use nothing special about $a$. Natural deduction turns these habits into a small list of exact rules. Each logical symbol gets a rule that says how to *prove* a sentence with that symbol, called its introduction rule, and one that says how to *use* it, called its elimination rule. Checking such a proof requires no insight: one compares each step with the list.

## Assumptions and derivations

Fix a first-order language, as in [first-order structures](first-order-structures.md). Besides its own symbols, we allow derivations to use an unlimited supply of extra constants $a,b,\dots$, called **parameters**, which stand for arbitrary objects.

A **derivation** is a finite tree of sentences. Its leaves are *assumptions*, or equalities $t=t$ as explained below; every other sentence follows from the ones directly above it by a rule. Some rules **discharge** assumptions: from that step on, the conclusion no longer depends on them. We write discharged assumptions in square brackets. If $\Gamma$ is a set of sentences, $\Gamma\vdash A$ means that there is a derivation ending in $A$ whose undischarged assumptions all lie in $\Gamma$. Even if $\Gamma$ is infinite, one derivation uses finitely many of its members. The symbol $\bot$ is a sentence that is false in every structure, and $\Gamma$ is **inconsistent** if $\Gamma\vdash\bot$.

## The rules for connectives

For "and" and "implies" the rules are

$$
\frac{A\qquad B}{A\land B}\qquad
\frac{A\land B}{A}\qquad
\frac{A\land B}{B}\qquad
\frac{\begin{matrix}[A]\\ \vdots\\ B\end{matrix}}{A\to B}\qquad
\frac{A\to B\qquad A}{B}
$$

The fourth is the introduction of $\to$: given a derivation of $B$ that may use $A$, conclude $A\to B$ and discharge $A$. The fifth, its elimination, is *modus ponens*. For "or", elimination is proof by cases:

$$
\frac{A}{A\lor B}\qquad
\frac{B}{A\lor B}\qquad
\frac{A\lor B\qquad \begin{matrix}[A]\\ \vdots\\ C\end{matrix}\qquad \begin{matrix}[B]\\ \vdots\\ C\end{matrix}}{C}
$$

For negation and $\bot$ we have

$$
\frac{\begin{matrix}[A]\\ \vdots\\ \bot\end{matrix}}{\neg A}\qquad
\frac{\neg A\qquad A}{\bot}\qquad
\frac{\bot}{A}\qquad
\frac{\begin{matrix}[\neg A]\\ \vdots\\ \bot\end{matrix}}{A}
$$

The first and the last look alike but differ. The first proves a negation by refuting $A$. The last is proof by contradiction, abbreviated RAA (*reductio ad absurdum*): it proves $A$ itself by refuting $\neg A$. Removing RAA gives *intuitionistic logic*, in which $A\lor\neg A$ is not derivable in general.

## The rules for quantifiers and equality

Here $t$ is any term without variables, and $a$ is a parameter:

$$
\frac{A(a)}{\forall x\,A(x)}\qquad
\frac{\forall x\,A(x)}{A(t)}\qquad
\frac{A(t)}{\exists x\,A(x)}\qquad
\frac{\exists x\,A(x)\qquad\begin{matrix}[A(a)]\\ \vdots\\ C\end{matrix}}{C}
$$

The first and the fourth carry the **eigenvariable condition**, which makes "let $a$ be arbitrary" precise. In the introduction of $\forall$, the parameter $a$ must not occur in $\forall x\,A(x)$ nor in any assumption still undischarged above $A(a)$. In the elimination of $\exists$, it must not occur in $\exists x\,A(x)$, in $C$, or in any undischarged assumption of the derivation of $C$ other than $A(a)$.

Equality has two rules: $t=t$ may be written at any point, with no assumption; and from $t_1=t_2$ and $A(t_1)$ one obtains $A(t_2)$, and the same with $t_1$ and $t_2$ exchanged.

## Worked derivations

**Contraposition:** $A\to B\vdash\neg B\to\neg A$. Assume $\neg B$ and $A$. From $A\to B$ and $A$ we get $B$; with $\neg B$ this gives $\bot$. Discharge $A$ to get $\neg A$, then discharge $\neg B$ to get $\neg B\to\neg A$. The figure shows the tree.

![The derivation of contraposition as a tree. Assumption 1 is discharged by the introduction of $\neg$ and assumption 2 by the introduction of $\to$; the premise $A\to B$ stays open.](../../../figures/mathematical-logic/model-theory/contraposition-derivation-tree.svg)

**Exchanging quantifiers:** $\exists x\forall y\,R(x,y)\vdash\forall y\exists x\,R(x,y)$. Written as a list, with the justification of each line:

1. $\exists x\forall y\,R(x,y)$, premise.
2. $\forall y\,R(a,y)$, assumption, with $a$ a new parameter.
3. $R(a,b)$, elimination of $\forall$ from 2, with $b$ another new parameter.
4. $\exists x\,R(x,b)$, introduction of $\exists$ from 3.
5. $\exists x\,R(x,b)$, elimination of $\exists$ from 1 and the derivation 2–4, discharging 2. This is allowed: $a$ occurs neither in line 1 nor in $\exists x\,R(x,b)$.
6. $\forall y\exists x\,R(x,y)$, introduction of $\forall$ from 5. This is allowed: the assumption still open is line 1, and neither it nor line 6 contains $b$.

Try the converse and the condition stops you. From $\forall y\exists x\,R(x,y)$ we get $\exists x\,R(x,b)$ and may assume $R(a,b)$. To reach $\forall y\,R(a,y)$ we would have to generalise on $b$ while the assumption $R(a,b)$, which contains $b$, is open. That is forbidden: $a$ was chosen depending on $b$.

## Soundness: derivable sentences follow

**Theorem (soundness).** If $\Gamma\vdash A$, then every structure that satisfies $\Gamma$ satisfies $A$; in symbols, $\Gamma\models A$.

*Proof.* Structures here also give a value to the parameters, chosen arbitrarily; this does not affect sentences without parameters. We use induction on the number of steps. With no steps, $A$ is an assumption, so $A\in\Gamma$, and there is nothing more to show. Otherwise look at the last rule and suppose the claim holds for all shorter derivations, whatever their assumptions and in every structure. Let $M\models\Gamma$.

*Introduction of $\to$.* There is a shorter derivation of $B$ from $\Gamma\cup\{A\}$. If $M\models A$, then $M\models\Gamma\cup\{A\}$, so $M\models B$. If $M\not\models A$, the implication holds by its truth table. In both cases $M\models A\to B$.

*RAA.* There is a derivation of $\bot$ from $\Gamma\cup\{\neg A\}$. If $M\models\neg A$, then $M\models\bot$, which is impossible. So $M\models A$. The introduction of $\neg$ is treated in the same way.

*Introduction of $\forall$.* Above we have $A(a)$, derived from a set $\Gamma_0\subseteq\Gamma$ of sentences not containing $a$. Take any $m$ in the domain and let $M'$ be $M$ with the value of $a$ changed to $m$. Since $a$ is absent from $\Gamma_0$, still $M'\models\Gamma_0$, so $M'\models A(a)$. As $a$ does not occur in $\forall x\,A(x)$, this says that $m$ satisfies $A(x)$ in $M$. Since $m$ was any element, $M\models\forall x\,A(x)$.

*Elimination of $\exists$.* Here $M\models\exists x\,A(x)$, so some $m$ satisfies $A(x)$. Change the value of $a$, which does not occur in $A(x)$, to $m$: the resulting $M'$ satisfies $A(a)$ and the other open assumptions, which do not contain $a$. Hence $M'\models C$, and $M\models C$ because $C$ does not contain $a$.

*The other rules* have conclusions that hold in $M$ directly by the truth conditions. In a proof by cases, for example, $M$ satisfies $A$ or $B$, and the corresponding derivation gives $C$; from $t_1=t_2$ the two terms have one value, so $A(t_1)$ and $A(t_2)$ agree; and $t=t$, which needs no premise, is true in every structure. $\square$

Soundness turns counterexamples into proofs of *underivability*. On the domain $\{0,1\}$ let $R$ be equality. Then $\forall y\exists x\,R(x,y)$ is true (take $x=y$), while $\exists x\forall y\,R(x,y)$ is false: $x=0$ fails at $y=1$ and $x=1$ fails at $y=0$. So the converse examined above has no derivation at all, however clever.

## Common mistakes and what comes next

- **Forgetting an open assumption.** Reaching $B$ under the assumption $A$ proves $A\to B$, not $B$.
- **Generalising a chosen object.** From $\exists x\,A(x)$ one may name a witness $a$, but $\forall x\,A(x)$ does not follow; the eigenvariable condition blocks precisely this step.
- **Confusing $\vdash$ with $\to$ or $\models$.** The first says that a derivation exists, the second is a symbol inside sentences, the third speaks about structures.

These rules formalise the usual [methods of proof](../../discrete-mathematics/logic-and-proof/methods-of-proof.md). Soundness says that they prove nothing wrong; that they miss nothing is [Gödel's completeness theorem](completeness-theorem.md). Since derivations are finite, the two together yield the [compactness theorem](compactness-theorem.md).
