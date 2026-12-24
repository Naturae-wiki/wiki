---
id: software-engineering/building-software/model-checking
title: Model checking
summary: Exploring every state of a system to prove that something bad never happens.
prerequisites: [theory-of-computation/automata-and-languages/finite-automata, algorithms-and-data-structures/graph-algorithms/breadth-first-search, operating-systems/concurrency/deadlock]
tags: [software-engineering, verification, concurrency]
aliases: [verifica di modelli, verifica automatica, model checker]
references:
  - title: "Semantics for Temporal Logic"
    author: Open Logic Project
    url: https://github.com/OpenLogicProject/openlogic/blob/master/content/applied-modal-logic/temporal-logic/temporal-logic-semantics.tex
    license: CC-BY-4.0
    note: Checked the future operators F and G of temporal logic. The model checking algorithms are not covered by this source.
  - title: "Operating Systems and Middleware, chapter Synchronization"
    author: Max Hailperin
    url: https://github.com/Max-Hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/synchronization.tex
    license: CC-BY-SA-3.0
    note: Checked that synchronisation bugs may almost never show themselves in ordinary running.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two threads can interleave their steps in a vast number of ways, and a test runs one of them. A fault that needs one unlucky order may survive years of testing. Model checking takes another path: describe the system as a finite set of states with transitions between them, and let a program visit every state that can be reached. If none of them is bad, that is a proof about the description, valid for all orders of events and all lengths of run. If one is bad, the search returns the exact sequence of steps that leads there.

## States, transitions and properties

A **transition system** consists of a set $S$ of states, a set $I \subseteq S$ of initial states and a relation $\to$ on $S$, where $s \to t$ means that one step can lead from $s$ to $t$. It resembles a [finite automaton](../../theory-of-computation/automata-and-languages/finite-automata.md) without an input word to accept: what matters is which states can occur. A state records everything that affects the future, namely the position of each process in its program and the values of the shared variables. Concurrency is modelled by interleaving: in each state, any process that is able to move may take the next step, so a state can have several successors.

A state is **reachable** if some finite sequence of steps leads to it from an initial state. The simplest properties are **invariants**: every reachable state satisfies a condition $P$. "The two processes are never both in the critical section" is one. An invariant is a **safety** property, one that says that something bad does not happen, and its violation is visible after finitely many steps. A **liveness** property says that something good eventually happens, for instance that a waiting process gets in. No finite run can refute it, since the good event might still come.

## Checking an invariant by search

In a finite system, checking an invariant is a graph search. Start a [breadth-first search](../../algorithms-and-data-structures/graph-algorithms/breadth-first-search.md) from the initial states, storing for each new state the state it was found from, and test $P$ on each one.

```python
from collections import deque

def explore(start, step, bad):
    parent, queue, stuck = {start: None}, deque([start]), []
    while queue:
        s = queue.popleft()
        if bad(s):
            path = []
            while s is not None:
                path.append(s)
                s = parent[s]
            return "violated", path[::-1]
        following = step(s)
        if not following:
            stuck.append(s)
        for t in following:
            if t not in parent:
                parent[t] = s
                queue.append(t)
    return "holds", len(parent), stuck
```

The search ends, because each of the finitely many states enters the queue at most once. It visits every reachable state, by induction on the number of steps: the initial state is visited, and if $s$ is visited and $s \to t$, then $t$ is found when $s$ is taken from the queue. So "holds" is a proof. If the answer is "violated", the parent links give a run from the start to a bad state, called a **counterexample**, and since breadth-first search finds states in order of distance, no shorter one exists. The time is proportional to the number of reachable states and transitions, if a state can be looked up in constant time on average. The list `stuck` collects states with no way out, which reveals [deadlocks](../../operating-systems/concurrency/deadlock.md).

## A worked example: a lock with two flags

Two processes share a critical section, and each has a flag that says "I want it" or "I am in it". In the first design, a process waits until the other's flag is down (step 0), then raises its own flag and enters (step 1), and finally lowers the flag and leaves (step 2). A state is the pair of positions. The flag is up exactly at position 2, so it need not be stored.

In the second design the first two actions are swapped: raise the flag (step 0), wait until the other's flag is down and enter (step 1), lower it and leave (step 2). Here the flag is up at positions 1 and 2.

```python
def both(rule):              # rule(mine, other) -> my next position, or None if I must wait
    def step(s):
        a, b = rule(s[0], s[1]), rule(s[1], s[0])
        return [(a, s[1])] * (a is not None) + [(s[0], b)] * (b is not None)
    return step

def check_then_set(mine, other):
    if mine == 0:
        return 1 if other != 2 else None
    return (mine + 1) % 3

def set_then_check(mine, other):
    if mine == 1:
        return 2 if other == 0 else None
    return (mine + 1) % 3

for rule in (check_then_set, set_then_check):
    print(explore((0, 0), both(rule), lambda s: s == (2, 2)))
```

```output
('violated', [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2)])
('holds', 8, [(1, 1)])
```

The first design fails in four steps: both see the flag down, then both raise their own and enter. The second is safe, as 8 of the 9 pairs are reachable and (2, 2) is not among them. But (1, 1) is stuck: both flags are up and each waits for the other. The figure shows the two state graphs, small enough to check by hand.

![Reachable states of the two designs; a state gives the positions of the two processes. On the left the thick path leads in four steps to the bad state 2,2. On the right 2,2 has no incoming arrow and is not reachable, but state 1,1 has no outgoing arrow and is a deadlock.](../../../figures/software-engineering/building-software/two-flag-states.svg)

Peterson's algorithm adds a shared variable saying whose turn it is: after raising the flag a process gives the turn to the other, and then waits while the other's flag is up and the turn is the other's. Its positions are 0 outside, 1 flag raised, 2 waiting, 3 inside.

```python
def peterson(s):
    out = []
    for i in (0, 1):
        pos, turn, j = [s[0], s[1]], s[2], 1 - i
        if pos[i] == 2 and pos[j] != 0 and turn == j:
            continue                       # must wait
        if pos[i] == 1:
            turn = j
        pos[i] = (pos[i] + 1) % 4
        out.append((pos[0], pos[1], turn))
    return out

print(explore((0, 0, 0), peterson, lambda s: s[0] == s[1] == 3))
```

```output
('holds', 20, [])
```

Of the $4 \times 4 \times 2 = 32$ conceivable states, 20 are reachable, none has both processes inside and none is stuck. The proof assumes that each step is atomic and that a write is visible to the other process before the writer goes on to its next read. Most modern processors do not guarantee the latter without special instructions: a process could read the other's flag as down while its own raised flag is still waiting to be written to memory. So both could enter, and the result does not carry over automatically to a direct translation into machine code.

## Properties over time

**Linear temporal logic** states properties of whole runs. $\mathbf{G}\,p$ says that $p$ holds now and at every later moment, and $\mathbf{F}\,p$ that it holds now or at some later one. (Some logic texts let both refer to strictly later moments.) Mutual exclusion is $\mathbf{G}\,\neg(\mathit{in}_0 \wedge \mathit{in}_1)$, and "whoever waits gets in" is $\mathbf{G}(\mathit{wait}_0 \to \mathbf{F}\,\mathit{in}_0)$.

In a finite system, a violation of such a formula can be taken to be a path followed by a cycle repeated for ever: an infinite run through finitely many states must revisit some of them. The checker translates the negated formula into an automaton on infinite words, runs it side by side with the system, and looks for a reachable cycle that passes through an accepting state. Liveness generally needs a **fairness** assumption as well, such as "a process that can always move eventually does". Without it, the run in which the scheduler ignores process 0 for ever is a counterexample to nearly any promise made to it.

## State explosion

The number of states grows exponentially with the number of components. Ten processes with 5 positions each give up to $5^{10} = 9{,}765{,}625$ combinations, and twenty give about $9.5 \times 10^{13}$. One 32-bit variable multiplies the count by up to $2^{32}$. This **state explosion** is the main obstacle.

Several remedies are used. *Partial-order reduction* explores one order of independent steps when all their orders lead to the same result. *Symbolic* methods represent large sets of states by formulas and not by lists. *Bounded* model checking asks a [satisfiability](../../theory-of-computation/computational-complexity/satisfiability-problem.md) solver whether a violation exists within $k$ steps; a "no" alone says nothing about longer runs. *Abstraction* merges states, for example keeping only the sign of a number. If every initial state and every step of the real system has a counterpart in the abstract one, an invariant proved there holds for the real system, while an abstract counterexample may be spurious and must be checked.

## Common mistakes

The proof concerns the model. If the model leaves out message loss or treats two instructions as one, the real system may still fail. Checking 3 processes does not establish the result for 4, unless a separate argument reduces the general case to a small one. A property may hold for an empty reason: a system stuck in its first state satisfies every "never" that its first state satisfies, so one should also check that the desired states can be reached.

Compared with [testing](software-testing.md), model checking covers all behaviours of a small model where testing covers some behaviours of the real program. For programs with unbounded memory no method decides every such question, because of the [halting problem](../../theory-of-computation/computability/halting-problem.md). It pays most where the state space is moderate and the interleavings are treacherous, as in locks, communication protocols and hardware control circuits.
