---
id: programming-languages/language-concepts/type-inference
title: Type inference
summary: Working out types without annotations, by collecting equations between unknown types and solving them by unification.
prerequisites: [programming-languages/language-concepts/polymorphism, theory-of-computation/computability/lambda-calculus]
tags: [programming-languages, types, unification]
aliases: [inferenza di tipo, algoritmo di Hindley-Milner, Hindley-Milner]
references:
  - title: "Structure and Interpretation of Computer Programs, section 4.4, Logic Programming"
    author: Harold Abelson, Gerald Jay Sussman and Julie Sussman
    url: https://github.com/sarabander/sicp/blob/master/html/4_002e4.xhtml
    license: CC-BY-SA-4.0
    note: Checked unification, its most general result, the test for a variable inside its own value, and its use in logic programming. Not a source for types.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A statically typed language checks a program before running it, but this does not oblige the programmer to write the types. In `fun x -> x + 1` nobody needs to be told that `x` is an integer: the addition says so. Type inference is the work of a compiler that recovers the missing types from the way values are used.

The method is that of a word problem in school algebra. Give a name to every unknown, write down an equation for each fact, solve the equations. Here the unknowns are types, each use of a function gives an equation, and the solving procedure is called **unification**. If the equations have no solution, the program has a type error. If the solution leaves an unknown free, the program works for every type in that place, and the compiler has discovered a [generic](polymorphism.md) function by itself.

## The language and its equations

Take the [lambda calculus](../../theory-of-computation/computability/lambda-calculus.md) with integer and boolean constants. A type is `int`, `bool`, a type variable $a, b, c, \dots$ standing for an unknown type, or a function type $s \to t$. The arrow groups to the right: $a \to b \to c$ means $a \to (b \to c)$. Each form of expression says something about types:

| expression | type | equation added |
|---|---|---|
| constant | `int` or `bool` | none |
| variable $x$ | the type recorded for $x$ | none |
| $\lambda x.\,e$ | $a \to t$, with $a$ new, recorded for $x$, and $t$ the type of $e$ | none |
| application $f\,e$, with $f : s$ and $e : t$ | $r$, a new variable | $s = t \to r$ |

The last row is the source of all the information: whatever is applied must be a function, it must accept the type of the argument, and its result is the type of the whole.

## A function solved by hand

Consider $\lambda f.\,\lambda x.\,f\,(f\,x)$, which applies a function twice. Let $f : a$ and $x : b$. The inner call $f\,x$ gets a new variable $c$ and the outer call a new variable $d$. The equations are

$$
a = b \to c, \qquad a = c \to d .
$$

Both right-hand sides equal $a$, so $b \to c = c \to d$. Two function types are equal when their arguments are equal and their results are equal, so $b = c$ and $c = d$. All of them reduce to one unknown, say $b$, and $a = b \to b$. The whole expression has type $a \to b \to d$, that is

$$
(b \to b) \to b \to b .
$$

Nothing determines $b$, so the function works for all types $b$. It does require that the argument $f$ return the same type as it takes, a condition nobody wrote.

![The syntax tree of the function that applies f twice, with the type first given to each node and the type after solving. The two calls give the two equations on the right, whose solution makes b, c and d the same type.](../../../figures/programming-languages/language-concepts/type-equations.svg)

## Unification

Unification takes two types and finds what the variables must be to make them equal. It compares their outermost shapes:

1. If the two are identical, there is nothing to do.
2. If one is a variable $v$ and the other a type $t$ that does not contain $v$, record $v = t$ and use $t$ for $v$ from then on.
3. If one is a variable that occurs *inside* the other, fail.
4. If both are function types, unify the arguments, then the results.
5. Otherwise, for example `int` against `bool` or against a function type, fail.

Rule 3 is the **occurs check**. An equation such as $a = a \to b$ has no finite solution, since the right-hand side always has more arrows than its own part $a$. It arises from $\lambda x.\,x\,x$: with $x : a$, the call demands $a = a \to b$. So self-application, the basis of endless reduction in the pure lambda calculus, is rejected.

**It stops.** Each use of rule 2 eliminates one variable for good, and there are finitely many. Between two such uses, rule 4 replaces a pair of types by pairs of smaller ones, which cannot go on for ever.

**It finds the most general answer.** Every step replaces the equations by others with exactly the same solutions: $s_1 \to s_2 = t_1 \to t_2$ holds if and only if $s_1 = t_1$ and $s_2 = t_2$, and once $v = t$ is known, replacing $v$ by $t$ changes nothing. So any solution of the original equations also satisfies the final list, which gives some variables in terms of the others. The other solutions are obtained by choosing types for the variables still free. The result assumes nothing that the program did not force. The type found in this way is the **principal type**: each type that the expression can have is an instance of it.

In the program, variables are integers and function types are pairs.

```python
from itertools import count

fresh, solved = count(), {}                 # solved: variable -> type

def find(t):                                # follow what is known about a variable
    while isinstance(t, int) and t in solved:
        t = solved[t]
    return t

def occurs(v, t):
    t = find(t)
    return t == v or isinstance(t, tuple) and any(occurs(v, s) for s in t)

def unify(s, t):
    s, t = find(s), find(t)
    if s == t:
        return
    if isinstance(s, int):
        if occurs(s, t):
            raise TypeError("infinite type")
        solved[s] = t
    elif isinstance(t, int):
        unify(t, s)
    elif isinstance(s, tuple) and isinstance(t, tuple):
        unify(s[0], t[0])
        unify(s[1], t[1])
    else:
        raise TypeError(f"{show(s)} is not {show(t)}")

def show(t):
    t = find(t)
    if isinstance(t, tuple):
        left = show(t[0])
        return (f"({left})" if "->" in left else left) + " -> " + show(t[1])
    return t if isinstance(t, str) else f"t{t}"
```

## Generic definitions

In $\lambda x.\,\dots$ the variable $x$ has one type throughout the body, even if that type is still unknown. This is too strict for definitions meant to be reused, such as an identity function applied to a number here and to a text there. The expression

$$
\text{let } x = e_1 \text{ in } e_2
$$

computes $e_1$, calls it $x$ and evaluates $e_2$. Since $e_1$ is known, its type can be inferred first and then **generalised**: its free variables are marked "for all". Each time $x$ is mentioned in $e_2$, those variables are replaced by new ones, so each use can settle on its own types.

There is one restriction: a variable that also occurs in the type of an enclosing $\lambda$ parameter must not be generalised. In $\lambda x.\,\text{let } y = x \text{ in } y$, let $x : a$. The type $a$ of $y$ is not "any type", it is the type of the particular $x$ that will arrive. Generalising it would give the whole function the type $a \to b$ and let an integer be used as a function.

```python
def free(t):
    t = find(t)
    return {t} if isinstance(t, int) else set().union(*map(free, t)) if isinstance(t, tuple) else set()

def rename(t, new):
    t = find(t)
    return tuple(rename(s, new) for s in t) if isinstance(t, tuple) else new.get(t, t)

def infer(e, env):                          # env: name -> (generalised variables, type)
    match e:
        case bool() | int():
            return type(e).__name__
        case str():
            general, t = env[e]
            return rename(t, {v: next(fresh) for v in general})
        case ("fun", x, body):
            a = next(fresh)
            return (a, infer(body, env | {x: (set(), a)}))
        case ("call", f, arg):
            f_type, arg_type, result = infer(f, env), infer(arg, env), next(fresh)
            unify(f_type, (arg_type, result))
            return result
        case ("let", x, value, body):
            t = infer(value, env)
            fixed = set().union(*(free(s) - g for g, s in env.values()))
            return infer(body, env | {x: (free(t) - fixed, t)})

identity = ("fun", "y", "y")
use = ("call", ("call", "id", "id"), 3)
for e in [("fun", "f", ("fun", "x", ("call", "f", ("call", "f", "x")))),
          ("fun", "x", ("call", "x", "x")),
          ("call", 3, True),
          ("let", "id", identity, use),
          ("call", ("fun", "id", use), identity),
          ("fun", "x", ("let", "y", "x", "y"))]:
    try:
        print(show(infer(e, {})))
    except TypeError as error:
        print("rejected:", error)
```

```output
(t3 -> t3) -> t3 -> t3
rejected: infinite type
rejected: int is not bool -> t6
int
rejected: infinite type
t14 -> t14
```

The first line is the example solved by hand, with `t3` for $b$. The second is $\lambda x.\,x\,x$, and the third applies the number 3 to a boolean. The fourth and fifth compute the same value, $(\mathit{id}\;\mathit{id})\,3$. With `let`, the two occurrences of `id` get the types $(\text{int} \to \text{int}) \to (\text{int} \to \text{int})$ and $\text{int} \to \text{int}$, and the result is an integer. When `id` is a $\lambda$ parameter, both occurrences share one type, and the call of `id` on itself fails the occurs check. The last line shows the restriction at work: the result has the type of the argument.

This system, with the algorithm that goes with it, is named after Hindley and Milner and is the core of the type systems of ML, OCaml and Haskell.

## Cost and limits

On ordinary programs the work grows roughly in proportion to their length. There are extreme cases. If the language has pairs, a chain of definitions $x_1 = (x_0, x_0)$, $x_2 = (x_1, x_1)$ and so on doubles the type at each line, and after 20 lines the type of $x_{20}$ mentions the type of $x_0$ $2^{20} = 1\,048\,576$ times. A good implementation shares equal parts instead of copying them, though some contrived programs defeat this too.

More expressive type systems lose the guarantee that every typable program can be inferred without help. Subtyping replaces equations by inequalities, and allowing parameters that are themselves polymorphic, without any limit, makes the general problem undecidable (a known theorem, stated here without proof). Languages with such features ask for annotations at certain points. Java's `var` and Rust, for example, infer types inside a function body and require them in the signature of a named function.

Assignment needs care too. If a mutable cell containing an empty list were generalised to "a list of any type", one part of the program could store integers in it and another read texts. ML languages avoid this by generalising only definitions whose right-hand side is of a restricted form, such as a function or a constant, that cannot create a new cell.

## Common mistakes

**Confusing inference with dynamic typing.** With inference the types are fixed before the program runs, and errors are found then. Only the writing is saved.

**Trusting the position of the error.** The compiler reports the equation at which solving failed. The wrong one may be elsewhere: if `f` is used once with a number and once with a text, the complaint falls on whichever call is examined second. An annotation on `f` places the blame correctly, which is one reason why programmers annotate important functions even when they need not. Such a type is also documentation that the compiler checks.

**Omitting the occurs check.** An implementation without it may loop when it tries to print or compare the circular type.

The same unification, applied to terms instead of types, is the basic step of logic [programming](programming-paradigms.md) in Prolog. In a [compiler](../compilers/compilers-and-interpreters.md), inference belongs to the semantic analysis that follows parsing.
