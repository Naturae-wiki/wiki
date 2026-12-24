---
id: discrete-mathematics/logic-and-proof/propositional-logic
title: Propositional logic
summary: Statements combined with and, or, not and implies, their truth tables, tautologies and logical equivalence.
prerequisites: []
tags: [logic, discrete-mathematics, truth-tables]
aliases: [logica proposizionale, calcolo proposizionale, propositional calculus]
references:
  - title: "Open Logic Text: valuations and satisfaction (propositional logic)"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/propositional-logic/syntax-and-semantics/valuations-sat.tex
    license: CC-BY-4.0
    note: Checked the definition of a valuation and the truth tables of the five connectives.
  - title: "Open Logic Text: semantic notions (propositional logic)"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/propositional-logic/syntax-and-semantics/semantic-notions.tex
    license: CC-BY-4.0
    note: Checked tautology, satisfiability, entailment, and that entailment means the premises with the negated conclusion are unsatisfiable.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

"If the disk is full, the backup fails. The backup did not fail. So the disk is not full." You can accept this argument without knowing anything about disks, because its correctness depends on how the sentences are joined and not on what they say. Propositional logic studies that layer of reasoning. It treats each basic statement as a sealed box that is either true or false, and asks how the truth of a compound statement follows from the truth of its boxes.

## Formulas and connectives

A **proposition** is a statement that is either true or false, such as "7 is prime" or "7 is even". A question or a command is not one, and neither is "$x > 3$" until $x$ has a value. We name propositions with letters $p, q, r, \dots$, called **propositional variables**.

**Formulas** are built by rules: every variable is a formula, and if $A$ and $B$ are formulas, so are

- $\lnot A$ (negation, "not $A$"),
- $(A \land B)$ (conjunction, "$A$ and $B$"),
- $(A \lor B)$ (disjunction, "$A$ or $B$"),
- $(A \to B)$ (implication, "if $A$ then $B$"),
- $(A \leftrightarrow B)$ (biconditional, "$A$ if and only if $B$").

Outer brackets are usually dropped, and $\lnot$ applies to the shortest formula after it, so $\lnot p \lor q$ means $(\lnot p) \lor q$.

A **valuation** assigns to each variable one of the two truth values, T (true) or F (false). The value of a compound formula is then computed from the inside out with this table:

| $A$ | $B$ | $\lnot A$ | $A \land B$ | $A \lor B$ | $A \to B$ | $A \leftrightarrow B$ |
|---|---|---|---|---|---|---|
| T | T | F | T | T | T | T |
| T | F | F | F | T | F | F |
| F | T | T | F | T | T | F |
| F | F | T | F | F | T | T |

Two columns deserve a comment. The disjunction is inclusive: it is true also when both parts are. The implication is false in one row only, where $A$ is true and $B$ is false. Think of $A \to B$ as a promise that says what happens if $A$ occurs. The promise is broken when $A$ occurs and $B$ does not; if $A$ does not occur, nothing has been broken, and the formula counts as true. The connective claims no causal link between $A$ and $B$.

## Tautologies, equivalence and entailment

A formula with $n$ variables has $2^n$ valuations, because each variable is set independently to one of two values. Listing the value of the formula for all of them gives its **truth table**, and the table sorts formulas into classes. A formula is a **tautology** if it is true in every row, such as $p \lor \lnot p$. It is **satisfiable** if it is true in at least one row, and **unsatisfiable** (a contradiction) if it is true in none, such as $p \land \lnot p$. It follows directly that $A$ is a tautology exactly when $\lnot A$ is unsatisfiable.

Two formulas are **logically equivalent**, written $A \equiv B$, if they have the same value under every valuation. That is the same as saying that $A \leftrightarrow B$ is a tautology. Note that $\equiv$ is a statement about formulas, while $\leftrightarrow$ is a connective inside them.

Premises $A_1, \dots, A_k$ **entail** a conclusion $B$, written $A_1, \dots, A_k \models B$, if $B$ is true under every valuation that makes all the premises true. This is the precise meaning of a valid argument.

## The equivalences used most

Each line can be verified with a table of four or eight rows.

$$
\begin{aligned}
A \to B &\equiv \lnot A \lor B \\
A \to B &\equiv \lnot B \to \lnot A && \text{(contrapositive)} \\
\lnot(A \land B) &\equiv \lnot A \lor \lnot B && \text{(De Morgan)} \\
\lnot(A \lor B) &\equiv \lnot A \land \lnot B && \text{(De Morgan)} \\
A \land (B \lor C) &\equiv (A \land B) \lor (A \land C) && \text{(distributivity)}
\end{aligned}
$$

An equivalence may also be derived from others, because replacing a part of a formula by an equivalent part leaves every value unchanged. The contrapositive comes from the first line used twice, together with the double negation $\lnot\lnot B \equiv B$ and the symmetry of $\lor$:

$$
\lnot B \to \lnot A \;\equiv\; \lnot\lnot B \lor \lnot A \;\equiv\; B \lor \lnot A \;\equiv\; \lnot A \lor B \;\equiv\; A \to B .
$$

The same tools give the negation of an implication, which people often get wrong:

$$
\lnot(A \to B) \equiv \lnot(\lnot A \lor B) \equiv A \land \lnot B .
$$

To refute "if it rains, the match is cancelled" you must point to a day when it rained and the match went on. The negation is a conjunction and not another implication.

## Worked example: checking an argument

A server log supports two facts. Either the cache is on or the query is slow; and if the cache is on, memory use is high. Does it follow that the query is slow or memory use is high?

Let $p$ be "the cache is on", $q$ "the query is slow" and $r$ "memory use is high". The premises are $p \lor q$ and $p \to r$, and the claimed conclusion is $q \lor r$. With three variables there are $2^3 = 8$ rows.

![Truth table with eight rows for the premises p or q, p implies r, and the conclusion q or r. The four shaded rows, marked with a tick, are those where both premises are true; the conclusion is true in each of them, so the argument is valid.](../../../figures/discrete-mathematics/logic-and-proof/truth-table-entailment.svg)

Both premises are true in four rows: TTT, TFT, FTT and FTF, writing the values in the order $p, q, r$. The conclusion is true in all four, so $p \lor q,\; p \to r \models q \lor r$. The other four rows do not matter. In TTF, for example, the conclusion is true and a premise is false, while in FFF the conclusion is false; neither has any bearing on validity.

The table can be cross-checked by reasoning. If $p$ is true, the second premise makes $r$ true. If $p$ is false, the first premise makes $q$ true. In both cases $q \lor r$ holds. This pattern, written with $\lnot p \lor r$ in place of $p \to r$, is called resolution, and it is the basic step of many automatic theorem provers.

Now drop the premise $p \lor q$. The row FFF makes $p \to r$ true and $q \lor r$ false, so $p \to r$ alone does not entail the conclusion. One such row is a complete disproof, and it is called a countermodel.

## Entailment as unsatisfiability

The definition of entailment can be restated in a form that computers use. The premises entail $B$ exactly when no valuation makes all of $A_1, \dots, A_k$ true and $B$ false, that is, when

$$
A_1 \land \dots \land A_k \land \lnot B
$$

is unsatisfiable. In the example, $(p \lor q) \land (p \to r) \land \lnot(q \lor r)$ must be unsatisfiable. Indeed the last part forces $q$ and $r$ false, then $p \to r$ forces $p$ false, and $p \lor q$ fails.

Truth tables decide every such question in a finite number of steps, but the number of rows doubles with each variable: 10 variables need $2^{10} = 1024$ rows, 30 need more than a billion. Whether satisfiability can always be tested in a time that grows only polynomially with the size of the formula is an open question, equivalent to the P versus NP problem.

## Every truth table has a formula

Are the five connectives enough to express any truth table? Yes, and $\lnot, \land, \lor$ suffice. Given a table on $p_1, \dots, p_n$ with at least one T, write for each row marked T the conjunction that describes it, taking $p_i$ if the row sets it to T and $\lnot p_i$ otherwise. That conjunction is true in its own row and in no other. The disjunction of these conjunctions is therefore true in exactly the marked rows. If no row is marked, $p_1 \land \lnot p_1$ does the job.

As a check, exclusive or is true in the rows TF and FT, so the recipe gives $(p \land \lnot q) \lor (\lnot p \land q)$. This form, a disjunction of conjunctions, is called disjunctive normal form, and it is one way to turn a specification of inputs and outputs into a digital circuit.

## Common mistakes

**Confusing an implication with its converse.** $A \to B$ and $B \to A$ differ in the rows TF and FT. "If a number is divisible by 4 it is even" is true for every integer, and its converse fails for 6. An implication is equivalent to its contrapositive, not to its converse.

**Negating a conjunction part by part.** The negation of "the file exists and is readable" is "the file does not exist or is not readable". Negation turns $\land$ into $\lor$, and the other way round.

**Reading "only if" backwards.** "$A$ only if $B$" means $A \to B$: whenever $A$ holds, $B$ must hold too. "$A$ if $B$" means $B \to A$.

**Mixing validity and truth.** A valid argument may have false premises and a false conclusion. Validity says only that true premises would guarantee a true conclusion.

## Where this leads

Propositional logic cannot look inside its boxes. From "every prime above 2 is odd" and "7 is a prime above 2" it cannot derive "7 is odd", because these are three unrelated letters to it. The page [predicate logic](predicate-logic.md) opens the boxes with variables and quantifiers. The contrapositive and the negation of an implication come back as proof strategies in [methods of proof](methods-of-proof.md), and the correspondence between connectives and set operations is used in [sets, relations and functions](sets-relations-and-functions.md).
