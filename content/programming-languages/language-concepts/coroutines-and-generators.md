---
id: programming-languages/language-concepts/coroutines-and-generators
title: Coroutines and generators
summary: Functions that pause and resume, for lazy sequences and cooperative tasks.
prerequisites: [programming-languages/language-concepts/scope-and-binding, operating-systems/concurrency/event-driven-programming]
tags: [programming-languages, control-flow, concurrency]
aliases: [coroutine, generatori, funzioni generatrici]
references:
  - title: "Structure and Interpretation of Computer Programs, section 3.5"
    author: Abelson, Sussman, Sussman
    url: https://github.com/sarabander/sicp/blob/master/html/3_002e5.xhtml
    license: CC-BY-SA-4.0
    note: Checked that a lazy sequence computes only the elements its consumer demands, interleaving production and use.
  - title: "Operating Systems and Middleware, chapter on threads"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/threads.tex
    license: CC-BY-SA-3.0
    note: Checked the yield operation, by which a thread gives up the processor voluntarily.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An ordinary function call has one entrance: the function starts at the top, runs until it returns, and its local variables are then gone. A coroutine can stop in the middle, hand control back to whoever is running it, and later continue from the same point with its local variables intact. Think of a reader who puts in a bookmark and gives the desk to someone else. Two uses follow. A generator pauses to deliver the next element of a sequence, so elements are computed when asked for. A cooperative task pauses when it has to wait, so that another task can use the processor.

## Suspending and resuming

A suspended computation needs two things in order to continue: the position in the code, and the values of its local variables. Together they form its frame. For ordinary calls, frames can live on a stack, because the call that started last ends first. A coroutine breaks that order, since its caller continues while the coroutine is still unfinished. Its frame must therefore be kept elsewhere, typically in an object on the heap.

In Python, a function whose body contains `yield` is a generator function. Calling it runs none of its body; it creates a generator object in the suspended state, positioned at the start. The operation `next(g)` resumes the body, which runs until one of three things happens:

- it reaches `yield v`: the body is suspended and `next` returns `v`;
- it returns, or reaches the end: the generator is finished, and `next` raises `StopIteration`;
- it raises another exception: this passes to the caller of `next`, and the generator is finished.

A `for` loop calls `next` repeatedly and ends when it sees `StopIteration`.

This is not the same as a [closure](scope-and-binding.md), although both keep variables alive. A closure called again starts at the top of its body; a generator also remembers where it was.

## A lazy pipeline

Generators can be connected, each taking elements from the one before. The following records who does what.

```python
trace = []

def naturals():
    n = 1
    while True:
        trace.append(f"make {n}")
        yield n
        n += 1

def squares(source):
    for x in source:
        trace.append(f"square {x}")
        yield x * x

def even(source):
    for x in source:
        trace.append(f"test {x}")
        if x % 2 == 0:
            yield x

pipeline = even(squares(naturals()))
print(trace)
print(next(pipeline))
print(trace)
```

```output
[]
4
['make 1', 'square 1', 'test 1', 'make 2', 'square 2', 'test 4']
```

Building the pipeline does nothing, as the empty trace shows. The single `next` asks `even` for an element, which asks `squares`, which asks `naturals`. The number 1 travels back up, becomes 1, and fails the test, so `even` asks again. The number 2 becomes 4, passes, and is returned. The remaining elements do not exist yet, and that is why a pipeline may begin with an infinite sequence. A second `next(pipeline)` would continue with "make 3" and return 16.

![The first request to the pipeline, with time running downwards. Requests travel left from the caller to naturals, values travel right; the value 1 is rejected by even, which asks again, and 4 is delivered after the second round.](../../../figures/programming-languages/language-concepts/pull-pipeline.svg)

The memory used is one frame for each stage, plus whatever the stages store, so it does not grow with the number of elements processed. Lists built by each stage would need space proportional to their lengths. The time is about the same if all elements are used, plus a small cost for each suspension, and lower if the consumer stops early.

## Passing values in

Communication can go both ways. The operation `g.send(v)` resumes `g` and makes its pending `yield` expression evaluate to `v`; `next(g)` is the same as `g.send(None)`. Here is a coroutine that maintains a running mean.

```python
def running_mean():
    total = count = 0
    mean = None
    while True:
        x = yield mean
        total += x
        count += 1
        mean = total / count

m = running_mean()
next(m)
print(m.send(10), m.send(20), m.send(3))
```

```output
10.0 15.0 11.0
```

The first `next` is needed to advance to the first `yield`; before that there is no pending expression to receive a value. Then $10/1 = 10$, $(10+20)/2 = 15$ and $33/3 = 11$. The state is held in local variables, with no class and no global variable.

## Cooperative tasks

If tasks are coroutines, a scheduler is a loop. It keeps a queue of tasks that can run, resumes the first until it yields, and puts it back at the end.

```python
from collections import deque

def task(name, steps):
    for i in range(1, steps + 1):
        yield f"{name}{i}"

def run(tasks):
    ready, done = deque(tasks), []
    while ready:
        t = ready.popleft()
        try:
            done.append(next(t))
            ready.append(t)
        except StopIteration:
            pass
    return done

print(run([task("A", 3), task("B", 1), task("C", 2)]))
```

```output
['A1', 'B1', 'C1', 'A2', 'C2', 'A3']
```

All of this happens in one thread. The steps of different tasks are interleaved but no two run at the same instant, so this is concurrency without parallelism, and it does not by itself make a computation faster.

The gain comes from waiting. In [event-driven programming](../../operating-systems/concurrency/event-driven-programming.md) a program registers callbacks and an event loop calls them when data arrives. A sequence of three waits then becomes three functions, with the shared state passed among them by hand. With coroutines the same logic is written as straight-line code: at each wait the task yields to the event loop, saying what it is waiting for, and the loop resumes it when the result is ready. The keywords `async` and `await` of Python, JavaScript and other languages package this idea. An `await` marks a place where the task may be suspended.

## Cooperative and preemptive switching

Threads managed by an operating system can usually be interrupted between almost any two instructions. A coroutine is switched only where it says so. Hence a stretch of code without a suspension point is not interleaved with other tasks of the same event loop, and many of the races that threads suffer cannot occur there. Races do remain across suspension points: if a task reads a balance, awaits, and then writes the balance plus 10, another task may have changed it in the meantime, and that change is lost.

The converse weakness is that one task that does not yield holds up all the others. If a task computes for 2 seconds without suspending, nothing else in that loop runs for 2 seconds. A blocking system call has the same effect.

Languages also differ in how deep a suspension can reach. A Python generator is stackless: only its own frame is saved, so `yield` must appear in the generator's own body, and a helper function that needs to suspend must itself be a generator, called with `yield from` (or `await` for asynchronous functions). Lua's coroutines are stackful: each has a stack of its own, and can be suspended inside nested ordinary calls. This convenience costs memory for a stack per task.

## Common mistakes

A generator can be consumed once. After `list(g)`, a second `list(g)` gives an empty list; to repeat the sequence, call the generator function again.

Calling a generator function and ignoring the result does nothing at all, and the same is true of calling an `async` function in Python without awaiting or scheduling it. Laziness also delays errors and side effects: an invalid argument checked in the body is reported at the first `next`, perhaps far from the call that supplied it. And if a generator reads from a file, the file must still be open when the elements are requested, not merely when the generator is created.

## Connections

The caller and the generator take turns, whereas an [exception](exceptions-and-error-handling.md) leaves a function for good. Generating only what is demanded is a programmable form of the lazy evaluation described in [parameter passing and evaluation strategies](parameter-passing-and-evaluation-strategies.md). A generator that yields each solution of a search is also a compact way of writing backtracking, and the page on [logic programming](logic-programming.md) uses it in this way.
