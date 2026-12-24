---
id: evolutionary-biology/history-of-life/origin-of-life
title: "Origin of life"
summary: "What is known and what is not about the step from chemistry to the first cells: early evidence, building blocks and the RNA world."
prerequisites: [evolutionary-biology/history-of-life/geological-time-scale, genetics/genes-and-genomes/dna-as-the-genetic-material]
tags: [origin-of-life, rna-world, prebiotic-chemistry, early-earth]
aliases: [Origine della vita, Abiogenesi]
references:
  - title: "Biology 2e, Prokaryotic Diversity"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66542/index.cnxml
    license: CC-BY-4.0
    note: "Checked: age of the Earth, microbial mats and stromatolites from about 3.5 Ga, early atmosphere without oxygen, hydrothermal vents as a possible setting."
  - title: "Biology 2e, Nucleic Acids"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66443/index.cnxml
    license: CC-BY-4.0
    note: "Checked: ribosomal RNA catalyses the formation of the peptide bond."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Every cell observed today comes from an earlier cell. Followed back, this chain must have a beginning, because the Earth itself has one. The origin of life is the question of how chemistry without organisms led to the first systems able to copy themselves, vary and so evolve.

Nobody has watched this happen or repeated the whole of it in a laboratory. What exists is a set of constraints from rocks, experiments on separate steps, and clues preserved in living cells. This page keeps apart what is well supported, what is plausible and what is unknown.

## When: the evidence in rocks

The Earth is about $4.54\unit{Ga}$ old. The most widely accepted early signs of life are about $3.5\unit{Ga}$ old: **stromatolites**, layered structures built by microbial mats, and associated microfossils. Older claims, up to about $3.8\unit{Ga}$ or beyond, rest largely on carbon isotopes and disputed structures in rocks that have been strongly heated.

These dates give a window, not a date. Life arose after the planet became habitable, whose timing is uncertain, and before the first secure traces. The difference $4.54-3.5=1.04\unit{Gyr}$ is therefore an upper limit on the time needed, if the $3.5\unit{Ga}$ evidence is right. Few rocks survive from the earliest part of that interval, so a missing trace says little.

The first organisms lived without free oxygen in the air. This helps the chemistry, since oxygen destroys many of the organic molecules that must accumulate.

## What has to be explained

A minimal living system combines three things.

- **Heredity:** a molecule whose sequence is copied, with occasional errors.
- **Metabolism:** a flow of energy and matter that drives synthesis.
- **Compartment:** a boundary that keeps a system's products near its own genes.

Together they allow natural selection, since variants that copy faster or last longer leave more descendants. Different research programmes start from different members of the list. "Genetics first" and "metabolism first" are the traditional labels, and many researchers now look for conditions in which the three develop together.

## Building blocks

The first step, from simple gases and minerals to small organic molecules, is the best supported. In the experiment published by Stanley Miller in 1953, electric sparks passed through water vapour, methane, ammonia and hydrogen produced amino acids. The early atmosphere was probably less rich in hydrogen than that mixture, and yields fall in more neutral gases, so the experiment shows a principle and does not reproduce the early Earth.

There are other sources. Some carbon-rich meteorites contain amino acids and nucleobases, and reactions between water and iron-rich rock can make small organic compounds. Laboratory routes to some nucleotides are known, but they often need particular reagents, concentrations and orders of steps.

The next step is harder. Joining amino acids or nucleotides releases water, and in dilute water the reverse reaction, hydrolysis, is favoured. Proposed solutions include cycles of drying and wetting, mineral surfaces, freezing, and chemically activated units.

## The RNA world

In modern cells DNA stores information and proteins do most of the catalysis. Each needs the other: proteins copy DNA, and DNA specifies proteins. The **RNA world** hypothesis avoids this circle by proposing an earlier stage in which RNA did both jobs. Three observations support it.

1. RNA carries a sequence that can be copied by base pairing.
2. Some RNA molecules, the **ribozymes**, are catalysts. In the ribosome the peptide bond is made by ribosomal RNA, so proteins are still assembled by an RNA machine.
3. Cells make the units of DNA from those of RNA, and several common cofactors, such as ATP and NAD, contain a ribonucleotide.

These are what one would expect of relics, although they do not prove that RNA was the first genetic material. Ribose is unstable, the prebiotic synthesis of long RNA is unsolved, and no fully self-sustaining RNA replicator is known. RNA may have had a simpler predecessor, or have worked with peptides from the start.

## A worked limit: how long can a gene be?

Suppose an RNA of length $L$ is copied with probability $q$ of placing each nucleotide correctly, independently at each site. The share of copies without any error is

$$Q=q^L.$$

Let the best sequence (the master) be copied $s$ times faster than its mutants, with equal rates of decay and negligible back mutation. If mutants copy at rate $k$, the master produces correct copies at rate $skQ$. It is maintained only when it makes correct copies faster than the mutants multiply:

$$sQ>1 \quad\Longrightarrow\quad L<\frac{\ln s}{-\ln q}\approx\frac{\ln s}{1-q},$$

where the approximation holds for $q$ close to 1. This is Manfred Eigen's **error threshold**. With $s=4$, so that $\ln s=1.386$:

| accuracy $q$ | limit on $L$ (rounded) |
|---|---|
| 0.95 | 27 |
| 0.99 | 138 |
| 0.999 | 1386 |

![Share of error-free copies against the length of the RNA, on a logarithmic length scale, for three copying accuracies. Each curve crosses the dotted threshold, drawn for a master copied four times faster than its mutants, at the greatest length that selection can maintain: 27, 138 and 1386 nucleotides.](../../../figures/evolutionary-biology/history-of-life/rna-copying-error-threshold.svg)

This exposes a difficulty known as Eigen's paradox: accurate copying needs a good catalyst, a good catalyst tends to be long, and long molecules need accurate copying. Several sequences that help each other, structures that tolerate mutations, and compartments that group cooperating molecules may soften it.

As a check, put $s=1$: the limit becomes zero, as it should, because a master with no advantage can't be maintained against mutation. With $q\to1$ the limit grows without bound.

Chance alone also has limits. There are $4^{20}=1.1\times10^{12}$ different RNA sequences of 20 nucleotides. One copy of each, at about $330\unit{g/mol}$ per nucleotide, weighs only $12\unit{ng}$. For 40 nucleotides the same collection weighs $26\unit{kg}$. Random synthesis can explore short sequences thoroughly and long ones hardly at all, so selection acting on short, poor catalysts matters more than one lucky long molecule.

## Compartments and settings

Fatty acids and similar molecules form closed vesicles in water without any enzyme. Simple vesicles can grow and divide in experiments, and their membranes let some small molecules through. A gene in a vesicle benefits from its own products, which links heredity to the fate of a whole protocell.

Where this happened is open. Alkaline **hydrothermal vents** offer mineral pores and natural chemical gradients, but water is abundant and dilution is a problem. Ponds or hot springs on land offer drying cycles and concentration, but little land may have been exposed. The evidence does not settle the choice.

## Common mistakes and limits

- **"Evolution explains the origin of life."** Natural selection needs something that already reproduces with variation. The first steps belong to chemistry, though selection may have begun before cells.
- **"The last universal common ancestor was the first cell."** LUCA is the most recent ancestor shared by all known living cells. It already had genes and ribosomes, and other lineages probably lived beside it.
- **"The parts are too improbable to meet by chance."** Such sums assume one target assembled in one step. Many sequences can do a job, and selection accumulates small gains.
- **"The problem is solved" or "nothing is known".** Several steps have good experiments behind them; a continuous path does not.

## Connections

The dates depend on the [geological time scale](geological-time-scale.md), and the division of labour between DNA and proteins on [DNA as the genetic material](../../genetics/genes-and-genomes/dna-as-the-genetic-material.md). Once cells existed, photosynthesis led to the *Great Oxidation Event*, and a merger of two kinds of cell to the *origin of eukaryotes*.
