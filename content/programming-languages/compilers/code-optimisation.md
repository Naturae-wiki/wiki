---
id: programming-languages/compilers/code-optimisation
title: Code optimisation
summary: Transforming a program into a faster one that behaves the same, using intermediate code, control-flow graphs and data-flow analysis.
prerequisites: [programming-languages/compilers/parsing]
tags: [compilers, optimisation, data-flow-analysis]
aliases: [ottimizzazione del codice, analisi del flusso dei dati, compiler optimization]
references:
  - title: "Data-flow analysis"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Data-flow_analysis
    license: CC-BY-SA-4.0
    note: Checked the backward equations for live variables, the iterative algorithm, its termination argument and the need for conservative results.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Programs contain work that nobody needs. Some of it is written on purpose, because `2 * 3` explains more than `6`. Much of it is created by the compiler itself, which translates each construct separately and does not notice that two of them compute the same thing. An optimiser removes such work. The name promises too much: the result is seldom the best possible program, just a better one. What must be guaranteed is the other half of the bargain, that the new program behaves like the old one for every input.

So each optimisation has two parts. An **analysis** proves a fact, such as "the value of `k` is never used again". A **transformation** relies on the fact, and deletes the assignment to `k`.

## Intermediate code and its graph

The tree made by the [parser](parsing.md) is first turned into **three-address code**: a list of simple instructions such as `u = t * k`, with at most one operation each, plus jumps. New names are invented for intermediate results. This code depends little on the source language or on the processor.

The list is then divided into **basic blocks**. A block is a run of instructions that is entered only at its first and left only at its last, so if one of them is executed, all are (unless one stops the program). The blocks are the nodes of the **control-flow graph**. There is an edge from $B$ to $C$ if $C$ may be executed directly after $B$.

Our example has the parameters `n`, `w` and `h`. In a high-level notation it is

```text
s = 0
for i = 0 to n - 1:
    k = 2 * 3
    s = s + (w * h) * k
    s = s + w * h
return s
```

![The control-flow graph of the example before and after optimisation. Above each block are the variables that are live at its entry. The body of the loop, B3, shrinks from eight instructions to four, and two instructions have moved to B1, where they run once.](../../../figures/programming-languages/compilers/loop-before-after.svg)

## Five transformations on one loop

**Constant folding.** `k = 2 * 3` has known operands, so the compiler does the multiplication and writes `k = 6`.

**Constant propagation.** Every path to `u = t * k` passes through `k = 6`, and nothing in between changes `k`. The instruction becomes `u = t * 6`.

**Common subexpression elimination.** `v = w * h` computes what `t = w * h` has just computed. Between them there is no assignment to `w`, `h` or `t`, so the second product can be replaced by a copy, `v = t`. Propagating the copy turns `s = s + v` into `s = s + t`.

**Dead code elimination.** After these steps nobody reads `k` or `v`. Their assignments have no other effect and are deleted.

**Loop-invariant code motion.** `t = w * h` gives the same value in every round, because the loop assigns neither `w` nor `h`. It can move to B1, in front of the loop. After that `u = t * 6` is invariant too, and follows.

None of the steps is impressive alone. They work because each prepares the next: without propagation `k` would not be dead, and without moving `t` one could not move `u`.

**What is gained.** Count executed instructions. B2 runs $n + 1$ times, B3 runs $n$ times, the others once. Before, the total is $2 + (n + 1) + 8n + 1 = 9n + 4$. After, it is $4 + (n + 1) + 4n + 1 = 5n + 6$. For $n = 100$ that is 904 against 506. For $n = 0$ it is 4 against 6: the optimised program is *slower*, because it computes products that are never used. The compiler bets that loops usually run more than once. Counting instructions is also only a rough guide to time, since a multiplication can take longer than an addition.

## Live variables

"Nobody reads `k`" needs a precise meaning, for programs with branches and loops. A variable $x$ is **live** at a point of the program if there is a path in the control-flow graph from that point to an instruction that reads $x$, with no assignment to $x$ on the way. An assignment to $x$ is dead if $x$ is not live directly after it. If the instruction has no other effect, it can go.

For a block $B$ let $\text{use}(B)$ be the variables that $B$ reads before any assignment to them in $B$, and $\text{def}(B)$ those that it assigns. With $\text{in}(B)$ and $\text{out}(B)$ for the variables live at entry and exit,

$$
\text{out}(B) = \bigcup_{C \text{ after } B} \text{in}(C), \qquad
\text{in}(B) = \text{use}(B) \cup (\text{out}(B) \setminus \text{def}(B)) .
$$

The first equation says that a path leaving $B$ continues in some successor. The second says that a variable is live at the entry if $B$ itself reads it first, or if it is needed later and $B$ does not overwrite it. Information flows backwards, from the reads to the earlier code.

Because of the loop the equations are circular: $\text{in}(B2)$ depends on $\text{in}(B3)$, which depends on $\text{in}(B2)$. They are solved by iteration. Start with empty sets, and apply the equations again and again until nothing changes. The program does this for the example after folding and propagation, when `k` and `v` have become useless.

```python
code = {                                     # (variable assigned, variables read)
    "B1": [("s", ""), ("i", "")],
    "B2": [("", "in")],
    "B3": [("k", ""), ("t", "wh"), ("u", "t"), ("s", "su"),
           ("v", "t"), ("s", "st"), ("i", "i")],
    "B4": [("", "s")]}
after = {"B1": ["B2"], "B2": ["B3", "B4"], "B3": ["B2"], "B4": []}

def backwards(block, live):
    """Live variables at the entry, and the dead assignments, given those at the exit."""
    dead = []
    for target, reads in reversed(code[block]):
        if target and target not in live:
            dead.append(target)
        live = (live - {target}) | set(reads)
    return live, dead

live_in = {b: set() for b in code}
changed = True
while changed:
    changed = False
    for b in ["B4", "B3", "B2", "B1"]:
        out = set().union(*(live_in[c] for c in after[b]))
        new, dead = backwards(b, out)
        changed |= new != live_in[b]
        live_in[b] = new
        print(f"{b}: {''.join(sorted(new)) + (' dead ' + ''.join(dead) if dead else ''):16}", end="")
    print()
```

```output
B4: s               B3: hisw dead isvk  B2: hinsw           B1: hnw             
B4: s               B3: hinsw dead vk   B2: hinsw           B1: hnw             
B4: s               B3: hinsw dead vk   B2: hinsw           B1: hnw             
```

Each line is one pass over the blocks, taken from the last to the first because information flows that way. In the first pass B3 believes that nothing is needed after it. It therefore takes the last assignment to `s` and the one to `i` for dead, which is wrong. The second pass sends the needs of B2 round the loop, and the third changes nothing. Only this final answer may be used: `v` and `k` are dead.

A check: at the entry of B1 the live variables are `h`, `n` and `w`, exactly the parameters. A local variable in that set would be one that might be read before it has a value.

**Why the iteration ends, and is right.** The right-hand sides are monotone: larger sets on the right give larger sets on the left. Starting from empty sets, the sets can therefore only grow from pass to pass. With $b$ blocks and $v$ variables there are at most $bv$ additions, so at most $bv$ passes change something, and one more notices the end. Each variable added is justified by a real path to a read, by induction on the additions. Conversely, when nothing changes any more the equations hold, and following a path backwards from a read to the point where $x$ is live shows that $x$ is in every set along it.

## The safe side

Liveness speaks of paths in the graph, and some of those paths may never be taken when the program runs. Whether a given instruction is ever reached cannot be decided by any algorithm for all programs. An analysis must therefore err in the direction that does no harm. A variable wrongly called live costs a useless instruction. A variable wrongly called dead costs a wrong result.

The same care limits the transformations. Moving `w * h` out of the loop was allowed because an unnecessary product does no harm here. With `w / h` instead, and $n = 0$, the original program never divides, while the changed one could stop with a division by zero. Such an instruction may be moved only if it is certain to run anyway or cannot fail.

## Common mistakes

**Treating computer numbers like real ones.** Replacing `x * 0` by `0` is right for integers, but in floating point `x` may be infinite or not a number, and then the product is not zero.

**Forgetting that memory has several names.** If `p` and `q` may point to the same place, a write through `p` destroys what is known about the value behind `q`. Unless the analysis can exclude it, a value read through `q` must be read again.

**Expecting a better algorithm.** The transformations above improve constant factors. A compiler will not normally replace a quadratic sorting method by a faster one.

**Relying on behaviour the language does not define.** "Behaves the same" refers to the rules of the source language. In C a program whose signed integers overflow has no guaranteed meaning, and an optimiser may assume that it does not happen. Such a program can change its behaviour when optimisation is switched on, although the compiler is correct.

## Where this leads

Other analyses have the same form with different sets and directions. *Reaching definitions*, for instance, asks forwards which assignments may have produced the value read here, and supports constant propagation. Liveness is used once more at the end of the pipeline: two variables that are live at the same time cannot share a register, which is where [register allocation](register-allocation.md) begins.
