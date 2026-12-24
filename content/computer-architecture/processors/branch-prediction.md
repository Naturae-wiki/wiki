---
id: computer-architecture/processors/branch-prediction
title: Branch prediction
summary: Guessing where a program goes next so that the pipeline stays full, how predictors learn from past outcomes, and the price of a wrong guess.
prerequisites: [computer-architecture/processors/pipelining]
tags: [processors, pipeline, performance]
aliases: [predizione dei salti, previsione delle diramazioni, branch predictor]
references:
  - title: "The RISC-V Instruction Set Manual, Volume I: RV32I Base Integer Instruction Set"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/rv32.adoc
    license: CC-BY-4.0
    note: Checked the static rule (backward taken, forward not taken), return-address stack hints for x1 and x5, and the remarks on conditional moves.
  - title: "Efficient Trace for RISC-V: branch trace"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/debug-trace/trace-branch.adoc
    license: CC-BY-4.0
    note: Checked a table of two-bit predictors indexed by low address bits, whose prediction changes after two failures.
  - title: "Dive into Deep Learning: Hardware"
    author: Zhang, Lipton, Li and Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_computational-performance/hardware.md
    license: CC-BY-SA-4.0
    note: Checked the typical cost of a mispredicted branch, 15 to 20 cycles.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A pipelined processor starts a new instruction before the previous ones have finished. At a conditional branch this creates a problem of knowledge: the instruction to start next depends on a comparison that has not been made yet. The processor could wait, and lose some cycles at every branch. Instead it guesses. It continues along the more likely path, and when the comparison is finally made it either finds that the work was useful or throws it away. Since most branches in most programs behave much as they did before, a small memory of past outcomes makes the guess right most of the time.

## The price of a wrong guess

In a [pipeline](pipelining.md), let the outcome of a branch be known $p$ cycles later than would be needed to fetch the right successor without a gap. If the guess was right, nothing is lost. If it was wrong, the instructions fetched in those $p$ cycles are on the wrong path. They must be **flushed**, that is, turned into bubbles before they change a register or the memory, and fetching restarts at the correct address. The loss of $p$ cycles is the **misprediction penalty**.

Let $b$ be the fraction of executed instructions that are conditional branches and $m$ the fraction of those that are mispredicted. On average each instruction carries $b\,m\,p$ lost cycles, so

$$
\text{CPI} = \text{CPI}_0 + b\,m\,p
$$

where $\text{CPI}_0$ is the value with perfect prediction. In a classic five-stage pipeline that decides branches in the execute stage, $p = 2$. Longer pipelines, built for faster clocks, have larger penalties, and 15 to 20 cycles are typical of large modern cores.

Take, for illustration, $b = 0.2$, $p = 15$ and $\text{CPI}_0 = 1$. Waiting at every branch is like $m = 1$ and gives $1 + 0.2 \times 15 = 4$ cycles per instruction. With $m = 0.05$ the result is $1.15$. If the processor starts four instructions per cycle, so that $\text{CPI}_0 = 0.25$, the same predictor gives $0.25 + 0.15 = 0.40$: three eighths of the time is lost to wrong guesses, although 95% of them are right. The wider and deeper the pipeline, the more accuracy is worth.

## Rules without memory

A **static** prediction does not depend on what the branch did earlier in the run. The simplest is to assume that no branch is taken, because the next instruction in memory is already on its way. A better rule looks at the direction. A branch that jumps backwards usually closes a loop and is taken on every pass except the last; a forward branch often skips over a rare case. The RISC-V manual tells compilers to assume *backward taken, forward not taken*, at least for the first encounter with a branch, and to arrange the code so that the common path is the one without jumps.

## Learning from the past

A **dynamic** predictor keeps a table in the processor, indexed by some low bits of the address of the branch. The simplest entry is one bit: the last outcome. The next prediction is that the branch does the same again.

Consider the branch at the bottom of a loop with four passes, which is executed again and again. Its outcomes are T, T, T, N (three times taken, then not taken), repeated. The last-outcome predictor is wrong at the N, as might be expected, and then *again* at the first T of the next execution, because it has just recorded an N. One exceptional event costs two mistakes.

The usual repair is a **two-bit saturating counter**. It holds a value from 0 to 3, goes up by one when the branch is taken and down by one when it is not, and stops at the ends. The prediction is "taken" for 2 and 3. From state 3, a single N leads to 2, which still predicts taken, and the following T restores 3. In the steady state a loop with $n \ge 3$ passes thus costs one misprediction per execution instead of two: $m = 1/n$ against $2/n$. For the loop above that is 25% against 50%.

The counter has its own worst case, which is why loops of two passes were left out. If the outcomes alternate T, N, T, N and the counter starts at 1, the first T is mispredicted and moves it to 2, the N is mispredicted and moves it back to 1, and so on: every prediction is wrong, although the pattern could hardly be simpler.

## Using the history

The alternating branch shows what is missing. The table remembers how *often* the branch is taken, not in what *order*. A **history-based** predictor records the last $k$ outcomes in a shift register and uses them to select a counter, so that there are up to $2^k$ counters for one branch, each learning what follows one particular history.

For T, T, T, N repeated, take $k = 3$. After the start-up the possible histories, oldest outcome first, are TTT, TTN, TNT and NTT. The first is always followed by N and the others by T. Each counter sees a constant outcome, and once trained the predictor makes no mistakes. With $k = 2$ this fails: the history TT is followed once by T and once by N. In general a loop with a fixed number of passes $n$ is learnt completely if $k \ge n - 1$, for then the history that precedes the exit, $n-1$ times T, occurs nowhere else.

![Predictions for the outcomes T, T, T, N repeated four times. The last-outcome predictor errs twice in each group, the two-bit counter once in each group after a wrong start, and the predictor with three outcomes of history errs only while its counters are being trained.](../../../figures/computer-architecture/processors/branch-predictor-trace.svg)

This program reproduces the comparison over 100 executions of the loop. Without history ($k=0$) the third function is just the two-bit counter.

```python
def errors_last(outcomes):
    previous, errors = 0, 0
    for taken in outcomes:
        errors += previous != taken
        previous = taken
    return errors

def errors_history(outcomes, k):
    counters, history, errors = {}, (0,) * k, 0
    for taken in outcomes:
        c = counters.get(history, 1)
        errors += (c >= 2) != bool(taken)
        counters[history] = min(3, c + 1) if taken else max(0, c - 1)
        history = (history + (taken,))[1:] if k else ()
    return errors

loop = [1, 1, 1, 0] * 100
print("last outcome", errors_last(loop))
for k in (0, 2, 3):
    print("history", k, errors_history(loop, k))
```

```output
last outcome 200
history 0 101
history 2 203
history 3 5
```

Two bits of history do worse than none here: the counter for TT swings between 1 and 2 and is wrong both times. The history can also be **global**, shared by all branches. Then one branch can be predicted from another: after `if (x < 0)` was taken, a later `if (x > 100)` on the same `x` will not be. Real predictors combine several tables with different history lengths and learn which to trust.

## Where to, as well as whether

A prediction of "taken" is of no use without the target address, which is needed when the branch is fetched, before it has even been decoded. A **branch target buffer** is a small cache, indexed by the address of an instruction, that stores where the jump at that address went last time. It serves unconditional jumps too, and for indirect jumps, whose target comes from a register, the last target is itself only a guess.

Function returns are the awkward case. The same return instruction goes back to a different place for each caller. The processor therefore keeps a **return-address stack**: a call pushes the address after itself, and a return pops its prediction. In RISC-V a call is recognised by its use of `x1` or `x5` for the link. The stack is small, and recursion deeper than its size loses the oldest entries.

## What programs can do

Prediction depends on the data. Run `if (x >= 128) sum += x;` over 10,000 random bytes, and no predictor based on earlier outcomes can be expected to do better than half right. Sort the bytes first and the branch is N for the first half and T for the second; a two-bit counter then makes about two mistakes in all. The instructions executed are nearly the same, and the times can differ several-fold.

If the condition is truly unpredictable, one can compute without a branch, for instance by multiplying `x` by the result of the comparison, 0 or 1, and adding it every time. A branch turned into arithmetic cannot be mispredicted, but the work of both cases is always done, and the result has to wait for the comparison. For a well-predicted branch this can be slower.

## Common mistakes

- **Thinking that a wrong guess gives wrong results.** Prediction affects only time. Registers and memory are updated as if the wrong path had never been entered. Traces do remain in the caches, however, and attacks such as Spectre use them to infer secret data.
- **Reading 95% accuracy as a 5% loss.** The loss is $b\,m\,p$ relative to $\text{CPI}_0$. In the example above the running time grew by 15% on one machine and by 60% on the other.
- **Counting misses per branch and per instruction as one figure.** With $b = 0.2$, a rate of 5% per branch is 1% per instruction, or 10 per thousand instructions.
- **Assuming one entry per branch.** The table is finite and often has no tags, so two branches can share an entry and disturb each other.

## Connections

Prediction removes most of the control hazards left open by [pipelining](pipelining.md), and it enters the [performance equation](processor-performance.md) through the CPI. It is also what makes the next step possible. A processor that looks for work among hundreds of instructions ahead has to pass many undecided branches, which is the setting of [out-of-order execution](out-of-order-execution.md).
