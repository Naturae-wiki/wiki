---
id: software-engineering/designing-software/design-patterns
title: Design patterns
summary: Named solutions to recurring design problems, shown with strategy, observer and adapter in one small program.
prerequisites: [software-engineering/designing-software/modularity-and-abstraction, programming-languages/language-concepts/polymorphism]
tags: [software-design, design-patterns, object-oriented]
aliases: [design pattern, schemi di progettazione]
references:
  - title: "Structure and Interpretation of Computer Programs, section 3.3.4, A Simulator for Digital Circuits"
    author: Harold Abelson, Gerald Jay Sussman, Julie Sussman
    url: https://github.com/sarabander/sicp/blob/master/html/3_002e3.xhtml
    license: CC-BY-SA-4.0
    note: Checked that wires keep a list of registered procedures and run each one when the signal changes, the observer mechanism.
  - title: "Structure and Interpretation of Computer Programs, section 1.3.1, Procedures as Arguments"
    author: Harold Abelson, Gerald Jay Sussman, Julie Sussman
    url: https://github.com/sarabander/sicp/blob/master/html/1_002e3.xhtml
    license: CC-BY-SA-4.0
    note: Checked passing the varying step of a computation as a procedure, the mechanism of strategy.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Programs in quite different fields run into the same design problems. One step of a computation must be replaceable. A change in one object must reach others that it should not know about. A useful component has the wrong interface. A design pattern is a known arrangement of parts for such a problem, with a name. The name matters as much as the arrangement: "make the smoothing rule a strategy" tells a colleague the structure, its purpose and its usual costs in one phrase.

## What a pattern consists of

A **design pattern** describes a problem that recurs, the context in which it arises, an arrangement of modules that solves it, and the consequences of adopting it. It is not a piece of code to copy, nor a library. The same pattern looks different in different languages and programs, and what stays constant is who knows what.

The three patterns here share one mechanism. Each separates a part that is stable from a part that varies, puts an interface between them, and lets the stable part work with the varying one through that interface only. This is [information hiding](modularity-and-abstraction.md) applied to a particular decision, and it relies on [polymorphism](../../programming-languages/language-concepts/polymorphism.md): the caller names an operation, and the object present at run time supplies the behaviour.

The running example is an invented greenhouse monitor. It reads a temperature, smooths the readings, and tells the interested parts of the program. The specification leaves three things open: which probe is used, how readings are smoothed, and who wants to know.

## Adapter: the right function, the wrong interface

The monitor is written for sources with a method `celsius()`. The probe that was bought comes with a class offering `read_f()`, in degrees Fahrenheit, and that class cannot be changed. An **adapter** is an object that has the interface the client expects, holds the existing object, and translates each call: here $C = (F - 32)\cdot\frac{5}{9}$.

The gain can be counted. Suppose there are $m$ clients that need temperatures and $n$ probes with different interfaces. If each client handles each probe, there are $mn$ translations to write. With one agreed interface and one adapter for each probe there are $n$. For $m = 4$ and $n = 3$ this is 12 against 3.

An adapter can translate names, units and argument order, but it cannot supply information that is missing. If the probe reports whole degrees, the adapter does not make it more precise.

## Strategy: a replaceable step

The probe sometimes produces a single wild reading. One remedy is to use the median of the last three values, but another greenhouse may prefer the latest value unchanged. Writing the choice as an `if` inside the monitor would mean editing the monitor for each new rule. With the **strategy** pattern, the rule is an object or function given to the monitor, which calls it without knowing which one it has.

In a language with first-class functions a strategy is often just a function passed as an argument. A class is useful when the strategy has its own settings or several operations.

## Observer: telling parts you do not know

An alarm, a display and a log all depend on the temperature. If the monitor called each by name, it would depend on all of them and change with every addition. With the **observer** pattern, the monitor (the *subject*) keeps a list of functions to call and offers an operation to add one. When its value changes, it calls each of them. The dependency has been reversed: the alarm knows the monitor, and the monitor knows only that it has a list of things to call.

The same mechanism drives simulators of digital circuits: each wire keeps a list of procedures, and a change of its signal runs them, so that the gates attached to it recompute their outputs.

## The three patterns in one program

```python
from statistics import median

class FahrenheitProbe:                    # supplied, cannot be changed
    def __init__(self, readings):
        self._readings = iter(readings)
    def read_f(self):
        return next(self._readings)

class CelsiusAdapter:
    def __init__(self, probe):
        self._probe = probe
    def celsius(self):
        return (self._probe.read_f() - 32) * 5 / 9

class Monitor:
    def __init__(self, source, smooth):
        self._source, self._smooth = source, smooth
        self._history, self._observers = [], []
    def subscribe(self, observer):
        self._observers.append(observer)
    def step(self):
        self._history.append(self._source.celsius())
        value = self._smooth(self._history[-3:])
        for observer in self._observers:
            observer(value)

def run(smooth):
    log, alarms = [], []
    probe = FahrenheitProbe([68, 68, 104, 68, 86, 86])
    monitor = Monitor(CelsiusAdapter(probe), smooth)
    monitor.subscribe(log.append)
    monitor.subscribe(lambda t: alarms.append(len(log)) if t > 28 else None)
    for _ in range(6):
        monitor.step()
    return log, alarms

print(run(lambda last: last[-1]))
print(run(median))
```
```output
([20.0, 20.0, 40.0, 20.0, 30.0, 30.0], [3, 5, 6])
([20.0, 20.0, 20.0, 20.0, 30.0, 30.0], [5, 6])
```

The readings 68, 104 and 86 °F become 20, 40 and 30 °C. With the latest value, the alarm for temperatures above 28 °C sounds at step 3 because of one wild reading. With the median of the last three, step 3 sees 20, 20, 40 and gives 20, while step 5 sees 40, 20, 30 and gives 30, so the real rise is still reported at steps 5 and 6. The class `Monitor` was the same in both runs.

![The parts of the greenhouse monitor, with each pattern marked on the connection it governs, above the values at each of the six steps: the wild third reading raises the alarm with the latest-value strategy and not with the median.](../../../figures/software-engineering/designing-software/patterns-greenhouse.svg)

## What each pattern costs

Every pattern adds an indirection, and a reader of `Monitor` can no longer see which smoothing rule runs without finding where the monitor was built. Observers have further traps. The alarm above counts steps by the length of the log, so it works only because the log subscribed first: a hidden dependence on order, which a sound design would avoid by passing the step number along. An observer that raises an exception prevents the later ones from being called, unless the subject handles it. An observer that is never removed stays reachable from the subject and is kept in memory with it. And an observer that changes the subject can start a cycle of notifications.

The test for using a pattern is therefore whether the variation is real. If there is one smoothing rule and no sign of a second, a direct call is simpler, and it can be replaced later.

## Common mistakes

Strategy and adapter can look alike in a diagram, since both are an object behind an interface. They differ in purpose: strategies are alternatives designed for one interface, while an adapter reconciles an interface that already exists. Another error is to count patterns as a measure of quality, when they are answers to problems the program may not have. It is also a mistake to expect the textbook class diagram in every language: where functions are values, several patterns shrink to a parameter.

At the scale of whole systems the observer idea returns as event-driven design, discussed in [software architecture](software-architecture.md). Moving existing code towards a pattern in small safe steps is a matter of [refactoring](../building-software/refactoring-and-technical-debt.md).
