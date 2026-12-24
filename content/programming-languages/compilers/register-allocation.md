---
id: programming-languages/compilers/register-allocation
title: Register allocation
summary: Fitting many variables into few registers by colouring an interference graph, and choosing what to keep in memory when they do not fit.
prerequisites: [programming-languages/compilers/code-optimisation, discrete-mathematics/graph-theory/graph-colouring]
tags: [compilers, graph-colouring, registers]
aliases: [allocazione dei registri, grafo di interferenza]
references:
  - title: "Register allocation"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Register_allocation
    license: CC-BY-SA-4.0
    note: Checked the phases of allocation by colouring, the degree rule, spilling, coalescing, linear scan, fixed registers and the complexity.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [optimiser](code-optimisation.md) invents names freely, and the code it hands on may use hundreds of variables. The processor has a few dozen registers at most. Everything else lives in memory, which is slower to reach, and on many processors an arithmetic instruction cannot use a value in memory at all before it has been loaded.

What saves the situation is that most variables are needed only briefly. Think of a small table in a workshop: many tools are used in a day, but if each is put away after use, a few places suffice. Two variables can use the same register as long as they are never needed at the same time. Deciding who shares with whom is **register allocation**.

## Interference

A variable is [live](code-optimisation.md) at a point if its present value may still be read later. Two variables **interfere** if they are live at the same point. If they shared a register there, one value would destroy the other.

The **interference graph** has a vertex for each variable and an edge between any two that interfere. An assignment of $k$ registers in which interfering variables get different registers is exactly a [colouring](../../discrete-mathematics/graph-theory/graph-colouring.md) of this graph with $k$ colours. Its chromatic number is therefore the number of registers needed to keep every variable in one fixed register all the time.

A small refinement: a variable that is assigned but never read is not live anywhere, yet its instruction still writes to a register. It must be made to interfere with whatever is live directly after that instruction.

## Worked example

This code receives `p`, `q` and `r` in registers.

```text
1  a = p + q
2  b = p * q
3  c = a + b
4  d = a * c
5  e = b + d
6  f = c + e
7  return f * r
```

Go backwards from the end. Before instruction 7 the variables `f` and `r` are live. Instruction 6 assigns `f` and reads `c` and `e`, so before it `c`, `e` and `r` are live. Continuing in this way gives the live sets

$$
\{p,q,r\},\ \{a,p,q,r\},\ \{a,b,r\},\ \{a,b,c,r\},\ \{b,c,d,r\},\ \{c,e,r\},\ \{f,r\}
$$

before instructions 1 to 7. Each set contributes edges between all its members.

![Panel (a): the range of instructions over which each variable is live, with the number of live variables before each instruction. Panel (b): the interference graph, with the number of the register beside each name, using four registers. Panel (c): the graph after r has been moved to memory, where r' is the copy loaded just before its use; three registers suffice.](../../../figures/programming-languages/compilers/interference-colouring.svg)

The number of variables live at a point is called the **register pressure**. Variables live together form a clique, so the largest pressure is a lower bound for the number of registers. Here it is 4. The colouring in panel (b) uses 4, so 4 is exact for this graph: nine variables fit in four registers. Notice that `a` and `d` share register 4 although `d = a * c` uses both. The value of `a` is read for the last time before `d` is written.

## Finding a colouring: simplify and select

Deciding whether a general graph has a colouring with $k \ge 3$ colours is NP-complete, so compilers use a heuristic that rests on one observation.

**Degree rule.** Let $x$ have fewer than $k$ neighbours. If the graph without $x$ can be coloured with $k$ colours, so can the whole graph. *Proof.* Colour the graph without $x$. The neighbours of $x$ use at most $k - 1$ colours, so one is left for $x$. $\blacksquare$

This gives two phases. **Simplify**: while some vertex has degree less than $k$, remove it with its edges and put it on a stack. Every removal lowers the degrees of others, so more vertices may qualify. **Select**: when the graph is empty, take the vertices off the stack and give each the smallest colour not used by its neighbours that are already back. Each vertex returns with the neighbours it had when it was removed, fewer than $k$, so a colour is always free.

```python
code = [("a", "pq"), ("b", "pq"), ("c", "ab"), ("d", "ac"),    # (assigned, read)
        ("e", "bd"), ("f", "ce"), ("", "fr")]

def interference(code):
    graph, live = {}, set()
    def together(xs):                                # all live at one point
        for x in xs:
            graph.setdefault(x, set()).update(xs - {x})
    for target, reads in reversed(code):
        together(live | set(target))
        live = (live - set(target)) | set(reads)
        together(live)
    return graph

def colour(graph, k):
    g = {x: set(n) for x, n in graph.items()}
    stack, register = [], {}
    while g:
        easy = [x for x in sorted(g) if len(g[x]) < k]
        if not easy:
            return "stuck, degrees " + " ".join(f"{x}:{len(g[x])}" for x in sorted(g))
        stack.append(easy[0])
        for y in g.pop(easy[0]):
            g[y].remove(easy[0])
    for x in reversed(stack):
        used = {register[y] for y in graph[x] if y in register}
        register[x] = min(set(range(1, k + 1)) - used)
    return " ".join(f"{x}={register[x]}" for x in sorted(register))

print(colour(interference(code), 4))
print(colour(interference(code), 3))
```

```output
a=4 b=2 c=3 d=4 e=2 f=2 p=3 q=2 r=1
stuck, degrees a:5 b:4 c:4 d:3 p:3 q:3 r:6
```

With three registers `e` and `f` can be removed, and then every remaining vertex has at least three neighbours.

## Spilling

When the values do not fit, one variable must live in memory, at least for part of the time. This is called a **spill**. A store is inserted after each assignment to it, and a load before each use. The loaded copy needs a register too, but only for a moment, so it interferes with little.

Which variable should go? A good candidate costs few memory accesses and interferes with many others. A common measure is the number of loads and stores divided by the current degree. For `r` it is $2/6$: one store on arrival, one load before instruction 7. For `c` it is $3/4$, with one assignment and two uses. For `p` it is $3/3$. So `r` is spilled. Accesses inside loops must be weighted more, because they are executed more often.

After the change the program is different, so liveness and interference are computed again. The variable `R` below is the short-lived copy, called r' in the figure.

```python
spilled = code[:-1] + [("R", ""), ("", "fR")]
print(colour(interference(spilled), 3))
```

```output
R=2 a=3 b=1 c=2 d=3 e=1 f=1 p=2 q=1
```

Now `r` arrives in register 3, the only one not taken by `p` and `q`. The final code can be followed by hand, here with $p = 2$, $q = 3$, $r = 5$:

```text
store R3 -> slot        slot = 5
R3 = R2 + R1            a = 5
R1 = R2 * R1            b = 6
R2 = R3 + R1            c = 11
R3 = R3 * R2            d = 55
R1 = R1 + R3            e = 61
R1 = R2 + R1            f = 72
load slot -> R2         r' = 5
return R1 * R2          360
```

The original program gives the same: $f = 11 + 61 = 72$ and $72 \cdot 5 = 360$.

## When the pressure is enough

In code without branches, each variable that is assigned once is live over one interval of instructions, as panel (a) shows. For intervals the largest pressure is not only a lower bound, it is sufficient. Take the variables in the order in which their intervals start, and give each any free register. When an interval starts, the others in use all contain that point, so there are at most $P - 1$ of them if $P$ is the largest pressure. With $P$ registers one is free.

This is the idea of **linear scan** allocation, which builds no graph and is fast enough for compilers that work while the program is running. With branches and loops, ranges have more complicated shapes. The graph can then need more colours than the largest pressure, and linear scan, which treats each range as one long interval, may spill without need.

## Being stuck is not a proof

The degree rule is sufficient, not necessary. A cycle of four vertices with $k = 2$ has no vertex of degree less than 2, but two colours are enough, by alternating. An improvement is therefore to be optimistic: when stuck, put the candidate on the stack anyway and go on. In the select phase its neighbours may happen to share colours, and one may be left. Only if none is left does the variable have to be spilled. In our example optimism would not help, since a pressure of 4 rules out three registers.

## Constraints from the machine

Some values have no free choice. By convention, the arguments and the result of a function are passed in particular registers, and a function call may overwrite some of the others. Such registers are added to the graph as vertices whose colour is fixed in advance.

Copies such as `x = y` offer an opportunity. If `x` and `y` do not otherwise interfere, giving them the same register makes the copy superfluous. Merging the two vertices is called **coalescing**. The merged vertex has the neighbours of both, so careless merging can turn a graph that was easy to colour into one that needs a spill.

## Common mistakes

**Counting variables instead of pressure.** Nine variables did not need nine registers. What matters is how many are live at once.

**Spilling the variable with the most uses because it "takes up a register".** Every use costs a load. A value that waits a long time without being used is the better choice.

**Forgetting that a spill needs registers.** Loading a value takes a register at the moment of use. That is why the analysis is repeated after spilling, and sometimes a second spill follows.

## Where this leads

Once the registers are fixed, what remains is to order the instructions and to write them in the encoding of the [instruction set](../../computer-architecture/processors/instruction-sets-and-assembly-language.md). Processors that execute instructions out of order repeat a similar trick in hardware: they rename the registers of the program to a larger set of physical ones, so that a reused name does not force one instruction to wait for another.
