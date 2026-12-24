---
id: algorithms-and-data-structures/design-techniques/local-search-and-simulated-annealing
title: Local search and simulated annealing
summary: Improving a solution step by step, and accepting some worse steps to escape local optima.
prerequisites: [theory-of-computation/computational-complexity/np-completeness, probability-and-statistics/stochastic-processes/markov-chains]
tags: [algorithms, optimisation, heuristics]
aliases: [ricerca locale, ricottura simulata, hill climbing]
references:
  - title: "Simulated Annealing"
    author: cp-algorithms contributors
    url: https://github.com/cp-algorithms/cp-algorithms/blob/main/src/num_methods/simulated_annealing.md
    license: CC-BY-SA-4.0
    note: Checked the acceptance rule, the geometric cooling schedule, the record of the best state and the travelling salesman neighbourhood.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many optimisation problems have a huge set of candidate solutions, a cost that is quick to compute for any one of them, and no known efficient way to find the cheapest. Local search takes a modest approach. Start from some complete solution, make a small change, keep the change if the cost goes down, and repeat until no small change helps. The picture is a walker in fog on hilly ground who always steps downhill: the walk ends in a valley, but perhaps not the deepest one. Simulated annealing lets the walker climb now and then, often at first and rarely later, so that shallow valleys can be left again.

Both methods are heuristics. For an [NP-hard](../../theory-of-computation/computational-complexity/np-completeness.md) problem they promise no optimum in polynomial time, but they are easy to write and often give good solutions.

## Neighbourhoods and local optima

A local search needs three ingredients: a finite set $S$ of states, a cost $E : S \to \mathbb{R}$ to minimise, and for each state $s$ a set $N(s)$ of **neighbours**, the states reachable by one small change. For the travelling salesman problem a state is a tour, and a neighbour may be obtained by swapping two cities or by reversing a section of the tour. A state is a **local optimum** if no neighbour has lower cost, and a **global optimum** if no state at all has.

Descent moves to a neighbour of strictly lower cost while there is one. It must stop, because the cost falls at each move, so no state repeats and $S$ is finite. It may still take a long time: with real or very large costs the number of moves can be exponential in the size of the input, even if each move is cheap. If the costs are whole numbers between 0 and $M$, at most $M$ moves are possible.

The neighbourhood is a design choice. A larger one has fewer local optima but costs more to examine. If every state were a neighbour of every other, each local optimum would be global, and one step would be exhaustive search.

## A case with a guarantee: maximum cut

Sometimes a local optimum is provably decent. In the maximum cut problem the vertices of a graph are divided into two sides, and we want as many edges as possible to join different sides. The problem is NP-hard. Let a neighbour be any division obtained by moving one vertex across.

At a local optimum, each vertex $v$ has at least as many neighbours in the graph on the other side as on its own; otherwise moving $v$ would cut more edges. So at least $\deg(v)/2$ of the edges at $v$ are cut. Add this over all the vertices. The degrees sum to $2m$ for a graph with $m$ edges, so the sum is at least $m$, and it counts each cut edge twice, once from each end. Hence at least $m/2$ edges are cut. No division cuts more than $m$, so a local optimum reaches at least half of the maximum. Each move gains at least one edge, so at most $m$ moves are needed.

Such a guarantee comes from the structure of the problem. For general costs, a local optimum can be arbitrarily bad.

## Accepting worse steps

Simulated annealing keeps one current state $s$ and a positive number $T$, the **temperature**. At each step it picks a random neighbour $s'$ and computes $\Delta = E(s') - E(s)$. If $\Delta \le 0$ it moves. If $\Delta > 0$ it moves with probability

$$
e^{-\Delta / T}
$$

and otherwise stays where it is. With $T = 2$ a rise of 1 is accepted with probability $e^{-0.5} \approx 0.61$ and a rise of 6 with probability $e^{-3} \approx 0.05$. The temperature is lowered as the search proceeds, for example by $T \leftarrow uT$ with $u$ slightly below 1. The name comes from annealing in metallurgy, where a heated metal is cooled slowly so that its atoms can settle into an arrangement of low energy.

Why this particular formula? At fixed $T$ the process is a [Markov chain](../../probability-and-statistics/stochastic-processes/markov-chains.md), and the rule gives it a known stationary distribution. Suppose each state proposes any given neighbour with the same probability $q$, and that being neighbours is a symmetric relation. Let

$$
\pi_T(s) = \frac{e^{-E(s)/T}}{Z}, \qquad Z = \sum_{r \in S} e^{-E(r)/T} .
$$

Take neighbours with $E(s) \le E(s')$. The probability flow upwards is $\pi_T(s)\, q\, e^{-(E(s') - E(s))/T} = q\,e^{-E(s')/T}/Z$, and the flow downwards is $\pi_T(s')\, q \cdot 1$, the same number. The flows balance for each pair, so $\pi_T$ does not change in one step: it is stationary. If all states can be reached from each other and the chain is aperiodic, the distribution of the current state tends to $\pi_T$ from any start.

The limits explain the method. As $T \to \infty$ all the weights tend to 1 and the chain wanders uniformly. As $T \to 0$ the ratio $\pi_T(s)/\pi_T(s_\text{min}) = e^{-(E(s) - E_\text{min})/T}$ tends to 0 for any state that is not optimal, so the probability gathers on the global optima.

## Worked example: seven states in a row

Let the states be $0, 1, \dots, 6$ with costs $4, 2, 5, 6, 3, 1, 4$. Neighbours are adjacent positions. A step proposes left or right with probability $\tfrac12$ each, and a proposal off the end is refused. State 1 is a local optimum with cost 2; state 5 is the global one with cost 1. Descent from state 0 moves to state 1 and stops there.

To leave the valley of state 1, the walk must climb to cost 5 and then to cost 6. At $T = 2$ the first climb from state 1 has probability $\tfrac12 e^{-3/2} \approx 0.112$ per step, and at $T = 0.5$ only $\tfrac12 e^{-6} \approx 0.0012$. At high temperature the barrier is easy to cross but the walk does not settle; at low temperature it settles wherever it happens to be. Cooling combines the two.

The chain is small enough to follow the exact probability of every state, with no random numbers. The program compares three ways of spending 400 steps from state 0.

```python
from math import exp

E = [4, 2, 5, 6, 3, 1, 4]

def step(p, T):
    """One step: p[i] is the probability of being in state i."""
    q = [0.0] * len(E)
    for i, mass in enumerate(p):
        for j in (i - 1, i + 1):
            move = 0.0
            if 0 <= j < len(E):
                move = 0.5 * min(1.0, exp(-(E[j] - E[i]) / T))
                q[j] += mass * move
            q[i] += mass * (0.5 - move)
    return q

def run(schedule):
    p = [1.0] + [0.0] * 6
    for T in schedule:
        p = step(p, T)
    return p

for name, sched in [("hot, T = 4", [4] * 400), ("cold, T = 0.3", [0.3] * 400),
                    ("cooling", [4 * 0.99 ** k for k in range(400)])]:
    p = run(sched)
    print(f"{name:14} local {p[1]:.3f}  global {p[5]:.3f}")
```
```output
hot, T = 4     local 0.195  global 0.251
cold, T = 0.3  local 0.999  global 0.000
cooling        local 0.359  global 0.641
```

The figure shows how the probability of the global optimum grows in the three runs. The hot run levels off near its stationary value $0.251$. The cold run has almost no chance of crossing in the time allowed. The cooled run does much better than either, but it keeps some probability in the wrong valley.

![Left: the costs of the seven states, with the local optimum at state 1 and the global optimum at state 5 separated by a barrier of cost 6. Right: the exact probability of being at state 5 after each step, for a constant high temperature, a constant low one and slow cooling, which ends highest.](../../../figures/algorithms-and-data-structures/design-techniques/annealing-landscape.svg)

## Choosing the schedule

A known theorem, not proved here, says that if neighbouring is symmetric, all states can be reached from each other and the temperature falls slowly enough, as $T_k = c/\ln(k+1)$ at step $k$ with $c$ at least the greatest climb needed to go from a local optimum that is not global to some state of lower cost (here $6 - 2 = 4$), the probability of being at a global optimum tends to 1. Such cooling is so slow that exhaustive search of a finite space would usually finish first. The theorem is a reassurance about the idea, not a practical recipe.

In practice one starts at a temperature where most proposals are accepted, cools geometrically, and stops when almost none are. The best state seen so far is stored separately, because the current state may be worse than it. Several independent runs protect against one unlucky run. Speed comes from computing $\Delta$ directly: reversing a section of a tour with symmetric distances changes two edges, so the change in length takes four distances, not a sum over the entire tour.

## Common mistakes

- Taking a result as optimal because several runs agree. They may share the same wide valley.
- Forgetting the scale of the costs. If they are all multiplied by 1000, the temperatures must be too, since only $\Delta/T$ matters.
- Using a neighbourhood that does not connect the states. If the optimum cannot be reached by any sequence of moves, no schedule will find it.
- Comparing methods on one run each. The result is random, so compare averages over many runs with equal time.

## Where this leads

Local search trades guarantees for simplicity. [Approximation algorithms](approximation-algorithms.md) keep a proved bound on the error, as the maximum cut argument did here, while [backtracking and branch and bound](backtracking-and-branch-and-bound.md) prove optimality at a possibly exponential cost. [Randomised algorithms](randomised-algorithms.md) use chance in other ways, with error probabilities that can be bounded. The balance argument behind the acceptance rule also underlies Markov chain Monte Carlo methods, which sample from a distribution instead of seeking its peak.
