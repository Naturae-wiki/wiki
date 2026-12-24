---
id: computer-architecture/memory-and-parallelism/graphics-processing-units
title: Graphics processing units
summary: Processors with many simple lanes running the same instruction on different data, how they handle branches and slow memory, and when they win.
prerequisites: [computer-architecture/memory-and-parallelism/multicore-processors-and-cache-coherence, computer-architecture/memory-and-parallelism/amdahl-law]
tags: [parallelism, performance, processors]
aliases: [GPU, processori grafici, unità di elaborazione grafica]
references:
  - title: "Dive into Deep Learning: Hardware"
    author: Zhang, Lipton, Li and Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_computational-performance/hardware.md
    license: CC-BY-SA-4.0
    note: Checked the Turing structure (four blocks of 16 floating-point units), 4352 lanes in the RTX 2080 Ti, memory latency, launch time and PCIe transfer rate.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To shade an image, the same small calculation is done for millions of pixels, and hardly any pixel needs to know the result of another. No one cares how long a single pixel takes, as long as the whole image is ready in time. A graphics processing unit, or GPU, is built for work of this shape. Where an ordinary processor (CPU) uses most of its transistors to finish *one* stream of instructions quickly, with prediction, reordering and large caches, a GPU uses most of them for arithmetic and accepts that each stream is slow. It aims at **throughput**, the work completed per second, rather than **latency**, the time for one piece of work.

## One instruction, many lanes

Fetching, decoding and scheduling an instruction costs hardware and energy. If the same instruction is to be applied to many data items, it can be fetched once and executed by many arithmetic units together. CPUs do this with *vector* instructions, for example adding eight pairs of numbers at once; the principle is called **SIMD**, single instruction, multiple data.

GPUs take it further and present it differently. The programmer writes a function for *one* data item, called a **kernel**, and asks for it to be run for a great many items. Each run is called a thread, though it is much lighter than a thread of an operating system. The hardware bundles threads into groups of fixed size, often 32, and executes each group in step: one instruction, issued to one **lane** per thread, each with its own registers. This is known as **SIMT**, single instruction, multiple threads. An NVIDIA group is called a *warp*, an AMD group a *wavefront*.

Lanes are assembled into larger units that resemble the cores of a CPU. In NVIDIA's Turing design such a unit has four blocks with 16 floating-point lanes each, 64 in all, together with a fast local memory. (A block serves a group of 32 threads in two halves, one after the other; the counts below ignore this and treat an instruction as one step.) The RTX 2080 Ti is advertised with 4352 "cores". These are lanes: $4352/64 = 68$ units that schedule instructions independently. The figure to set beside a CPU with 8 or 16 cores is 68, with much wider vectors, not 4352.

## Branches: paying for both sides

What happens if threads of one group disagree at an `if`? The lanes share one instruction at a time, so the group executes both sides in turn. A **mask** with one bit per lane says who takes part, and the others stand idle. This is **divergence**.

Take a group of 8 lanes and a kernel that compares $x$ with 0, executes four instructions A1 to A4 if $x > 0$ and two instructions B1, B2 otherwise, and stores the result. For the data 3, −1, 4, −5, 9, −2, 6, 8 there are five positive values.

![The kernel on eight lanes, step by step. The group executes the A side for five lanes and then the B side for the other three, eight steps in all, although no single thread needs more than six.](../../../figures/computer-architecture/memory-and-parallelism/gpu-divergence.svg)

The group needs $1 + 4 + 2 + 1 = 8$ steps. The lanes do useful work in $8 + 5 \times 4 + 3 \times 2 + 8 = 42$ of the $64$ places, about 66%. If all eight values were positive, there would be 6 steps and no idle places, because a side that nobody takes can be skipped. The cost thus depends on how the data are grouped: sorting the items so that similar ones fall in the same group removes most of the waste. It does not matter if *different* groups take different paths.

Loops behave in the same way. A group stays in a loop until its slowest member has finished. If seven lanes need 10 passes and one needs 100, all eight are held for 100 passes, and only $170$ of the $800$ places are used.

## Hiding a slow memory

Reading the main memory of a GPU takes some hundreds of cycles. A CPU fights such delays with large caches and by looking for other work in the same stream. A GPU instead switches to another group of threads. Each unit keeps many groups resident, with their registers in place, so changing from one to the next costs practically nothing.

Suppose a group executes 10 instructions, one per cycle, and then waits 400 cycles for data. One group alone keeps the unit busy for 10 cycles in 410, or 2.4%. While it waits, others can run, and $410/10 = 41$ groups suffice to have one ready at every moment. With 32 lanes per group this makes $41 \times 32 = 1312$ threads for a single unit. That is why a GPU needs an enormous number of independent items: they are not only a source of parallelism but also the means of hiding latency.

Groups only hide the delay; the data must still arrive fast enough. The memory of a GPU is therefore built for a high transfer rate, several times that of the ordinary memory of a CPU of the same generation. Neighbouring lanes that read neighbouring addresses can be served by a few large transfers. Lanes that read scattered addresses need many, and the lanes then wait for bandwidth.

Sharing is restricted as well. Threads of the same unit can exchange data through its local memory and wait for each other at a *barrier*. Between units, communication is slower and guarantees are weaker than those of [coherent caches](multicore-processors-and-cache-coherence.md), and programs are written so as to need little of it.

## When the journey is worth it

Many GPUs are separate devices with their own memory. The data travel there and back over a link, and starting a kernel has a fixed cost. For $W$ operations and $D$ bytes, a simple model is

$$
T_\text{CPU} = \frac{W}{R_\text{CPU}}, \qquad
T_\text{GPU} = t_0 + \frac{D}{B} + \frac{W}{R_\text{GPU}}
$$

with $R$ the rates of computation, $B$ the rate of the link and $t_0$ the launch time. Take $t_0 = 10\unit{\mu s}$ and $B = 12\unit{GB/s}$, typical of a PCIe 3.0 connection, and assume rates of $10^{11}$ operations per second for the CPU and $5 \times 10^{12}$ for the GPU, 50 times as many. Numbers occupy 4 bytes. Adding two vectors of length $n$ takes $n$ operations and moves $12n$ bytes, two vectors there and one back. Multiplying two $n \times n$ matrices in the ordinary way takes about $2n^3$ operations and moves $12n^2$ bytes.

```python
CPU, GPU = 1e11, 5e12          # operations per second
LAUNCH, LINK = 10e-6, 12e9     # seconds, bytes per second

def times(operations, transferred):
    return operations / CPU, LAUNCH + transferred / LINK + operations / GPU

n = 10**6
print("vector sum: %.0f µs against %.0f µs" % tuple(t * 1e6 for t in times(n, 12 * n)))
for n in (50, 100, 1000, 4000):
    cpu, gpu = times(2 * n**3, 12 * n**2)
    print("matrices of size", n, "speed-up %.2f" % (cpu / gpu))
```

```output
vector sum: 10 µs against 1010 µs
matrices of size 50 speed-up 0.20
matrices of size 100 speed-up 0.98
matrices of size 1000 speed-up 14.18
matrices of size 4000 speed-up 30.76
```

The vector sum is about a hundred times *slower* on the GPU, and a longer vector would not help, because work and transfer grow together: each number costs $0.01\unit{ns}$ of CPU time and $1\unit{ns}$ of travel. For matrices the work grows as $n^3$ and the traffic as $n^2$. The GPU breaks even near $n = 100$ and approaches the factor 50 as $n$ grows. The quantity that decides is the number of operations per byte moved. If the data are already on the device, or stay there for many kernels in a row, the transfer is paid once and even simple operations can be worth while.

This is [Amdahl's law](amdahl-law.md) again. For $n = 1000$ the launch and the transfer take $1.01\unit{ms}$ out of the CPU's $20\unit{ms}$. Even an infinitely fast GPU could not exceed a factor of $20/1.01 \approx 19.8$.

## Which work fits

Good candidates have many independent items, the same steps for each, regular access to memory and much arithmetic per byte: images, matrix multiplication and hence neural networks, simulations on grids. Poor ones are a long chain of dependent steps, few items, decisions that differ from item to item, or pointers to be followed through memory. Most programs contain both kinds, and the usual arrangement is that a CPU runs the program and hands over suitable parts.

## Common mistakes

- **Comparing lanes with CPU cores.** A lane has no instruction stream of its own, and a lane alone is slower than a CPU core.
- **Quoting the peak rate.** It assumes that every lane is active in every cycle with its data at hand. Divergence and memory traffic reduce it.
- **Leaving transfers out of a measurement.** Timing only the kernel makes a losing case look like a winning one.
- **Using too few threads.** Giving a GPU a handful of threads, as one would with a CPU, leaves almost all of it idle.

## Connections

A GPU combines two ideas from earlier pages, parallel lanes and switching to other work during a wait, and it applies both on a large scale. A major use beyond graphics is the training of neural networks, treated in the machine learning pages, where most of the time goes into products of matrices.
