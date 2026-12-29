---
id: genetics/mutation-and-repair/dna-repair
title: "DNA repair"
summary: "The pathways that correct mismatches, damaged bases and broken strands before they become mutations."
prerequisites: [genetics/genes-and-genomes/dna-as-the-genetic-material, biochemistry/molecular-genetics/dna-replication]
tags: [genetics, dna-repair, mismatch-repair, excision-repair, double-strand-breaks]
aliases: ["riparazione del DNA", "sistemi di riparazione del DNA", "riparazione per escissione"]
references:
  - title: "Biology 2e, DNA Repair"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66392/index.cnxml"
    license: "CC-BY-4.0"
    note: "Proofreading, mismatch repair and methylation in E. coli, nucleotide excision repair of thymine dimers, xeroderma pigmentosum."
  - title: "Exploiting DNA Endonucleases to Advance Mechanisms of DNA Repair"
    author: "Marlo K. Thompson, Robert W. Sobol, Aishwarya Prakash"
    url: "https://doi.org/10.3390/biology10060530"
    license: "CC-BY-4.0"
    note: "MutS, MutL, MutH and MSH/MLH proteins; steps of base excision repair; end joining and homology-directed repair, cell-cycle phases, times."
  - title: "DNA repair"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/DNA_repair"
    license: "CC-BY-SA-4.0"
    note: "Lesions per cell per day, breaks per cycle, photolyase and methyltransferase, translesion synthesis, inherited repair defects."
  - title: "All You Need Is Light. Photorepair of UV-Induced Pyrimidine Dimers"
    author: "Agnieszka Katarzyna Banaś, Piotr Zgłobicki, Ewa Kowalska, Aneta Bażant, Dariusz Dziga, Wojciech Strzałka"
    url: "https://doi.org/10.3390/genes11111304"
    license: "CC-BY-4.0"
    note: "Photolyases in plants and most organisms investigated, lost in placental mammals; RNA polymerase stalled at lesions in transcription-coupled excision repair."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

DNA is a molecule in warm water, exposed to oxygen, reactive products of metabolism and sometimes radiation. It is damaged all the time. Estimates for human cells start at about ten thousand lesions per cell per day, yet few of them ever become mutations. The genetic material does not last because it escapes damage; it lasts because it can be mended. The reason is the double helix: what one strand has lost, the other still says.

## Damage is not yet mutation

Two words must be kept apart.

- A **lesion** is a chemical or physical fault: a missing or altered base, two bases joined together, a broken strand. A **mismatch** is a pair of normal bases that do not belong together, such as G opposite T.
- A **mutation** is a change of sequence in which both strands agree. The molecule is chemically perfect, and nothing marks it as wrong.

Replication turns the first into the second. Take a C–G pair whose cytosine loses its amino group and becomes uracil. The pair is now U–G. If a replication fork arrives first, the two strands separate, and uracil, which pairs like thymine, directs an A into the new strand. After one more round one of the descendants has a T–A pair where there was C–G. No enzyme can now tell that this is not the original sequence.

Repair is therefore a race against the next [replication](../../biochemistry/molecular-genetics/dna-replication.md). It has to find the fault while it can still be recognised, and it needs a source of the correct sequence.

## Three ways to use the intact strand

Most faults affect one strand. The remedy then has a common plan: **recognise** the fault, **cut out** a piece of the faulty strand, **copy** the other strand with a DNA polymerase, and **seal** the last gap with DNA ligase. The pathways differ in what they recognise and how much they remove.

![Five repair pathways in three stages, not to scale. In the first three rows (mismatch, a uracil, a thymine dimer) a piece of the upper strand is removed and copied again from the lower strand; the new DNA is the thicker line. In end joining the trimmed ends are joined and base pairs are lost. In homologous recombination the 3′ ends are exposed and the missing piece is copied from the sister chromatid, drawn below.](../../../figures/genetics/mutation-and-repair/repair-pathways-compared.svg)

**Mismatch repair** deals with copying errors that escaped the polymerase's proofreading. Its special problem is that both bases are normal: which one is wrong? The new one, so the system must know which strand is new. In *Escherichia coli* the adenines of a short sequence are methylated some time after synthesis, so for a while only the old strand carries the mark. The protein MutS binds the mismatch and recruits MutL; the endonuclease MutH cuts the unmethylated strand; an exonuclease removes the stretch with the error; polymerase and ligase finish. Eukaryotes have relatives of MutS and MutL (in humans MSH2, MSH6, MLH1 and PMS2) but not MutH. They appear to recognise the new strand by its nicks and by its association with replication proteins.

**Base excision repair** handles small changes that hardly bend the helix: uracil, oxidised guanine, some methylated bases.

1. A **DNA glycosylase** specific for one or a few kinds of damage flips the base out and cuts it from its sugar. Human cells have several.
2. An endonuclease cuts the backbone at the site left without a base. The same step serves the sites where a purine has simply fallen off.
3. A polymerase inserts one nucleotide, or a few, and a ligase closes the nick.

This pathway suggests why DNA contains thymine and RNA uracil. If uracil were a normal base of DNA, a uracil made from cytosine could not be recognised.

**Nucleotide excision repair** recognises a distortion of the helix instead of a particular base. The classic case is the **pyrimidine dimer**, two neighbouring pyrimidines, often thymines, joined by ultraviolet light. The strand is cut on both sides of the lesion, an oligonucleotide is removed, and the gap is filled. One set of proteins can thus deal with many bulky lesions, including some never met before. A blocked RNA polymerase can also summon it, so transcribed strands tend to be repaired sooner.

A few lesions are simply **reversed**, with no cutting. *Photolyase*, found in most organisms examined but lost in placental mammals, humans included, uses the energy of light to split pyrimidine dimers. A methyltransferase takes the methyl group off a guanine and is used up by the act: one protein molecule for each lesion.

## When both strands are broken

A **double-strand break** leaves no intact strand at that point, and the two pieces may drift apart. A dividing human cell is estimated to suffer about 10 to 50 per cycle. Two main solutions exist.

**Non-homologous end joining** joins what is there. The Ku proteins bind the two ends, other factors trim or fill them if necessary, and a ligase joins them. It is fast, about half an hour, and works through most of the cell cycle. But no template says what was lost, so small deletions or insertions are common, and with several breaks the wrong ends can be joined.

**Homologous recombination** borrows a template. One strand at each end is cut back to expose a 3′ tail; the tail invades an identical or very similar double helix, usually the **sister chromatid**, and a polymerase extends it. It takes hours and, in most cells, works mainly in late S and G2, when a sister exists. It is usually accurate, because the information is copied. If the template is the other homologous chromosome, which may carry a different allele, the sequence can change.

Before replication, then, when no sister chromatid exists, a cell relies largely on end joining: a slightly altered chromosome is generally less harmful than a broken one.

## Worked example: how many lesions are present at once?

Suppose lesions arise at a constant rate $\lambda = 10\,000$ per day, and that each is repaired with a probability $k$ per unit time. Their number $n$ obeys

$$\frac{\dd n}{\dd t} = \lambda - k n, \qquad n(t) = \frac{\lambda}{k}\left(1 - e^{-kt}\right),$$

starting from none. The second expression satisfies the first, since $\dd n/\dd t = \lambda e^{-kt} = \lambda - kn$. After a few times $1/k$, damage and repair balance at $n^* = \lambda/k$.

Assume a half-life of 1 hour. Then $k = \ln 2/(1\unit{h}) = 0.693\unit{h^{-1}} = 16.6\unit{day^{-1}}$ and

$$n^* = \frac{10\,000}{16.6} \approx 600 .$$

The cell always carries hundreds of lesions, but only those present when the fork passes can be copied wrongly. If repair is ten times slower, $n^*$ is about 6000. With no repair at all, $k \to 0$ gives $n = \lambda t$: 10,000 after one day, 100,000 after ten, as expected from simple accumulation.

Is the opposite strand a safe template? A diploid human nucleus has about $1.24 \times 10^{10}$ nucleotides. If the 600 lesions are scattered at random, the chance that the partner of a damaged nucleotide is itself damaged is $600/(1.24\times10^{10}) \approx 5\times10^{-8}$. The expected number of facing pairs is $600 \times 5\times10^{-8}/2 \approx 1.5\times10^{-5}$ per cell. For scattered damage the intact strand is almost certainly there. Clustered damage, which ionising radiation produces, breaks this assumption, and is much more dangerous.

## What happens when repair fails

Inherited defects show that these pathways matter. In people with **xeroderma pigmentosum** nucleotide excision repair is defective. Dimers made by sunlight persist, the skin is extremely sensitive to ultraviolet light, and the risk of skin cancer is high. Inherited defects of mismatch repair raise the risk of colorectal cancer; the tumours show changes in the length of short repeated sequences, where the polymerase slips easily. Mutations in *BRCA1* and *BRCA2*, whose proteins take part in homologous recombination, raise the risk of breast cancer. Each defect leaves its own kind of mutation, as expected if each pathway guards against a different fault.

If a lesion is still there when the fork arrives, specialised polymerases can copy past it. This **translesion synthesis** is tolerance, not repair: the lesion remains and the base inserted may be wrong. The cell may also stop its cycle, or die.

## Common mistakes and limits

- **"Proofreading and mismatch repair are the same."** Proofreading is done by the polymerase at the end it is extending; mismatch repair comes after the polymerase has moved on, with other proteins.
- **"Mismatch repair fixes thymine dimers."** Dimers are damaged bases, and are mainly dealt with by excision or light.
- **"Repair always restores the sequence."** End joining often does not.
- **"Repair enzymes find mutations."** They find lesions and mismatches. An established mutation is an ordinary base pair.
- **One rate for all lesions** is a simplification. Types differ greatly in frequency and lifetime, and published totals span two orders of magnitude, depending on what is counted.

## Connections

Repair relies on the complementary strands of [DNA](../genes-and-genomes/dna-as-the-genetic-material.md) and completes the accuracy of [replication](../../biochemistry/molecular-genetics/dna-replication.md). What escapes it is counted by the *mutation rate* and classified among *point mutations*; wrongly joined breaks are a source of *chromosomal rearrangements*. The machinery of homologous recombination also makes the crossovers of *meiosis*.
