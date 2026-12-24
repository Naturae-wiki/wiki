---
id: biochemistry/molecular-genetics/polymerase-chain-reaction
title: "Polymerase chain reaction"
summary: "Exponential copying of a chosen DNA segment by cycles of heating, annealing and extension, and its quantitative version."
prerequisites: [biochemistry/molecular-genetics/dna-replication]
tags: [pcr, dna-polymerase, primers, qpcr, exponential-growth]
aliases: ["reazione a catena della polimerasi", "PCR", "PCR quantitativa"]
references:
  - title: "Estimating Real-Time qPCR Amplification Efficiency from Single-Reaction Data"
    author: "Joel Tellinghuisen"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8303528/"
    license: "CC-BY-4.0"
    note: "Exponential growth law, amplification factor falling from about 2 to 1 at the plateau, logistic model, calibration line of the quantification cycle against log N0 and its slope."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A sample may contain a handful of copies of one interesting DNA segment among millions of other sequences. The polymerase chain reaction, **PCR**, turns that handful into enough material to see, sequence or measure, and it copies almost nothing else.

The trick has two parts. Two short synthetic strands, the primers, mark the ends of the segment, because a DNA polymerase starts only where a primer is paired. Then the copying is repeated, and each new copy serves as a template in the next round. The number of copies grows like a population that doubles in every generation.

## What the reaction contains

A PCR uses the chemistry of [DNA replication](dna-replication.md), with fewer proteins:

- the **template**, DNA that contains the target;
- two **primers**, single strands of DNA usually about 20 nucleotides long, in large excess;
- the four **dNTPs**;
- a **heat-stable DNA polymerase**, such as *Taq* polymerase, from a bacterium that lives in hot springs;
- a buffer with $\mathrm{Mg^{2+}}$, which the polymerase needs.

There is no helicase, since heat separates the strands. There is no primase, since the primers are supplied. There is no ligase either: each strand is copied from its own primer in one piece, without Okazaki fragments.

The primers are complementary to *opposite* strands and their 3′ ends point toward each other. Written 5′ to 3′, the forward primer has the sequence of the upper strand at the left end of the target. The reverse primer has the sequence of the lower strand at the right end, that is, the reverse complement of the upper strand there.

## The three steps of a cycle

1. **Denaturation**, at about $95\unit{^\circ C}$. The base pairs open and the strands separate. The covalent backbone survives.
2. **Annealing**, usually between $50$ and $65\unit{^\circ C}$. The primers pair with their sites. They win against the reunion of the long strands because they are short, fast to find their site and far more numerous.
3. **Extension**, near $72\unit{^\circ C}$ for *Taq* polymerase. The enzyme adds nucleotides to the 3′ end of each primer.

The annealing temperature controls the selectivity. If it is too low, primers also stay on sites with some mismatches, and unwanted segments are copied. If it is too high, they do not stay anywhere. An ordinary polymerase would be destroyed at the first denaturation; a heat-stable one allows all the cycles to run in a closed tube, with only the temperature changing.

How specific is a primer of 20 nucleotides? In a random sequence, a given 20-letter word occurs with probability $4^{-20}$ at each position. A genome of $3.1 \times 10^9$ base pairs offers twice that number of positions, counting both strands. The expected number of accidental exact matches is

$$2 \times 3.1 \times 10^9 / 4^{20} \approx 0.006.$$

With 12 nucleotides it would be about 370. Real genomes are not random and contain repeats, so a primer must still be compared with the known sequence.

## Which products are made

On the original strands nothing stops the polymerase at the end of the target, so a copy has a defined start, its primer, and an indefinite end. Call it a *long* strand. When a long strand is itself copied, the polymerase runs off the template at the end defined by the first primer. The product is then a *short* strand, bounded by both primers.

Start from one duplex and assume perfect copying. Each cycle makes one long strand from each of the two original strands, so after $n$ cycles there are $2n$ long strands. The total number of strands is $2 \times 2^n = 2^{n+1}$. Subtracting the 2 originals and the long ones gives

$$S_n = 2^{n+1} - 2n - 2.$$

The first short strands appear in cycle 2: $S_1 = 0$, $S_2 = 2$, $S_3 = 8$. After 30 cycles there are 60 long strands and more than two billion short ones. Linear growth is lost beside exponential growth, and the product seems to have a single length.

## Exponential growth and its end

Let $N_n$ be the number of copies after $n$ cycles and $E$ the **efficiency**, the fraction of templates copied in a cycle, between 0 and 1. Then $N_{n+1} = N_n + E N_n$. If $E$ is constant,

$$N_n = N_0 (1 + E)^n.$$

Some authors use the symbol $E$ for the whole factor $1 + E$, between 1 and 2; check the definition before comparing numbers.

**Example.** Start with $N_0 = 100$ copies and run 30 cycles. With $E = 1$, $N_{30} = 100 \times 2^{30} = 1.07 \times 10^{11}$. With $E = 0.90$, $N_{30} = 100 \times 1.9^{30} = 2.3 \times 10^{10}$. A loss of $10\%$ in efficiency has reduced the yield by a factor of $4.7$, because it is repeated 30 times. If the segment has 200 base pairs, with a mean molar mass of about $617\unit{g/mol}$ per pair, the first result corresponds to $22\unit{ng}$ of DNA.

The growth cannot last. Primers and dNTPs are consumed, the polymerase is limited or loses activity, and the abundant product strands pair with each other before primers reach them. The efficiency falls toward zero and the number of copies reaches a **plateau**. A simple description replaces $E$ by $E(1 - N/K)$, where $K$ is the plateau. For $N \ll K$ it returns the exponential law, and at $N = K$ growth stops. This is a convenient logistic form, not a mechanism.

![Computed amplification curves for one hundred, ten thousand and one million starting copies, with efficiency 0.90 and the same plateau. On the linear scale, left, three S-shaped curves rise one after the other and reach the same height. On the logarithmic scale, right, the early parts are parallel straight lines, evenly spaced where they cross the dotted threshold.](../../../figures/biochemistry/molecular-genetics/qpcr-amplification-curves.svg)

The left panel carries a warning. After 45 cycles the three samples look alike, although they started with amounts differing by a factor of up to $10\,000$. The final amount says little about the initial one. The information is in *when* each curve rises.

## Quantitative PCR

In **quantitative PCR** (qPCR, or real-time PCR) the product is followed during the reaction by fluorescence, from a dye that shines when bound to double-stranded DNA or from a probe that binds the target. A threshold is set above the background, in the region where all the curves are still exponential. The **quantification cycle** $C_q$ is the cycle, in general not a whole number, at which the signal crosses it.

If the threshold corresponds to $N_t$ copies, then $N_t = N_0(1+E)^{C_q}$. Taking decimal logarithms and solving,

$$C_q = \frac{\log_{10} N_t}{\log_{10}(1+E)} - \frac{1}{\log_{10}(1+E)}\,\log_{10} N_0.$$

A plot of $C_q$ against $\log_{10} N_0$ for known dilutions is a straight line of slope

$$s = -\frac{1}{\log_{10}(1+E)}, \qquad\text{so}\qquad E = 10^{-1/s} - 1.$$

For $E = 1$ the slope is $-3.32$: a sample ten times more dilute crosses the threshold $3.32$ cycles later, since $2^{3.32} \approx 10$. For $E = 0.90$ the delay is $3.59$ cycles.

**Example.** A dilution series gives $s = -3.45$. Then $E = 10^{1/3.45} - 1 = 0.95$. Two samples measured with the same primers have $C_q$ values that differ by $4.2$. The earlier one had $1.949^{4.2} \approx 16$ times more target. Assuming perfect doubling would give $2^{4.2} \approx 18$.

This works only if the two reactions have the same efficiency. Substances carried over from the sample can inhibit the polymerase, and they delay $C_q$ just as a lower amount would.

To measure RNA, it is first copied into DNA by a **reverse transcriptase**, an enzyme that makes DNA on an RNA template. The efficiency of that step then enters the result too.

## Common mistakes and limits

- **Reading the plateau as a quantity.** Only the exponential region relates simply to $N_0$.
- **Two primers for the same strand.** They give no exponential growth: each cycle copies the original strand again, and the copies are not templates for either primer.
- **Forgetting contamination.** The method amplifies a stray molecule as well as the intended one, so controls without template are essential.
- **Assuming perfect copies.** *Taq* polymerase has no 3′ to 5′ proofreading. An error made in an early cycle is inherited by many of the products. When the exact sequence matters, polymerases with proofreading are preferred.

The segment must also be short enough to be copied in one extension step, and the sequences at its two ends must be known in order to design the primers. For very small $N_0$, chance matters: a portion expected to contain one molecule may contain none.

## Connections

PCR is [DNA replication](dna-replication.md) reduced to strand separation, priming and extension, and it relies on the [pairing of complementary bases](../biomolecules/nucleotides-and-nucleic-acids.md). Preceded by reverse transcription, it measures the RNA made in *transcription*, and is therefore a common tool in the study of the *regulation of gene expression*.
