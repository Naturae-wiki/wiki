---
id: software-engineering/designing-software/modularity-and-abstraction
title: Modularity and abstraction
summary: Dividing a program into parts that hide their decisions behind small interfaces, so that a change stays in one place and each part can be understood alone.
prerequisites: [programming-languages/language-concepts/programming-paradigms]
tags: [software-design, modularity, abstraction]
aliases: [modularità e astrazione, information hiding, occultamento dell'informazione]
references:
  - title: "Structure and Interpretation of Computer Programs, section 2.1.2, Abstraction Barriers"
    author: Harold Abelson, Gerald Jay Sussman, Julie Sussman
    url: https://github.com/sarabander/sicp/blob/master/html/2_002e1.xhtml
    license: CC-BY-SA-4.0
    note: Checked the idea of an abstraction barrier and why confining a representation to few modules makes it cheaper to change.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A large program is hard to work on because a person can keep only a small part of it in mind at once. The remedy is to divide it into parts such that work on one part needs little knowledge of the others. Division alone is not enough: a program cut into fifty files, each relying on the inner details of the rest, is as hard to change as one long file. What matters is what each part is allowed to know. A good part keeps its decisions to itself and offers the others a small, stable description of what it does.

## Modules, interfaces and hidden decisions

A **module** is a unit of a program that can be named and used by other units: a function, a class, a file, a package. Its **interface** is everything a user of the module must know in order to use it correctly. Its **implementation** is everything else. **Abstraction** is the act of describing the module by the first and leaving out the second.

The interface is more than a list of function names and types. It includes the meaning of each operation, the conditions the caller must respect, the errors that can come back, and often a promise about cost. If callers must call `open` before `read`, that rule belongs to the interface even though no type signature shows it.

**Information hiding** is the rule for choosing the modules: list the decisions that are likely to change, such as a file format, a data structure or an outside supplier, and give each one to a single module whose interface does not reveal it. The question is then not "which steps does the program perform?" but "which decisions should be known in one place?".

[Programming paradigms](../../programming-languages/language-concepts/programming-paradigms.md) give different tools for this. Objects hide state behind methods, and functional programs hide a representation behind the functions that build and inspect it. The principle is common to both.

## Why hiding limits the cost of change

Say that module $B$ depends on a decision $d$ if $B$ could stop working when $d$ is altered. Changing $d$ means inspecting the modules that depend on it, and repairing those that break. If $k$ modules depend on $d$, the change concerns up to $k$ modules; if $d$ is hidden inside one module and the interface keeps its meaning, no correct user can have relied on $d$, so $k = 1$.

The same argument bounds the effort of understanding. Among $n$ modules there are $n(n-1)/2$ pairs, and if every pair may share details, each of them is a possible source of surprise. With 10 modules that is 45 pairs. Hidden decisions do not remove the calls between modules, but each call then rests on the interface alone.

The figure applies the count to an invented library program with five modules. In the first design every module parses the loan file itself, so the file format is known in five places. In the second, a storage module owns the format and offers operations such as "loans of this member". Replacing the text file by a database touches five modules in one design and one in the other. The price is an additional module and an additional interface to design.

![Two designs of a library program: on the left five modules each read the loan file directly, so a new file format affects five modules; on the right they call a storage module, which is the one place that knows the format.](../../../figures/software-engineering/designing-software/modularity-hidden-format.svg)

## A worked example: two representations, one interface

A module summarises a stream of whole-number measurements. Its interface has three operations: `add(x)`, `mean()` and `variance()`, the mean squared distance from the mean. The first implementation keeps every value.

```python
class ListSample:
    def __init__(self):
        self._values = []
    def add(self, x):
        self._values.append(x)
    def mean(self):
        return sum(self._values) / len(self._values)
    def variance(self):
        m = self.mean()
        return sum((x - m) ** 2 for x in self._values) / len(self._values)

class RunningSample:
    def __init__(self):
        self._n = self._sum = self._squares = 0
    def add(self, x):
        self._n += 1
        self._sum += x
        self._squares += x * x
    def mean(self):
        return self._sum / self._n
    def variance(self):
        return self._squares / self._n - self.mean() ** 2

def report(sample, data):
    for x in data:
        sample.add(x)
    return sample.mean(), sample.variance()

print(report(ListSample(), [4, 7, 7, 10]))
print(report(RunningSample(), [4, 7, 7, 10]))
```
```output
(7.0, 4.5)
(7.0, 4.5)
```

By hand, the mean is $28/4 = 7$ and the squared distances are $9, 0, 0, 9$, so the variance is $18/4 = 4.5$. The second class stores three numbers instead of all the values. It uses the identity

$$
\frac1n\sum_i (x_i - m)^2 = \frac1n\sum_i x_i^2 - 2m\cdot\frac1n\sum_i x_i + m^2 = \frac1n\sum_i x_i^2 - m^2 ,
$$

which gives $214/4 - 49 = 53.5 - 49 = 4.5$. The function `report` did not change, because it uses the three operations and nothing else. Had it read `sample._values` directly, the new class would have broken it. In Python the leading underscore is a convention that asks users to stay out; other languages enforce the barrier in the compiler.

## What the interface commits you to

The example also shows that an interface is itself a decision, and the most expensive one to change. If it had offered `median()`, the version with three numbers could not have been written, since values with equal count, sum and sum of squares can have different medians: 0, 3, 3 and 1, 1, 4 both have count 3, sum 6 and sum of squares 18, but medians 3 and 1. Every operation added to an interface rules out some implementations, which is a reason to keep interfaces small.

A small interface over a substantial implementation is the profitable case: users learn little and gain much. A module whose interface is as complicated as its body hides nothing, and its users pay for the additional step.

Two older words describe the same balance. **Cohesion** is how closely the contents of one module belong together; **coupling** is how much modules rely on each other. Hiding a decision puts all the code that knows it in one place, which raises cohesion, and removes that knowledge from the others, which lowers coupling.

## Where abstractions leak

An implementation can show through in ways that the interface did not mention. The two classes above agree in the example, but division is rounded, so for the values 0, 0, 1 the two variances already differ in the last digits. The subtraction in `RunningSample` can lose much more accuracy when the variance is small compared with the squared mean. Their cost differs too: `variance()` takes time proportional to the number of values in one class and constant time, for numbers of bounded size, in the other. When such a property matters to callers, it should be stated as part of the interface; when it is not promised, callers should not rely on it.

## Common mistakes

Dividing a program by the order of its steps (read, process, write) tends to spread the data format over all the steps, because each needs it. Exposing a field through a pair of methods that get and set it hides very little, since the representation is still visible in the type. Abstracting too early is the opposite fault: an interface designed for imagined uses, with one implementation and many options, costs understanding and may not fit the second use when it arrives.

[Design patterns](design-patterns.md) are recurring ways to place such barriers inside a program, [software architecture](software-architecture.md) applies the same reasoning to whole systems, and [designing programming interfaces](interface-design-for-programs.md) looks at the interface itself.
