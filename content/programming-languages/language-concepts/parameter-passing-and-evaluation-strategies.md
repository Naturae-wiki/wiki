---
id: programming-languages/language-concepts/parameter-passing-and-evaluation-strategies
title: Parameter passing and evaluation strategies
summary: What a call hands to a function, by value, by reference or by sharing, and when arguments are computed, in eager and lazy evaluation.
prerequisites: [programming-languages/language-concepts/scope-and-binding]
tags: [programming-languages, functions, evaluation]
aliases: [passaggio dei parametri, strategie di valutazione, call by value and call by reference]
references:
  - title: "Evaluation strategy"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Evaluation_strategy
    license: CC-BY-SA-4.0
    note: Checked the definitions of the calling conventions, thunks, the languages named, the order of arguments in C, and termination under normal order.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A function is written with parameters, names that stand for things not yet known, and called with arguments, expressions that supply them. Between the two lies a decision that the notation `f(e)` hides. Does the function receive the value of `e`, the place where that value is stored, or the expression itself, to be computed later? The same program text can give different answers under different conventions, so each language has to fix one, and its programmers have to know which.

Two questions are involved. The first is *what* the parameter is bound to, which decides whether the function can change the caller's variables. The second is *when* the argument is computed, which decides how much work is done and whether the call finishes at all.

## What the parameter is bound to

Picture memory as a set of numbered cells. As in [scope and binding](scope-and-binding.md), a variable is a name bound to a cell, and assignment changes the content of the cell.

- **By value.** The argument is evaluated, and the parameter is a new cell that starts with a copy of the result. Assigning to the parameter changes only the new cell.
- **By reference.** The argument must denote a cell, such as a variable or an array element. The parameter becomes another name for that cell, so assigning to it changes the caller's data.
- **By copy-restore** (also value-result). The parameter is a new cell, as with call by value, but when the function returns, its final content is copied back into the argument's cell. We take this to be the cell chosen at the time of the call.
- **By name.** The parameter stands for the unevaluated argument expression. Each use of the parameter evaluates the expression again, with the variables it had at the place of the call.

ALGOL 60 offered call by value and call by name. Today call by value is the most familiar convention; C uses nothing else, though an array argument is first turned into a pointer to its first element, and C++ adds reference parameters.

## One program, four answers

Let $i = 0$ and let the array $a$ hold $10, 20$. Consider this procedure, which can also see $i$ and $a$ directly, and the call `p(a[i])`:

```text
procedure p(x):
    i := 1
    x := x + 5
    a[0] := 2 * a[0]
```

By value, $x$ is a private cell that goes from $10$ to $15$ and is then forgotten. Only the last line touches the array, which ends as $20, 20$. By reference, $x$ is the cell $a[0]$, chosen when the call is made. The second line makes it $15$, the third doubles it, and the array ends as $30, 20$. By copy-restore, the private cell reaches $15$ and $a[0]$ is doubled to $20$, but the return overwrites it with $15$, giving $15, 20$. By name, $x$ means "`a[i]`, whatever `i` is now". After the first line that is $a[1]$, which becomes $25$, and the array ends as $20, 25$.

The conventions can be imitated by giving the body two small functions, one that reads the parameter and one that writes it:

```python
def call_p(mode):
    a, i = [10, 20], 0
    k = i                          # the index when the call is made
    x = a[k]                       # a private copy, used by two of the modes
    def cell():                    # the list and index that the parameter means
        return a, (k if mode == "reference" else i)
    private = mode in ("value", "copy-restore")
    i = 1                          # i := 1
    if private:                    # x := x + 5
        x = x + 5
    else:
        block, j = cell()
        block[j] = block[j] + 5
    a[0] = 2 * a[0]                # a[0] := 2 * a[0]
    if mode == "copy-restore":
        a[k] = x
    return a

for mode in ("value", "reference", "copy-restore", "name"):
    print(mode, call_p(mode))
```

```output
value [20, 20]
reference [30, 20]
copy-restore [15, 20]
name [20, 25]
```

![The array a and the private cell of x, where there is one, after each step of the call under the four conventions. Shaded cells have just changed. All four start from 10, 20 and end with different arrays.](../../../figures/programming-languages/language-concepts/four-calling-conventions.svg)

The example works because the procedure reaches the same cell by two routes, through $x$ and through $a$. Two names for one cell are called **aliases**. If the body had used neither $a$ nor $i$ directly, reference, copy-restore and name would have agreed. Aliasing is also why programs with reference parameters are harder to reason about: a line that does not mention $x$ may change it.

## Pointers and sharing

C has no reference parameters, but a program can pass an address by value. Here `swap` receives copies of two addresses, and follows them to the caller's cells:

```c
#include <stdio.h>

void swap(int *p, int *q) {
    int t = *p;
    *p = *q;
    *q = t;
}

int main(void) {
    int m = 3, n = 8;
    swap(&m, &n);
    printf("%d %d\n", m, n);
}
```

```output
8 3
```

With parameters `int p, int q` the function would exchange its own copies, and `main` would still print `3 8`.

In Python a variable holds a reference to an object, and a call copies the reference. Java does this for objects too, while its primitive types, such as `int`, are copied themselves. The caller and the function then share the object but not the variable. Barbara Liskov described the convention in 1974 for the language CLU, and it is known as **call by sharing**. It is call by value in which the values happen to be references.

```python
def change(items):
    items.append(3)        # changes the shared object
    items = [0]            # rebinds the local name only
    items.append(4)

numbers = [1, 2]
change(numbers)
print(numbers)
```

```output
[1, 2, 3]
```

The `3` arrives, because both names refer to one list at that moment. The assignment makes the local name refer to a new list, and what follows is invisible to the caller. A quick test for true call by reference is to try writing `swap` so that `swap(m, n)` exchanges two variables. In Python and Java it cannot be done.

## When the argument is computed

Call by value is **eager** (or strict): the arguments are evaluated first, whether or not they are needed. Call by name is **non-strict**: a function that ignores its parameter never evaluates the argument. **Call by need**, or lazy evaluation, improves on call by name by storing the value after the first evaluation. Haskell is the best-known language built around it.

In an eager language the delay can be written by hand, by wrapping the expression in a function without arguments. Such a wrapped expression is a **thunk**.

```python
count = 0

def costly():
    global count
    count += 1
    return 7

def need(thunk):                   # evaluates at most once
    box = []
    def value():
        if not box:
            box.append(thunk())
        return box[0]
    return value

square = lambda x: x() * x()
ignore = lambda x: 0

for f in (square, ignore):
    for wrap in (lambda e: (lambda v: lambda: v)(e()), lambda e: e, need):
        count = 0
        f(wrap(costly))
        print(count, end=" ")
    print()
```

```output
1 2 1 
1 0 0 
```

The columns count evaluations of the argument by value, by name and by need. For `square` the numbers are $1, 2, 1$ and for `ignore` they are $1, 0, 0$. In general, if the body uses the parameter $k$ times, they are $1$, $k$ and $\min(k, 1)$. Need is therefore never worse than either of the others by this count, although a thunk costs memory and some bookkeeping.

The answers agree when nothing in the program has side effects and every evaluation ends. An argument then has the same value whenever it is computed, so keeping the first result changes nothing. If evaluating the argument prints or assigns, name repeats the effect $k$ times and need performs it once, at a moment that is hard to predict. This is why lazy languages keep effects separate from ordinary expressions.

Termination can differ even without side effects. If `loop()` runs forever, then `ignore(loop())` never returns under call by value, but returns $0$ by name or by need. In a language without side effects, evaluating the outermost call first gives a result whenever some other order does (a theorem proved for the lambda calculus, stated here without proof). The reverse fails, as this example shows. Laziness also makes endless data usable, since a list of all primes is harmless while only its first ten elements are requested.

Eager languages contain non-strict corners as well. In Python `x != 0 and 1 / x > 2` is safe for $x = 0$, because `and` evaluates its right side only if the left is true, and `if` evaluates one branch. Neither could be replaced by an ordinary eager function of the same arguments.

## Common mistakes

**Saying that Python passes lists by reference.** Mutation is visible to the caller, assignment to the parameter is not. The second fact is what separates sharing from reference.

**Confusing a copy of a reference with a copy of the data.** A function that sorts a list "in its own parameter" sorts the caller's list. If that is not wanted, copy the list first, and remember that a plain copy still shares any lists nested inside.

**Relying on the order of arguments.** Python evaluates them from left to right. C does not fix the order, so a call such as `f(g(), h())` may run `h` first, and a program whose result depends on that is not portable.

**Expecting lazy to mean faster.** Laziness saves work that is never needed. When everything is needed, the thunks are pure overhead.

## Connections

A thunk must remember the variables of the place where it was written, so it is a closure, the construction explained in [scope and binding](scope-and-binding.md). The [functional style](programming-paradigms.md) makes the choice of strategy matter less for results, because its expressions have no effects. The later pages on the lambda calculus study evaluation order in its purest form, and those on operational semantics show how a convention can be written as an exact rule.
