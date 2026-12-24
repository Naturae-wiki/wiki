---
id: computer-architecture/processors/processor-performance
title: Processor performance
summary: Execution time from instruction count, cycles per instruction and clock rate, and what each design choice changes.
prerequisites: [computer-architecture/processors/instruction-sets-and-assembly-language]
tags: [processors, performance, benchmarks]
aliases: [prestazioni del processore, cicli per istruzione, iron law of performance]
references:
  - title: "The RISC-V Instruction Set Manual, Volume I: Zicntr Extension for Base Counters and Timers"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/zicntr.adoc
    license: CC-BY-4.0
    note: Checked the cycle, time and retired-instruction counters, and CPI as cycles divided by instructions retired with one hardware thread per core.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A processor with a higher clock rate can be slower than its rival. A program with fewer instructions can take longer than one with more. Such results look like paradoxes only while speed is judged by a single number. The time a program takes is a product of three factors, and many design decisions improve one of them at the expense of another. Judging a design means multiplying all three.

## The performance equation

A processor is a clocked circuit: its registers can change only at the ticks of a clock, and the interval between ticks is the **cycle time** $T_c$. Its inverse is the **clock rate** $f = 1/T_c$; at $2\unit{GHz}$ a cycle lasts $0.5\unit{ns}$. While a program runs, let

- $N$ be the **instruction count**, the number of instructions executed (an instruction in a loop counts once for every pass);
- $C$ be the number of clock cycles that go by;
- $\text{CPI} = C/N$ be the average number of **cycles per instruction**.

The time is the number of cycles times the length of each, and $C = N \cdot \text{CPI}$ by definition, so

$$
T = N \times \text{CPI} \times T_c = \frac{N \times \text{CPI}}{f}
$$

The units confirm it: instructions, times cycles per instruction, times seconds per cycle, leave seconds. The formula assumes that the clock rate is constant during the run and that $T$ counts only the time in which the processor works on this program, not waiting for a disc or for other programs.

CPI is an average over kinds of instruction. If kind $i$ is executed $N_i$ times and takes $c_i$ cycles each time on average, then

$$
\text{CPI} = \sum_i \frac{N_i}{N}\, c_i
$$

The weights $N_i/N$ belong to the program and to its input. A processor therefore has no CPI of its own, only a CPI for a given program.

## Three versions of one loop

Take the loop from the page on [instruction sets](instruction-sets-and-assembly-language.md), which adds up an array. It runs one `addi`, and then for each element `lw`, `add`, `addi`, `addi`, `bne`. For 1000 elements this makes 3001 arithmetic instructions, 1000 loads and 1000 branches, $N = 5001$ in all.

Suppose (these figures are invented) that on a processor with a $2\unit{GHz}$ clock arithmetic takes 1 cycle, a load 3 and a branch 2, and that the instructions do not overlap. Then

$$
C = 3001 \times 1 + 1000 \times 3 + 1000 \times 2 = 8001, \qquad \text{CPI} = \frac{8001}{5001} \approx 1.60
$$

and $T = 8001 \times 0.5\unit{ns} \approx 4.00\unit{\mu s}$. There are two proposals to improve it.

**A faster clock.** The hardware team offers $2.5\unit{GHz}$, that is, cycles of $0.4\unit{ns}$. The memory does not become faster with the clock, so the $1.5\unit{ns}$ of a load no longer fit in 3 cycles and it needs 4. The count becomes $3001 + 4000 + 2000 = 9001$ cycles and $T = 9001 \times 0.4 \approx 3.60\unit{\mu s}$. The clock rate rose by 25% but the program is only $8001 \times 0.5/(9001 \times 0.4) \approx 1.11$ times as fast.

**A better compiler.** The software team keeps the old processor and treats four elements in each pass: four loads at offsets 0, 4, 8 and 12, four `add`, one `addi` for the address, one for the counter, and one `bne`. This is called loop unrolling, and it works directly here because 1000 is a multiple of 4. In 250 passes there are $1 + 250 \times 6 = 1501$ arithmetic instructions, 1000 loads and 250 branches, so $N = 2751$ and

$$
C = 1501 + 3000 + 500 = 5001, \qquad \text{CPI} \approx 1.82, \qquad T \approx 2.50\unit{\mu s}
$$

This is $1.60$ times as fast as the original, although its CPI is *worse*. The unrolled loop dropped cheap instructions and kept all the expensive loads, so the average cost went up while the total went down.

![Execution time of the three versions, split by kind of instruction. The faster clock shortens the arithmetic and the branches but leaves the time for loads almost as it was. Unrolling removes half of the arithmetic and three quarters of the branches, and wins despite having the highest CPI.](../../../figures/computer-architecture/processors/performance-three-versions.svg)

## Which decision moves which factor

| Decision | $N$ | CPI | $T_c$ |
|---|---|---|---|
| Algorithm, input | yes | through the mix | no |
| Compiler | yes | through the mix | no |
| Instruction set | yes | yes | yes |
| Organisation of the processor | no | yes | yes |
| Circuit technology | no | indirectly, through memory | yes |

The rows are not independent. An instruction that does more work can lower $N$, but if it needs a longer path through the logic it can lengthen the cycle for *every* instruction, since the clock must wait for the slowest path between two registers. Dividing the work into shorter steps permits a faster clock, but each instruction then takes more steps. Pipelining, the subject of the next page, overlaps those steps so that CPI stays near 1 all the same. Processors that start several instructions in one cycle can bring CPI below 1; people then often quote the inverse, **instructions per cycle** (IPC).

The clock has a physical limit as well. The power that switching circuits consume grows roughly as $V^2 f$, with $V$ the supply voltage, and a higher $f$ usually calls for a higher $V$. Beyond some point the chip cannot get rid of the heat, and other ways to gain speed are needed.

## Speed-up and misleading rates

To compare two machines or two versions, use the ratio of times on the same task. Version B is $T_A/T_B$ **times as fast** as A. The ratio of the equation for the two,

$$
\frac{T_A}{T_B} = \frac{N_A}{N_B}\cdot\frac{\text{CPI}_A}{\text{CPI}_B}\cdot\frac{f_B}{f_A}
$$

shows when a shortcut is safe. The same compiled program on two processors with the same instruction set has the same $N$, normally, and the comparison reduces to $\text{CPI}/f$. The clock rate alone decides only if CPI is also the same.

A rate that has often been advertised is MIPS, millions of instructions per second, equal to $f/(\text{CPI}\times 10^6)$. For the original loop it is $5001/4.0005 \approx 1250$, and for the unrolled loop $2751/2.5005 \approx 1100$. The faster program has the lower MIPS. The rate counts instructions completed, not work done, and here the work is to add up 1000 numbers.

## Several programs at once

Machines are compared with **benchmarks**, collections of programs meant to resemble real use. Reducing many times to one number needs care. Suppose program 1 takes 10 s on machine A and 20 s on machine B, while program 2 takes 40 s on A and 20 s on B.

| | A | B | time on B / time on A |
|---|---|---|---|
| Program 1 | 10 s | 20 s | 2 |
| Program 2 | 40 s | 20 s | 0.5 |

The arithmetic mean of the ratios is $1.25$, which seems to say that B is slower. Take the ratios the other way round, A over B, and they are $0.5$ and $2$: the mean is again $1.25$, and now A seems slower. The geometric mean, $\sqrt{2 \times 0.5} = 1$, does not depend on which machine is the reference, which is why some benchmark suites use it. It still does not predict a time. Someone who runs each program once waits 50 s with A and 40 s with B; someone who runs the first one ten times for each run of the second waits 140 s with A and 220 s with B. The question to settle first is which mixture of work matters.

## Measuring CPI

The three factors can be observed on real machines. RISC-V defines three counters that a program may read, where the system permits it: cycles (`rdcycle`), instructions completed (`rdinstret`) and real time (`rdtime`). Read them before and after a piece of code, subtract, and the first difference divided by the second is the CPI. This holds when a single stream of instructions has the core to itself. If several share a core, the cycle counter counts for all of them.

Such measurements often contradict tables of instruction timings. How long a load takes depends on where the data is found, and how long a branch takes depends on whether its outcome was predicted. In the equation those effects all appear in the CPI, which makes it the factor that later pages on pipelining and on the memory hierarchy try hardest to reduce. The equation also explains why improving one kind of instruction has limited value: the loads in the example take $3000$ of $8001$ cycles, so even free loads would leave $5001$. That argument in general form is Amdahl's law.
