---
id: computational-physics/computational-methods/high-performance-computing
title: "High-performance computing"
summary: "Parallel computing on clusters and accelerators, including data decomposition and scaling."
prerequisites: []
tags: [computational-physics, high-performance-computing, parallel-computing, amdahls-law, scaling, domain-decomposition]
aliases: [calcolo ad alte prestazioni, calcolo parallelo, supercalcolo]
references:
  - title: "Amdahl's law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Amdahl%27s_law"
    license: "CC-BY-SA-4.0"
    note: "Statement of the law, Gene Amdahl at the AFIPS Spring Joint Computer Conference, 1967."
  - title: "Gustafson's law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gustafson%27s_law"
    license: "CC-BY-SA-4.0"
    note: "Scaled speedup when problem size grows with processor count; Gustafson and Barsis, Communications of the ACM, 1988."
  - title: "Scalability"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Scalability"
    license: "CC-BY-SA-4.0"
    note: "Definitions of strong scaling (fixed total problem) and weak scaling (fixed problem per processor)."
  - title: "Roofline model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Roofline_model"
    license: "CC-BY-SA-4.0"
    note: "Arithmetic intensity in operations per byte, bandwidth and peak ceilings, ridge point; Williams, Waterman and Patterson 2009."
  - title: "Message Passing Interface"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Message_Passing_Interface"
    license: "CC-BY-SA-4.0"
    note: "MPI as a de facto standard for message passing on distributed memory, MPI 1.0 in 1994, point-to-point and collective operations, hybrid use with threads."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Many problems in physics are too big for one processor: a turbulent flow on a billion grid points, a galaxy of a hundred million particles, a lattice field theory with an enormous number of configurations to sample. **High-performance computing** (HPC) attacks them by splitting the work among many processors that run at the same time, in a cluster of networked computers or on accelerators with thousands of simple cores. The idea is as old as a team of human computers dividing a table of logarithms between them, and it has the same two difficulties. Some of the work cannot be divided, and the workers have to talk to each other. How much a program gains from more processors is decided by those two costs, and the picture to keep in mind is a construction site: a hundred labourers dig a trench a hundred times faster, but they do not pour one foundation slab a hundred times faster, and they waste time if they keep walking to the site office for instructions.

## Speedup and efficiency

Let $T(1)$ be the time a program takes on one processor and $T(P)$ the time on $P$ processors. The **speedup** and the **parallel efficiency** are

$$
S(P) = \frac{T(1)}{T(P)}, \qquad E(P) = \frac{S(P)}{P} .
$$

Both are pure numbers. Ideal behaviour is $S = P$ and $E = 1$; real programs usually fall below it. Two ways of adding processors are distinguished. In **strong scaling** the total problem is fixed and each processor gets a smaller share as $P$ grows; the question is how much faster a given calculation finishes. In **weak scaling** the problem per processor is fixed, so the total problem grows with $P$; the question is whether a bigger calculation can be done in the same time.

## Amdahl's law

Suppose a fraction $f$ of the single-processor run time is inherently serial (reading input, a step that only one processor can do), and the remaining fraction $1 - f$ divides perfectly among $P$ processors. Then $T(P) = f\,T(1) + (1 - f)\,T(1)/P$, and dividing $T(1)$ by this gives **Amdahl's law** (Gene Amdahl, 1967):

$$
S(P) = \frac{1}{f + \dfrac{1 - f}{P}} \;\xrightarrow{\;P\to\infty\;}\; \frac1f .
$$

However many processors are used, the speedup never exceeds $1/f$. **Checks:** for $P = 1$ the formula gives $S = 1$; for $f = 0$ it gives $S = P$; for $f = 1$ it gives $S = 1$, as it must.

## Gustafson's law

Amdahl's assumption of a fixed problem is pessimistic for science, where more processors are usually spent on a bigger or finer problem. Measure instead the time of the parallel run and call $f'$ the fraction of it spent in serial work, so that the parallel part takes $1 - f'$ of that time. The same work done on one processor would take $f' + (1 - f')P$ in those units, since each of the $P$ processors did a share $1 - f'$. The **scaled speedup** (Gustafson and Barsis, 1988) is therefore

$$
S_\text{scaled}(P) = f' + (1 - f')\,P ,
$$

linear in $P$ with slope $1 - f'$. The two laws do not contradict each other: they answer the strong-scaling and the weak-scaling questions, and $f$ and $f'$ are fractions of different run times.

## Worked example: what a serial fraction costs

Take $f = 0.05$, so that $5\,\%$ of the original run is serial. On $P = 8$ processors Amdahl's law gives $S = 1/(0.05 + 0.95/8) = 5.93$, an efficiency of $74\,\%$. On $64$ processors $S = 1/(0.05 + 0.95/64) = 15.4$ and $E = 24\,\%$; on $1024$ processors $S = 19.6$ and $E$ is below $2\,\%$, already close to the ceiling $1/f = 20$. With $f = 0.01$ the same machines give $S = 7.48$, $39.3$ and $91.2$. Under Gustafson's assumption, with a serial fraction $f' = 0.05$ of the parallel run, $64$ processors give $S_\text{scaled} = 0.05 + 0.95 \times 64 = 60.9$. The left half of the figure shows these curves: the Amdahl curves flatten at $1/f$, while the scaled speedup stays close to the ideal line.

![Left: speedup against number of processors on log axes, Amdahl curves for serial fractions 0.01, 0.05 and 0.2 flattening at 1/f, and the nearly ideal Gustafson line. Right: ratio of halo to interior cells for a 1024³ grid in cubic subdomains, rising under strong scaling and constant under weak scaling](../../../figures/computational-physics/computational-methods/parallel-scaling.svg)

## Machines and programming models

A **shared-memory** machine has several cores that read and write one common memory; threads (for example with OpenMP directives) split loops among them. A **distributed-memory** cluster is a set of nodes, each with its own memory, joined by a network; a process on one node cannot read another node's memory and must exchange messages. The de facto standard for this is MPI, the Message Passing Interface, whose first version appeared in 1994. It provides point-to-point sends and receives and **collective** operations such as broadcast, reduction (summing a number over all processes) and all-to-all exchange. Real clusters are hybrid, with MPI between nodes and threads within a node. **Accelerators** such as graphics processors apply the same instruction to many data elements at once; they suit regular, data-parallel arithmetic and usually need the data to be moved to their own memory first.

## Memory hierarchy and the roofline

On modern hardware moving data costs more than arithmetic. Memory is organised as a hierarchy: a few registers, small fast caches, large slower main memory, and, on a cluster, other nodes reached through the network, each level larger and slower than the one before. Codes run fast when they reuse data while it is in a fast level, for example by sweeping through arrays in the order they are stored.

The **roofline model** makes this quantitative. The **arithmetic intensity** $I$ of a kernel is the number of floating-point operations per byte moved from main memory. A processor with peak rate $F$ (operations per second) and memory bandwidth $B$ (bytes per second) can then reach at most

$$
\text{performance} \le \min(F,\; I\,B) .
$$

Below the ridge point $I = F/B$ the kernel is **memory-bound**; above it, **compute-bound**. A typical stencil update of a grid, $u_\text{new} = u + r\,(\text{sum of the six neighbours} - 6u)$, needs about $9$ operations per cell and moves at least $16$ bytes (one double-precision value read, one written), so $I \approx 0.56$ operation per byte. On an illustrative node with $F = 10^{12}$ operations per second and $B = 10^{11}$ bytes per second the ridge point is $10$ operations per byte, and the stencil can use at most $5.6\,\%$ of the peak rate. Such kernels are limited by bandwidth, not by arithmetic speed.

## Data decomposition

The commonest way to parallelise a simulation on a grid is **domain decomposition**: cut the domain into subdomains, one per process, and let each process update its own cells. A cell next to a cut needs values owned by a neighbour, so each subdomain keeps a layer of **halo** (or ghost) cells that are refreshed by messages before each step. Work grows with the volume of a subdomain and communication with its surface. For a cubic subdomain of edge $n$ cells, the interior has $n^3$ cells and a one-cell halo about $6n^2$, a ratio of $6/n$.

**Worked example.** A $1024^3$ grid in double precision takes $1024^3 \times 8$ bytes $= 8.6$ gigabytes per field. Shared among $P = 8$ processes as cubes of edge $512$, the halo is $1.2\,\%$ of the interior; for $P = 64$ (edge $256$) it is $2.3\,\%$, for $P = 512$ (edge $128$) $4.7\,\%$ and for $P = 4096$ (edge $64$) $9.4\,\%$. Under strong scaling the communication share grows steadily with $P$, while under weak scaling with $128^3$ cells per process it stays at $4.7\,\%$, as the right half of the figure shows. Each message also pays a fixed start-up latency, which dominates once subdomains become small.

## Common mistakes

- **A weak baseline.** Speedups must be measured against the best serial code, not against the parallel code run on one processor.
- **Ignoring load balance.** The step ends when the slowest process finishes; uneven subdomains or particles clustering in one region waste the rest.
- **Surprise at superlinear speedup.** $S > P$ can happen in strong scaling when each share starts to fit in cache. It is a memory effect, not a violation of the laws above.
- **Expecting bit-identical results.** Floating-point addition is not associative ([rounding errors](../../numerical-analysis/core-algorithms/rounding-errors.md)), so a sum reduced in a different order on a different number of processes can differ in the last digits.
- **Forgetting input and output.** Writing results from thousands of processes can become the serial fraction that caps the speedup.

## Connections

Some methods parallelise almost trivially: independent [Monte Carlo methods](../../numerical-analysis/core-algorithms/monte-carlo-methods.md) runs need no communication until their results are averaged. Grid methods such as [finite-difference methods](../../numerical-analysis/differential-equations/finite-difference-methods.md) and [finite-element methods](../../numerical-analysis/differential-equations/finite-element-methods.md) use domain decomposition and halo exchange, and their large sparse systems are solved by iterative methods from [numerical linear algebra](../../numerical-analysis/core-algorithms/numerical-linear-algebra.md). The [fast Fourier transform](../../numerical-analysis/core-algorithms/fast-fourier-transform.md) needs all-to-all communication and is therefore harder to scale. *Exact diagonalization* of large quantum systems distributes its vectors across nodes because a single node cannot hold them, and the training of neural networks in *Machine learning for physics* relies on the same data-parallel accelerators.
