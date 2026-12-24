---
id: computer-architecture/digital-logic/finite-state-machines
title: Finite state machines in hardware
summary: How a state diagram becomes a clocked circuit, with a register holding the state and combinational logic computing the next state and the outputs, and how fast that circuit can run.
prerequisites: [computer-architecture/digital-logic/flip-flops-and-registers, theory-of-computation/automata-and-languages/finite-automata]
tags: [digital-logic, sequential-circuits, automata]
aliases: [macchine a stati finiti, reti sequenziali sincrone, Moore and Mealy machines]
references:
  - title: "Finite-state machine"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Finite-state_machine
    license: CC-BY-SA-4.0
    note: Checked the definitions of Moore and Mealy machines, the conversion between them, and the register plus combinational logic structure.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A traffic light, a lift controller and the unit that sequences a processor share one difficulty: what they must do now depends on what has happened before. A combinational circuit cannot do this, because its output is a function of the present input alone. The cure is to summarise the past in a small number of bits, the **state**, keep those bits in a [register](flip-flops-and-registers.md), and let a [combinational circuit](combinational-circuits.md) work out the next state from the present state and the present input. At each clock edge the register takes the new value and the cycle repeats.

This is the [finite automaton](../../theory-of-computation/automata-and-languages/finite-automata.md) made of gates. Two things change. The machine never reaches the end of its input, so instead of accepting or rejecting a word it produces an output in every clock cycle. And the states must be written as bits, which leaves the designer a choice.

## The structure of the circuit

A synchronous machine has a set of states $S$ with a reset state $s_0$, input values $X$, output values $Z$, a next-state function $\delta: S \times X \to S$ and an output function $\lambda$. If $s_t$ and $x_t$ are the state and the input during clock cycle $t$, then

$$
s_{t+1} = \delta(s_t, x_t), \qquad
z_t = \begin{cases}\lambda(s_t) & \text{Moore machine}\\ \lambda(s_t, x_t) & \text{Mealy machine}\end{cases}
$$

The hardware mirrors the formulas. A register of $k$ flip-flops holds $s_t$, so $2^k \ge |S|$ is needed. One combinational block computes $\delta$ and feeds the inputs of the flip-flops; another computes $\lambda$. The feedback loop from the register through the next-state logic and back is harmless because it is cut by the edge-triggered register: whatever the logic does in the middle of a cycle, the state changes only at the next edge.

In a Moore machine the output is a function of the state, so it changes only as a result of a clock edge. In a Mealy machine a change of the input can pass straight through to the output in the middle of a cycle.

## From a specification to gates

Take a detector with one input bit per cycle and one output, which must be 1 when the last three bits received were 101. Occurrences may overlap: 10101 contains two.

**States.** Ask what must be remembered. The useful information is the longest ending of the input so far that could be the beginning of 101. This gives four states: $S_0$ (nothing useful), $S_1$ (the input ends in 1), $S_2$ (it ends in 10) and $S_3$ (it ends in 101). As a Moore machine, the output is 1 in $S_3$ only.

**Transitions.** From $S_1$ another 1 leaves us in $S_1$, since the new 1 can start a pattern. From $S_2$ a 0 gives an ending 100, which is useless, so back to $S_0$. From $S_3$, where the input ends in 101, a 0 produces the ending 1010, whose last two bits are 10: the next state is $S_2$, not $S_0$. This is where overlap is handled. A 1 from $S_3$ leads to $S_1$.

![State diagram of the Moore detector of 101 on the left, with the output written under each state name, and its circuit on the right: two flip-flops hold the state, the next-state logic computes D1 and D0 from the state and the input x, and the output is taken from the state alone.](../../../figures/computer-architecture/digital-logic/fsm-detector.svg)

**Encoding.** Number the states in binary with two bits $q_1 q_0$, so $S_0 = 00$, $S_1 = 01$, $S_2 = 10$ and $S_3 = 11$. The state diagram becomes an ordinary truth table, where $d_1 d_0$ is the next state.

| $q_1 q_0$ | next if $x=0$ | next if $x=1$ | $z$ |
|---|---|---|---|
| 00 | 00 | 01 | 0 |
| 01 | 10 | 01 | 0 |
| 10 | 00 | 11 | 0 |
| 11 | 10 | 01 | 1 |

**Equations.** The last bit of the next state is 1 exactly in the column $x=1$, so $d_0 = x$. The first bit is 1 in three cells: with $x=0$ in states 01 and 11, which together mean $\bar x q_0$, and with $x=1$ in state 10. Hence

$$
d_0 = x, \qquad d_1 = \bar x\, q_0 + x\, q_1 \bar q_0, \qquad z = q_1 q_0
$$

Two flip-flops and a handful of gates are the entire circuit. The program below runs these equations on the stream 10101101 and compares the result with the definition.

```python
def moore(bits):
    q1 = q0 = 0
    out = []
    for x in bits:                      # one clock edge per bit
        d0 = x
        d1 = (1 - x) & q0 | x & q1 & (1 - q0)
        q1, q0 = d1, d0                 # both flip-flops change together
        out.append(q1 & q0)             # z after the edge
    return out

bits = [1, 0, 1, 0, 1, 1, 0, 1]
print(moore(bits))
print([int(bits[max(0, i-2):i+1] == [1, 0, 1]) for i in range(len(bits))])
```

```output
[0, 0, 1, 0, 1, 0, 0, 1]
[0, 0, 1, 0, 1, 0, 0, 1]
```

## The Mealy version

Look at the rows of $S_1$ and $S_3$ in the table: the next states are identical, and the two states differ only in their output. If the output may depend on the input, that difference can move onto the transition into $S_3$, and $S_3$ can be merged with $S_1$. Three states remain, with codes 00, 01 and 10:

$$
d_0 = x, \qquad d_1 = \bar x\, q_0, \qquad z = x\, q_1
$$

The output is 1 while the machine is in $S_2$ and the input is 1, that is, during the same cycle in which the final bit of the pattern is present. The Moore machine has to store that bit first and answers one cycle later.

![Timing of both detectors on the input 10101101, computed from the equations: the state changes at rising clock edges, the Mealy output is high in the same cycle as the last bit of each 101, and the Moore output is high one cycle later.](../../../figures/computer-architecture/digital-logic/fsm-timing.svg)

The earlier answer has a price. A Mealy output follows every wobble of $x$ during the cycle, and its delay adds to the delay of whatever circuit produced $x$. If two Mealy machines feed each other, the combined logic may even contain a loop with no register in it. Designers often put a flip-flop on a Mealy output, which removes the wobble and gives back the cycle that was gained.

## Choosing the state codes

Any assignment of distinct codes to states gives a correct machine, but the size and speed of the logic differ. Binary encoding uses the fewest flip-flops, $\lceil \log_2 |S| \rceil$ for $|S| \ge 2$. **One-hot** encoding uses one flip-flop per state, exactly one of which holds a 1. The equations can then be read off the diagram: each state's flip-flop receives the OR of its incoming arrows. For the Moore detector,

$$
d_{S_2} = \bar x\,(q_{S_1} + q_{S_3}), \qquad d_{S_3} = x\, q_{S_2}
$$

and likewise for the others. The logic is shallow even when there are many states, which suits devices rich in flip-flops.

Binary codes may leave some patterns unused. In the Mealy version the code 11 stands for no state. If a disturbance puts the register there, the equations send it to 10 for $x=0$ and to 01 for $x=1$, so the machine returns to a legal state after one edge. That was luck, and it should be checked in every design. The reset is equally important: at power-up flip-flops may hold any value, so without a reset the starting state is unknown.

## How fast the clock can run

After an edge, the new state appears at the register outputs after the clock-to-output delay $t_\text{cq}$, passes through the next-state logic in at most $t_\text{logic}$, and must be stable at the flip-flop inputs a set-up time $t_\text{su}$ before the next edge. The clock period therefore satisfies

$$
T \ge t_\text{cq} + t_\text{logic} + t_\text{su}
$$

As an example, let $t_\text{cq} = 100\unit{ps}$, $t_\text{su} = 50\unit{ps}$ and each gate take $50\unit{ps}$. The longest path of the Moore detector goes through an inverter, an AND and an OR, so $T \ge 100 + 150 + 50 = 300\unit{ps}$ and the frequency is at most about $3.3\unit{GHz}$. This assumes that $x$ arrives early in the cycle; if it comes late from another circuit, that path may set the limit.

With no logic between the flip-flops, $t_\text{logic} = 0$ and the bound reduces to the shift-register limit $t_\text{cq} + t_\text{su}$. Making the state bits simpler to compute, or splitting a slow step into two states, moves the design towards that limit.

## Common mistakes

Forgetting a transition is the most frequent error: every state needs a next state for every input value, including the ones that "cannot happen". For non-overlapping detection, the arrows leaving the accepting state change, so the specification must say which kind is wanted.

An input that is not synchronised with the clock, such as a push button, must not feed the next-state logic directly. If it changes near an edge, one state bit may take the new value and another the old one, and the machine can jump to a state that no arrow leads to from the present one. The usual remedy is to pass the input through two flip-flops in series first and use only the second output, which also makes trouble from a flip-flop caught in mid-change very unlikely.

Finally, a finite machine cannot count without limit. A detector for "as many 1s as 0s" needs an unbounded number of states, for the same reason that no finite automaton recognises that language.

The control unit in the [von Neumann architecture](../processors/von-neumann-architecture.md) is one of these machines: its states are the steps of fetching and executing an instruction, its input is the instruction, and its outputs steer the rest of the processor.
