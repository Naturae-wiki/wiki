---
id: software-engineering/building-software/property-based-testing-and-fuzzing
title: Property-based testing and fuzzing
summary: Letting a machine invent the inputs and checking general properties of the outputs.
prerequisites: [software-engineering/building-software/software-testing, algorithms-and-data-structures/design-techniques/randomised-algorithms]
tags: [software-engineering, testing, randomisation]
aliases: [test basato su proprietà, fuzz testing]
references:
  - title: "Challenges and exceptional cases in testing"
    author: The Turing Way Community
    url: https://github.com/the-turing-way/the-turing-way/blob/main/book/website/reproducible-research/testing/testing-exceptions.md
    license: CC-BY-4.0
    note: Checked only the use of fixed random seeds to make random tests repeatable, and that such tests can be brittle.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A test written by hand covers a case its author thought of, and the author of the code has often thought of the same cases. A computer can supply inputs that nobody thought of, thousands of them. The difficulty moves elsewhere: with a random input nobody has worked out the expected answer. The way round it is to check something that must be true of every answer. Sorting any list must give a list in order; decoding what was encoded must give back the original. **Property-based testing** and **fuzzing** both follow this plan, and differ mainly in how rich the property is and how the inputs are made.

## From examples to properties

An example-based [test](software-testing.md) states that $f(x_0) = y_0$ for one chosen $x_0$. A property states that $P(x, f(x))$ holds for every valid input $x$. The tool draws inputs from a **generator**, evaluates $P$, and stops at the first violation. A violation is a proof that the program or the property is wrong. A run without violations is evidence, not proof.

A few patterns supply most useful properties. A **round trip** says that one operation undoes another, such as decoding after encoding. An **invariant** says that something is preserved: sorting returns a rearrangement of its input. A **reference model** compares a fast implementation with a slow, obvious one. A **metamorphic** property relates two runs, such as the length of a shortest path in an undirected graph, which must not change when the two ends are exchanged.

A property may be true and still too weak. "The output is in order" is satisfied by a sorting function that always returns the empty list. Adding "and it is a rearrangement of the input" determines the result completely for a list of integers.

## A worked example

Run-length encoding replaces each run of equal characters by its length and the character, so `aaabcc` becomes `3a1b2c`. The decoder below assumes that every count is a single digit. The property is the round trip, over strings of the letters a and b.

```python
import random
from itertools import groupby

def encode(s):
    return "".join(f"{len(list(g))}{c}" for c, g in groupby(s))

def decode(t):
    return "".join(int(t[i]) * t[i + 1] for i in range(0, len(t), 2))

def fails(s):
    try:
        return decode(encode(s)) != s
    except (ValueError, IndexError):
        return True

rng = random.Random(1)
for trial in range(1, 1001):
    s = "".join(rng.choice("ab") for _ in range(rng.randrange(61)))
    if fails(s):
        print(trial, len(s), s)
        break
```

```output
57 32 aaaaabaabaabaaabbaabaaaaaaaaaabb
```

The hand-made example `aaabcc` passes, and so did 56 random strings. The 57th contains a run of ten, whose count has two digits, and the decoder misreads it. Fixing the seed of the generator (here 1) makes the run repeatable. The failing input should also be stored as an ordinary test, since a change to the generator alters what a seed produces.

## Shrinking the counterexample

A string of 32 characters hides its lesson. **Shrinking** looks for a smaller input that still fails: propose a simpler variant, keep it if the property is still violated, and repeat until no proposal fails.

```python
def shrink(s):
    for size in (8, 4, 2, 1):
        for i in range(len(s) - size + 1):
            smaller = s[:i] + s[i + size:]
            if fails(smaller):
                print(len(smaller), smaller)
                return shrink(smaller)
    return s

minimal = shrink(s)
print(encode(minimal))
```

```output
24 baabaaabbaabaaaaaaaaaabb
16 baabaaaaaaaaaabb
12 aaaaaaaaaabb
10 aaaaaaaaaa
10a
```

The result, ten equal letters, almost names the bug. The process terminates because each accepted step shortens the string. The result is a local minimum: deleting any one character makes the failure vanish, but a different and shorter failing input could exist in general. Here none does, because a string shorter than ten cannot contain a count of two digits.

![Each row is a failing input kept by the shrinker, starting from the random string of 32 characters. Deletions of 8, 8, 4 and 2 characters leave exactly ten letters a, the shortest input that breaks the decoder; the shaded cells mark a run of at least ten.](../../../figures/software-engineering/building-software/shrinking-run.svg)

## The chance of finding a fault

If each independent random input fails with probability $p$, then $n$ inputs all miss with probability $(1-p)^n$, and the expected number of trials up to the first failure is $1/p$. Everything depends on $p$, and $p$ depends on the generator.

For the generator above, with length uniform from 0 to 60 and two letters, a dynamic programme over the current run length gives $p \approx 0.0218$. About 46 trials are expected, which agrees well with the 57 observed, and 100 trials find the fault with probability $1 - (1 - 0.0218)^{100} \approx 0.89$. Now use 26 letters. For a string of length 60, a run of ten must start somewhere among 51 positions, and each start has probability $26^{-9}$, so by the union bound $p \le 51 \times 26^{-9} \approx 9.4 \times 10^{-12}$. The test would almost never find the fault. The program has not improved; the inputs have become uninteresting. This is why generators deliberately produce repeated values, empty collections, extreme numbers and other special cases, and why one should look at a sample of what they generate.

## Fuzzing and feedback

A **fuzzer** feeds a whole program, typically one that parses files or messages, with a stream of unusual inputs. The property is usually modest: the program must not crash, hang, or trip a run-time check such as one for memory errors. Many fuzzers start from valid sample files and mutate them, because purely random bytes are commonly rejected by the first check.

**Coverage-guided** fuzzers add feedback. The program is instrumented to report which branches it took, and an input that reaches a new branch is kept as a parent for later mutations. A small model shows the effect. Suppose that a fault lies behind four nested tests, each comparing one input byte with a fixed value. Uniform blind guessing succeeds with probability $256^{-4}$, so it needs $256^4 \approx 4.3 \times 10^9$ tries on average. With feedback, suppose each step replaces one of the four bytes, chosen at random, by a random value, and keeps the change only when a new branch is reached. The next byte becomes correct with probability $\tfrac14 \cdot \tfrac1{256} = \tfrac1{1024}$ per step. Starting with all four bytes wrong and ignoring lucky changes, the four stages take $4 \times 1024 = 4096$ steps on average. Feedback turned a product of difficulties into a sum.

The advantage vanishes if the four bytes are compared in a single test, because then partial success opens no new branch. Checksums have this effect, and some fuzzers respond by splitting comparisons or by solving for the required bytes.

## Common mistakes

Repeating the implementation inside the property tests nothing, since both sides share the same error. Discarding most generated inputs with a precondition leaves few real trials: random lists of ten distinct numbers are sorted only once in $10!$ cases, so a test of binary search should sort the list rather than wait. Treating a thousand passes as proof ignores how small $p$ may be. And fuzzing should be run only on software one is entitled to test, in an isolated environment, because the inputs are designed to break things.

These methods extend hand-written tests and do not replace them: a known important case should be tested every time, not with some probability. They rest on the same reasoning as [randomised algorithms](../../algorithms-and-data-structures/design-techniques/randomised-algorithms.md) with one-sided error, where a "no" is certain and a "yes" is only probable. Shrinking is also a debugging method in its own right, while model checking, treated later, replaces sampling by a complete search of the states.
