---
id: computer-architecture/processors/vector-instructions
title: Vector instructions
summary: One instruction that works on several numbers at once, and what stops a loop from using it.
prerequisites: [computer-architecture/processors/instruction-sets-and-assembly-language, computer-architecture/processors/processor-performance]
tags: [computer-architecture, parallelism, performance]
aliases: [istruzioni vettoriali, istruzioni SIMD, SIMD instructions]
references:
  - title: "The RISC-V Instruction Set Manual: Vector Extension"
    author: RISC-V International
    url: https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/vector-common.adoc
    license: CC-BY-4.0
    note: Checked VLMAX = LMUL*VLEN/SEW, the strip-mining loop, the rules for vl, masks, and ordered and unordered sum reductions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A loop that adds two arrays of a thousand numbers spends much of its effort on things other than adding: fetching and decoding the same few instructions a thousand times, advancing pointers, testing for the end. The additions themselves are independent of one another. A **vector instruction** exploits this. Its operands are registers wide enough to hold several numbers, and it applies one operation to all of them, element by element. The scheme is called SIMD, for *single instruction, multiple data*. It costs less hardware than several complete cores, since one instruction is fetched and decoded for many results.

## Lanes and vector length

A vector register of $V$ bits holds $V/S$ elements of $S$ bits. With 128 bits that is four numbers of 32 bits, or two of 64 bits, or sixteen bytes. Each position is a **lane**. An addition of vectors computes, for each lane $i$,

$$
d_i = a_i + b_i
$$

with no carry from one lane to the next. Loads and stores move a whole vector between a register and consecutive addresses, and a **broadcast** copies one number to all lanes. Data from different lanes meet only in special instructions, such as permutations and reductions.

Two designs exist. In the first, the width is part of the instruction: x86 has had families of 128, 256 and 512 bits, and a program written for one width does not profit from a wider machine until it is rewritten or recompiled. In the second, the program asks how many elements it may process. The RISC-V vector extension does this with `vsetvli`: the program states how many elements are left, and the processor writes in the register `vl` how many the next instructions will handle. The largest possible value is

$$
\text{VLMAX} = \text{LMUL}\cdot\frac{\text{VLEN}}{\text{SEW}}
$$

where VLEN is the register width in bits, SEW the element width in bits and LMUL the number of registers grouped into one operand.

## A loop cut into strips

The standard example computes $y_i \leftarrow a x_i + y_i$ for $n$ numbers of 32 bits:

```text
# a0 = n, a1 = address of x, a2 = address of y, fa0 = a
loop:
    vsetvli t0, a0, e32, m1, ta, ma   # t0 = vl = elements in this strip
    vle32.v v0, (a1)                  # load vl elements of x
    vle32.v v1, (a2)                  # load vl elements of y
    vfmacc.vf v1, fa0, v0             # v1 = v1 + a * v0
    vse32.v v1, (a2)                  # store vl elements of y
    slli    t1, t0, 2                 # bytes processed = 4 * vl
    add     a1, a1, t1
    add     a2, a2, t1
    sub     a0, a0, t0
    bnez    a0, loop
```

Cutting a long loop into pieces of the vector length is called **strip mining**. Take $n = 10$ and VLEN = 128, so VLMAX is 4. The first strip has 4 elements. With 6 left, a common implementation takes 4 and then 2. The specification also allows 3 and 3, because when more than VLMAX but fewer than $2\cdot\text{VLMAX}$ elements remain, the processor may split them more evenly; the loop is correct in both cases, since it advances by the value it was given.

![Ten elements processed in strips of four lanes: two full strips and a last strip in which two lanes are inactive, compared with the ten separate steps of the scalar loop.](../../../figures/computer-architecture/processors/vector-strips.svg)

The scalar loop has 8 instructions per element: two loads, a multiply-add, a store, two pointer increments, a counter decrement and a branch. For 10 elements this makes 80 instructions. The vector loop has 10 instructions per strip and 3 strips, so 30. For $n = 1000$ the counts are 8,000 and $250 \times 10 = 2500$, a ratio of 3.2 with four lanes.

The [performance equation](processor-performance.md) warns against reading 3.2 as the speed-up. It is a ratio of instruction counts, and the other two factors, cycles per instruction and cycle time, may change as well. A vector load that misses in the cache still waits for memory. If the arrays do not fit in the cache, the memory bandwidth sets the pace, and a scalar loop that already saturates it gains nothing from vectors.

## What stops a loop

A vector instruction reads all its inputs before it writes any result. The transformation is therefore correct only if no iteration in a strip needs a result produced by an earlier iteration in the same strip. The following program imitates strips of four on two loops.

```python
def scalar(a, step):
    a = a[:]
    for i in range(step, len(a)):
        a[i] = a[i - step] + 1
    return a

def vector(a, step, lanes=4):
    a = a[:]
    for i in range(step, len(a), lanes):
        strip = range(i, min(i + lanes, len(a)))
        loaded = [a[j - step] for j in strip]     # the whole load comes first
        for j, value in zip(strip, loaded):
            a[j] = value + 1
    return a

start = [0] * 9
for step in (1, 4):
    print("distance", step, scalar(start, step), vector(start, step))
```

```output
distance 1 [0, 1, 2, 3, 4, 5, 6, 7, 8] [0, 1, 1, 1, 1, 2, 1, 1, 1]
distance 4 [0, 0, 0, 0, 1, 1, 1, 1, 2] [0, 0, 0, 0, 1, 1, 1, 1, 2]
```

With distance 1, each iteration uses the value written by the one before, and the vector version is wrong. With distance 4, the value needed was written in the previous strip, and both agree. In general a dependence from an earlier iteration at distance $k$ allows strips of at most $k$ elements. The opposite case, `a[i] = a[i + 1] + 1`, is harmless here: the scalar loop reads the old value too, and so does the vector load.

Other obstacles have partial remedies.

**Possible aliasing.** In a C function that receives two pointers, the arrays may overlap, and the compiler cannot assume that they don't. It inserts a test at run time and keeps a scalar version, or gives up. The `restrict` keyword is the programmer's promise that the objects are not accessed in conflicting ways through other pointers.

**Conditions.** `if (x[i] > 0) y[i] = x[i];` has no single path for all lanes. The comparison produces a **mask** with one bit per lane, and the store acts only where the bit is 1. When both branches do work, a strip with mixed lanes pays for both.

**Reductions.** A sum passes one accumulator through all iterations. It can be split into one partial sum per lane, added together at the end, but this changes the order of the additions. For integers with wrap-around the result is the same. For floating-point numbers it may not be, because rounded addition is not associative:

```python
data = [1e16, 1.0, -1e16, 1.0] * 2
one_by_one = 0.0
for v in data:
    one_by_one += v
lanes = [data[i] + data[i + 4] for i in range(4)]
print(one_by_one, (lanes[0] + lanes[2]) + (lanes[1] + lanes[3]))
```

```output
1.0 4.0
```

The exact sum is 4. Neither order is right by principle; here the second happens to be exact. GCC and Clang keep the written order by default, and need an option that permits reordering before they vectorise such a sum. RISC-V offers both an ordered sum and an unordered one, and notes that the second allows faster implementations.

**Layout.** Lanes are filled most cheaply from consecutive addresses. If the $x$ coordinates of points lie among $y$ and $z$ coordinates, a strided or indexed load is needed, which is often slower. Storing each coordinate in an array of its own avoids it.

## Checks and limits

With one lane, VLMAX = 1, the vector loop needs ten instructions per element and is longer than the scalar loop, as expected. At the other end, suppose that a fraction $f$ of the original running time can be vectorised and becomes $s$ times faster. The total speed-up is $1/((1-f) + f/s)$. With $f = 0.8$ and $s = 4$ it is $1/(0.2 + 0.2) = 2.5$, and no number of lanes can bring it above 5. This is [Amdahl's law](../memory-and-parallelism/amdahl-law.md).

## Common mistakes

**Confusing lanes with cores.** Lanes execute the same instruction at the same time on behalf of one thread. Cores follow separate programs, and a machine with several cores usually has vector registers in each of them.

**Forgetting the tail.** With fixed-width instructions, a loop for $n$ that is not a multiple of the width needs a scalar remainder or a mask. Reading a full vector past the end of an array is an error even if the extra lanes are ignored.

**Rewriting by hand too early.** Compilers vectorise simple loops, and their reports say which loop failed and why. Removing the obstacle in the source, such as a dependence or a doubtful pointer, is often enough.

## Connections

Vector units fit into a [pipelined](pipelining.md) processor like other execution units, and [graphics processors](../memory-and-parallelism/graphics-processing-units.md) carry the idea further, with many threads grouped to execute one instruction together.
