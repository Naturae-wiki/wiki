---
id: software-engineering/building-software/debugging
title: Debugging
summary: "Finding the cause of a failure by method: reproduce, reduce, bisect and explain."
prerequisites: [software-engineering/building-software/software-testing, algorithms-and-data-structures/searching-and-sorting/binary-search]
tags: [software-engineering, debugging]
aliases: [ricerca degli errori nei programmi, correzione degli errori]
references:
  - title: "Acceptance and Regression Testing"
    author: The Turing Way Community
    url: https://github.com/the-turing-way/the-turing-way/blob/main/book/website/reproducible-research/testing/testing-acceptance-regression.md
    license: CC-BY-4.0
    note: Checked the retesting of repaired bugs and of old behaviour after a change.
  - title: "Writing robust code"
    author: The Turing Way Community
    url: https://github.com/the-turing-way/the-turing-way/blob/main/book/website/reproducible-research/code-quality/code-quality-robust.md
    license: CC-BY-4.0
    note: Checked silent failures, whose symptoms appear away from their cause, and the use of stated assumptions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A program printed 6 where it should have printed −3. The wrong line of code may be thousands of steps before the print statement, and reading the program from the top in the hope of noticing it is slow. Debugging by method treats the search as an experiment. There is a set of places where the cause could be, and each observation should rule out as many of them as possible. The work ends not when the symptom disappears, but when the cause is understood well enough to predict when the failure occurs and when it does not.

## Defect, wrong state, failure

Three things are easily confused. The **defect** is the mistake in the program text. When it is executed under the right conditions it produces a **wrong state**: some variable has a value it should not have. If that state spreads through later computations and reaches the output, users see a **failure**.

Each link can be absent. A defect on a line that is not executed does no harm, and a wrong value that is overwritten before being read leaves no trace. This is why a passing [test](software-testing.md) does not exclude a defect. In the other direction, every failure caused by the program has a chain leading back to a defect, along which each wrong value was computed either from an earlier wrong value or by faulty code from correct ones. Debugging means walking this chain backwards to the step where correct state turned into wrong state.

## Reproduce and reduce

First make the failure happen on demand. Record the input, the program version, the configuration and, if the program uses random numbers, the seed. Then write the failure down as a test that fails now and should pass after the repair.

Some failures appear only in a fraction $q$ of runs, for instance because they depend on the timing of threads. Then one passing run says little. If runs are independent, $n$ runs of the still broken program all pass with probability $(1-q)^n$. For $q = 0.2$ this is $0.0115$ after 20 runs and $0.0092$ after 21, so 21 clean runs are needed before "it is fixed" would be a mistake with a chance below one per cent. Raising $q$, by adding load or delays, saves more time than patience does.

Next reduce the input. Remove half of it; if the failure persists, continue with the rest, otherwise restore that half and try removing another part. Whatever has been removed was not needed for the failure, and a failure on three lines suggests hypotheses that a failure on three thousand lines hides.

## A worked example

The function below reports the median of a list of readings and the change from the first to the last.

```python
def median(values):
    values.sort()
    mid = len(values) // 2
    if len(values) % 2 == 1:
        return values[mid]
    return (values[mid - 1] + values[mid]) / 2

def report(readings):
    m = median(readings)
    change = readings[-1] - readings[0]
    return m, change

print(report([7, 3, 9, 4]))
```

```output
(5.5, 6)
```

The sorted readings are 3, 4, 7, 9, so the median 5.5 is right. The change should be $4 - 7 = -3$, but 6 is printed. The line that computes it is plainly correct, so its inputs must be wrong. **Hypothesis:** the list has changed before that line. **Prediction:** it is right at the start of `report` and wrong after the call to `median`. **Experiment:** look at it at both points.

```python
readings = [7, 3, 9, 4]
print("before", readings)
median(readings)
print("after ", readings)
```

```output
before [7, 3, 9, 4]
after  [3, 4, 7, 9]
```

The state is correct before the call and wrong after it, so the defect lies inside `median`: `values.sort()` reorders the caller's list. The explanation accounts for the number seen, since $9 - 3 = 6$. It also predicts something new, that a list already in increasing order gives a correct report. That prediction holds and shows why the fault could survive casual testing. The repair is `values = sorted(values)`, which makes a new list.

Swapping the two lines of `report` would also have made the output right. That removes this symptom and leaves the defect for the next caller of `median`. A repair belongs where correct state becomes wrong.

## Bisection

The two observations above are the smallest case of a general method. Suppose there is a sequence of points $0, 1, \dots, n$, that point 0 is good and point $n$ is bad, and that each can be checked. Test the middle point $m$ of the current pair. If it is good, it becomes the new good end; if bad, the new bad end. The invariant, as in [binary search](../../algorithms-and-data-structures/searching-and-sorting/binary-search.md), is that the left end is good and the right end is bad. When the ends are neighbours, the right one is a bad point whose predecessor is good.

Each check reduces the distance from $d$ to at most $\lceil d/2 \rceil$, so at most $\lceil \log_2 n \rceil$ checks suffice. The points may be moments during one run, stages of a processing pipeline, or versions of the source. For versions, tools such as `git bisect` automate the search. With 1,000 changes between a good and a bad version, 10 checks find a change that introduced the failure, since $2^9 < 1000 \le 2^{10}$. If the check is a script, nobody needs to be present.

![Bisection over 16 changes, where version 0 is good, version 16 is bad and change 11 introduced the fault. The tests of versions 8, 12, 10 and 11 narrow the interval to the neighbours 10, good, and 11, bad. Shaded cells are still possible culprits before each test.](../../../figures/software-engineering/building-software/bisecting-versions.svg)

What if the points are not neatly good and then bad? Suppose the fault was introduced, repaired and introduced again. The invariant still holds, so bisection still ends at some change from good to bad, but it need not be the first or the last such change. Wrong answers are more serious. A check that fails for an unrelated reason, or an intermittent failure that happens not to occur, sends the search into the wrong half with no later warning. For an intermittent failure, each "good" verdict needs repeated runs, as computed above. Versions that do not build must be skipped, and may leave several suspects.

## Tools for observing state

A debugger stops the program at a chosen line or condition and shows the variables and the chain of active calls. Print statements or a log give less detail but show a whole history, which suits problems spread over time. **Assertions** check assumptions while the program runs: an assertion that a list keeps its order would have stopped the example inside `report`, close to the cause, instead of letting a silent error travel. The earlier a wrong state is noticed, the shorter the chain to walk back.

Observation can disturb what it observes. Printing takes time, and in a program with a [race condition](../../operating-systems/concurrency/race-conditions-and-mutual-exclusion.md) that may be enough to hide the failure. In such cases it helps to record events in memory and print them later, or to use a tool that checks how shared data are accessed.

## Common mistakes

Changing several things at once makes the result impossible to interpret; change one, and undo it if it did not help. Trusting an unverified assumption ("that function works") excludes the guilty part from the search. Stopping when the symptom vanishes, without being able to say why, often means that the fault has only moved. An error message is worth reading in full, but it reports where a problem was noticed, not necessarily where it began.

After the repair, keep the failing test as a regression test, and search the code for the same mistake elsewhere. Property-based testing automates the reduction step, and continuous integration keeps the interval to be bisected short, by checking each change as it arrives.
