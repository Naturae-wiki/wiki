---
id: programming-languages/language-concepts/type-systems
title: Type systems
summary: Rules that classify values and expressions and rule out some errors, checked before a program runs or while it runs.
prerequisites: [programming-languages/language-concepts/programming-paradigms]
tags: [programming-languages, types, static-checking]
aliases: [sistemi di tipi, tipizzazione]
references:
  - title: "Type system"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Type_system
    license: CC-BY-SA-4.0
    note: Checked static and dynamic checking, why static checking is conservative, nominal and structural types, gradual typing and downcasts.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Inside a computer a number, a piece of text and the address of an object are all patterns of bits, and nothing in the bits says which is which. A type is a label that says what kind of value something is, and so which operations make sense on it: two integers can be multiplied, two pieces of text cannot. A type system is the set of rules that gives types to the parts of a program and forbids the combinations that make no sense.

The rules can be applied at two moments. A **static** type system checks the program text before it runs, as in Java, C or Haskell. A **dynamic** one attaches the type to each value and checks each operation when it is performed, as in Python or JavaScript. The first can give a promise about every run, at the cost of refusing some harmless programs; the second refuses nothing in advance and discovers a mistake when execution reaches it.

## Types as rules

To see what a static system promises, take a tiny language of expressions: integer constants, `true` and `false`, variables, addition `a + b`, comparison `a < b` and `if c then a else b`. It has two types, `int` and `bool`.

An **environment** $\Gamma$ records the declared type of each variable. The statement $\Gamma \vdash e : T$ is read "with the declarations $\Gamma$, the expression $e$ has type $T$". Constants have their obvious type, a variable has its declared type, and the other forms follow three rules. Above the line are the conditions, below it the conclusion:

$$
\frac{\Gamma \vdash a : \text{int} \quad \Gamma \vdash b : \text{int}}{\Gamma \vdash a + b : \text{int}}
\qquad
\frac{\Gamma \vdash a : \text{int} \quad \Gamma \vdash b : \text{int}}{\Gamma \vdash a < b : \text{bool}}
$$

$$
\frac{\Gamma \vdash c : \text{bool} \quad \Gamma \vdash a : T \quad \Gamma \vdash b : T}{\Gamma \vdash \text{if } c \text{ then } a \text{ else } b : T}
$$

In the last rule $T$ may be either type, but it must be the same in both branches. An expression is **well typed** if some type can be derived for it with these rules.

## A derivation and a checker

Declare $x$ to be an integer and consider `if x < 3 then x + 1 else 0`. Working from the leaves: $x$ and $3$ are `int`, so $x < 3$ is `bool`; $x$ and $1$ are `int`, so $x + 1$ is `int`; $0$ is `int`. The condition is `bool` and the branches agree, so the whole is `int`. The derivation has the shape of the expression itself, with a type at each node.

![The derivation for the expression if x < 3 then x + 1 else 0, with x declared an integer. Types are computed from the leaves up, and each inner node applies one rule to the types of its children; the two branches of the if must agree.](../../../figures/programming-languages/language-concepts/type-derivation.svg)

Because there is exactly one rule for each form of expression, the rules can be read as a program:

```python
def type_of(e, env):
    if isinstance(e, bool): return "bool"
    if isinstance(e, int): return "int"
    if isinstance(e, str): return env[e]          # a variable
    op, *args = e
    types = [type_of(a, env) for a in args]
    if op == "+" and types == ["int", "int"]: return "int"
    if op == "<" and types == ["int", "int"]: return "bool"
    if op == "if" and types[0] == "bool" and types[1] == types[2]: return types[1]
    raise TypeError(f"{op} cannot take {', '.join(types)}")

env = {"x": "int"}
print(type_of(("if", ("<", "x", 3), ("+", "x", 1), 0), env))
for bad in [("+", "x", True), ("if", True, 1, ("+", 2, False))]:
    try:
        print(type_of(bad, env))
    except TypeError as error:
        print("rejected:", error)
```

```output
int
rejected: + cannot take int, bool
rejected: + cannot take int, bool
```

The checker never needs the value of `x`. It looks at each part of the expression once, so checking takes time proportional to the size of the program, and its verdict covers every integer that `x` may turn out to be.

## What the promise is, and why it holds

Let evaluation work as expected, failing with a type error if `+` or `<` meets a boolean or `if` meets a condition that is not a boolean. The system is **sound**, which here means:

> If $\Gamma \vdash e : T$ and every variable holds a value of its declared type, then evaluating $e$ causes no type error and gives a value of type $T$.

The proof goes through the forms of expressions, assuming the claim for the parts. For a constant or a variable it is immediate. If $e$ is $a + b$, its type can only come from the first rule, so $a$ and $b$ have type `int`; by assumption they evaluate to integers without error, addition is defined on them, and the result is an integer. Comparison is identical, with a boolean result. If $e$ is an `if`, the condition gives `true` or `false`; one branch is then evaluated and, whichever it is, it gives a value of type $T$, because both branches have type $T$. That is where the requirement of equal types is used.

For languages with loops and functions the statement becomes: the program does not reach a type error, though it may run forever. Soundness concerns only the errors the types describe. In most languages division by zero, an index out of range and a wrong formula are all well typed.

## The price: some good programs are refused

The second rejected expression above, `if true then 1 else 2 + false`, would evaluate to 1 without trouble, since the faulty branch is never taken. The checker refuses it because it does not look at which branch runs.

Smarter rules could accept this case, but not every case. In a general-purpose language, knowing whether execution reaches a certain line is as hard as knowing whether an arbitrary program stops, which no algorithm can decide; the later page on the halting problem proves it. A static checker that always gives an answer and never lets a type error through must therefore reject some programs that would run correctly.

Dynamic checking makes the opposite trade:

```python
def describe(n):
    if n < 1000:
        return "small: " + str(n)
    return "large: " + n              # str() forgotten

print(describe(5))
try:
    print(describe(5000))
except TypeError:
    print("type error, found only now")
```

```output
small: 5
type error, found only now
```

The mistake stays hidden until a test, or a user, supplies a large number. Python still protects the program: the operation is stopped rather than performed on meaningless bits. This is a safe language with dynamic checks, not a language without types.

## Other distinctions

**Declared or inferred.** Static does not imply writing types everywhere. In Haskell most of them can be left out and the compiler works them out, by a method that has its own later page.

**Nominal or structural.** Two record types with the same fields but different names are different in a *nominal* system such as Java's, and interchangeable in a *structural* one such as TypeScript's. Nominal types keep apart things that merely look alike, for example a price and a weight each stored as one number.

**Strong or weak.** These words have no agreed definition. "Weak" may mean that values are converted silently (JavaScript evaluates `"3" * 2` as 6), or that the types can be bypassed, as with casts between pointer types in C. It is clearer to name the property meant. C shows that the axes are independent: it checks statically, yet it is not sound, because a pointer can be cast and then used at the wrong type.

**Mixtures.** Java checks most things statically, but a cast from a general type to a more specific one is tested at run time. *Gradual* typing goes further and lets typed and untyped parts coexist. Python's annotations are read by separate tools and are not enforced by the interpreter.

## Common mistakes

A program that passes the checker has not been shown to be correct, only free of one class of errors. Choosing informative types widens that class: if a function returns "either a user or nothing" as a distinct type, forgetting the second case becomes a type error.

It is also wrong to think that in dynamic languages variables have types. In Python the *values* have them, and one name can refer to an integer now and to text later. In a static language the type belongs to the expression in the program text.

Finally, static checking does not only find errors. A compiler that knows both operands of `+` are machine integers can emit a single instruction, with no test of their tags at run time, and declared types document what a function expects.

This page builds on [programming paradigms](programming-paradigms.md), because functional and object-oriented languages have shaped types in different ways. The rules here give each expression at most one type. [Polymorphism](polymorphism.md) relaxes that, so that one function can serve many types without giving up the promise.
