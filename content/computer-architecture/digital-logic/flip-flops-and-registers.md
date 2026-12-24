---
id: computer-architecture/digital-logic/flip-flops-and-registers
title: Flip-flops and registers
summary: Circuits with feedback that store a bit and change only on a clock edge.
prerequisites: [computer-architecture/digital-logic/combinational-circuits]
tags: [computer-architecture, digital-logic, sequential-circuits]
aliases: [flip-flop, registri, latch]
references:
  - title: "Flip-flop (electronics)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Flip-flop_(electronics)
    license: CC-BY-SA-4.0
    note: Checked the NOR latch and its forbidden input, the gated D latch, the master-slave flip-flop, setup and hold times and metastability.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A combinational circuit forgets: change its inputs and the old output is lost. To store a bit, a circuit must keep producing it from itself, which requires a loop. Two inverters in a ring already do so. If the first gives 1, the second gives 0, which makes the first give 1, and the situation confirms itself; the opposite situation does too. The rest of the page adds a way to write into the loop, and then a way to write at one precise instant, so that thousands of stored bits can change together.

## The SR latch

Replace the two inverters with NOR gates, each having one free input. Call the free inputs $R$ (reset) and $S$ (set), and the outputs $Q$ and $Q'$:

$$
Q = \overline{R + Q'}, \qquad Q' = \overline{S + Q}
$$

With $S = R = 0$ each NOR acts as an inverter of its other input, so the ring keeps whichever state it has. With $S = 1$, $R = 0$ the second equation forces $Q' = 0$, and the first then gives $Q = 1$. With $S = 0$, $R = 1$ the first forces $Q = 0$, and the second gives $Q' = 1$. When the input returns to 0, the state remains.

| $S$ | $R$ | $Q$ afterwards |
|---|---|---|
| 0 | 0 | unchanged |
| 1 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 1 | not allowed |

With both inputs at 1 both outputs are 0, so $Q'$ is no longer the complement of $Q$. Worse, if the two inputs then fall together, each gate tries to rise and to push the other down, and the final state depends on tiny differences between them.

The equations with $S = R = 0$ have two solutions, $Q = 0$ and $Q = 1$. That is the point: the output is not a function of the present input, and the circuit is not [combinational](combinational-circuits.md) but sequential.

## The D latch

One data input avoids the forbidden case. A gated D latch has a data input $D$ and an enable $E$, and drives the previous circuit with $S = D E$ and $R = \bar D E$, which are never both 1 in the steady state. While $E = 0$ both are 0 and the bit is kept. While $E = 1$ the latch is set if $D = 1$ and reset if $D = 0$, so $Q$ follows $D$. The latch is then said to be **transparent**.

Transparency is a problem in a loop. Suppose a latch holds a number, an adder computes that number plus one, and the result returns to the latch. While $E = 1$ the new value passes through, is increased again, passes through again, and the number of steps depends on how long $E$ stays high. We need a storage element that takes one step per clock cycle.

## The edge-triggered flip-flop

Put two D latches in series. The first, called the master, is enabled when the clock is 0; the second, the slave, when the clock is 1. At no time, in the ideal picture, are both transparent.

While the clock is 0 the master follows $D$, and the slave holds the output. When the clock rises, the master closes and keeps the value that $D$ had at that moment, and the slave opens and shows it. While the clock is 1 the master does not listen to $D$, so the output stays still. When the clock falls, the slave closes on the value it already shows, and the master starts to follow $D$ again. The output can therefore change only at the rising edge, and

$$
Q_\text{next} = D \text{ at the rising edge}
$$

This circuit is a **D flip-flop**. In current usage, "latch" means a circuit controlled by the level of its enable and "flip-flop" one controlled by an edge, although older texts use the words more loosely.

![Left, the SR latch made of two NOR gates, the output of each being an input of the other. Right, a D flip-flop made of two D latches, where the inverter makes the master open while the clock is 0 and the slave while it is 1.](../../../figures/computer-architecture/digital-logic/latch-and-flip-flop.svg)

**Worked example.** The next figure applies the same data to a latch and to a flip-flop, both holding 0 at the start. At the first rising edge, time 2, $D = 1$ and both outputs become 1. At time 2.8 the data falls while the clock is still 1: the latch follows it down and, at 3.4, up again, whereas the flip-flop keeps 1. At time 6 the flip-flop samples 0 and keeps it until time 10, although $D$ has risen at 6.8. Over the three cycles the flip-flop shows the sequence 1, 0, 1: the values of $D$ at the three edges and nothing else.

![Simulated signals of a D latch and a D flip-flop with the same clock and data. The dotted lines mark the rising edges. The latch output copies the data whenever the clock is 1, while the flip-flop output changes only at the dotted lines.](../../../figures/computer-architecture/digital-logic/latch-and-flip-flop-timing.svg)

## Registers

A **register** of $n$ bits is a row of $n$ D flip-flops with a common clock. Usually it must keep its content for many cycles, so a [multiplexer](combinational-circuits.md) in front of each flip-flop chooses between new data and the present output, under a write-enable signal $w$: $D = w \cdot \text{new} + \bar w \cdot Q$. Gating the clock itself with $w$ looks simpler, but a glitch on $w$ while the clock is 1 could become a false edge.

If each flip-flop takes its data from its neighbour, the result is a shift register. All of them sample before any of them changes, so every bit moves exactly one place per cycle. The program builds the flip-flop from the two latches and shifts the bits 1, 0, 1, 1 into four of them. With transparent latches in their place, one bit could run through the whole row in a single cycle.

```python
class FlipFlop:
    def __init__(self):
        self.master = self.q = 0
    def step(self, clock, d):
        if clock == 0:
            self.master = d
        else:
            self.q = self.master

row = [FlipFlop() for _ in range(4)]
for bit in (1, 0, 1, 1):
    for clock in (0, 1):
        inputs = [bit] + [f.q for f in row[:-1]]
        for f, d in zip(row, inputs):
            f.step(clock, d)
    print(bit, [f.q for f in row])
```

```output
1 [1, 0, 0, 0]
0 [0, 1, 0, 0]
1 [1, 0, 1, 0]
1 [1, 1, 0, 1]
```

## Timing and the clock period

A real flip-flop needs $D$ to be stable for a **setup time** $t_\text{su}$ before the edge and a **hold time** $t_\text{h}$ after it, so that the loop of the master closes on a definite value. Its output appears a delay $t_\text{cq}$ after the edge.

Consider a path from one register, through logic with worst delay $t_\text{logic}$, to another register on the same clock. The data leaves after $t_\text{cq}$, takes $t_\text{logic}$, and must arrive $t_\text{su}$ before the next edge. If the edge reaches both registers at the same instant, the period $T$ must satisfy

$$
T \ge t_\text{cq} + t_\text{logic} + t_\text{su}
$$

Take illustrative values, not those of a particular circuit. With $t_\text{cq} = 50$ ps, $t_\text{logic} = 600$ ps and $t_\text{su} = 40$ ps, the period is at least 690 ps and the frequency at most about 1.45 GHz. Even with no logic at all the period could not go below 90 ps, so cutting the logic into shorter pieces brings a diminishing return.

There is a second condition. The new data must not arrive so early that it disturbs the capture of the old one: the shortest delay, $t_\text{cq,min} + t_\text{logic,min}$, must be at least $t_\text{h}$. The period does not appear in it, so slowing the clock cannot repair a violation.

## Metastability

If $D$ changes too close to the edge, the loop may be left near the balance point between its two states. It leaves that point eventually, but no fixed time is certain to be enough. This cannot be excluded for signals that come from outside, such as a button or a circuit with another clock. The usual remedy is to pass the signal through two flip-flops in series, giving the first a full cycle to decide before anything else uses its value. The probability of failure becomes very small, not zero.

## Common mistakes

- **Using "latch" and "flip-flop" as synonyms.** They agree if the data is still while the clock is 1, and differ otherwise.
- **Thinking that the flip-flop samples during the whole high phase.** It takes the value at the edge; later changes wait for the next one.
- **Curing a hold violation with a slower clock.** The period is not in that condition. What helps is extra delay on the short path, a flip-flop with a shorter hold time, or a smaller difference between the arrival times of the edge at the two registers.
- **Expecting a defined value at power-on.** The loop settles into one of its states, and which one is not known, so circuits include a reset.

## Where it leads

Registers divide time into cycles: during a cycle combinational logic computes, and at the edge all results are stored together. A register holding a state, with logic that computes the next one, is a [finite state machine](finite-state-machines.md). A [processor](../processors/von-neumann-architecture.md) is built on the same plan, with registers for the program counter and the data and an [ALU](adders-and-arithmetic-circuits.md) between them.
