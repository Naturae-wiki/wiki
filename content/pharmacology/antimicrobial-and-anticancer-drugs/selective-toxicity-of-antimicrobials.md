---
id: pharmacology/antimicrobial-and-anticancer-drugs/selective-toxicity-of-antimicrobials
title: "Selective toxicity and antimicrobial spectrum"
summary: "The principle that antimicrobial drugs exploit differences between microbe and host, and the ideas of bactericidal versus bacteriostatic action and narrow versus broad spectrum."
prerequisites: [microbiology/bacteria/bacterial-cell-structure]
tags: [pharmacology, antimicrobials, antibiotics, selective-toxicity, bactericidal, bacteriostatic, spectrum]
aliases: [tossicità selettiva, spettro antimicrobico, battericida e batteriostatico]
references:
  - title: "Antibiotic"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Antibiotic"
    license: "CC-BY-SA-4.0"
    note: "Bactericidal and bacteriostatic classes, narrow and broad spectrum, Ehrlich and arsphenamine, disturbance of the microbiota, no effect on viruses."
  - title: "Mechanistic Insights into Clinically Relevant Ribosome-Targeting Antibiotics"
    author: "S. J. Krawczyk, M. Leśniczak-Staszak, E. Gowin, W. Szaflarski"
    url: "https://doi.org/10.3390/biom14101263"
    license: "CC-BY-4.0"
    note: "Spectra of tetracyclines, chloramphenicol, aminoglycosides and linezolid; effect of linezolid on mitochondrial protein synthesis."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
It is easy to kill bacteria. Bleach, boiling water and strong acid all do it. The hard part is to kill them inside a person without killing the person. A useful antimicrobial drug must harm the microbe at a concentration that the patient can tolerate, and this property is called **selective toxicity**.

Selectivity needs a difference to work on. The drug must act on something that the microbe has and we lack, or that is built differently in the two. The more the microbe resembles us, the fewer such differences there are.

Three questions can then be asked about any antimicrobial. What difference does it exploit? Does it kill, or only stop growth? And which microbes does it reach?

## Where the differences lie

The parts of the bacterial cell are described in [Bacterial cell structure](../../microbiology/bacteria/bacterial-cell-structure.md). Seen as targets, they fall into three groups.

| Difference | Example of target | Example of drug group |
| --- | --- | --- |
| Present in the microbe, absent in us | peptidoglycan wall | penicillins |
| Present in both, but built differently | ribosome: 70S in bacteria, 80S in our cytoplasm | tetracyclines, macrolides |
| Same reaction, different enzyme | dihydrofolate reductase, needed to make DNA building blocks | trimethoprim |

The first kind is the cleanest. Human cells have no peptidoglycan, so a drug that blocks its synthesis finds no equivalent target in us. That does not make it harmless: people can be allergic to penicillins, and allergy has nothing to do with the bacterial target.

The second and third kinds depend on **binding**. The drug fits the microbial version well and ours poorly. Selectivity is then a matter of degree and can be lost if the concentration is high enough.

Ribosomes show how subtle this can be. Our cytoplasmic ribosomes differ from those of bacteria, but our **mitochondria** have ribosomes of their own, which are more like the bacterial ones. Linezolid, which blocks bacterial protein synthesis, can also interfere with protein synthesis in mitochondria, and this is thought to explain some of its unwanted effects.

Differences shrink as the microbe comes closer to us. Fungi are eukaryotes with 80S ribosomes, so antifungal drugs aim at their distinctive sterol, ergosterol, or at the glucan of their wall. A virus uses the host cell's own machinery, and leaves few targets apart from the proteins it encodes itself. This is why antibacterial drugs are not effective against viral infections.

## A worked case: how much selectivity is enough?

If a drug binds reversibly to one site, the fraction of target occupied at concentration $C$ is

$$
f=\frac{C}{C+K},
$$

where $K$ is the concentration that occupies half of the target. A small $K$ means tight binding.

In the test tube trimethoprim is reported to bind bacterial dihydrofolate reductase about 30,000 times more tightly than the mammalian enzyme, and to half-inhibit the bacterial one at about 5 nM (figures quoted by [Young and colleagues, 2025](https://doi.org/10.1007/s11307-025-02064-7) from earlier work). Take these as rough values of $K$: 5 nM for the bacterium and $5\unit{nM}\times30{,}000=150{,}000\unit{nM}$ for the mammal. At a concentration of $1000\unit{nM}$, chosen for illustration,

$$
f_{\text{bacterial}}=\frac{1000}{1000+5}\approx 99.5\ \%,\qquad
f_{\text{mammalian}}=\frac{1000}{1000+150{,}000}\approx 0.7\ \%.
$$

The bacterial enzyme is almost shut down and ours is almost untouched.

![Two panels of computed curves. Left: fraction of enzyme blocked against drug concentration on a logarithmic scale; the bacterial curve is half-way at 5 nM and the mammalian one at 150,000 nM, and at 1000 nM they stand at 99.5 and 0.7 per cent. Right: bacteria per mL over 8 hours on a logarithmic scale; without drug the number rises 256-fold, with a bacteriostatic drug it stays level, with a bactericidal drug it falls 10,000-fold.](../../../figures/pharmacology/antimicrobial-and-anticancer-drugs/selectivity-and-killing.svg)

**A limiting case.** Suppose instead that the ratio were only 10, with $K$ of 5 and 50 nM. Blocking 90 % of the bacterial enzyme takes $C=9K=45\unit{nM}$. At that concentration the mammalian enzyme is blocked by $45/(45+50)\approx47\ \%$. No choice of concentration would strongly block one and spare the other. With no difference at all, the drug would be simply a poison.

**What the calculation leaves out.** Real toxicity can come from a quite different target. Drug levels vary between tissues, and a bacterium can keep the drug out. The relation between the useful and the harmful dose in people is a separate, measured quantity; see *Therapeutic index and therapeutic window*.

## Killing or stopping

A **bactericidal** drug kills bacteria. A **bacteriostatic** drug stops them from multiplying, and if it is removed they can grow again. In the laboratory the two are told apart by exposing a culture to the drug, then counting how many cells are still able to form colonies.

- Often listed as bactericidal: penicillins, cephalosporins, quinolones, aminoglycosides.
- Often listed as bacteriostatic: tetracyclines, macrolides, lincosamides.

The mechanism gives a hint but no firm rule. Most drugs that act on the ribosome are bacteriostatic, yet aminoglycosides act there too and kill. The label also depends on the species, on the concentration and on how the test is done. One drug can kill one species and merely hold another in check.

**Does it matter for patients?** It seems natural that killing should be better. With a static drug, however, the immune system usually clears what is left. In a [2018 systematic review by Wald-Dickler and colleagues](https://doi.org/10.1093/cid/cix1127), 49 of 56 randomised trials that compared a static with a cidal drug found no significant difference in effectiveness; six favoured the static drug and one the cidal. A [2022 meta-analysis by Saleem and colleagues](https://doi.org/10.1016/j.cmi.2021.12.021) of 43 trials in adults with pneumonia likewise found similar cure rates. These trials do not settle every situation. Where the immune system cannot do its part, as in severe neutropenia, the evidence is thinner and killing is often preferred on theoretical grounds.

## Spectrum

The **spectrum** of a drug is the range of microbes on which it acts at concentrations reached in the body.

- A **narrow-spectrum** drug acts on a limited group. Linezolid is used against gram-positive bacteria and has no useful action on most gram-negative ones. Fidaxomicin is narrower still.
- A **broad-spectrum** drug acts on many groups. Tetracyclines act on many gram-positive and gram-negative bacteria and on some that lack a normal wall.

Three things set the spectrum:

1. **Is the target there?** Penicillins cannot act on *Mycoplasma*, which has no peptidoglycan.
2. **Can the drug reach it?** The outer membrane of gram-negative bacteria keeps many molecules out, and efflux pumps remove others.
3. **Does the microbe destroy or evade the drug?** Some species are naturally resistant for this reason.

Breadth is useful when the cause of a serious infection is still unknown. It has a price: a broad drug also strikes the harmless bacteria of the gut and skin. When these are depleted, others can take over, as *Clostridioides difficile* does in the colon. Wide use also favours resistant strains in many species at once, the theme of *Selection of antimicrobial resistance by drug use*.

Spectrum describes a species in general. Whether a particular isolate is susceptible has to be measured, as described in *Antimicrobial susceptibility testing*.

## Where the idea came from

Paul Ehrlich knew from his work with dyes that some of them stain microbes and leave other cells pale. He reasoned that a chemical might be found that would poison the microbe in the same selective way. His group tested hundreds of arsenic compounds, and one of them, arsphenamine, was announced as a treatment for syphilis in 1910. It was toxic by modern standards, but it showed that the principle could work.

## Common misconceptions and limits

- **"Selective means safe."** It means less harmful to us than to the microbe through the intended target. Allergy, effects on other targets and damage to the normal flora remain possible.
- **"Bactericidal drugs are stronger."** The words describe a laboratory outcome, not a rank.
- **"Broad spectrum means more powerful."** Against a susceptible organism a narrow drug may act just as well, or better.
- **"Antibiotics help against colds."** Colds are caused by viruses, which have neither a wall nor ribosomes to attack.

This page gives the vocabulary for the drug classes that follow: *Cell wall synthesis inhibitors*, *Bacterial protein synthesis inhibitors*, *Inhibitors of bacterial DNA and folate synthesis* and *Antiviral drug mechanisms*. The same principle, applied to a much harder case in which the target cell is our own, returns in *Cytotoxic and targeted anticancer drugs*.
