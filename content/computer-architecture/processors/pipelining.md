---
id: computer-architecture/processors/pipelining
title: Pipelining
summary: Overlapping the stages of successive instructions, and the hazards that force stalls.
prerequisites: [computer-architecture/processors/processor-performance]
tags: [processors, pipelining, performance]
aliases: [pipeline, esecuzione in pipeline, instruction pipelining]
references:
  - title: "Classic RISC pipeline"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Classic_RISC_pipeline
    license: CC-BY-SA-4.0
    note: Checked the five stages, forwarding, the one-cycle stall after a load, the cost of taken branches, delay slots and precise exceptions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Four people have laundry to do, and there is one washer, one dryer and one ironing board. Nobody waits for the first person to finish ironing before starting the washer. As soon as a load moves to the dryer, the next goes in. Each load takes as long as before, but loads are finished much more often. A pipelined processor treats instructions in this way. Executing an instruction is a sequence of steps that use different circuits, and several instructions can be under way at once, each in a different step. The gain is in throughput, not in the time for one instruction. It would come free if instructions were independent; they are not, and handling their dependences is most of the difficulty.

## Five stages

The classic division, for a load-store [instruction set](instruction-sets-and-assembly-language.md) such as RISC-V, has five **stages**:

- **IF**, instruction fetch: read the instruction at the address in the program counter;
- **ID**, decode: work out what it is and read its source registers;
- **EX**, execute: do the arithmetic, or compute an address, or compare the operands of a branch;
- **MEM**, memory: read or write data, for loads and stores only;
- **WB**, write-back: put the result in the destination register.

Between two stages sits a [register](../digital-logic/flip-flops-and-registers.md) that captures everything the next stage needs. At each clock tick every instruction moves forward by one stage. If nothing interferes, instruction number $i$ is in IF in cycle $i$ and in WB in cycle $i + 4$. The registers keep the stages separate: the circuits of EX can work on one instruction while those of ID already read the operands of the next.

## What is gained

With $k$ stages and no interference, the first instruction ends in cycle $k$ and one more ends in every cycle after that, so $N$ instructions take $N + k - 1$ cycles. For large $N$ the number of cycles per instruction (CPI) tends to 1.

The clock must allow for the slowest stage and for the delay of the registers. Suppose (invented figures) that the five stages need 200, 100, 180, 200 and 100 ps, and a register 20 ps. A processor that does everything in one long cycle needs $780 + 20 = 800$ ps per instruction. The pipelined one needs a cycle of $200 + 20 = 220$ ps. In the ideal case it is

$$
\frac{800}{220} \approx 3.6
$$

times as fast, not 5. Two things are lost: the stages are not equally long, and each adds the delay of a register. The time for one instruction has actually grown, from 800 to $5 \times 220 = 1100$ ps.

## Hazards

A **hazard** is a situation in which the next instruction cannot do its next stage in the next cycle without giving a wrong result. There are three kinds.

**Structural hazards.** Two instructions need the same circuit at the same time. With a single memory that serves one request per cycle, a load in MEM would clash with the fetch of a later instruction. The usual solution is to duplicate the resource, here with separate [caches](../memory-and-parallelism/cache-memory.md) for instructions and data.

**Data hazards.** An instruction needs a result that is not yet in its register. In

```text
addi x11, x11, -1
bne  x11, x0, loop
```

the `addi` writes `x11` in its WB, in cycle 5 if it starts in cycle 1. The `bne` would read it in ID in cycle 3, and would find the old value.

**Control hazards.** After a branch, the processor does not know which instruction to fetch until the branch has been evaluated.

The general remedy is the **stall**: hold the instruction and those behind it where they are, and let empty slots, called bubbles, move down the pipeline. It is always correct and always costs time. The rest of the design consists of avoiding stalls.

## Forwarding

In the example the new value of `x11` exists long before it is written: `addi` computes it in EX, in cycle 3, and `bne` needs it at the start of its own EX, in cycle 4. An additional path carries the output of the arithmetic unit back to its input. This is **forwarding**, or bypassing. The control logic compares the destination registers of the instructions ahead with the sources of the one entering EX, and picks the most recent match. Results of arithmetic then never cause a stall in this pipeline.

A load is different. Its value comes out of the memory at the end of MEM, one cycle later. If the very next instruction needs it in EX, that instruction would need the value at the start of the same cycle in which it is being read. No wire carries data back in time, so one stall remains: the **load-use** hazard.

Without forwarding, a consumer waits until the value is in the register. Assume that a register written in WB can be read in ID during the same cycle. Then the consumer's EX comes at least 3 cycles after the producer's EX, against 1 with forwarding (2 after a load).

## A loop, cycle by cycle

This loop, from the page on instruction sets, adds up an array. Assume forwarding, and a processor that keeps fetching the instructions after a branch until the branch is evaluated in EX. If the branch is taken, the two instructions fetched in the meantime are wrong and are discarded, or **flushed**, at a cost of 2 cycles.

![Stages occupied in each cycle during one pass of the loop, followed by the first instruction of the next pass. In (a) the add waits one cycle for the value loaded just before it, and the instructions behind it wait too. In (b) an independent instruction fills that gap. Both lose two cycles after the taken branch.](../../../figures/computer-architecture/processors/pipeline-loop-timing.svg)

One pass has 5 instructions and takes $5 + 1 + 2 = 8$ cycles, so its CPI is $1.6$. A compiler can improve this without any change to the hardware. The instruction `addi x10, x10, 4` does not depend on `add`, and the load has already read `x10` by the time it changes. Moved between `lw` and `add`, it does useful work during the wait, and the pass takes 7 cycles. Choosing the order in this way is called **instruction scheduling**.

The rules are few enough to be programmed. The function records, for each register, the first cycle in which its value can enter an EX stage.

```python
def cycles(program, passes, forwarding=True):
    ready, ex = {}, 2              # so that the first instruction has EX in cycle 3
    first, body = program
    for op, dest, sources in first + body * passes:
        ex = max([ex + 1] + [ready.get(s, 0) for s in sources])
        if dest:
            wait = 3 if not forwarding else 2 if op == "lw" else 1
            ready[dest] = ex + wait
        if op == "bne":
            last_branch, ex = ex, ex + 2          # taken: two slots flushed
    return last_branch + 2         # the last branch is not taken; it ends in WB

init = [("addi", "x12", [])]
lw, add = ("lw", "x13", ["x10"]), ("add", "x12", ["x12", "x13"])
next_, count = ("addi", "x10", ["x10"]), ("addi", "x11", ["x11"])
bne = ("bne", None, ["x11"])

original = (init, [lw, add, next_, count, bne])
reordered = (init, [lw, next_, add, count, bne])
N = 1 + 5 * 1000
for name, c in [("no forwarding", cycles(original, 1000, False)),
                ("forwarding", cycles(original, 1000)),
                ("reordered", cycles(reordered, 1000))]:
    print(f"{name}: {c} cycles, CPI {c / N:.2f}")
```

```output
no forwarding: 11003 cycles, CPI 2.20
forwarding: 8003 cycles, CPI 1.60
reordered: 7003 cycles, CPI 1.40
```

The second line can be checked by hand: $N + k - 1 = 5005$ cycles without hazards, plus 1000 stalls after loads, plus $2 \times 999$ for the branches that are taken, make $8003$. With the clock figures above, the reordered loop takes $7003 \times 220\unit{ps} \approx 1.54\unit{\mu s}$, and the single-cycle processor $5001 \times 800\unit{ps} \approx 4.00\unit{\mu s}$: $2.6$ times as fast, out of an ideal $3.6$.

## How deep should a pipeline be?

If $k$ stages give a clock $k$ times as fast, why stop at five? Suppose the logic, 780 ps in all, could be divided evenly, with 20 ps for each register, and that the cycles lost per instruction grow with the depth, as $0.1\,k$. (A deeper pipeline has fetched more wrong instructions by the time a branch is resolved.) The time per instruction is

$$
\left(\frac{780}{k} + 20\right)\left(1 + 0.1\,k\right)
$$

It is 264 ps for $k = 5$, 177 for $k = 20$ and 198 for $k = 40$. Beyond some depth the register delays and the lost cycles outweigh the shorter steps. The numbers are illustrative, but the shape is general: there is a best depth, and it increases as fewer cycles are lost.

## Common mistakes

**Saying that a pipeline makes each instruction faster.** It usually makes it slower. What improves is the rate of completion.

**Taking every dependence for a stall.** A dependence belongs to the program; whether it is a hazard, and what it costs, depends on the pipeline. With forwarding, most of those in the loop cost nothing.

**Forgetting interruptions.** If a load fails in MEM, later instructions are already in the pipeline. They must be cancelled without having changed a register or the memory, and the earlier ones must complete. The program then sees a **precise** exception, as if instructions ran one at a time.

## Connections

In the equation of [processor performance](processor-performance.md), pipelining shortens the cycle time while trying to hold CPI near 1. Fetching past every branch as if it were not taken is a crude guess, and in this loop it is nearly always wrong. [Branch prediction](branch-prediction.md) improves on it. [Out-of-order execution](out-of-order-execution.md) lets hardware do the reordering that the compiler did here, and is usually combined with starting more than one instruction per cycle.
