---
id: computer-architecture/memory-and-parallelism/amdahl-law
title: Amdahl's law
summary: The limit on speed-up set by the serial part of a program, its use for any partial improvement, and Gustafson's view with growing problems.
prerequisites: [computer-architecture/processors/processor-performance]
tags: [performance, parallelism]
aliases: [legge di Amdahl, legge di Gustafson, speed-up]
references:
  - title: "Amdahl's law"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Amdahl%27s_law
    license: CC-BY-SA-4.0
    note: Checked the limit set by the unimproved part, the assumptions, diminishing returns and Amdahl's 1967 presentation. The scaled speed-up is derived on the page.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Suppose a journey consists of an hour by road and nineteen hours by train. A faster train helps a great deal, but not even an infinitely fast one makes the journey shorter than the hour by road. The same holds for a program of which one part can be accelerated and another cannot. As the first part shrinks, the second takes up more and more of the remaining time, and in the end it is all that matters. Amdahl's law turns this into a formula. It is named after Gene Amdahl, who presented the argument at a conference in 1967, and is used most often to say how much several processors can gain.

## The law

Let a program take time $T_1$ on one processor. A fraction $s$ of this time, the **serial fraction**, is spent on work that must be done by one processor at a time. The rest, $1 - s$, can be divided perfectly among $N$ processors. With $N$ processors the serial part takes $sT_1$ as before, and the parallel part takes $(1-s)T_1/N$, so

$$
T_N = sT_1 + \frac{(1-s)\,T_1}{N}
$$

The **speed-up** is the ratio $S(N) = T_1/T_N$. Dividing by $T_1$ gives

$$
S(N) = \frac{1}{s + \dfrac{1-s}{N}}
$$

The second term of the denominator is positive when $s < 1$, so for $s > 0$ the speed-up stays below

$$
S(N) < \lim_{N\to\infty} S(N) = \frac{1}{s}
$$

Three assumptions are built in. The amount of work is the same whatever $N$ is; the parallel part divides evenly and without extra cost; and $s$ is a fraction of the *time on one processor*, not of the lines of code.

## Worked example: five per cent serial

A program runs for 100 s on one processor, 5 s of which are serial: $s = 0.05$ and the limit is 20. The remaining 95 s are divided.

| $N$ | serial | parallel | total | speed-up | efficiency |
|---|---|---|---|---|---|
| 1 | 5 s | 95 s | 100 s | 1 | 100% |
| 4 | 5 s | 23.75 s | 28.75 s | 3.48 | 87% |
| 19 | 5 s | 5 s | 10 s | 10 | 53% |
| 64 | 5 s | 1.48 s | 6.48 s | 15.42 | 24% |
| 1024 | 5 s | 0.09 s | 5.09 s | 19.64 | 2% |

The **efficiency** is $S(N)/N$, the average fraction of the processors' time that does useful work. The third row is a landmark. When $N = (1-s)/s$, the parallel part has shrunk to the size of the serial part. The total is then $2sT_1$, and the speed-up is $1/(2s)$, exactly half the limit. Nineteen processors reach a speed-up of 10, and no number of further ones can add another 10.

![Speed-up by Amdahl's law for four serial fractions, on logarithmic scales. All the curves start close to the ideal line S = N; the larger s is, the sooner a curve leaves it and bends towards its limit 1/s, marked at the right.](../../../figures/computer-architecture/memory-and-parallelism/amdahl-curves.svg)

For a small number of processors the serial fraction hardly shows: with $N = 2$ and $s = 0.05$ the speed-up is 1.90. This is why a program that does well in a test on a laptop can disappoint on a large machine.

## The general form

Nothing in the derivation depends on processors. Let a fraction $f$ of the original time be affected by some improvement, and let that part become $k$ times as fast. Then

$$
S = \frac{1}{(1-f) + \dfrac{f}{k}}
$$

On the page about [processor performance](../processors/processor-performance.md), loads take 3000 of the 8001 cycles of a loop, so $f \approx 0.375$. Loads three times as fast give $S = 8001/(5001 + 1000) \approx 1.33$, and loads that take no time at all give $8001/5001 \approx 1.60$. If instead the other 5001 cycles are made only twice as fast, $S = 8001/(3000 + 2500.5) \approx 1.45$, which is better than tripling the speed of the loads. The advice is to improve the common case, where "common" means where the time goes. After each improvement the shares change and must be measured again.

## Reading the serial fraction from a measurement

The law can be inverted. From $1/S = s + (1-s)/N$ one collects the terms in $s$, obtaining $1/S - 1/N = s\,(1 - 1/N)$, and therefore

$$
s = \frac{1/S - 1/N}{1 - 1/N} \qquad (N > 1)
$$

If 16 processors give a measured speed-up of 8, then $s = (1/8 - 1/16)/(15/16) = 1/15 \approx 6.7\%$. More of the same processors would never bring more than 15. The figure is an *effective* fraction: it includes everything that behaves like serial work. Computing it for several values of $N$ is a useful diagnosis. If it stays constant, the law describes the program well. If it grows with $N$, there is a cost that grows with the number of processors, such as communication.

## When more processors make it slower

The formula never decreases as $N$ grows, but real programs often do get slower beyond some point. Suppose that coordination adds a time $cNT_1$, proportional to the number of processors:

$$
\frac{T_N}{T_1} = s + \frac{1-s}{N} + cN
$$

Setting the derivative $-(1-s)/N^2 + c$ to zero gives the best number, $N^* = \sqrt{(1-s)/c}$. With $s = 0.05$ and an assumed $c = 0.0005$ this is $\sqrt{1900} \approx 43.6$. At $N = 44$ the speed-up is 10.7, and at $N = 100$ it has fallen to 9.1. The limit of 20 is out of reach.

## Gustafson's view

Amdahl's question is how much faster a fixed task becomes. Often the question is another one: with a bigger machine, how much more can be done in the same time? A weather service does not compute yesterday's forecast in a tenth of the time; it uses a finer grid. The parallel work then grows with the machine, while the serial part, such as reading the settings, may stay about the same.

Let the run on $N$ processors take one unit of time, with a fraction $\sigma$ of it serial and $1-\sigma$ spent with all processors busy. A single processor would need $\sigma + (1-\sigma)N$ for the same work. The **scaled speed-up** is therefore

$$
S_G(N) = \sigma + (1-\sigma)N
$$

which grows without limit. With $\sigma = 0.05$ and $N = 64$ it is $60.85$, against the $15.42$ of the table.

![The same serial part, 20% on one processor, in the two views. With fixed work the bars become shorter, and the speed-up after eight processors is 3.33. With fixed time the work grows with the processors, and the scaled speed-up is 6.60.](../../../figures/computer-architecture/memory-and-parallelism/amdahl-gustafson-bars.svg)

The two laws do not contradict each other. Their fractions refer to different runs: $s$ to the time on one processor, $\sigma$ to the time on $N$. For the enlarged problem the time on one processor is $\sigma + (1-\sigma)N$, of which $\sigma$ is serial, so

$$
s = \frac{\sigma}{\sigma + (1-\sigma)N}
$$

For the numbers above this is $0.05/60.85 \approx 0.08\%$. Amdahl's formula with that $s$ and $N = 64$ gives $60.85$ again. Enlarging the problem has made the serial fraction smaller; for any one size, Amdahl's limit still holds.

## Common mistakes

- **Counting code instead of time.** One serial line that reads a large file can outweigh a thousand parallel ones.
- **Putting $\sigma$ into Amdahl's formula.** A serial share measured while many processors are running must be converted first.
- **Comparing with a poor baseline.** $T_1$ should be the time of a good serial program. The parallel version run on one processor is often slower, and dividing by its time flatters the result.
- **Treating $S \le N$ as a law of nature.** It follows from the model. Occasionally a measured speed-up exceeds $N$, for example because the data, once divided, fit in the caches of the several processors.
- **Ignoring uneven division.** The parallel part ends when the *last* processor finishes. If one of four has 40% of the work, that part becomes at most 2.5 times as fast.

## Connections

The law extends the reasoning of the [performance equation](../processors/processor-performance.md) from kinds of instruction to parts of a program. It sets the terms for [multicore processors](multicore-processors-and-cache-coherence.md), where coherence traffic plays the role of the growing cost $cN$, and for [graphics processing units](graphics-processing-units.md), where moving the data to the device often acts as the serial part.
