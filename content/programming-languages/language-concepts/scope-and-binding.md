---
id: programming-languages/language-concepts/scope-and-binding
title: Scope and binding
summary: Which declaration a name refers to, static and dynamic scope, and closures that remember their environment.
prerequisites: [programming-languages/language-concepts/programming-paradigms, algorithms-and-data-structures/foundations/recursion]
tags: [programming-languages, scope, closures]
aliases: [ambito di visibilità, scoping statico e dinamico, chiusure]
references:
  - title: "Scope (computer science)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Scope_(computer_science)
    license: CC-BY-SA-4.0
    note: Checked binding, scope and extent, lexical and dynamic scope with the languages that use them, the Bash example, Python's rules and closures.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A program may contain fifty variables called `i`, and nobody is confused, because each use of `i` refers to one of them according to a rule. The rule is part of the language. It lets a function be written without knowing the names used elsewhere, and it decides what happens when a function is passed around and called far from where it was written.

The picture to keep in mind is a set of nested boxes, one for each function or block, with names written inside. To find what a name means, look in the box where the name is used, then in the box around it, and so on outwards. The one real question is what "around" means: around in the program text, or around in the sequence of calls.

## Words

A **binding** associates a name with something: a variable, a function, a constant. A **declaration** is the piece of text that creates a binding, such as a parameter or a definition. The **scope** of a binding is the part of the program in which the name refers to it. The **environment** at a point of the execution is the collection of all bindings in force there.

Within a function, a name is **bound** if the function itself declares it, and **free** otherwise. In

```python
rate = 3

def cost(hours):
    return hours * rate
```

`hours` is bound in `cost` and `rate` is free. The meaning of the bound names is settled inside the function; the scope rule is about the free ones.

When an inner declaration reuses a name from outside, the inner one **shadows** the outer one within its scope. The outer variable still exists, and the name refers to it again when the inner scope ends.

Scope concerns text and names. The **lifetime** (or extent) of a variable concerns time: it runs from the creation of the variable to its end. The two can differ. If `cost` called another function, its variable `hours` would stay alive during that call, although the code being executed could not name it.

Languages also differ in which constructs open a new scope. In C every block in braces does. In Python functions, classes, modules and comprehensions do, but the body of an `if` or `for` does not, so a variable first assigned in a loop is still there after it.

## Static and dynamic scope

Consider this program, in an invented notation:

```text
let x = 1
function g():  return x
function f():  let x = 2
               return g()
print f()
```

The `x` in `g` is free. Two answers are possible.

Under **static scope**, also called lexical scope, a free name refers to the declaration in the smallest enclosing piece of *text* that declares it. The text around `g` is the whole program, where `x = 1`, so the program prints 1.

Under **dynamic scope**, it refers to the most recent binding that is still active in the chain of *calls*. When `g` runs, it has been called by `f`, which has bound `x` to 2, so the program prints 2.

![The program at the moment when g runs. Each box is an environment. Following the static links, which go from a function to the text around it, g reaches the global x with value 1. Following the dynamic links, which go to the caller, g first meets the x of f with value 2.](../../../figures/programming-languages/language-concepts/static-and-dynamic-links.svg)

Most modern languages are statically scoped, among them C, Java, Python, JavaScript, Haskell and Scheme. Early Lisps used dynamic scope, and the Bash shell still does. Some languages offer it for chosen variables, as Common Lisp does with its special variables.

## Both rules in one small interpreter

The difference comes down to one line. The interpreter below evaluates expressions written as nested tuples. An environment is a pair of a dictionary and the next environment outwards. A function value keeps its parameter, its body and the environment in which it was created.

```python
def lookup(name, env):
    while env is not None:
        names, env = env
        if name in names:
            return names[name]
    raise NameError(name)

def run(e, env, dynamic):
    if isinstance(e, str):
        return lookup(e, env)
    if isinstance(e, int):
        return e
    if e[0] == "fun":                       # ("fun", parameter, body)
        return (e[1], e[2], env)
    if e[0] == "let":                       # ("let", name, value, body)
        return run(e[3], ({e[1]: run(e[2], env, dynamic)}, env), dynamic)
    if e[0] == "call":                      # ("call", function, argument)
        parameter, body, home = run(e[1], env, dynamic)
        outer = env if dynamic else home    # the whole difference
        return run(body, ({parameter: run(e[2], env, dynamic)}, outer), dynamic)

def program(local):
    return ("let", "x", 1,
            ("let", "g", ("fun", "_", "x"),
             ("let", "f", ("fun", "_", ("let", local, 2, ("call", "g", 0))),
              ("call", "f", 0))))

for local in ("x", "y"):
    print(local, "static:", run(program(local), None, False),
          "dynamic:", run(program(local), None, True))
```

```output
x static: 1 dynamic: 2
y static: 1 dynamic: 1
```

The second line repeats the experiment with the local variable of `f` renamed to `y`. This is the main argument for static scope. Under it, a local variable can be renamed throughout its scope, to a name not used elsewhere, without changing the result: every use is tied by the text to its declaration, and all are renamed together. Under dynamic scope the renaming changed the result from 2 to 1, because `g` was using the private variable of its caller. One would have to know everything a function calls, directly or indirectly, before choosing a name in it.

Dynamic scope has a use of its own: it passes a setting, such as an output stream or a number format, to everything called below a certain point, without adding a parameter to each function.

There is also a gain in speed. Under static scope a compiler can work out where each name is declared before the program runs. It can replace the name by a pair of numbers: how many levels outwards, and which slot at that level. No names need be searched during execution.

## Recursion and the right copy

A recursive function has one text but many active calls, and each call has its own bindings for the parameters and local variables. In `factorial(3)`, three variables `n`, with values 3, 2 and 1, are alive together while the innermost call runs. (A base case of 1 is assumed.) Static scope says which *declaration* a name belongs to. Which *copy* is meant follows from the static link: a function created inside a call refers to the variables of that particular call.

## Closures

If functions can be returned as results, a function may outlive the call that created it. Its free variables must then remain available, although the call has ended. A function together with the environment in which it was created is a **closure**; it is the triple that the interpreter returns for `fun`.

```python
def make_counter(start):
    count = start
    def step():
        nonlocal count
        count += 1
        return count
    return step

a = make_counter(0)
b = make_counter(10)
print(a(), a(), b(), a())
```

```output
1 2 11 3
```

Each call of `make_counter` creates a new variable `count`, and the function returned holds on to that one. So `a` and `b` have the same code and separate states, and no other code can name either `count`. In this way closures give some of the encapsulation associated with objects in the page on [programming paradigms](programming-paradigms.md). The price is that such a variable cannot live only on the call stack, where it would vanish when `make_counter` returns. It is usually kept in memory that is reclaimed once no closure refers to it.

A closure captures the *variable*, in Python and many other languages, and not the value it had at the time:

```python
late = [lambda: i for i in range(3)]
early = [lambda i=i: i for i in range(3)]
print([f() for f in late], [f() for f in early])
```

```output
[2, 2, 2] [0, 1, 2]
```

All three functions in `late` share one variable `i`, which is 2 when they are finally called. In `early` a default argument copies the value at the moment of creation, into a parameter of each function.

## Common mistakes

**Assigning to an outer variable by accident.** In Python, an assignment anywhere in a function makes the name local to the *whole* function, unless `global` or `nonlocal` says otherwise. So this fails instead of reading the outer `total`:

```python
total = 5
def add(amount):
    total = total + amount      # both sides mean the local total
    return total

try:
    add(1)
except UnboundLocalError:
    print("local total has no value yet")
```

```output
local total has no value yet
```

**Thinking that static scope fixes values.** It fixes which variable is meant. If the global `rate` changes to 4, the next call of `cost(2)` gives 8, not 6.

**Confusing static scope with static types.** Python has static scope and checks types while running. They are separate decisions, and the second belongs to [type systems](type-systems.md).

**Confusing a hidden variable with a dead one.** A shadowed or captured variable may be unreachable by name and still alive.

What a call passes to a parameter, a value or access to the caller's variable, is the subject of the later page on parameter passing. Closures take their purest form in the lambda calculus, where functions are the only values and substitution has to respect scope.
