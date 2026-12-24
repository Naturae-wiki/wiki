---
id: microbiology/laboratory-microbiology/pcr-in-diagnostic-microbiology
title: "PCR in diagnostic microbiology"
summary: "Detecting and identifying pathogens by amplifying their nucleic acids with the polymerase chain reaction, including real-time PCR."
prerequisites: [microbiology/bacterial-genetics/bacterial-genome-and-plasmids, microbiology/viruses/virus-structure-and-replication]
tags: [microbiology, laboratory, pcr, real-time-pcr, rt-pcr, cycle-threshold, diagnostics]
aliases: [reazione a catena della polimerasi, PCR diagnostica, PCR in tempo reale]
references:
  - title: "Polymerase chain reaction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Polymerase_chain_reaction"
    license: "CC-BY-SA-4.0"
    note: "Components, temperatures and times of the three steps, number of cycles, Taq polymerase, plateau, contamination, inhibitors."
  - title: "Viral Dynamics and Real-Time RT-PCR Ct Values Correlation with Disease Severity in COVID-19"
    author: "A. A. Rabaan, R. Tirupathi, A. A. Sule, J. Aldali, A. Al Mutair, S. Alhumaid, Muzaheed, N. Gupta, T. Koritala, R. Adhikari, M. Bilal, M. Dhawan, R. Tiwari, S. Mitra, T. B. Emran, K. Dhama"
    url: "https://doi.org/10.3390/diagnostics11061091"
    license: "CC-BY-4.0"
    note: "Definition of Ct, about 3 cycles per tenfold change, causes of false negatives, inconsistent link between Ct and severity."
  - title: "Breaking Boundaries in Pneumonia Diagnostics: Transitioning from Tradition to Molecular Frontiers with Multiplex PCR"
    author: "A. M. Walker, T. T. Timbrook, B. Hommel, A. M. Prinzi"
    url: "https://doi.org/10.3390/diagnostics14070752"
    license: "CC-BY-4.0"
    note: "Multiplex panels, resistance genes, colonisation versus infection, detection after antibiotics."
  - title: "The Molecular Diagnosis of Invasive Fungal Diseases with a Focus on PCR"
    author: "L. Brown, M. Cruciani, C. O. Morton, A. Alanio, R. A. Barnes, J. P. Donnelly, F. Hagen, R. Gorton, M. Lackner, J. Loeffler, L. Millon, R. Rautemaa-Richardson, P. L. White"
    url: "https://doi.org/10.3390/diagnostics15151909"
    license: "CC-BY-4.0"
    note: "Advantages of real-time PCR, internal controls, inhibition by heparin, contamination and colonisation as false positives, pre-test probability."
  - title: "Present and Future Applications of Digital PCR in Infectious Diseases Diagnosis"
    author: "L. Sancha Dominguez, A. Cotos Suárez, M. Sánchez Ledesma, J. L. Muñoz Bellido"
    url: "https://doi.org/10.3390/diagnostics14090931"
    license: "CC-BY-4.0"
    note: "No distinction of viable organisms, primer mismatches, inhibitors, digital PCR without a standard curve."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A throat swab may hold very few virus particles among a great many human cells. That is far too little genetic material to be seen directly. The **polymerase chain reaction** (PCR) gets round this by copying one chosen stretch of DNA, again and again, until there is enough to detect. If the stretch occurs only in the pathogen, copies appear only if the pathogen's DNA was there.

This is a different question from the one asked by culture. Culture asks "is something alive that will grow on this medium?" PCR asks "is this sequence present?" Most strengths and weaknesses of the method follow from that change of question.

## What goes into the tube

- **Template**: nucleic acid extracted from the sample.
- Two **primers**: short single strands of DNA, one matching each end of the target. They decide *what* is copied.
- A **heat-stable DNA polymerase**, such as *Taq*, from the hot-spring bacterium *Thermus aquaticus*. It can only extend a strand that has already been started, which is why it needs a primer.
- The four **nucleotides**, magnesium ions and a buffer.

The targets are short, commonly 100 to 10,000 base pairs, and at the lower end in diagnostic tests. For comparison, an average bacterial gene has about 870 base pairs, as noted in [Bacterial genome and plasmids](../bacterial-genetics/bacterial-genome-and-plasmids.md). A test therefore reads a tiny part of the genome.

## The cycle

1. **Denaturation**, at about 95 °C. The two strands of DNA separate.
2. **Annealing**, at about 50 to 65 °C. The primers bind to their matching sites. Too cool, and they also bind to sites that match badly; too warm, and they do not bind at all.
3. **Extension**, at about 72 °C with *Taq*. The polymerase lengthens each primer into a full copy of the strand.

Each new strand serves as a template in the next cycle, so the number of copies can double every time. A run has some 20 to 40 cycles. Exact temperatures and times depend on the primers, the enzyme and the target.

![Two panels. Left: one PCR cycle. A double strand is separated at about 95 degrees Celsius, primers bind at 50 to 65, and strands are extended at about 72, giving two double strands. Right: computed signal against cycle number for 1,000,000, 1000 and 10 starting copies. The three S-shaped curves have the same form and cross the threshold at about cycles 13, 23 and 30.](../../../figures/microbiology/laboratory-microbiology/pcr-cycle-and-curves.svg)

**Viruses with an RNA genome** need an extra step, because the polymerase used copies DNA. The enzyme **reverse transcriptase** first makes a DNA copy, and the test is called RT-PCR. Here RT stands for reverse transcription, not for "real-time". The kinds of viral genome are described in [Virus structure and replication](../viruses/virus-structure-and-replication.md).

## Real-time PCR

In the original method one looks at the product after the run. In **real-time** or **quantitative PCR** (qPCR), a dye or a labelled probe gives off light in proportion to the product, and the instrument reads it at every cycle. The tube stays closed, which lowers the danger of contaminating the laboratory with copies, and the result comes sooner.

The signal stays hidden in the background at first, then rises steeply, then levels off as reagents run short and the enzyme loses activity. The cycle at which it crosses a set threshold is the **cycle threshold**, Ct. The more target at the start, the lower the Ct.

If each cycle multiplies the copies by $1+E$, where $E$ is the **efficiency** (1 for perfect doubling), then after $n$ cycles

$$
N = N_0\,(1+E)^{n}.
$$

At the threshold $N$ has the same value $N_t$ for every sample in the run, so

$$
C_t=\frac{\log (N_t/N_0)}{\log(1+E)} .
$$

The formula holds only for the steep part of the curve, before the plateau.

## A worked case: reading a Ct

Let the threshold correspond to $N_t=10^{10}$ copies (an assumed value; it depends on the instrument) and let doubling be perfect.

- A reaction that starts with 1000 copies crosses at $\log_2 10^{7}\approx 23.3$ cycles.
- One that starts with 10 copies crosses at $\log_2 10^{9}\approx 29.9$ cycles.

The gap is $6.6$ cycles for a hundredfold difference, so $3.3$ cycles for each factor of ten. If the efficiency were 90 % instead, the first reaction would cross at $7/\log_{10}1.9\approx25.1$. The same sample can therefore give different Ct values in different tests.

**Back to the patient's sample.** Suppose 0.2 mL of fluid was extracted into 100 µL, and 5 µL of that went into the tube. The 1000 copies in the tube stand for $1000\times100/5=20{,}000$ in the extract, hence $20{,}000/0.2=10^{5}$ copies per mL, assuming nothing was lost.

**A limiting case.** No reaction can start with fewer than one copy. A single copy crosses at $\log_2 10^{10}\approx33.2$ cycles here. That explains why running far beyond 40 cycles adds little: with perfect doubling, a signal much later than 33 could not come from a true target.

Now take a sample with 100 copies per mL. The 0.2 mL contain 20, and the tube receives one on average. By chance some tubes get two and some none. The Poisson distribution gives the probability of none as $e^{-1}\approx0.37$. More than a third of such tests would be negative although the chemistry works perfectly. Near the limit, a negative result says "little or none", not "none".

## What it is used for

- **Organisms that grow slowly, poorly or not at all in the laboratory**, among them many viruses. *Mycobacterium tuberculosis* takes weeks to grow; PCR needs hours.
- **Samples taken after antibiotics were started**, when bacteria may no longer grow although their DNA is still there.
- **Panels.** In **multiplex** PCR several primer pairs work in one test, so that one sample is searched for a list of viruses and bacteria.
- **Genes rather than species**, such as genes for toxins or for antibiotic resistance.
- **Quantity**, for instance following the amount of a virus in blood over time, using standards of known concentration.

## What can go wrong

**False negatives.** The sample may be taken at the wrong time or from the wrong place. Substances in blood or faeces, or the anticoagulant heparin, can inhibit the enzyme. Mutations under a primer can stop it from binding. Laboratories add an **internal control**, a sequence that should always be amplified: if it fails too, the test is invalid rather than negative.

**False positives.** The power of the method is also its weak point, since a trace of earlier product can be amplified as readily as the patient's sample. Hence separate rooms for setting up and for analysing, and a control tube without template.

**True positives that mislead.** The sequence may be there without explaining the illness. Its owner may be dead, or may be a harmless resident of the airways, a distinction drawn in [Colonisation, infection and disease](../host-pathogen-interactions/colonisation-infection-and-disease.md).

## Common misconceptions and limits

- **"PCR finds any microbe."** It finds what its primers fit. An unexpected pathogen is missed, whereas a culture may grow it.
- **"A positive result means the person is infectious."** PCR does not distinguish living from dead organisms.
- **"Ct is a measure of how ill someone is."** It reflects the amount of target in that tube. Studies of COVID-19 have linked it with severity inconsistently, and values from different tests should not be compared directly.
- **"A resistance gene found in a sample belongs to the pathogen found in it."** In a mixed sample it may come from another bacterium.
- **"PCR has replaced culture."** An isolate is still needed for many susceptibility tests, which measure how the living organism behaves.

How likely a positive result is to be right depends also on how likely the disease was beforehand, as with any test. Growing and naming microbes by other means is the subject of *Microbial culture and identification*.
