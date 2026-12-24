---
id: machine-learning/decisions-and-learning/automated-planning
title: Automated planning
summary: Finding a sequence of actions that reaches a goal, described by preconditions and effects.
prerequisites: [algorithms-and-data-structures/graph-algorithms/a-star-search, discrete-mathematics/logic-and-proof/propositional-logic]
tags: [artificial-intelligence, search, logic]
aliases: [pianificazione automatica, STRIPS planning]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: 'Compiling Temporal Numeric Planning into Discrete PDDL+: Extended Version'
    author: Andrea Micheli, Enrico Scala, Alessandro Valentini
    url: https://arxiv.org/abs/2603.12188
    license: CC-BY-SA-4.0
    note: 'Introduction and Background: initial state, goal, preconditions, effects, applicability, successor state in which other fluents keep their value. Heuristics not covered.'
---

A route planner knows about roads, and a chess program knows about chess. An automated planner knows about neither. It is given a description of what each action needs and what it changes, together with a starting situation and a goal, and it works out a sequence of actions. The same program can then move parcels, control a workshop or operate a lift. The price of this generality is that the space of situations is huge and is never written down. The planner has to explore it through the descriptions, and it also has to get its sense of direction from them.

## States, actions and goals

We use the classical form, often called STRIPS. A situation is described by a finite set $F$ of **facts**, each of which is a proposition that is true or false. A **state** is the set of facts that are true; facts not listed are false. An **action** $a$ has three sets of facts:

- $\mathrm{pre}(a)$, the facts that must be true before it,
- $\mathrm{add}(a)$, the facts it makes true,
- $\mathrm{del}(a)$, the facts it makes false.

The action can be used in state $s$ if $\mathrm{pre}(a)\subseteq s$, and it leads to

$$
s' = (s\setminus \mathrm{del}(a))\cup\mathrm{add}(a) .
$$

All other facts stay as they were. The **goal** $G$ is a set of facts, and any state containing $G$ is a goal state. A **plan** is a sequence of actions, each usable when its turn comes, leading from the initial state to a goal state. It is *optimal* if no plan has fewer actions or, when actions have costs, a smaller total cost.

The model makes strong assumptions: the initial state is fully known, every action has one certain outcome, nothing else changes the world, and actions happen one at a time.

## Worked example: a van and a parcel

There are two places, $A$ and $B$. The van starts at $A$ and the parcel at $B$, and the parcel is wanted at $A$. The facts are *van A*, *van B*, *parcel A*, *parcel B* and *parcel in van*.

| action | pre | add | del |
|---|---|---|---|
| drive(A,B) | van A | van B | van A |
| load(B) | van B, parcel B | parcel in van | parcel B |
| unload(A) | van A, parcel in van | parcel A | parcel in van |

The actions drive(B,A), load(A) and unload(B) are the mirror images. Five facts have $2^5 = 32$ subsets, but only $2\cdot3 = 6$ states can be reached, since the van is in one of two places and the parcel in one of three.

![The six reachable states, with the van at A in the upper row and at B in the lower row. Each arrow is an action. The thick red path is the shortest plan from the start: drive to B, load, drive back, unload.](../../../figures/machine-learning/decisions-and-learning/planning-state-graph.svg)

The shortest plan is drive(A,B), load(B), drive(B,A), unload(A). It cannot be shorter: the parcel must be loaded and unloaded, before loading the van must get to $B$, and between the two it must return.

## Planning is search in an implicit graph

States are vertices and actions are edges, so a plan is a path. Breadth-first search or [A*](../../algorithms-and-data-structures/graph-algorithms/a-star-search.md) finds one. What is new is the size. With $n$ facts there can be $2^n$ states. Even the plan itself may be exponentially long: the Towers of Hanoi with $k$ discs have a description of size polynomial in $k$, and the shortest solution has $2^k-1$ moves. Deciding whether a plan exists is PSPACE-complete for this language, a result we quote. This suggests that planning is harder than satisfiability, which lies in NP.

One can also search **backwards** from the goal. To achieve a set $G$ of facts with $a$ as the last action, $a$ must add something in $G$ and delete nothing in $G$ (unless it also adds it back), and before it the facts $(G\setminus\mathrm{add}(a))\cup\mathrm{pre}(a)$ must hold. This considers only relevant actions, but its search nodes are sets of facts to be achieved, some of which no reachable state satisfies.

## A heuristic from the description

A* needs an estimate of the remaining distance. The planner can compute one without human help by solving an easier problem. In the **delete relaxation** every $\mathrm{del}(a)$ is replaced by the empty set. Facts, once true, stay true.

**The relaxed optimum never overestimates.** Take a real plan $a_1,\dots,a_m$ from $s$, and run the same actions in the relaxed problem. By induction, after each step the relaxed state contains the real one: it does at the start, both gain $\mathrm{add}(a_i)$, and only the real one loses facts. Hence every precondition is satisfied and the goal is reached. So the relaxed problem has a plan of at most the same length, and its optimal length $h^+(s)$ is at most the true distance.

In the example, the relaxed plan is drive(A,B), load(B), unload(A). The van is still counted as being at $A$ after leaving it, so $h^+ = 3$ while the true distance is $4$. The return trip is exactly what the relaxation overlooks.

Computing $h^+$ exactly is itself NP-hard, so planners approximate it. Give each fact in $s$ the value $0$. Give every other fact the smallest value of $1 + (\text{value of the preconditions})$ over the actions that add it, repeating until nothing changes. If a set of facts is valued by its **maximum**, the result $h_{\max}$ is admissible, because achieving a set is at least as hard as achieving its hardest member. If it is valued by the **sum**, $h_\text{add}$ is often more informative but may overestimate, since one action can serve several facts. Then A* may return a plan that is not optimal.

By hand: *van B* has value $1$, *parcel in van* $2$, and *parcel A* $1+\max(0,2) = 3$.

```python
from heapq import heappush, heappop

def act(name, pre, add, dele):
    return name, frozenset(pre), frozenset(add), frozenset(dele)

actions = []
for x, y in (("A", "B"), ("B", "A")):
    actions += [act(f"drive({x},{y})", ["van " + x], ["van " + y], ["van " + x]),
                act(f"load({x})", ["van " + x, "parcel " + x], ["in van"], ["parcel " + x]),
                act(f"unload({x})", ["van " + x, "in van"], ["parcel " + x], ["in van"])]

def h_max(state, goal):
    inf, value, changed = float("inf"), dict.fromkeys(state, 0), True
    while changed:
        changed = False
        for _, pre, add, _ in actions:
            v = 1 + max((value.get(f, inf) for f in pre), default=0)
            for f in add:
                if v < value.get(f, inf):
                    value[f], changed = v, True
    return max((value.get(f, inf) for f in goal), default=0)

def plan(start, goal):
    queue, best = [(h_max(start, goal), 0, sorted(start), [])], {start: 0}
    while queue:
        _, g, facts, path = heappop(queue)
        s = frozenset(facts)
        if goal <= s:
            return path
        for name, pre, add, dele in actions:
            t = (s - dele) | add
            if pre <= s and g + 1 < best.get(t, float("inf")):
                best[t] = g + 1
                heappush(queue, (g + 1 + h_max(t, goal), g + 1, sorted(t), path + [name]))

start, goal = frozenset(["van A", "parcel B"]), frozenset(["parcel A"])
print(h_max(start, goal), plan(start, goal))
```

```output
3 ['drive(A,B)', 'load(B)', 'drive(B,A)', 'unload(A)']
```

Nothing in `h_max` or `plan` mentions vans. Another list of actions gives another planner. If the heuristic is infinite, the goal cannot be reached even in the relaxed problem, and so not in the real one.

## Planning as satisfiability

Fix a length $k$ and introduce a propositional variable for each fact at each time $0,\dots,k$ and for each action at each step $1,\dots,k$. Then write [formulas](../../discrete-mathematics/logic-and-proof/propositional-logic.md) saying that the initial state holds at time $0$ and the goal at time $k$, that an action implies its preconditions before it and its effects after it, that at most one action happens per step, and that a fact changes only if some action changes it. This last group, the *frame axioms*, is easily forgotten; without it parcels could move by themselves. A satisfying assignment is a plan with at most $k$ actions. Trying $k = 0,1,2,\dots$ finds a shortest one, but if no plan exists the loop does not end without a separate stopping rule.

## Common mistakes

- **Omitting deletions.** If drive(A,B) does not delete *van A*, the van is in two places and the planner will exploit it.
- **Planning for each goal separately.** Achieving the second goal may undo the first. The search has to consider them together.
- **Using an inadmissible heuristic and calling the plan optimal.**
- **Trusting the plan in an uncertain world.** If loading can fail, a fixed sequence is not enough; one needs to observe and plan again, or a policy.

## Connections

Planning adds descriptions to graph search and time to *constraint satisfaction*. When outcomes are random and their probabilities known, the right model is a [Markov decision process](markov-decision-processes.md), whose solution says what to do in every state. When even the effects of actions are unknown, they must be learned, as in [reinforcement learning](reinforcement-learning.md).
