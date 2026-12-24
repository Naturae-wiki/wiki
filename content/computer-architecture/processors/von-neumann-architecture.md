---
id: computer-architecture/processors/von-neumann-architecture
title: Von Neumann architecture
summary: A processor connected to one memory that holds both the program and its data, the cycle of fetching, decoding and executing instructions, and the bottleneck that sharing one memory creates.
prerequisites: [computer-architecture/digital-logic/flip-flops-and-registers, computer-architecture/digital-logic/adders-and-arithmetic-circuits]
tags: [processors, computer-organisation, stored-program]
aliases: [architettura di von Neumann, macchina di von Neumann, stored-program computer]
references:
  - title: "Von Neumann architecture"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Von_Neumann_architecture
    license: CC-BY-SA-4.0
    note: Checked the components, the 1945 report and its disputed credit, the Harvard comparison, the bottleneck and self-modifying code.
  - title: "The RISC-V Instruction Set Manual, Volume I: Introduction"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/intro.adoc
    license: CC-BY-4.0
    note: Checked the single address space, instruction fetch as an implicit read of memory, and the need for a fence after writing code.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An [adder](../digital-logic/adders-and-arithmetic-circuits.md) can add, and a [register](../digital-logic/flip-flops-and-registers.md) can remember, but a circuit wired to compute one formula computes only that formula. Early electronic machines such as ENIAC were given a new task by setting switches and moving cables. The idea behind nearly every general-purpose computer since is to write the task down as numbers, put those numbers in the same memory as the data, and build one fixed circuit that reads them one after another and does what they say. Changing the task then means changing the contents of a memory, with no rewiring.

The design carries the name of John von Neumann because he wrote the 1945 report, on the planned computer EDVAC, that made it widely known. The attribution is disputed: the report drew on the work of J. Presper Eckert, John Mauchly and their group, and circulated under von Neumann's name alone.

## The parts

A von Neumann machine has a processor, a memory, and input and output devices, joined by a set of shared wires called a **bus**. The **memory** is an array of words, each with a numerical address; it can be asked for the word at an address, or told to replace it. The processor contains:

- the **program counter** (PC), a register holding the address of the next instruction to fetch;
- the **instruction register** (IR), holding the instruction being carried out;
- one or more **data registers**, here a single one called the accumulator (A);
- the **arithmetic logic unit**, which computes;
- the **control unit**, a clocked circuit that raises the right control signals in the right order.

Nothing marks a word in memory as an instruction or as a number. What makes a word an instruction is that the program counter pointed to it when it was read.

## The instruction cycle

The processor repeats three steps for as long as it runs.

1. **Fetch.** Read the memory word whose address is in PC, put it in IR, and add 1 to PC.
2. **Decode.** Split the bits of IR into fields: which operation, on which operands.
3. **Execute.** Perform the operation. This may read or write memory, use the arithmetic unit, or overwrite PC.

Since PC is increased at every fetch, instructions run in the order in which they are stored, unless one of them changes PC. Overwriting PC is a **jump**. Doing so only if some condition holds is a conditional jump, and that is enough to build every loop and every `if`.

## A complete machine in sixteen words

Consider a memory of 16 words of 8 bits. An instruction uses the first hexadecimal digit for the operation and the second for an address $n$. Write $M[n]$ for the word at address $n$.

| Code | Name | Effect |
|---|---|---|
| 0 | HALT | stop |
| 1 | LOAD n | A ← M[n] |
| 2 | ADD n | A ← A + M[n] |
| 3 | SUB n | A ← A − M[n] |
| 4 | STORE n | M[n] ← A |
| 5 | JUMP n | PC ← n |
| 6 | JZ n | if A = 0 then PC ← n |

There is no multiplication, so the program in the figure computes $3 \times 4$ by adding 3 four times. Word 14 counts the additions still to do and word 15 collects the sum.

![The machine at the start of its first cycle: PC holds 0, so the word 1E at address 0 is read into the instruction register and decoded as LOAD 14. Instructions occupy words 0 to 8 and data words 12 to 15 of the same memory, and both kinds of word travel over the same bus.](../../../figures/computer-architecture/processors/von-neumann-machine.svg)

Here is the first pass through the loop, with the registers as they stand after each instruction.

| Fetched from | Word | Instruction | A | PC | Memory change |
|---|---|---|---|---|---|
| 0 | 1E | LOAD 14 | 4 | 1 | |
| 1 | 68 | JZ 8 | 4 | 2 | |
| 2 | 3D | SUB 13 | 3 | 3 | |
| 3 | 4E | STORE 14 | 3 | 4 | M[14] = 3 |
| 4 | 1F | LOAD 15 | 0 | 5 | |
| 5 | 2C | ADD 12 | 3 | 6 | |
| 6 | 4F | STORE 15 | 3 | 7 | M[15] = 3 |
| 7 | 50 | JUMP 0 | 3 | 0 | |

After four passes the counter is 0. The fifth LOAD puts 0 in A, the jump at address 1 is taken, and the machine halts at address 8. A simulator of the whole machine is hardly longer than its description:

```python
memory = [0x1E, 0x68, 0x3D, 0x4E, 0x1F, 0x2C, 0x4F, 0x50,
          0x00, 0x00, 0x00, 0x00, 0x03, 0x01, 0x04, 0x00]

def run(M):
    pc = a = fetches = data = 0
    while True:
        ir = M[pc]                          # fetch
        pc = (pc + 1) % 16
        fetches += 1
        op, n = ir >> 4, ir & 15            # decode
        if op in (1, 2, 3, 4):
            data += 1                       # one more memory access
        if op == 0: return fetches, data    # execute
        elif op == 1: a = M[n]
        elif op == 2: a = (a + M[n]) % 256
        elif op == 3: a = (a - M[n]) % 256
        elif op == 4: M[n] = a
        elif op == 5: pc = n
        elif op == 6 and a == 0: pc = n

print(run(memory), memory[15])
```

```output
(35, 25) 12
```

The counts can be checked by hand. Each of the four passes has 8 instructions, 6 of which use data in memory. The last visit adds LOAD, JZ and HALT, of which one uses data. That makes $4 \times 8 + 3 = 35$ fetches and $4 \times 6 + 1 = 25$ data accesses.

## Programs are data

Because instructions are ordinary words, a program can be read, copied and produced by another program. Loading an application from a disc, compiling a source file and translating code just before running it all rely on this.

A program can also alter itself. In the example, adding 1 to word 0 turns 1E into 1F, that is, LOAD 14 into LOAD 15. Early programs walked through arrays this way, by arithmetic on their own instructions. Registers that hold addresses later made the trick unnecessary, and modern systems normally forbid writing to memory pages that hold running code, since an attacker who can place bytes in a program's memory and have them executed controls the program.

The opposite accident is possible too. If the HALT at address 8 were missing and the next words were not zeros, the program counter would walk into the data and the machine would execute it without complaint.

## The bottleneck

Instructions and data share one path to one memory, so a fetch and a data access cannot happen at the same moment. In the example 35 instructions need $35 + 25 = 60$ memory accesses, about 1.7 for each instruction. If an access takes $50\unit{ns}$ and the internal work of an instruction $1\unit{ns}$, the memory accounts for $60 \times 50 = 3000\unit{ns}$ and the processor for $35\unit{ns}$. A processor with an infinitely fast arithmetic unit would finish in $3000$ instead of $3035\unit{ns}$, barely sooner. This limit is known as the **von Neumann bottleneck**.

A **Harvard architecture** gives instructions a memory and a path of their own. The two kinds of access can then overlap, but the 35 fetches still take $35 \times 50 = 1750\unit{ns}$, so for this program the gain is at most a factor $60/35 \approx 1.7$. The machine also loses the freedom to divide its memory between code and data as each program requires.

Most present processors combine the two. Programs see one address space holding everything, while inside the chip there are separate small, fast memories (caches) for recently used instructions and data. The seam is occasionally visible: on a RISC-V processor, a program that has just written new instructions must execute a special instruction, `fence.i`, before it can rely on fetching them, because the fetch might otherwise deliver the old contents.

## Common misconceptions

The program counter holds an address, not an instruction, and during execution it already points to the next instruction in this machine. Conventions differ: in RISC-V the PC visible to a program is the address of the current instruction, so jump distances must be computed according to the manual of the machine in question.

The strict sequence of fetch, decode and execute is a promise about results, not a description of modern circuits. Processors overlap the steps of many instructions and even reorder them, while making a single program's results come out as if each instruction had finished before the next began.

It is also wrong to think that so few operations make the machine fundamentally weaker. The real limits of this toy are its sixteen words and its time; a richer instruction set mainly makes programs shorter and faster. The next page, on instruction sets, replaces this toy with the commands of a real processor, and the pages on pipelining and the memory hierarchy attack its two sources of slowness.
