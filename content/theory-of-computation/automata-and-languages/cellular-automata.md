---
id: theory-of-computation/automata-and-languages/cellular-automata
title: Cellular automata
summary: Grids of cells updated by one local rule, from simple patterns to universal computation.
prerequisites: [theory-of-computation/computability/universal-turing-machine]
tags: [automata, theory-of-computation, simulation]
aliases: [automi cellulari, gioco della vita]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Computational Hierarchy of Elementary Cellular Automata
    author: Barbora Hudcová, Tomáš Mikolov
    url: https://arxiv.org/abs/2108.00415
    license: CC-BY-4.0
    note: 'Checked in Basic Notions: local rule with synchronous updates, Wolfram numbers, 256 elementary rules, cyclic grid; later sections: rule 90 is linear.'
---

Take a row of squares, each black or white, and one short rule that says what colour a square takes next, given its own colour and those of its two neighbours. Apply the rule to all the squares at the same moment, again and again. That is a cellular automaton. There is no central control, no moving head and no program counter, only a multitude of identical small machines that look at their neighbours. Some rules die out or repeat, some draw fractals, and some can carry out any computation that a Turing machine can. The subject shows how little local machinery is needed for complicated behaviour.

## Definition

A **cellular automaton** consists of

- a regular grid of cells, here the integers $\mathbb{Z}$ (a row) or $\mathbb{Z}^2$ (a plane);
- a finite set $S$ of cell states;
- a finite **neighbourhood**, a list of relative positions, the same for each cell;
- a **local rule** $f$, which gives the next state of a cell from the states of its neighbourhood.

A **configuration** assigns a state to each cell. One step replaces the configuration $x$ by a new one $x'$, with all cells updated together. For a row with neighbourhood $(-1, 0, 1)$,

$$
x'_i = f(x_{i-1}, x_i, x_{i+1}) .
$$

The evolution is deterministic: the present configuration fixes the whole future. It is also local: in one step a cell is influenced only by cells at distance at most 1, so after $t$ steps only by cells at distance at most $t$. This speed limit holds whatever the rule. On a computer one uses a finite row, often closed into a ring so that each cell has two neighbours.

## Elementary rules and their numbers

The smallest interesting case has two states, 0 and 1, on a row with nearest neighbours. There are $2^3 = 8$ neighbourhoods, and a rule chooses 0 or 1 for each, so there are $2^8 = 256$ **elementary** rules. Write the neighbourhoods as binary numbers from 111 down to 000 and read the eight outputs as a binary number. That is the rule's number. Two examples:

| left, centre, right | 111 | 110 | 101 | 100 | 011 | 010 | 001 | 000 |
|---|---|---|---|---|---|---|---|---|
| rule 90 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| rule 110 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 0 |

Indeed $64 + 16 + 8 + 2 = 90$ and $64 + 32 + 8 + 4 + 2 = 110$.

Follow rule 110 by hand from the row $0\,0\,0\,1\,0$, with zeros beyond the ends. The third cell sees $0,0,1$ and becomes 1. The fourth sees $0,1,0$ and stays 1. The fifth sees $1,0,0$ and stays 0. The new row is $0\,0\,1\,1\,0$. Next, the second cell sees $0,0,1$ and becomes 1, the third sees $0,1,1$ and stays 1, the fourth sees $1,1,0$ and stays 1, giving $0\,1\,1\,1\,0$. In the program a rule is applied by shifting its number.

```python
def step(rule, row):
    n = len(row)
    return [rule >> (4 * row[i - 1] + 2 * row[i] + row[(i + 1) % n]) & 1 for i in range(n)]

row = [0] * 12
row[10] = 1
for _ in range(6):
    print("".join(".#"[c] for c in row))
    row = step(110, row)
```
```output
..........#.
.........##.
........###.
.......##.#.
......#####.
.....##...#.
```

## Rule 90 draws Pascal's triangle

The table of rule 90 does not depend on the centre cell: the output is 1 exactly when the two neighbours differ. So $x'_i = x_{i-1} + x_{i+1} \pmod 2$. Start from a single 1 at position 0.

**Claim.** After $t$ steps the cell at position $-t + 2k$ holds $\binom{t}{k} \bmod 2$ for $k = 0, \dots, t$, and all other cells hold 0.

At $t = 0$ this is the starting row. If it holds at time $t$, the cell at position $-(t+1) + 2k$ has the neighbours $-t + 2(k-1)$ and $-t + 2k$, so its new value is $\binom{t}{k-1} + \binom{t}{k} = \binom{t+1}{k}$ modulo 2, by Pascal's rule. Cells of the other parity have neighbours that hold 0. This proves the claim by induction.

For $t = 4$ the binomial coefficients are $1, 4, 6, 4, 1$, so only the ends survive, at positions $-4$ and $4$. The same happens at each power of two, $t = 2^m$: two single cells are left, a distance $2^{m+1}$ apart, and each starts to repeat the history of the original one. During the next $2^m - 1$ steps the two copies do not meet. If $N(m)$ is the number of black cells in the first $2^m$ rows, then the following $2^m$ rows contain two copies, so $N(m+1) = 3N(m)$, and with $N(0) = 1$ we get $N(m) = 3^m$. The 32 rows in the figure have $3^5 = 243$ black cells. The shape is a discrete Sierpinski triangle.

![Thirty-two steps, from top to bottom, of two elementary rules started from one black cell. Left: rule 90 gives nested triangles, the odd entries of Pascal's triangle. Right: rule 110 grows to the left only and mixes regular stripes with irregular parts.](../../../figures/theory-of-computation/automata-and-languages/rules-90-and-110.svg)

## Simulating a Turing machine

Cellular automata can compute whatever [Turing machines](../computability/turing-machines.md) can. The construction is direct. Let the machine have tape alphabet $\Gamma$ and states $Q$, and suppose its head moves left or right at each step. Use a row of cells with the state set

$$
S = \Gamma \cup (Q \times \Gamma) .
$$

A cell in state $a \in \Gamma$ is a tape square holding $a$. A cell in state $(q, a)$ is a square holding $a$ with the head on it in state $q$. The local rule is:

- if the centre is $(q, a)$ and the machine then writes $b$, the new centre is $b$, since the head moves away;
- if the centre is $a$ and the left neighbour carries the head and is about to move right into state $q'$, the new centre is $(q', a)$; similarly for a head arriving from the right;
- otherwise the centre is unchanged.

Each case looks at three cells only, so this is a legal rule, and one step of the automaton is one step of the machine. For a halted head, let the cell keep its state. For neighbourhoods with two heads, which never arise from a proper start, any choice will do. Applying the construction to a [universal Turing machine](../computability/universal-turing-machine.md) gives a single cellular automaton that can carry out any computation, with program and input written in the initial configuration.

It follows that questions about the distant future of a cellular automaton can be undecidable. For the universal one, no algorithm decides from a finite starting pattern whether a cell in a halting state will ever appear, because that is the [halting problem](../computability/halting-problem.md).

## Small universal rules

The construction needs many cell states. It is more surprising that two are enough even with nearest neighbours in a row: Matthew Cook proved that rule 110 is universal. The input is coded in moving structures that collide on a periodic background, so the initial row is not blank far away, but repeats a fixed pattern on each side.

In the plane, the best known example is Conway's **Game of Life**. Each cell has eight neighbours. A live cell survives with two or three live neighbours, a dead cell becomes live with exactly three, and all others are dead at the next step. A **glider** of five cells moves without any cell moving: after four steps the same shape appears one cell further along a diagonal.

```python
from collections import Counter

def life(live):
    near = Counter((x + dx, y + dy) for x, y in live for dx in (-1, 0, 1)
                   for dy in (-1, 0, 1) if (dx, dy) != (0, 0))
    return {c for c, k in near.items() if k == 3 or (k == 2 and c in live)}

glider = {(1, 0), (2, 1), (0, 2), (1, 2), (2, 2)}
now = glider
for _ in range(4):
    now = life(now)
print(now == {(x + 1, y + 1) for x, y in glider})
```
```output
True
```

Streams of gliders can act as signals, and their collisions as logic gates. This is the basis of the proofs that Life is universal too.

## Losing the past

The future is determined, but the past need not be. On a ring of four cells there are 16 configurations, and applying rule 110 to all of them gives only 10 different results. So some configurations have several predecessors, and 6 have none at all: they can occur only as a starting point. On a finite ring the two facts go together, since a map from a finite set to itself is one to one exactly when it is onto.

## Common mistakes

- Updating cells one after the other in place. A cell would then see new values on one side and old ones on the other, which is a different system. Compute the new row separately.
- Forgetting the boundary. A pattern on a ring of $n$ cells can differ from the one on an infinite row as soon as influences from the two sides meet.
- Confusing complicated looks with universality. A disordered picture proves nothing; universality needs an explicit simulation.
- Confusing these machines with [finite automata](finite-automata.md). Each cell is finite, but the row is unbounded, and with it the memory.

## Where this leads

The simulation is more evidence for the [Church-Turing thesis](../computability/church-turing-thesis.md), from a model that works in parallel. Similar local rules are used as simplified models of fluids, traffic, forest fires and growing crystals, where the cells stand for small regions of space.
