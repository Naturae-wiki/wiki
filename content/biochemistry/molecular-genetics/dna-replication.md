---
id: biochemistry/molecular-genetics/dna-replication
title: "DNA replication"
summary: "Semiconservative copying of the double helix by polymerases, leading and lagging strands, and the accuracy gained by proofreading."
prerequisites: [biochemistry/biomolecules/nucleotides-and-nucleic-acids, biochemistry/enzymes/enzyme-catalysis]
tags: [dna, replication, dna-polymerase, okazaki-fragments, proofreading]
aliases: ["replicazione del DNA", "duplicazione del DNA"]
references:
  - title: "Structural insights into eukaryotic DNA replication"
    author: "Sylvie Doublié, Karl E. Zahn"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4142720/"
    license: "CC-BY-3.0"
    note: "Direction and chemistry of synthesis, primers, roles of polymerases alpha, delta and epsilon, separate exonuclease site, gain from proofreading 10 to 100."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Before a cell divides it must copy its DNA. The structure of the molecule suggests how: the two strands are complementary, so each one contains the instructions for making the other. Separate them, build a new partner along each, and one double helix has become two.

The principle is simple, but the chemistry imposes a constraint. The enzymes that build DNA extend a chain in one direction only, while the two strands of the helix run in opposite directions. Much of the machinery of replication exists to reconcile these two facts. The rest exists to keep errors rare.

## Each daughter keeps one old strand

Copying by strand separation is **semiconservative**: each daughter helix has one parental strand and one new strand. The alternative is testable. Suppose cells are grown until all their DNA contains the heavy isotope $\mathrm{^{15}N}$, then moved to a medium with $\mathrm{^{14}N}$, so that every new strand is light.

One duplex has two heavy strands. After $n$ rounds there are $2^n$ duplexes, and the two heavy strands, still intact, sit in two different ones. The fraction of hybrid (heavy–light) duplexes is therefore

$$f_\text{hybrid} = \frac{2}{2^n} = 2^{1-n}, \qquad n \ge 1.$$

After one round all the duplexes are hybrid; after two, half are hybrid and half light; after three, a quarter are hybrid. If the old helix stayed whole and a new one were made beside it, no hybrid would appear at any round, and one duplex in two would still be fully heavy after the first. The hybrid at $n = 1$ excludes that model, and the light duplexes at $n = 2$ exclude one in which old and new pieces are mixed evenly along every strand. Density separation of DNA from bacteria treated in this way gave the semiconservative pattern.

## The reaction of DNA polymerase

A **DNA polymerase** adds nucleotides to the 3′ end of a chain. Its substrates are the four deoxynucleoside triphosphates, dNTPs, where N stands for A, G, C or T:

$$\mathrm{DNA}_m + \mathrm{dNTP} \rightarrow \mathrm{DNA}_{m+1} + \mathrm{PP_i},$$

where $m$ is the number of nucleotides in the growing chain and $\mathrm{PP_i}$ is pyrophosphate. The steps are these.

1. The enzyme holds the template and the growing strand. An incoming dNTP pairs with the next template base.
2. If the pair has the right shape, the enzyme closes around it and aligns the reacting groups.
3. The oxygen of the 3′ hydroxyl of the chain attacks the α phosphorus of the dNTP. Metal ions in the active site, normally $\mathrm{Mg^{2+}}$, help to activate the hydroxyl and to stabilise the negative charge that builds up in the [transition state](../enzymes/enzyme-catalysis.md).
4. Pyrophosphate leaves. Its later hydrolysis to phosphate pulls the overall process forward.

Two consequences follow. Synthesis runs **5′ to 3′**, because the chain grows at its 3′ end, and the template is read 3′ to 5′. And a DNA polymerase needs a chain to extend, a **primer** with a free 3′ hydroxyl. In cells the primer is generally a short piece of RNA made by an enzyme called **primase**, which can start from nothing but a template.

## Leading and lagging strands

Replication begins at specific regions called **origins**, and usually proceeds both ways. Each place where the helix is being opened is a **replication fork**. A **helicase** separates the strands using ATP, proteins that bind single strands keep them apart, and a **topoisomerase** ahead of the fork removes the overwinding that the opening creates.

![Replication fork moving to the right. The two parental strands, black, are paired on the right and separate on the left. On the upper template, whose 3′ end is at the left, the leading strand grows as one continuous arrow toward the fork. On the lower template, of opposite polarity, the lagging strand is made as two separate arrows that point away from the fork, each beginning with a short dashed RNA primer at its 5′ end.](../../../figures/biochemistry/molecular-genetics/replication-fork.svg)

On one template, 5′ to 3′ synthesis points toward the fork. The polymerase follows the helicase, and the **leading strand** grows continuously. On the other template the same direction points *away* from the fork. There the polymerase must wait until a stretch of template is exposed, copy it backward, and start again closer to the fork. This **lagging strand** is made in pieces, the **Okazaki fragments**, roughly one to two thousand nucleotides long in bacteria and one to two hundred in eukaryotes.

Each fragment has its own primer. The RNA is removed, the gap is filled with DNA, and **DNA ligase** makes the last phosphodiester bond between neighbouring fragments.

In eukaryotic nuclei the work is divided. Polymerase α, which includes the primase, makes the primers and extends them a little. In yeast, polymerase ε mainly copies the leading strand and polymerase δ the lagging strand. A ring-shaped protein, the sliding clamp, holds a polymerase on the DNA, so that many nucleotides are added before it falls off.

## Worked example: how long it takes

Take a circular bacterial chromosome of $4.6 \times 10^6$ base pairs with one origin and two forks, each advancing at $1000$ base pairs per second, a representative speed. Each fork copies half the circle:

$$t = \frac{4.6 \times 10^6}{2 \times 1000\unit{s^{-1}}} = 2300\unit{s} \approx 38\unit{min}.$$

With fragments of $1500$ nucleotides, the lagging strands of the two forks need about $4.6 \times 10^6/1500 \approx 3100$ fragments.

Now try a genome of $3.1 \times 10^9$ base pairs and a eukaryotic speed near $50$ base pairs per second. A single fork would need about $6 \times 10^7\unit{s}$, some two years. Cells copy such a genome in hours because they use thousands of origins at once, on many chromosomes.

## Accuracy in three steps

**Selection.** Suppose a polymerase chose between nucleotides at equilibrium. To make one error in $20\,000$, an assumed value for selection alone, before any correction, the right and wrong choices would have to differ by

$$\Delta\Delta G = RT \ln(20\,000) = 25.5\unit{kJ/mol} \quad \text{at } 310\unit{K},$$

with $R$ the gas constant and $T$ the temperature. In solution the difference in stability between a matched and a mismatched pair at the end of a chain is generally smaller. The active site increases the discrimination because it accepts only a pair with the correct width and geometry, and binds a mismatched transition state poorly.

**Proofreading.** Many replicative polymerases have a second active site, a **3′ to 5′ exonuclease**, about $4\unit{nm}$ from the first. It hydrolyses the last phosphodiester bond and removes the nucleotide just added. Let a chain end either be extended, with rate constant $k_\text{ext}$, or be excised, with rate constant $k_\text{exo}$. The probability that it survives is

$$P = \frac{k_\text{ext}}{k_\text{ext} + k_\text{exo}}.$$

A correct end is extended fast, so $P_\text{c} \approx 1$. A mismatched end frays and is misaligned; its extension is slow and it moves more easily to the exonuclease site, so $P_\text{w} \ll 1$. The error frequency falls from $\varepsilon$ to about $\varepsilon P_\text{w}/P_\text{c}$. If excision of a wrong end is $99$ times faster than its extension, $P_\text{w} = 1/100$. Measured gains are typically between 10 and 100.

**Mismatch repair.** After the fork has passed, other proteins find remaining mismatches, cut out a piece of the *new* strand and have it made again.

Consider what these factors mean for a diploid cell with $2 \times 3.1 \times 10^9$ base pairs. It makes $1.24 \times 10^{10}$ nucleotides of new DNA per division. The first line uses the assumed frequency above; the factors of $100$ are illustrative too.

| Error frequency | Errors per division |
|---|---|
| $1/20\,000 = 5 \times 10^{-5}$, selection alone | $6.2 \times 10^5$ |
| $5 \times 10^{-7}$, after a gain of 100 from proofreading | $6.2 \times 10^3$ |
| $5 \times 10^{-9}$, after a further gain of 100 from mismatch repair | about $62$ |

Limiting cases support the formula. With no exonuclease, $k_\text{exo} = 0$, both probabilities equal 1 and nothing is gained. If excision were very fast for every end, $P_\text{c}$ would also fall: correct nucleotides would be wasted and synthesis would stall. Accuracy costs dNTPs and time.

Proofreading also gives a reason for the direction of synthesis. In 5′ to 3′ growth the energy for each bond arrives with the new dNTP, so a corrected end can be extended again at once. If a chain grew at its 5′ end and carried the triphosphate itself, excision would leave an end without the activating group.

## Common mistakes

- **"The lagging strand grows 3′ to 5′."** Each fragment grows 5′ to 3′; only the overall advance goes the other way.
- **"One new helix and one old helix."** Each daughter helix is half old.
- **"Polymerase opens the helix and starts the chain."** At the fork these tasks belong to the helicase and the primase.
- **Mixing the two hydrolytic directions.** Proofreading works 3′ to 5′, backward along the new strand.

The rate constants above summarise a mechanism with several more steps, and speeds and error rates depend on organism, sequence and nucleotide concentrations. At the ends of linear chromosomes the last primer cannot be replaced in the usual way, which requires special structures, the telomeres.

## Connections

Replication uses the [complementary pairs](../biomolecules/nucleotides-and-nucleic-acids.md) as its code and [enzyme catalysis](../enzymes/enzyme-catalysis.md) for speed and selectivity. *Transcription* uses a similar reaction to make RNA, without the need for a primer. The *polymerase chain reaction* repeats strand separation and copying in a test tube, with heat in place of the helicase.
