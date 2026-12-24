---
id: computer-architecture/processors/programmable-logic
title: Programmable logic
summary: Chips whose circuits are defined after manufacture, from lookup tables to hardware description languages.
prerequisites: [computer-architecture/digital-logic/finite-state-machines]
tags: [computer-architecture, digital-logic, hardware-design]
aliases: [logica programmabile, FPGA, field-programmable gate array]
references:
  - title: "Field-programmable gate array"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Field-programmable_gate_array
    license: CC-BY-SA-4.0
    note: Checked the logic cell, volatile configuration, hard blocks, design flow and the 2006 comparison with fixed chips in area, power and speed.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A circuit designed on paper can become a chip of its own, but preparing the manufacture is slow and expensive, and an error found afterwards means doing it again. Programmable logic avoids the factory. The chip is made in advance as a regular array of small general-purpose circuits and wires with switches. What it computes is decided later, by loading a string of bits that sets every circuit and every switch. The most common device of this kind is the **field-programmable gate array**, or FPGA. Loading the bits is not like loading a program: no instructions are fetched. The bits *are* the shape of the circuit, and all of it works at the same time.

## A gate made of memory

How can one circuit play the role of any gate? A function of $k$ bits has a truth table with $2^k$ rows, so it can be stored in $2^k$ bits of memory and read by using the inputs as the address. This is a **lookup table**, or LUT. In hardware it consists of $2^k$ storage cells and a multiplexer that selects one of them.

A 4-input LUT has 16 cells, which can be filled in $2^{16} = 65\,536$ ways, one for each function of four bits. An AND of four inputs and an irregular function with no short formula cost the same and take about the same time. What matters is the number of inputs, not the number of gates in the formula.

A wider function is split. Choose one input $x$ and write

$$
f = \bar x\, f_0 + x\, f_1
$$

where $f_0$ and $f_1$ are what remains of $f$ after setting $x$ to 0 and to 1. This **Shannon expansion** is true because for each value of $x$ one term vanishes and the other gives $f$. Both parts have one input fewer. A function of 6 inputs therefore needs at most $2^{2} = 4$ tables of 4 inputs, plus multiplexers that select among them by the two remaining inputs. Without special structure the number doubles for each additional input, but the functions in real circuits usually decompose far better.

## Cells, wires and special blocks

A **logic cell** contains a LUT, a D flip-flop, and a multiplexer that chooses whether the output is taken before or after the flip-flop. That is the pattern of a [finite-state machine](../digital-logic/finite-state-machines.md): logic followed by a register. Many cells also have a fast path to a neighbour for the carry of an adder, which would be slow through general wiring.

Between the cells run wires in rows and columns, joined at programmable switches. This interconnect takes up most of the chip, more than the logic itself. Around the edge, or in columns, are input/output circuits. Because some functions are needed often and are wasteful to build from tables, larger devices also include ready-made blocks: memories, multipliers, sometimes a whole processor.

In most FPGAs the configuration is held in static memory, which forgets when the power is removed. An external memory chip then supplies it at every start. Other devices use flash memory and keep the configuration.

## Worked example: a detector in lookup tables

A machine receives one bit $x$ per clock cycle and must output 1 when the last three bits were 101. Use four states: 00 for "nothing useful yet", 01 for "last bit was a 1" (without a 10 before it), 10 for "ended in 10", 11 for "ended in 101". From 00 a 1 leads to 01; from 01 a 0 leads to 10; from 10 a 1 leads to 11; from 11 a 0 leads to 10, since the last 1 can start a new pattern. The complete table, addressed by $Q_1Q_0x$, is this:

| address $Q_1Q_0x$ | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---|---|---|---|---|---|---|---|
| next state $D_1D_0$ | 00 | 01 | 10 | 01 | 00 | 11 | 10 | 01 |
| table for $D_1$ | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| table for $D_0$ | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |

The two lower rows are the contents of two LUTs with three inputs. No minimisation is needed: they are copied from the table. Two flip-flops hold $Q_1Q_0$, and a third LUT computes the output $Q_1Q_0$, a plain AND.

![The detector of 101 on two logic cells: each cell holds the eight bits of one column of the next-state table, selected by the present state and the input, followed by a flip-flop whose output returns to both tables.](../../../figures/computer-architecture/processors/lut-state-machine.svg)

Now suppose the pattern should be 110 instead. The wires stay the same; other bits are loaded. The program below simulates the two cells and treats the configuration as data.

```python
def run(next_state, bits):
    """next_state[address] = D1D0; returns the output after each input bit."""
    lut1 = [s >> 1 for s in next_state]     # contents of the table for D1
    lut0 = [s & 1 for s in next_state]      # contents of the table for D0
    q1 = q0 = 0
    out = ""
    for x in bits:
        address = 4 * q1 + 2 * q0 + int(x)
        q1, q0 = lut1[address], lut0[address]   # clock edge
        out += str(q1 & q0)
    return lut1, lut0, out

print(run([0, 1, 2, 1, 0, 3, 2, 1], "110101100"))   # pattern 101
print(run([0, 1, 0, 2, 3, 2, 0, 1], "110101100"))   # pattern 110
```

```output
([0, 0, 1, 0, 0, 1, 1, 0], [0, 1, 0, 1, 0, 1, 0, 1], '000101000')
([0, 0, 0, 1, 1, 1, 0, 0], [0, 1, 0, 0, 1, 0, 0, 1], '001000010')
```

In the input 110101100 the pattern 101 ends at positions 4 and 6, and 110 ends at positions 3 and 8, counting from 1. The outputs agree.

## From a description to a bit file

Nobody fills in thousands of tables by hand. The designer writes the circuit in a **hardware description language**, such as Verilog or VHDL. In Verilog the detector is

```text
module detector(input clk, input x, output found);
  reg [1:0] q = 0;
  always @(posedge clk)          // on every rising edge, all at once
    case ({q, x})
      3'b001, 3'b011, 3'b111: q <= 2'b01;
      3'b010, 3'b110:         q <= 2'b10;
      3'b101:                 q <= 2'b11;
      default:                q <= 2'b00;
    endcase
  assign found = q[1] & q[0];    // a wire, not a step
endmodule
```

The text looks like a program but describes hardware that exists permanently. The `assign` line is a gate that is always active, and several `always` blocks would be several circuits working side by side. Tools then process it in stages. **Simulation** checks the behaviour on test inputs. **Synthesis** turns the description into LUTs, flip-flops and special blocks. **Place and route** gives every element a position and every connection a path. **Timing analysis** adds up the delays, and finally the **bitstream** is produced and loaded.

Placement matters because wires are slow. With invented but plausible delays, let a flip-flop take $0.1\unit{ns}$ to show its value, a LUT $0.2\unit{ns}$, each stretch of wire $0.5\unit{ns}$, and let the input be stable $0.1\unit{ns}$ before the edge. A path through one LUT has two wires and needs a period of $0.1 + 0.5 + 0.2 + 0.5 + 0.1 = 1.4\unit{ns}$, about $714\unit{MHz}$. A path through four LUTs has five wires: $0.1 + 4\times0.2 + 5\times0.5 + 0.1 = 3.5\unit{ns}$, about $286\unit{MHz}$. Wires make up $2.5$ of the $3.5\unit{ns}$. Registers between the LUTs restore the short period and add cycles of latency, as in [pipelining](pipelining.md). They are cheap here, since each cell already has a flip-flop.

## What the flexibility costs

A fixed chip, called an ASIC, needs no configuration memory and no switches along its wires. One study from 2006 found that designs on FPGAs took on average about 40 times the area, consumed about 12 times the dynamic power and ran at about a third of the speed. Ready-made blocks reduce the gap, and the numbers change with the technology, but the direction does not: generality is paid for in silicon.

Against a processor the comparison is different. The clock of an FPGA design is usually much lower, so it wins only by doing more in each cycle: hundreds of small operations in parallel, on operands of exactly the width needed, with data flowing from one unit to the next without passing through memory. Tasks with a fixed structure and a strict response time fit well, such as signal processing, network equipment and the testing of a chip design before manufacture. A task with many different steps, each used rarely, fits a processor better, because unused circuits still occupy cells.

## Common mistakes

**Reading the description as a sequence of steps.** In a clocked block, `<=` assignments take effect together at the edge. The pair `a <= b; b <= a;` exchanges two registers, while the same assignments in a sequential language would lose a value.

**Trusting simulation alone.** A functional simulation normally ignores real delays. A design can be logically correct and fail on the chip because its longest path is too slow for the clock.

**Counting gates.** Capacity is used up by LUTs, flip-flops, special blocks and wiring. A device may be full because one of them has run out, while others are free.

## Connections

The lookup table is a direct use of the truth tables of [combinational circuits](../digital-logic/combinational-circuits.md). An FPGA can also hold a whole processor with the [instruction set](instruction-sets-and-assembly-language.md) of one's choice, which is a common way to test a new one.
