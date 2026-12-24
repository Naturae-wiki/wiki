---
id: discrete-mathematics/logic-and-proof/predicate-logic
title: Predicate logic
summary: Logic with variables, predicates and the quantifiers for all and there exists, and how to negate and nest them.
prerequisites: [discrete-mathematics/logic-and-proof/propositional-logic]
tags: [logic, discrete-mathematics, quantifiers]
aliases: [logica dei predicati, logica del primo ordine, first-order logic]
references:
  - title: "Open Logic Text: satisfaction of a formula in a structure"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/first-order-logic/syntax-and-semantics/satisfaction.tex
    license: CC-BY-4.0
    note: Checked the truth conditions of the two quantifiers and the role of variable assignments.
  - title: "Open Logic Text: subsets"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/sets-functions-relations/sets/subsets.tex
    license: CC-BY-4.0
    note: Checked that a bounded universal unfolds to an implication and a bounded existential to a conjunction.
  - title: "Open Logic Text: the decision problem is unsolvable"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/turing-machines/undecidability/unsolvability-decision-problem.tex
    license: CC-BY-4.0
    note: Checked that no Turing machine decides whether a first-order sentence is valid, and that the proof uses the halting problem.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

"Every user has a password" and "there is a password that every user has" contain almost the same words, yet the first describes an ordinary system and the second a security disaster. The difference lies in the order of "every" and "there is". Predicate logic makes such statements precise. It keeps the connectives of [propositional logic](propositional-logic.md), and adds a way to talk about objects, their properties, and how many of them have a property: all, or at least one.

## Domains, predicates and quantifiers

Fix a **domain** $D$, a non-empty collection of objects that the variables range over, for instance the integers or the users of a system. A **predicate** is a statement with gaps to be filled by objects of the domain. $E(x)$ might mean "$x$ is even", and $L(x, y)$ might mean "$x < y$". A predicate alone has no truth value; once every gap holds an object, it becomes a proposition: over the integers $E(6)$ is true and $L(5, 2)$ is false.

The other way to fill a gap is a **quantifier**:

- $\forall x\, P(x)$, "for all $x$, $P(x)$", is true when $P(a)$ is true for every object $a$ of $D$;
- $\exists x\, P(x)$, "there exists $x$ such that $P(x)$", is true when $P(a)$ is true for at least one object $a$ of $D$.

On a finite domain $\{a_1, \dots, a_n\}$ the quantifiers are long connectives:

$$
\forall x\, P(x) \;\text{ says }\; P(a_1) \land \dots \land P(a_n), \qquad
\exists x\, P(x) \;\text{ says }\; P(a_1) \lor \dots \lor P(a_n).
$$

On an infinite domain no such finite formula is available, and that is where quantifiers add real power.

The domain is part of the meaning. $\exists x\, (x^2 = 2)$ is true over the real numbers and false over the rationals.

## Free and bound variables

In $\exists y\, (x < y)$ the variable $y$ is **bound** by the quantifier, while $x$ is **free**. A formula with a free variable is still a predicate: its truth depends on $x$. Over the domain $\{1, 2, 3, 4\}$, $\exists y\, (x < y)$ is true for $x = 1, 2, 3$ and false for $x = 4$. A formula without free variables is a **sentence**, and in a given domain, with given meanings for its predicates, it is true or false.

The name of a bound variable does not matter, as with a loop index in a program: $\exists y\, (x < y)$ and $\exists z\, (x < z)$ say the same thing. But $\exists x\, (x < x)$ does not, because the new name has captured the free $x$. Rename a bound variable only to a name that is not already in use in the formula.

## Restricting a quantifier

Often we want to speak of part of the domain. "Every prime greater than 2 is odd" and "some prime is even", over the integers, become

$$
\forall x\, \big( (x \text{ is prime} \land x > 2) \to x \text{ is odd} \big), \qquad
\exists x\, \big( x \text{ is prime} \land x \text{ is even} \big).
$$

The universal statement takes an implication and the existential one a conjunction. Swapping them produces formulas that mean something else. $\forall x\, (x \text{ is prime} \land \dots)$ claims that every integer is prime. $\exists x\, (x \text{ is prime} \to x \text{ is even})$ is true merely because of $x = 9$, which is not prime and so makes the implication true.

The abbreviations $\forall x \in A\; P(x)$ and $\exists x \in A\; P(x)$ stand for $\forall x\,(x \in A \to P(x))$ and $\exists x\,(x \in A \land P(x))$. If $A$ has no elements, the first is true, because the implication has a false left side for every $x$; one says it is **vacuously** true. The second is false.

## Negating quantifiers

To deny that all swans are white, exhibit one swan that is not white. To deny that some swan is green, check that every swan is not green. In symbols:

$$
\lnot \forall x\, P(x) \equiv \exists x\, \lnot P(x), \qquad
\lnot \exists x\, P(x) \equiv \forall x\, \lnot P(x).
$$

*Proof.* $\lnot \forall x\, P(x)$ is true exactly when it is not the case that $P(a)$ is true for every $a$ in $D$. That means that for some $a$ the statement $P(a)$ is false, so $\lnot P(a)$ is true, and this is the condition for $\exists x\, \lnot P(x)$. For the second law, apply the first to the predicate $\lnot P$: $\lnot \forall x\, \lnot P(x) \equiv \exists x\, \lnot\lnot P(x) \equiv \exists x\, P(x)$. Negating both ends gives $\forall x\, \lnot P(x) \equiv \lnot \exists x\, P(x)$. On a finite domain both laws reduce to De Morgan's laws for $\land$ and $\lor$.

For a statement with several quantifiers, push the negation inwards one quantifier at a time, turning each $\forall$ into $\exists$ and each $\exists$ into $\forall$, and finally negate what remains.

**Example.** A sequence of numbers $a_0, a_1, a_2, \dots$ is bounded above when $\exists M\, \forall n\, (a_n \le M)$. It is therefore not bounded above when

$$
\lnot \exists M\, \forall n\, (a_n \le M) \equiv \forall M\, \exists n\, (a_n > M):
$$

whatever bound is proposed, some term exceeds it. With $a_n = 3n$ and the proposal $M = 100$, the term $a_{34} = 102$ does.

With a restricted quantifier the restriction stays as it is. The negation of $\forall x \in A\; P(x)$ is $\exists x \in A\; \lnot P(x)$, because $\lnot(x \in A \to P(x))$ is equivalent to $x \in A \land \lnot P(x)$.

## The order of nested quantifiers

Read a nested statement as a game played from left to right. In $\forall x\, \exists y\, R(x, y)$ an opponent picks $x$, and you answer with a $y$ that may depend on $x$. In $\exists y\, \forall x\, R(x, y)$ you must commit to a single $y$ before the opponent picks $x$.

![Two relations on the domain 1 to 4, drawn as grids with x on the rows and y on the columns; a dot marks a true pair. In grid (a) every row has a dot but no column is full, so for all x there exists y holds and exists y for all x fails. In grid (b) column 3 is full, so both statements hold.](../../../figures/discrete-mathematics/logic-and-proof/quantifier-order-grids.svg)

In a grid with $x$ on the rows and $y$ on the columns, $\forall x\, \exists y\, R(x,y)$ says that each row contains a dot. $\exists y\, \forall x\, R(x, y)$ says that some column is full. The relation in panel (a) is "$y = x + 1$, or $x = 4$ and $y = 1$". Each $x$ has its own $y$: 2, 3, 4 and 1. No $y$ serves all four rows, so the first sentence is true and the second is false. The relation in panel (b) is "$y = 3$ or $x = y$", and $y = 3$ serves every row.

One direction always holds: if $\exists y\, \forall x\, R(x,y)$ is true, so is $\forall x\, \exists y\, R(x,y)$. Take a $y$, call it $b$, with $R(a, b)$ true for every $a$. Then, given any $a$, the answer $b$ works. Panel (a) shows that the converse can fail. Two adjacent quantifiers of the same kind can be exchanged freely, since $\forall x\, \forall y$ and $\forall y\, \forall x$ both speak of all pairs, and $\exists x\, \exists y$ and $\exists y\, \exists x$ both ask for one pair.

On a finite domain, sentences can be tested by brute force. In Python `all` and `any` play the roles of the two quantifiers:

```python
D = [1, 2, 3, 4]

def a(x, y): return y == x + 1 or (x == 4 and y == 1)
def b(x, y): return y == 3 or x == y

for R in (a, b):
    print(R.__name__,
          all(any(R(x, y) for y in D) for x in D),   # for all x there exists y
          any(all(R(x, y) for x in D) for y in D))   # there exists y for all x
```

```output
a True False
b True True
```

## Common mistakes

**Splitting a quantifier over the wrong connective.** $\forall x\,(P(x) \land Q(x))$ is equivalent to $\forall x\, P(x) \land \forall x\, Q(x)$, and $\exists$ splits over $\lor$ in the same way. The other two combinations fail. Every integer is even or odd, but it is false that every integer is even or that every integer is odd.

**Forgetting that variables may coincide.** $\forall x\, \forall y\, R(x, y)$ includes the pairs with $x = y$. If two different objects are intended, write $x \ne y$ explicitly.

**Negating "every" as "none".** The negation of "all tests pass" is "at least one test fails", not "no test passes".

**Trusting examples.** A hundred cases that satisfy $P$ do not prove $\forall x\, P(x)$ on a larger domain, while a single counterexample refutes it.

## Limits and connections

On an infinite domain a universal sentence cannot be verified by trying every object, so a proof is needed; the page [methods of proof](methods-of-proof.md) shows how the shape of the quantifiers suggests the shape of the argument. A stronger limit also holds: no algorithm can decide, for every sentence of predicate logic, whether it is true in all domains under all readings of its predicates. This contrasts with propositional logic, where truth tables settle the matter, and is proved with the ideas of the later page on the halting problem.

Quantifiers also sit inside the definitions of the next page, [sets, relations and functions](sets-relations-and-functions.md): "injective" and "surjective" are nested quantified sentences, and exchanging the "for all" and the "there exists" of "surjective" changes the concept.
