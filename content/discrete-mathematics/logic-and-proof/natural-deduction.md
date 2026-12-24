---
id: discrete-mathematics/logic-and-proof/natural-deduction
title: Natural deduction
summary: Proofs as trees built with introduction and elimination rules for each connective and quantifier.
prerequisites: [discrete-mathematics/logic-and-proof/predicate-logic, discrete-mathematics/graph-theory/trees]
tags: [logic, proof-theory, formal-systems]
aliases: [deduzione naturale, calcolo della deduzione naturale]
references:
  - title: "Open Logic Text: Natural deduction, propositional rules"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/first-order-logic/natural-deduction/propositional-rules.tex
    license: CC-BY-4.0
    note: Checked the introduction and elimination rules for each connective, the two rules for falsity and optional discharge.
  - title: "Open Logic Text: Natural deduction, quantifier rules"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/first-order-logic/natural-deduction/quantifier-rules.tex
    license: CC-BY-4.0
    note: Checked the quantifier rules and their eigenvariable conditions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A mathematician who wants to prove "if $A$ then $B$" writes "suppose $A$", argues until $B$ appears, and then stops supposing. Natural deduction turns this habit into a formal system. Each connective gets two kinds of rule: an introduction rule, which says how to prove a statement of that form, and an elimination rule, which says how to use one. A proof is a [tree](../graph-theory/trees.md) with the conclusion at the root, assumptions at the leaves, and one rule at each step between them.

The system never mentions truth values. Whether a tree is a correct proof can be checked by looking at the shapes of the formulas alone, so a machine can do it.

## Rules for the connectives

Write $\bot$ for a statement that is false, "contradiction". A formula in square brackets is an assumption that the rule may discharge: above the line it was supposed, below the line the conclusion no longer depends on it. A column of dots stands for a whole subproof.

For conjunction and implication the rules are

$$
\frac{A \quad B}{A \land B}\,{\land}I \qquad
\frac{A \land B}{A}\,{\land}E \qquad
\frac{A \land B}{B}\,{\land}E \qquad
\frac{\begin{matrix}[A]\\ \vdots\\ B\end{matrix}}{A \to B}\,{\to}I \qquad
\frac{A \to B \quad A}{B}\,{\to}E
$$

The last rule is the old modus ponens. For disjunction, either side is enough to prove it, and using it means arguing by cases:

$$
\frac{A}{A \lor B}\,{\lor}I \qquad
\frac{B}{A \lor B}\,{\lor}I \qquad
\frac{\begin{matrix}{}\\ {}\\ A \lor B\end{matrix} \quad \begin{matrix}[A]\\ \vdots\\ C\end{matrix} \quad \begin{matrix}[B]\\ \vdots\\ C\end{matrix}}{C}\,{\lor}E
$$

Negation behaves like an implication into $\bot$, and two more rules concern $\bot$ itself:

$$
\frac{\begin{matrix}[A]\\ \vdots\\ \bot\end{matrix}}{\lnot A}\,{\lnot}I \qquad
\frac{\lnot A \quad A}{\bot}\,{\lnot}E \qquad
\frac{\bot}{A}\,{\bot}E \qquad
\frac{\begin{matrix}[\lnot A]\\ \vdots\\ \bot\end{matrix}}{A}\,\text{RAA}
$$

RAA stands for *reductio ad absurdum*. It gives classical logic. Leaving it out gives intuitionistic logic, in which $A \lor \lnot A$ is not provable in general. The rules ${\lnot}I$ and RAA look alike but differ: the first proves a negation, the second removes one.

We write $\Gamma \vdash A$ if there is a proof tree with conclusion $A$ whose undischarged assumptions all belong to the set $\Gamma$. If $\Gamma$ is empty, $A$ is a theorem.

## Worked example: two premises into one

We prove $p \to (q \to r) \vdash (p \land q) \to r$. Reading from the goal upwards, the conclusion is an implication, so the last step should be ${\to}I$: suppose $p \land q$ and aim at $r$. The premise yields $r$ if we can supply first $p$ and then $q$, and both come from the supposition by ${\land}E$. Written from the leaves down:

1. From $[p \land q]$ get $p$ by ${\land}E$.
2. From the premise $p \to (q \to r)$ and $p$ get $q \to r$ by ${\to}E$.
3. From $[p \land q]$, used a second time, get $q$ by ${\land}E$.
4. From $q \to r$ and $q$ get $r$ by ${\to}E$.
5. Discharge both copies of $p \land q$ and conclude $(p \land q) \to r$ by ${\to}I$.

![Proof tree of (p and q) → r from the premise p → (q → r). The leaves are at the top and the conclusion at the bottom. The two dashed boxes are the same supposition, used twice and discharged together by the last step; the thick box is the premise, the one assumption left open.](../../../figures/discrete-mathematics/logic-and-proof/deduction-tree.svg)

The tree has three leaves. Two of them are discharged at the root, so the conclusion rests on the premise alone, which is what the statement claims. A truth table for the same entailment would need 8 rows; the tree also shows why it holds.

## Rules for the quantifiers

Let $A(t)$ be the formula $A(x)$ with a term $t$ put in place of the free occurrences of $x$, where no variable of $t$ becomes bound by the substitution. Let $a$ be a name, used as an arbitrary object.

$$
\frac{A(a)}{\forall x\,A(x)}\,{\forall}I \qquad
\frac{\forall x\,A(x)}{A(t)}\,{\forall}E \qquad
\frac{A(t)}{\exists x\,A(x)}\,{\exists}I \qquad
\frac{\begin{matrix}{}\\ {}\\ \exists x\,A(x)\end{matrix} \quad \begin{matrix}[A(a)]\\ \vdots\\ C\end{matrix}}{C}\,{\exists}E
$$

Two of the rules carry a condition that $a$ is really arbitrary. In ${\forall}I$, $a$ must not occur in any undischarged assumption on which $A(a)$ depends, nor in the conclusion $\forall x\,A(x)$. In ${\exists}E$, $a$ must not occur in $\exists x\,A(x)$, in $C$, or in any undischarged assumption of the subproof other than $A(a)$. Without the first condition we could suppose $A(a)$, conclude $\forall x\,A(x)$ at once, and so prove that if one object has a property then all do.

**Example.** The [order of quantifiers](predicate-logic.md) may be exchanged in one direction: $\exists x\,\forall y\,R(x,y) \vdash \forall y\,\exists x\,R(x,y)$. Suppose $\forall y\,R(a,y)$ for a fresh name $a$. By ${\forall}E$ we get $R(a,b)$ with $b$ another fresh name, and by ${\exists}I$ we get $\exists x\,R(x,b)$. This formula does not contain $a$, so ${\exists}E$ applied to the premise discharges the supposition. Now $b$ occurs in no open assumption, and ${\forall}I$ gives $\forall y\,\exists x\,R(x,y)$.

The converse fails, and it helps to see where an attempted proof breaks. From $\forall y\,\exists x\,R(x,y)$ we get $\exists x\,R(x,b)$ and suppose $R(a,b)$. We would like to generalise over $b$, but $b$ occurs in the open assumption $R(a,b)$. The condition blocks exactly the step that would treat an $x$ chosen for one $y$ as good for every $y$.

## Why the rules can be trusted

The system is sound: if $\Gamma \vdash A$, then $A$ is true in every interpretation that makes all of $\Gamma$ true. The proof is by [induction](mathematical-induction.md) on the size of the tree. A single leaf $A$ is its own open assumption, so the claim is immediate. For a larger tree, look at the last rule and assume the claim for the subtrees above it.

Take ${\to}I$, with conclusion $A \to B$ and open assumptions in $\Gamma$. The subtree proves $B$ from $\Gamma$ and possibly $A$. Consider an interpretation in which $\Gamma$ is true. If $A$ is false there, $A \to B$ is true. If $A$ is true there, all assumptions of the subtree are true, so $B$ is true by the induction hypothesis, and again $A \to B$ is true. The other rules are treated in the same way; the conditions on names are what make the cases of ${\forall}I$ and ${\exists}E$ work.

As a consequence $\bot$ is not a theorem, since it is false in every interpretation. The converse of soundness is Gödel's completeness theorem: for the classical rules of first-order logic, whatever follows semantically from $\Gamma$ also has a proof tree. Finding it is another matter. For predicate logic no algorithm decides, for every formula, whether a proof exists.

## Common mistakes

Discharging an assumption is allowed only by a rule that says so, and only above that rule. An assumption used in another branch stays open. On the other hand, a rule may discharge several copies, as in the example, or none: from $q$ one may infer $p \to q$ by ${\to}I$ without ever having used $p$.

Eliminating a disjunction does not mean choosing a side. From $A \lor B$ alone neither $A$ nor $B$ follows in general; the conclusion $C$ must be reached in both cases.

## Where this leads

The rules are the skeleton of the [methods of proof](methods-of-proof.md) used in ordinary mathematics: direct proof is ${\to}I$, proof by cases is ${\lor}E$, contradiction is RAA. In computer science the intuitionistic rules turn out to be typing rules. A proof of $A \to B$ corresponds to a function from $A$ to $B$, and discharging an assumption corresponds to binding a parameter. That correspondence, treated in the page on propositions as types, is the basis of several proof assistants.
