---
id: programming-languages/language-concepts/polymorphism
title: Polymorphism
summary: "One piece of code for many types: overloading, generics and subtyping with dynamic dispatch, and what each one promises."
prerequisites: [programming-languages/language-concepts/type-systems]
tags: [programming-languages, types, object-oriented]
aliases: [polimorfismo, generics, dynamic dispatch]
references:
  - title: "Polymorphism (computer science)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Polymorphism_(computer_science)
    license: CC-BY-SA-4.0
    note: Checked the three kinds of polymorphism, their names, dispatch through a table of functions and monomorphised templates.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A strict [type system](type-systems.md) that gives every function one fixed type soon becomes a burden. The code that reverses a list of integers is, letter for letter, the code that reverses a list of names, yet it would have to be written twice. Polymorphism, from the Greek for "many forms", is the ability of one name or one piece of code to work with several types while the checks remain in force.

The word covers three different mechanisms. **Overloading** gives one name to several pieces of code. **Parametric polymorphism**, or generics, uses one piece of code for all types, without looking at which one it has. **Subtyping** lets a value of a more specific type stand where a more general one is expected. The useful questions are how many bodies of code there are, and when the one to run is chosen.

## Overloading: one name, several bodies

In most languages `+` adds integers with one machine instruction and floating-point numbers with another. The two operations share a symbol and little else. Many languages let programmers do the same with their own functions, here in Java:

```text
static String show(int n)     { return "number " + n; }
static String show(String s)  { return "text " + s; }

show(3)        // the compiler selects the first
show("three")  // the compiler selects the second
```

This is also called **ad hoc** polymorphism, because it covers a list of types chosen one by one, and nothing obliges the bodies to be related. In Java the selection uses the types of the arguments *as known to the compiler*, and is over before the program runs. A call with a type not on the list, and not convertible to one that is, does not compile.

## Generics: one body for all types

A generic function has a type containing variables. The type of a function that returns the first element of a non-empty list is written

$$
\text{first} : \forall T.\; \text{List}\langle T\rangle \to T
$$

and read "for every type $T$, from a list of $T$ to a $T$". It says more than "from a list to something". If the argument is a list of integers the checker knows that the result is an integer, so `first(numbers) - 1` is accepted and `first(names) - 1` is not.

The body cannot use any operation that some types lack, since $T$ might be any type. This restriction gives information in return. Consider a function of type $\forall T.\,\text{List}\langle T\rangle \to \text{List}\langle T\rangle$, in a language where functions are pure, there is no null value and code cannot inspect the type of a value. The function has no way to create a $T$, compare two of them or change one. If it returns normally, each element of its result is one of the elements it received: it may reorder, drop or repeat them, by a scheme that depends only on the length of the list. So from the type alone we know that it cannot, for example, double the numbers.

Often some capability is needed. To find the largest element one must compare, so the type variable gets a bound: "for every $T$ that can be ordered". Java writes such bounds with interfaces, Rust with traits and Haskell with type classes.

Compilers implement generics in two main ways. C++ and Rust normally produce a separate copy of the code for each type used, which runs fast but enlarges the program. Java keeps one copy, which handles all values through references; this is why a Java `List<int>` is not allowed and `List<Integer>` is.

## Subtyping: a value of a more specific type

A type $S$ is a **subtype** of $T$, written $S <: T$, if a value of type $S$ can be used wherever a $T$ is expected. The added typing rule says exactly this:

$$
\frac{\Gamma \vdash e : S \qquad S <: T}{\Gamma \vdash e : T}
$$

If every shape has an area, then `Circle` and `Rectangle` can be subtypes of `Shape`, and a function that adds up the areas of a list of shapes accepts any mixture of the two. Unlike a generic function called on a list of circles, it works on a list whose elements have *different* types.

The function cannot know, when it is compiled, which area formula to use. Each call `s.area()` selects the body from the object that `s` refers to at that moment. This is **dynamic dispatch**. It allows new shapes to be added later without touching, or even recompiling, the function that adds the areas.

## How dynamic dispatch works

A common implementation gives each class one table with the addresses of its methods, and each object a hidden pointer to the table of its class. The position of `area` in the table is the same for every subtype of `Shape`. A call then becomes: follow the pointer to the table, read the entry at the known position, jump there. C has no classes, but the mechanism can be built by hand:

```c
#include <stdio.h>

typedef struct Shape Shape;
typedef struct { int (*area)(const Shape *); const char *name; } Table;
struct Shape { const Table *table; int a, b; };

int square_area(const Shape *s)    { return s->a * s->a; }
int rectangle_area(const Shape *s) { return s->a * s->b; }

const Table square    = { square_area, "square" };
const Table rectangle = { rectangle_area, "rectangle" };

int main(void) {
    Shape shapes[] = { {&square, 3, 0}, {&rectangle, 2, 5}, {&square, 4, 0} };
    int total = 0;
    for (int i = 0; i < 3; i++) {
        int area = shapes[i].table->area(&shapes[i]);
        printf("%s %d\n", shapes[i].table->name, area);
        total += area;
    }
    printf("total %d\n", total);
}
```

```output
square 9
rectangle 10
square 16
total 35
```

The loop contains no `if` on the kind of shape. The areas are $3^2 = 9$, $2\cdot 5 = 10$ and $4^2 = 16$, and their sum is 35. The cost of the flexibility is two extra memory reads and a jump whose target is not fixed, which also makes it harder for a compiler to insert the body of the method directly into the loop.

![The three objects of the C program and the two tables they point to. A call to area follows the pointer in the object, then the entry in the table: both squares share one table, and the loop does not need to know the class.](../../../figures/programming-languages/language-concepts/dispatch-table.svg)

## Static and dynamic choice together

Overloading and dispatch meet in one well-known trap. Suppose that in Java `Cat` extends `Animal`, that both classes define `sound()`, and that two functions `describe(Animal a)` and `describe(Cat c)` exist.

```text
Animal pet = new Cat();
pet.sound();      // Cat's version: chosen at run time from the object
describe(pet);    // describe(Animal): chosen by the compiler from the variable
```

The object is a cat in both lines. The method call looks at the object, while the overloaded function was selected from the declared type of `pet`. A few languages, such as Common Lisp with its object system, choose from the run-time types of all the arguments.

## When subtyping is safe

A subtype must keep the promises of the general type, not merely have methods with the same names. This demand is known as the **Liskov substitution principle**. A `Square` that inherits from a rectangle with a `setWidth` method is a standard failure: code that sets the width to 5 and the height to 4 expects an area of 20, and a square that keeps its sides equal gives 16. If shapes cannot be modified, the problem disappears.

A second question is whether a list of cats is a list of animals. For reading, yes: each element taken out is an animal. For writing, no. If a list of cats could be passed as a list of animals, a function could add a dog to it, and the owner of the list would later take out a "cat" that barks. A list that can be both read and written must therefore be **invariant**: neither is a subtype of the other. Java accepts the conversion for arrays, and has to compensate with a check at run time each time an object is stored in one.

For functions the direction reverses on the argument. Where a function from cats to names is required, one from animals to names will do, since it can handle any cat. In general

$$
(A' \to B') <: (A \to B) \quad\text{if}\quad A <: A' \ \text{and}\ B' <: B.
$$

## Common mistakes

Inheritance and subtyping are often confused. Inheritance reuses code from another class; subtyping is a claim about substitution. Languages such as Java tie them together for classes, but an interface can give subtyping with no code to inherit.

Generics are not the same as using a universal type such as `Object`. A list of `Object` accepts anything, and what comes out must be cast back, with the error postponed to run time. A generic list remembers the element type.

In dynamically checked languages these mechanisms look different. Python lets any object be used if it has the method called, whatever its class, which is known as duck typing; the test happens at the call.

These ideas extend the [type systems](type-systems.md) page, and dispatch is the part of object-oriented [programming](programming-paradigms.md) that makes objects interchangeable. The later page on type inference shows how a compiler finds the most general type, such as $\forall T.\,\text{List}\langle T\rangle \to T$, without being told.
