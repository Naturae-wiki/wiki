---
id: computer-architecture/processors/instruction-sets-and-assembly-language
title: Instruction sets and assembly language
summary: The commands a processor understands, their encoding and addressing, shown with RISC-V.
prerequisites: [computer-architecture/processors/von-neumann-architecture]
tags: [processors, assembly-language, risc-v]
aliases: [insieme di istruzioni, linguaggio assembly, instruction set architecture]
references:
  - title: "The RISC-V Instruction Set Manual, Volume I: RV32I Base Integer Instruction Set"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/rv32.adoc
    license: CC-BY-4.0
    note: Checked the registers, the instruction formats and immediate layouts, sign extension, branch and jump ranges, LUI, JAL, JALR and the load-store rule.
  - title: "The RISC-V Instruction Set Manual, Volume I: Introduction"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/intro.adoc
    license: CC-BY-4.0
    note: Checked the optional 16-bit instructions and the storage of instructions as little-endian parcels.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The toy machine of the page on the [von Neumann architecture](von-neumann-architecture.md) had seven commands. A real processor has more, but the principle is the same: each command is a pattern of bits, and the hardware is built to react to it. The list of commands, together with the registers, the memory and the effects that a program can rely on, is the **instruction set architecture** (ISA). It is a contract with two sides. Compilers produce any program out of the listed instructions, and chip designers may build the circuits however they like, provided that each instruction has the promised effect. That is why one program can run on a small, slow chip and on a large, fast one.

**Assembly language** is the ISA in readable form. One line normally stands for one instruction, and a program called the assembler translates the line into bits. The examples here use RV32I, the 32-bit base integer instruction set of RISC-V, whose specification is open.

## What a program can see

An RV32I program sees three things: 32 registers of 32 bits, called `x0` to `x31`; the program counter `pc`, which holds the address of the current instruction; and a memory in which every *byte* has its own 32-bit address. Register `x0` always reads as 0, and writing to it has no effect.

RISC-V is a **load-store** architecture. Arithmetic works on registers only, and separate instructions move values between registers and memory. A 32-bit word fills four consecutive byte addresses, so neighbouring words of an array are 4 apart.

| Instruction | Effect | Kind |
|---|---|---|
| `add rd, rs1, rs2` | rd ← rs1 + rs2 | arithmetic, two registers |
| `addi rd, rs1, imm` | rd ← rs1 + imm | arithmetic, register and constant |
| `lw rd, imm(rs1)` | rd ← word at address rs1 + imm | load |
| `sw rs2, imm(rs1)` | word at address rs1 + imm ← rs2 | store |
| `beq rs1, rs2, target` | if rs1 = rs2, continue at target | conditional branch |
| `jal rd, target` | rd ← pc + 4, continue at target | jump |

In the names, `rs1` and `rs2` are source registers, `rd` is the destination, and `imm`, the **immediate**, is a constant stored inside the instruction. The other instructions of RV32I are mostly variations: subtraction, logic, shifts and comparisons, loads and stores of 8 and 16 bits, and branches such as `bne` (not equal) and `blt` (less than).

## A loop in assembly

Let `x10` hold the address of an array of words and `x11` its length, at least 1. This program leaves the sum in `x12`:

```text
      addi x12, x0, 0      # sum = 0
loop: lw   x13, 0(x10)     # x13 = current element
      add  x12, x12, x13   # sum = sum + x13
      addi x10, x10, 4     # address of the next element
      addi x11, x11, -1    # one element fewer to go
      bne  x11, x0, loop   # repeat while x11 is not 0
```

The word `loop` is a label, a name for an address; it produces no instruction. There is no "set to zero" and no "subtract a constant", because `addi` with `x0` or with a negative constant already does both. For the array 5, 7, 9 the first instruction runs once and the other five run three times, 16 instructions in all.

## From text to bits

Every RV32I instruction is 32 bits long. The bits are divided into fields, and there are a few **formats** that differ in how they use the bits left over for the immediate:

- **R** has three registers (`add`); **I** has two registers and a 12-bit immediate (`addi`, `lw`).
- **S** has two sources and an immediate (`sw`); **B** is the same with the bits of the immediate arranged differently (`beq`, `bne`).
- **U** and **J** have one register and a 20-bit immediate (`lui`, `jal`).

Whenever a format has `rs1`, `rs2` or `rd`, that field is in the same place. The circuit can therefore start reading the registers before it has worked out which instruction it has.

Take `addi x10, x10, 4`. In the I format the fields, from the left, are the immediate 4, the source 10, the function code 0 (three bits that say "add"), the destination 10, and the operation code `0010011`:

$$
\underbrace{000000000100}_{\text{imm}}\;\underbrace{01010}_{\text{rs1}}\;\underbrace{000}_{\text{funct3}}\;\underbrace{01010}_{\text{rd}}\;\underbrace{0010011}_{\text{opcode}}
$$

Regrouped in fours, this is `0000 0000 0100 0101 0000 0101 0001 0011`, or `00450513` in hexadecimal. The figure shows the whole program encoded in this way.

![The six instructions of the loop as 32-bit words, each divided into its fields, with the bit positions along the top. The fields rs1 and rd keep their places in every format that has them; the branch stores its distance of −16 bytes in two separate pieces.](../../../figures/computer-architecture/processors/riscv-encoding.svg)

The branch does not contain the address of `loop`. It contains a distance from its own address: the branch is at address 20 and `loop` at 4 if the program starts at 0, so the distance is $4 - 20 = -16$. The words would be unchanged if the program were loaded elsewhere.

The next program checks the encoding by running it. It takes the six words, extracts the fields and does what they say, for the array 5, 7, 9 stored at address 100.

```python
code = [0x00000613, 0x00052683, 0x00D60633, 0x00450513, 0xFFF58593, 0xFE0598E3]
mem = {100: 5, 104: 7, 108: 9}
x = [0] * 32
x[10], x[11] = 100, 3

def signed(value, bits):
    return value - (1 << bits) if value >> (bits - 1) else value

pc = steps = 0
while pc < 4 * len(code):
    w = code[pc // 4]
    op, rd, rs1, rs2 = w & 127, w >> 7 & 31, w >> 15 & 31, w >> 20 & 31
    imm = signed(w >> 20, 12)
    after = pc + 4
    if op == 0b0010011:                     # addi
        x[rd] = (x[rs1] + imm) % 2**32
    elif op == 0b0110011:                   # add
        x[rd] = (x[rs1] + x[rs2]) % 2**32
    elif op == 0b0000011:                   # lw
        x[rd] = mem[x[rs1] + imm]
    elif op == 0b1100011:                   # bne, format B
        d = (w >> 31) << 12 | (w >> 7 & 1) << 11 | (w >> 25 & 63) << 5 | (w >> 8 & 15) << 1
        if x[rs1] != x[rs2]:
            after = pc + signed(d, 13)
    pc = after
    steps += 1

print("sum", x[12], "after", steps, "instructions")
```

```output
sum 21 after 16 instructions
```

It recognises just the four operations in use and never writes to `x0`; a full simulator would also have to look at the function codes.

## Where operands come from

The ways to name an operand are called **addressing modes**. RV32I has four, and the loop uses them all.

- **Register**: the operand is in a register, as in `add`.
- **Immediate**: it is in the instruction itself, as in `addi`.
- **Base plus offset**: it is in memory, at a register plus a constant, as in `lw x13, 0(x10)`. With `8(x10)` the instruction would read two words further on. This suits fields of a record and local variables.
- **PC-relative**: a branch or a `jal` goes to `pc` plus a constant.

The limits come from the field widths. A 12-bit [two's complement](../digital-logic/integer-representation.md) immediate covers $-2048$ to $2047$. A branch distance is always even, so its lowest bit is not stored and 12 bits reach about 4 KiB either way; `jal`, with 20 bits, reaches about 1 MiB.

A larger constant takes two instructions. `lui rd, imm` puts 20 bits in the upper part of a register and zeros in the lower 12, and an `addi` completes it. To obtain 4095, which does not fit in a 12-bit immediate, write `lui x5, 1`, which gives $1 \times 4096$, then `addi x5, x5, -1`. The apparent choice, `lui` with 0 and `addi` with 4095, fails because the twelve ones of 4095 would be read as $-1$.

## Calling a function

`jal x1, f` jumps to `f` and leaves the address of the instruction after the call in `x1`. The function returns with `jalr x0, 0(x1)`, which jumps to the address held in `x1` and discards the new return address by writing it to `x0`. The assembler accepts `ret` as another name for it, a **pseudoinstruction**: a convenient spelling that has no encoding of its own.

If `f` calls another function, `x1` is overwritten, so `f` must first save it in memory, on the stack pointed to by `x2`. The RV32I instructions treat `x1` and `x2` like every other register except `x0`. The use of `x1` and `x2` is a convention among programs, which lets code from different compilers work together.

## Common mistakes

Adding 1 to move to the next element of an array of words is the classic slip: the step is 4, because addresses count bytes. Another is to look for types. A register holds 32 bits, and it is the instruction that decides whether they are signed (`blt`), unsigned (`bltu`) or an address. Overflow in `add` raises no error either: the result is kept modulo $2^{32}$.

Assembly is not the same for all processors. The x86 family has instructions of varying length, from 1 to 15 bytes, and many of its arithmetic instructions can take an operand from memory. RISC-V itself has optional 16-bit forms of common instructions. Nor is a shorter program necessarily a faster one, since instructions differ in the time they need. How to weigh instruction count against time is the subject of the page on processor performance, and the regular formats seen here will matter again for pipelining.
