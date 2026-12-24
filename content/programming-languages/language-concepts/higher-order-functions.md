---
id: programming-languages/language-concepts/higher-order-functions
title: Higher-order functions
summary: Functions that take or return functions, such as map, filter and fold, and why the direction of a fold sometimes matters.
prerequisites: [programming-languages/language-concepts/scope-and-binding]
tags: [programming-languages, functional-programming, abstraction]
aliases: [funzioni di ordine superiore, funzioni di ordine più alto]
references:
  - title: "Structure and Interpretation of Computer Programs, sections 1.3 and 2.2.3"
    author: Abelson, Sussman, Sussman
    url: https://github.com/sarabander/sicp/blob/master/html/2_002e2.xhtml
    license: CC-BY-SA-4.0
    note: Checked the definitions of the right fold (accumulate) and the left fold, and that some operators give different results.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Summing a list, multiplying its elements and finding its longest word are three loops with one shape: start from some value, visit the elements, combine each with what you have so far. If functions can be passed as arguments, the shape can be written once and the combining step handed in. A higher-order function is a function that takes a function as an argument, returns one as its result, or both. It lets a program give a name to a pattern of computation, in the way that an ordinary function gives a name to a computation on particular values.

## Functions as values

For this to work, the language must treat functions as values: they can be stored in a variable, placed in a list, passed and returned. Such functions are called first-class. In terms of types, if $A \to B$ is the type of functions from $A$ to $B$, a higher-order function has an arrow inside its argument or its result. Composition has both:

$$
\mathrm{compose} : (B \to C) \times (A \to B) \to (A \to C), \qquad \mathrm{compose}(f, g)(x) = f(g(x))
$$

The returned function needs $f$ and $g$ after `compose` has finished. It is therefore a closure, code together with the environment in which it was defined, as described in [scope and binding](scope-and-binding.md). Under lexical scope the names `f` and `g` in the inner function refer to the variables of the call that created it, whatever those names mean where the result is later used.

```python
def compose(f, g):
    return lambda x: f(g(x))

double = lambda x: 2 * x
succ = lambda x: x + 1
print(compose(double, succ)(5), compose(succ, double)(5))
```

```output
12 11
```

The two answers differ because composition is not commutative: the first doubles $5 + 1$, the second adds one to $2 \cdot 5$.

A function of two arguments can also be turned into one that takes the first and returns a function awaiting the second: $f(x, y)$ becomes $g(x)(y)$. This is currying. It makes partial application, fixing some arguments now and supplying the rest later, an ordinary call: with `add = lambda x: lambda y: x + y`, the value `add(1)` is the successor function.

## Map, filter and fold

Three higher-order functions cover many loops over a list. Map applies $f$ to each element and keeps the length: $\mathrm{map}(f, [x_1, \dots, x_n]) = [f(x_1), \dots, f(x_n)]$. Filter keeps, in their original order, the elements for which a predicate is true. Fold reduces a list to one value with a binary operation $\oplus$ and a starting value $z$. There are two natural directions:

$$
\begin{aligned}
\mathrm{foldr}(\oplus, z, [x_1, \dots, x_n]) &= x_1 \oplus (x_2 \oplus (\cdots (x_n \oplus z))) \\
\mathrm{foldl}(\oplus, z, [x_1, \dots, x_n]) &= ((z \oplus x_1) \oplus x_2) \cdots \oplus x_n
\end{aligned}
$$

Both return $z$ on the empty list. The right fold follows the recursive structure of a list, an element followed by a shorter list, while the left fold is a loop with an accumulator.

```python
def foldr(op, z, xs):
    return z if not xs else op(xs[0], foldr(op, z, xs[1:]))

def foldl(op, z, xs):
    acc = z
    for x in xs:
        acc = op(acc, x)
    return acc

sub = lambda a, b: a - b
print(foldr(sub, 0, [1, 2, 3]), foldl(sub, 0, [1, 2, 3]))
```

```output
2 -6
```

By hand, the right fold is $1 - (2 - (3 - 0)) = 1 - (2 - 3) = 1 - (-1) = 2$, and the left fold is $((0 - 1) - 2) - 3 = -6$.

![Folding the list 1, 2, 3 with subtraction and starting value 0. The right fold on the left of the figure nests towards the end of the list and gives 2; the left fold nests towards the start and gives −6. Each inner node shows the value computed there.](../../../figures/programming-languages/language-concepts/two-folds.svg)

Fold is the most general of the three. Mapping $f$ is a right fold whose operation puts $f(x)$ in front of the list built so far, starting from the empty list. Filtering is a right fold whose operation puts $x$ in front only if the predicate holds.

## When the two folds agree

Suppose $\oplus$ is associative, so $(a \oplus b) \oplus c = a \oplus (b \oplus c)$, and $z$ is an identity for it, so $z \oplus a = a \oplus z = a$. Then the two folds are equal on every finite list. To see why, prove a slightly stronger statement by induction on the list $xs$: for every $a$,

$$
a \oplus \mathrm{foldr}(\oplus, z, xs) = \mathrm{foldl}(\oplus, a, xs).
$$

For the empty list the left side is $a \oplus z = a$, and so is the right. For a list with first element $x$ and remainder $r$, the definition of the right fold and associativity give

$$
a \oplus (x \oplus \mathrm{foldr}(\oplus, z, r)) = (a \oplus x) \oplus \mathrm{foldr}(\oplus, z, r) = \mathrm{foldl}(\oplus, a \oplus x, r),
$$

where the last step is the induction hypothesis with $a \oplus x$ in place of $a$. The right side is $\mathrm{foldl}(\oplus, a, xs)$, because the loop's first step replaces $a$ by $a \oplus x$. Setting $a = z$ gives the claim, since $z$ is a left identity.

Subtraction fails the condition: $(1 - 2) - 3 = -4$ but $1 - (2 - 3) = 2$. Addition of integers with 0 satisfies it, as does joining strings with the empty string, although joining is not commutative. Floating-point addition is not exactly associative, so its two folds may differ in the last digits.

Associativity has a practical use. When $z$ is an identity, it allows a long list to be cut into consecutive blocks, each block folded separately from $z$, perhaps on different machines, and the partial results combined in order.

## Laws that justify rewriting

Because map has a precise meaning, programs that use it can be transformed by equations. The best known is fusion:

$$
\mathrm{map}(f, \mathrm{map}(g, xs)) = \mathrm{map}(\mathrm{compose}(f, g), xs).
$$

Element $i$ of either side is $f(g(x_i))$, so the lists are equal. The right side makes one pass and builds no intermediate list. The law assumes that $f$ and $g$ have no side effects. If both print something, the left side (evaluated eagerly) prints all of $g$'s messages before $f$'s, and the right side interleaves them.

As a small check, take $[1, 2, 3, 4]$, keep the even numbers, square them and add: filter gives $[2, 4]$, map gives $[4, 16]$, and the fold gives $20$. Squaring first and then keeping the even squares gives the same result here, because an integer is even exactly when its square is. In general, filter and map cannot be exchanged without changing the predicate.

## Common mistakes

Passing the result of a call where a function is wanted is the most frequent slip: `map(f(), xs)` calls `f` immediately, whereas `map(f, xs)` hands it over.

Closures capture variables, and in Python they do not copy the value at the moment of definition. Functions created in a loop therefore share the loop variable:

```python
late = [lambda x: x + i for i in range(3)]
fixed = [lambda x, i=i: x + i for i in range(3)]
print([f(10) for f in late], [f(10) for f in fixed])
```

```output
[12, 12, 12] [10, 11, 12]
```

All three functions in `late` read `i` after the loop has ended with $i = 2$. The default argument in `fixed` is evaluated when each function is created.

A further trap is the starting value. A fold for a product must start from 1, since starting from 0 makes every numerical product 0, and a maximum has no identity among the integers, so the empty list needs separate treatment. Finally, the recursive `foldr` above uses a stack frame for each element, and its slices copy the remaining list each time, so it is a definition to reason with and unsuitable for long lists in Python.

## Connections

Higher-order functions are the everyday tool of the functional style in [programming paradigms](programming-paradigms.md), and their types, such as $(A \to B) \times \mathrm{List}(A) \to \mathrm{List}(B)$ for map, are a standard example of [polymorphism](polymorphism.md). The [lambda calculus](../../theory-of-computation/computability/lambda-calculus.md) takes the idea to its limit, with functions as the only kind of value. The next page, on [algebraic data types](algebraic-data-types-and-pattern-matching.md), shows that a right fold is one instance of a general recipe: one case for each way in which a value can be built.
