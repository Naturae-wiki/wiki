---
id: programming-languages/compilers/just-in-time-compilation
title: Just-in-time compilation
summary: Compiling the busy parts of a program while it runs, with guesses that may be undone.
prerequisites: [programming-languages/compilers/code-optimisation]
tags: [compilers, optimisation, virtual-machines]
aliases: [compilazione just-in-time, compilazione al volo, JIT]
references:
  - title: "The RISC-V Instruction Set Manual, Volume I, Zifencei Extension for Instruction-Fetch Fence"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/zifencei.adoc
    license: CC-BY-4.0
    note: Checked that newly written instructions need FENCE.I before they are sure to be fetched, on the same hart only, and the remark on JIT compilers.
  - title: "Dive into Deep Learning, Compilers and Interpreters"
    author: Zhang et al.
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_computational-performance/hybridize.md
    license: CC-BY-SA-4.0
    note: Checked that frameworks such as PyTorch and TensorFlow compile a model's computation just in time.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A compiler that works before the program starts has plenty of time but knows little: not which functions will be busy, nor what values will arrive. An interpreter starts at once and sees every value, but pays for decoding the program again at each step. A **just-in-time compiler**, or JIT, combines the two. Typically the program begins in an interpreter, which counts what is used often. The busy parts are translated to machine code while the program runs, and the observations made so far guide the translation. Some of these observations are only guesses about the future. The compiled code therefore checks them, and returns to the interpreter when one fails.

## When is it worth compiling?

Compiling costs time that the user is waiting for. Let one call of a function cost $I$ in the interpreter and $C < I$ when compiled, and let compiling cost $K$. After $n$ calls, interpreting has cost $nI$, and compiling at the start costs $K + nC$. The second is cheaper when

$$
n > n_0 = \frac{K}{I - C} .
$$

With invented costs $I = 50$, $C = 10$ and $K = 1000$ microseconds the limit is $n_0 = 1000/40 = 25$ calls. The difficulty is that nobody knows $n$ in advance. A function called once should be left alone, and a function called a million times should be compiled immediately.

There is a simple rule that never does badly: interpret the first $n_0$ calls, and compile if there is another one. In this model it costs less than twice what a clairvoyant would pay, who knows $n$ and picks the better plan.

*Proof.* Take $n_0$ to be whole; otherwise round it down, and the excess computed below only becomes smaller. If $n \le n_0$, the rule interprets throughout, and so would the clairvoyant: the costs are equal. If $n > n_0$, the clairvoyant compiles at the start and pays $K + nC$. The rule pays

$$
n_0 I + K + (n - n_0)\,C = (K + nC) + n_0 (I - C) = (K + nC) + K .
$$

The excess is exactly $K$, which is less than $K + nC$. So the ratio is below $2$. $\square$

With the numbers above, 26 calls cost $25\cdot50 + 1000 + 10 = 2260$ by the rule and $1260$ at best, a ratio of $1.79$. For 100 calls the figures are $3000$ and $2000$, a ratio of $1.5$. For 10 000 calls the ratio is $1.01$: the excess stays at $K$ and loses importance.

![Total cost against the number of calls for the three plans in the example. The rule follows the interpreter for 25 calls, pays once for compiling, and then runs parallel to the plan that compiled at the start, exactly 1000 microseconds above it.](../../../figures/programming-languages/compilers/jit-break-even.svg)

## Levels of effort

Real systems often use more than one compiler. A quick one produces mediocre code; a slow one applies the transformations of [code optimisation](code-optimisation.md) thoroughly. Suppose the slow one costs $12\,000$ and brings a call down to $2$. Compared with the quick code at $10$ per call it pays off after another $12\,000/8 = 1500$ calls. The same reasoning applies at each level, so a function climbs from interpreter to quick code to optimised code as its counter grows. The compilation can run on another processor core while the old version continues to serve.

Counting calls is not enough. A program may call one function once and spend an hour in its loop. The backward jump of a loop is therefore counted as well, and when it becomes busy, the running activation must change from the interpreter's representation to that of compiled code in the middle of the loop. This is called *on-stack replacement*: the current values of the local variables are copied to the places where the machine code expects them.

## Guessing with a safety check

The larger gains come from information that is not in the program text. In a language without static types, `a + b` may mean the addition of integers or the joining of strings. General code must look at both types each time. If the interpreter has seen only integers in this place, the compiler can produce code for integers alone, preceded by a test, the **guard**. When the guard fails, execution is handed back to the interpreter, which can deal with every case. This return is called **deoptimisation**.

A guess can also concern a value. Take the expression `price * (100 + rate) // 100`, where the rate has been 20 in every call so far. Specialised to that value, $100 + 20$ is computed at compile time.

```python
import operator
OPS = {"+": operator.add, "*": operator.mul, "//": operator.floordiv}
tree = ("//", ("*", "price", ("+", 100, "rate")), 100)

def interpret(e, env):
    if isinstance(e, tuple):
        return OPS[e[0]](interpret(e[1], env), interpret(e[2], env))
    return env[e] if isinstance(e, str) else e

def specialise(e, known):                      # known: the guessed values
    if not isinstance(e, tuple):
        return known.get(e, e)
    a, b = specialise(e[1], known), specialise(e[2], known)
    if isinstance(a, int) and isinstance(b, int):
        return OPS[e[0]](a, b)                 # constant folding
    return (e[0], a, b)

def source(e):
    return f"({source(e[1])} {e[0]} {source(e[2])})" if isinstance(e, tuple) else str(e)

calls, compiled = 0, None
def run(price, rate):
    global calls, compiled
    calls += 1
    if compiled and rate == 20:                # the guard
        return "compiled", compiled(price)
    if compiled:
        compiled, calls = None, 0              # deoptimise, count again
    elif calls == 3 and rate == 20:
        text = source(specialise(tree, {"rate": 20}))
        compiled = eval("lambda price: " + text)
        print("generated:", text)
    return "interpreted", interpret(tree, {"price": price, "rate": rate})

for price, rate in [(50, 20), (80, 20), (30, 20), (70, 20), (70, 10), (70, 20)]:
    print(price, rate, *run(price, rate))
```

```output
50 20 interpreted 60
80 20 interpreted 96
generated: ((price * 120) // 100)
30 20 interpreted 36
70 20 compiled 84
70 10 interpreted 77
70 20 interpreted 84
```

The toy generates Python text rather than machine code and has the guessed value written into it, but the steps are the real ones. Three calls are observed, code is generated with one operation fewer, the fourth call uses it, and the fifth violates the guess. The compiled function would have returned $70 \cdot 120 // 100 = 84$, which is wrong for a rate of 10; the guard sends the call to the interpreter, and the answer is 77.

## Why the result stays correct

An optimised version has to behave like the original for every input. Specialised code satisfies a weaker statement: it agrees with the original for every input *that passes the guard*. The interpreter covers the remaining inputs. Since each call goes to one or the other, the combination is right for all inputs, whether the guess was good or bad. A bad guess costs time, not correctness.

This needs care when a guard sits in the middle of a function. Part of the work is already done, perhaps with a visible effect such as printed output, and starting over would repeat it. The compiler therefore records, for each guard, how to rebuild the interpreter's state at that point: which register or stack slot holds which variable, and which instruction comes next. The interpreter continues from there.

A guess that fails again and again is expensive, because the system compiles, falls back and compiles once more. Practical systems remember the failure and generate more general code the next time.

## Writing code at run time

The generated instructions are first of all data, written by store instructions. A processor may keep separate caches for data and instructions, and does not necessarily notice that an address it has already fetched now holds something else. On RISC-V a program must execute the instruction `FENCE.I` before its own processor core is sure to fetch the new instructions, and other cores have to do the same for themselves. Forgetting this gives errors that appear on some machines and not on others.

Memory that is writable and executable at the same moment is also convenient for an attacker, who may turn a memory error into foreign code. Many systems therefore keep a page either writable or executable, and change its permission after the code is written. Some platforms forbid run-time code generation for ordinary applications altogether.

## Common mistakes

**"A JIT is always faster than an interpreter."** For short runs the compilation is not repaid. A command that finishes in a few milliseconds may never reach the first threshold.

**"Compiled ahead is always faster than compiled just in time."** The ahead-of-time compiler has more time, the JIT has more knowledge. A guess that holds can remove work that the other must leave in. Which effect wins depends on the program.

**Measuring the warm-up.** A benchmark that times the first calls measures the interpreter and the compiler. One that ignores them hides a cost that users feel. Both numbers should be reported.

**Confusing the guard with a proof.** An optimisation based on data-flow analysis holds in every execution. One based on observation holds until the guard says otherwise, and is unsound without it.

## Connections

The page combines the two approaches compared in [compilers and interpreters](compilers-and-interpreters.md). Quick compilers favour cheap methods of [register allocation](register-allocation.md) over careful ones, because their own running time counts. The technique is also used outside general-purpose languages: machine learning frameworks compile the computation described by a model when it is first run or on request. In hardware, [branch prediction](../../computer-architecture/processors/branch-prediction.md) follows the same plan of guessing from the past, checking, and undoing.
