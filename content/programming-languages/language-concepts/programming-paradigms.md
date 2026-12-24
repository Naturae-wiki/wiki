---
id: programming-languages/language-concepts/programming-paradigms
title: Programming paradigms
summary: Imperative, object-oriented, functional and logic programming, compared on one problem as ways of organising state and computation.
prerequisites: [algorithms-and-data-structures/foundations/algorithms]
tags: [programming-languages, paradigms]
aliases: [paradigmi di programmazione]
references:
  - title: "Programming paradigm"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Programming_paradigm
    license: CC-BY-SA-4.0
    note: Checked how the four paradigms are characterised, multi-paradigm languages and Floyd's 1978 lecture.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An [algorithm](../../algorithms-and-data-structures/foundations/algorithms.md) can be written down in very different ways, even for the same task. One program is a list of commands that change variables, another a set of functions applied to one another, another a set of facts and rules from which answers are deduced. Each of these is a paradigm: a view of what a program is made of and what running it means. Robert Floyd made the word popular in the field with his 1978 Turing Award lecture, referring to Thomas Kuhn's account of science.

The most useful question to ask of a paradigm is what it does with **state**, the values that change while the program runs. Imperative programs change state openly, object-oriented ones divide it among objects, functional ones avoid changing it, and logic programs describe relations and leave the search for answers to the language.

## One problem for all four

A family is given by pairs (parent, child): Ada is a parent of Bruno and Carla, Carla of Dario, and Dario of Elsa. The task is to find all the descendants of a person. The answer for Ada is Bruno, Carla, Dario and Elsa, and for Carla it is Dario and Elsa. We assume that nobody is their own descendant and that each person has at most one recorded parent, so that no name is reached twice.

```python
children = {"ada": ["bruno", "carla"], "bruno": [], "carla": ["dario"],
            "dario": ["elsa"], "elsa": []}
```

## Imperative: commands that change state

The program is a sequence of statements. Assignments change variables, while loops and conditionals decide which statement comes next. In the **procedural** style, commands are gathered into procedures that call one another.

```python
def descendants_imperative(person):
    found = []
    to_visit = [person]
    while to_visit:
        current = to_visit.pop()
        for child in children[current]:
            found.append(child)
            to_visit.append(child)
    return found

print(descendants_imperative("ada"))
```

```output
['bruno', 'carla', 'dario', 'elsa']
```

To understand the loop, follow the two lists through time: a statement such as `found.append(child)` means something only in relation to the state at that moment. This is close to how a processor works, which gives the programmer control over memory and cost. The price is that the order of statements matters everywhere. Any procedure that can reach a variable may change it, so knowing its value at one point may require reading distant code.

## Object-oriented: state divided among objects

An object joins some state to the operations (methods) allowed on it. Code outside asks the object to do something, instead of handling its data directly; this is **encapsulation**. Here each person knows their own children and nothing else.

```python
class Person:
    def __init__(self, name, *kids):
        self.name = name
        self._kids = list(kids)

    def descendants(self):
        found = []
        for kid in self._kids:
            found += [kid.name] + kid.descendants()
        return found

elsa = Person("elsa")
dario = Person("dario", elsa)
carla = Person("carla", dario)
ada = Person("ada", Person("bruno"), carla)
print(ada.descendants())
```

```output
['bruno', 'carla', 'dario', 'elsa']
```

No part of the program holds the whole family. Ada asks Bruno and Carla, Carla asks Dario, and so on. If `_kids` later became a query to a database, only the class would change. Most object-oriented languages are also imperative inside their methods, as here. What they add is a rule about who may touch which state. Another contribution, the ability to treat objects of different classes through the same operations, has its own page on [polymorphism](polymorphism.md).

## Functional: values computed from values

A functional program is a set of definitions, in the sense of mathematics. A **pure** function returns a result that depends only on its arguments and has no other effect; variables, once defined, do not change, and repetition is expressed by [recursion](../../algorithms-and-data-structures/foundations/recursion.md) or by functions such as `map` that take other functions as arguments.

```python
def descendants(person):
    return [name for child in children[person] for name in [child] + descendants(child)]

print(descendants("ada"))
```

```output
['bruno', 'carla', 'dario', 'elsa']
```

The definition reads: the descendants of a person are, for each child, that child followed by the child's descendants. It can be evaluated by replacing equals with equals:

$$
\begin{aligned}
d(\text{carla}) &= [\text{dario}] + d(\text{dario}) \\
&= [\text{dario}] + [\text{elsa}] + d(\text{elsa}) = [\text{dario}, \text{elsa}].
\end{aligned}
$$

That an expression can be replaced by its value anywhere without changing the result is called **referential transparency**. It holds because no hidden state exists for the call to read or alter, and it is why pure functions are easy to test, to cache and to run in parallel. Real programs must also print and store things. Functional languages confine such effects to marked places, as Haskell does through its types, or simply discourage them, as the ML family does. The approach may also create many temporary values: the expression above builds a new list at every level.

## Logic: relations and deduction

A logic program states facts and rules, and running it means asking for the values that make a statement provable. In Prolog a capital letter starts a variable, `:-` reads "if" and a comma reads "and":

```text
parent(ada, bruno).   parent(ada, carla).
parent(carla, dario). parent(dario, elsa).

ancestor(X, Y) :- parent(X, Y).
ancestor(X, Y) :- parent(X, Z), ancestor(Z, Y).
```

The query `ancestor(ada, Y)` gives the four descendants. The same rules answer `ancestor(X, elsa)`, who are Elsa's ancestors, with Dario, Ada and Carla in some order. The other three programs would need new code for that, because they fix a direction from input to output, whereas a rule only states a relation.

Prolog works backwards from the query. The meaning of the rules can also be computed forwards: start from the facts and add whatever a rule permits until nothing is new.

```python
parent = {(p, c) for p in children for c in children[p]}
ancestor = set(parent)
print(len(ancestor), "facts")
while True:
    new = {(x, y) for x, z in parent for w, y in ancestor if z == w} - ancestor
    if not new:
        break
    ancestor |= new
    print("add", sorted(new))
print(sorted(x for x, y in ancestor if y == "elsa"))
```

```output
4 facts
add [('ada', 'dario'), ('carla', 'elsa')]
add [('ada', 'elsa')]
['ada', 'carla', 'dario']
```

The loop ends because five people allow at most $5 \times 5 = 25$ pairs. The final set has $4 + 2 + 1 = 7$. In Prolog the separation between logic and control is not complete: the order of rules and conditions affects speed and even termination. If the last rule began with `ancestor(Z, Y)`, the standard search strategy could call it forever, although the logical content would be unchanged.

![What each program manipulates while it finds Ada's descendants: the two lists of the imperative loop after each iteration, the objects and the requests they send, the values returned by the functional calls, and the facts deduced in each round by the logic program.](../../../figures/programming-languages/language-concepts/four-paradigms.svg)

## Declarative and imperative

Functional and logic programming are often called **declarative**, because they describe the result more than the steps. The query language [SQL](../../databases/relational-databases/sql.md) belongs to the same family: a query says which rows are wanted and the database chooses how to find them. The distinction is one of degree. The functional definition above still suggests an order of work, and a Prolog programmer thinks about the search.

Declarative also does not mean free. The machine underneath executes instructions that change memory, and somebody, usually the implementer of the language, has to turn descriptions into those instructions well.

## Choosing, and common mistakes

Python ran all the examples except the Prolog text, and most widely used languages likewise support several paradigms. It is therefore safer to say that a *program* is written in a functional style than to file each *language* under one heading. Using the keyword `class` does not make a design object-oriented if all fields are read and written from outside, and using `map` does not make a program functional if the mapped function modifies global variables.

Nor does the choice of paradigm limit what can be computed, for general-purpose languages with unbounded memory: each of the four can simulate the others, as the forward deduction in Python hints. What changes is which mistakes are easy to make, and which changes stay local. An imperative style suits code close to the hardware or built around updating data in place. Objects suit programs with many kinds of long-lived entities. Pure functions suit transformations of data, and logic suits problems given as rules.

The later page on scope and binding explains how a name finds its value in these styles, and [type systems](type-systems.md) shows how a language can check a program's pieces before they run.
