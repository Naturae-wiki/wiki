---
id: programming-languages/language-concepts/algebraic-data-types-and-pattern-matching
title: Algebraic data types and pattern matching
summary: Types built from choices and combinations, taken apart by cases the compiler can check.
prerequisites: [programming-languages/language-concepts/type-systems, algorithms-and-data-structures/foundations/recursion]
tags: [programming-languages, types, pattern-matching]
aliases: [tipi di dato algebrici, corrispondenza di pattern, tagged unions]
references:
  - title: "Open Logic Project: Propositions as types, introduction and proof terms"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/OpenLogic/blob/master/content/proof-theory/propositions-as-types/proof-terms.tex
    license: CC-BY-4.0
    note: Checked pairs with projections as product types, and injections with a two-branch case as sum types.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A payment is made by card, with a number and an expiry date, or by bank transfer, with an account code, or in cash, with nothing more to say. A record with a field for each possibility would admit nonsense, such as a cash payment with an expiry date, or a card payment without one. An algebraic data type describes such data directly, as a choice between alternatives, each carrying exactly its own fields. Pattern matching is the matching way to use it: one piece of code per alternative, in which that alternative's fields, and no others, are available.

## Sums and products

Two operations build new types from old ones. A product type $A \times B$ holds a value of $A$ and a value of $B$, as a pair or record does. A sum type $A + B$ holds a value of $A$ or a value of $B$, together with a tag that says which. The tag matters: in $\mathrm{Bool} + \mathrm{Bool}$, the value "left, true" differs from "right, true".

An algebraic data type is a sum of products with a name for each alternative. The names are called constructors. In the notation used below, a vertical bar separates the alternatives:

```text
type Option(A) = None | Some(A)
type Expr      = Num(Int) | Add(Expr, Expr) | Mul(Expr, Expr)
type List(A)   = Nil | Cons(A, List(A))
```

The last two are recursive: the type being defined appears among its own fields. We read them inductively, so that a value of `Expr` is whatever can be built from the constructors in finitely many steps. (Some lazy languages also admit infinite values.)

## Why "algebraic"

Write $|A|$ for the number of values of a finite type. A pair is chosen by two independent choices, and a tagged value by a choice of side and then of value on that side, so

$$
|A \times B| = |A| \cdot |B|, \qquad |A + B| = |A| + |B|.
$$

With $|\mathrm{Bool}| = 2$, the type $\mathrm{Bool} \times \mathrm{Bool}$ has $4$ values, and $\mathrm{Option}(\mathrm{Bool})$ has $1 + 2 = 3$: `None`, `Some(false)` and `Some(true)`. The constructor `None` counts as 1 because it has no fields and so can be built in one way.

Counting is a quick test of a design. Suppose a request is waiting, or has succeeded with a Boolean answer, or has failed with one of 3 error codes. A record with a flag `done`, an optional answer and an optional code has $2 \cdot 3 \cdot 4 = 24$ values. The sum `Waiting | Ok(Bool) | Failed(Code)` has $1 + 2 + 3 = 6$, one for each real situation. The other 18 values of the record are states that the program must hope never to see.

The recursive types obey equations of the same kind. If $L_n$ is the number of lists of Booleans of length at most $n$, then $L_0 = 1$ and $L_{n+1} = 1 + 2L_n$, because such a list is `Nil` or a Boolean followed by a shorter list. This gives $1, 3, 7, 15, \dots$, which agrees with $1 + 2 + 4 + 8 = 15$ for lengths 0 to 3.

## Taking values apart

A pattern has the form of a value with variables in some places. Matching `Add(l, r)` against a value checks the tag and, if it is `Add`, binds `l` and `r` to the two fields. The cases are usually tried from top to bottom, and the first that fits is chosen. In Python, classes can play the part of constructors:

```python
from dataclasses import dataclass

@dataclass
class Num:
    value: int

@dataclass
class Add:
    left: "Num | Add | Mul"
    right: "Num | Add | Mul"

@dataclass
class Mul:
    left: "Num | Add | Mul"
    right: "Num | Add | Mul"

def evaluate(e):
    match e:
        case Num(n):    return n
        case Add(l, r): return evaluate(l) + evaluate(r)
        case Mul(l, r): return evaluate(l) * evaluate(r)

print(evaluate(Mul(Add(Num(2), Num(3)), Num(4))))
```

```output
20
```

Follow the call by hand. The outermost constructor is `Mul`, with `l` bound to `Add(Num(2), Num(3))` and `r` to `Num(4)`. The first is an `Add` whose fields evaluate to 2 and 3, giving 5; the second gives 4; the product is 20.

The function has the same shape as the type, one case per constructor and one recursive call per recursive field. This is why it ends: each call receives a strictly smaller part of a finite value. The matching proof method is structural induction. To show a property of all expressions, show it for `Num(n)`, then for `Add(l, r)` and `Mul(l, r)` assuming it for `l` and `r`.

## Checking that no case is missing

Since the constructors of a type are listed in its definition, a compiler can compare them with the cases. A match is exhaustive if every value of the type fits at least one pattern, and a case is redundant if every value it accepts is caught by one or another of the cases before it.

With nested patterns the check works by splitting. Consider a function that merges two sorted lists, matching on the pair, with the cases `(Nil, ys)`, `(xs, Nil)` and `(Cons(x, r), Cons(y, s))`. Split the first component by its constructor. If it is `Nil`, the first case accepts anything. If it is a `Cons`, the first case is out, so split the second component: `Nil` is caught by the second case and `Cons` by the third. All branches end in a case, so the match is exhaustive. Without the second case, one branch would end with nothing, and the path to it is a counterexample that the compiler can print: `(Cons(_, _), Nil)`.

![Left: the expression (2 + 3) × 4 as a value of the type Expr, with the result of evaluate beside each constructor. Right: which case of the merge function handles each combination of constructors; deleting case 2 leaves the lower left square empty.](../../../figures/programming-languages/language-concepts/constructors-and-cases.svg)

The benefit appears when a program changes. Add a constructor `Neg(Expr)`, and an exhaustiveness checker points to each match that does not yet handle it. Languages differ in severity: a missing case is an error in Rust and by default a warning in OCaml. Python itself does not check at all. Without a matching case, `evaluate` would fall through and return `None`; external type checkers can do the comparison if the union type is declared in annotations.

The check is limited to the form of the data. A case may carry a guard, an extra Boolean condition such as `n > 0`. In general a compiler cannot decide whether a set of guards covers all possibilities, so guarded cases are normally not counted as covering anything.

## The trade-off with objects

The same expressions could be objects, with a method `evaluate` in each class. The two arrangements make different changes easy. With an algebraic type, a new operation such as printing is one new function, while a new constructor requires an edit to every existing match. With classes and [dynamic dispatch](polymorphism.md), a new kind of expression is one new class, while a new operation requires a method in every class. A closed, stable set of alternatives favours the first arrangement, and an open one the second.

## Common mistakes

A wildcard case `_` placed last makes a match exhaustive and thereby silences the checker: a constructor added later falls into it without any warning. Naming the constructors is safer when the alternatives need different treatment.

Order matters when patterns overlap. In the merge function the pair `(Nil, Nil)` fits both of the first two cases and is handled by the first; if a general case comes before a special one, the special one is never reached. A plain name in a pattern is a new variable that accepts anything, and is not compared with an existing variable of that name.

It is also easy to confuse a sum with an untagged union, as in C, where the bytes are shared but nothing records which alternative was stored. In the union the programmer must remember; in the sum the tag does.

## Connections

This page adds a way of defining types to the rules of [type systems](type-systems.md), and its functions are the [recursion](../../algorithms-and-data-structures/foundations/recursion.md) that the data prescribes. The right fold of [higher-order functions](higher-order-functions.md) is that recursion for lists. Compilers represent the syntax trees produced by [parsing](../compilers/parsing.md) in this way, sums with a failure alternative are used in [error handling](exceptions-and-error-handling.md), and the logical reading of products and sums as "and" and "or" is the subject of [propositions as types](propositions-as-types.md).
