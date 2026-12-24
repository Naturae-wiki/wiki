---
id: microbiology/viruses/virus-structure-and-replication
title: "Virus structure and replication"
summary: "Viruses as genomes packed in a protein capsid, sometimes enveloped, that replicate only inside host cells through attachment, entry, synthesis, assembly and release."
prerequisites: [microbiology/bacteria/prokaryotic-and-eukaryotic-cells]
tags: [microbiology, viruses, capsid, envelope, replication-cycle, burst-size]
references:
  - title: "Virus"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Virus"
    license: "CC-BY-SA-4.0"
    note: "Virion parts, capsid symmetry and 60 subunits, sizes, genome types and sizes, steps of the cycle, lysis and budding, provirus, host range, cytopathic effects, antiviral drug mechanisms."
  - title: "Imaging, Tracking and Computational Analyses of Virus Entry and Egress with the Cytoskeleton"
    author: "I-H. Wang, C. J. Burckhardt, A. Yakimovich, U. F. Greber"
    url: "https://doi.org/10.3390/v10040166"
    license: "CC-BY-4.0"
    note: "Entry by fusion at the plasma membrane or endocytosis and endosomal escape; transport on microtubules; diffusion too slow for particles over 50 nm in cytosol; adenovirus about 90 nm."
  - title: "Characterization and Genomic Study of the Novel Bacteriophage HY01 Infecting Both Escherichia coli O157:H7 and Shigella flexneri: Potential as a Biocontrol Agent in Food"
    author: "H. Lee, H.-J. Ku, D.-H. Lee, Y.-T. Kim, H. Shin, S. Ryu, J.-H. Lee"
    url: "https://doi.org/10.1371/journal.pone.0168985"
    license: "CC-BY-4.0"
    note: "One-step growth curves: eclipse 5 min, latent period 25 and 15 min, burst size about 25 and 100 in the two hosts; host range table. Used in the worked example and figure."
aliases: [struttura e replicazione dei virus, ciclo replicativo virale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A virus is a set of genetic instructions in a protective package. Outside a cell the package does nothing: it has no metabolism, no ribosomes and no way to grow. Inside a suitable cell the instructions are read by the cell's own machinery, which then makes parts for new packages. The picture to keep in mind is not a small animal that eats and divides, but a message that makes its reader copy it.

Two facts follow, and they organise this page. The particle has to be **stable enough** to survive the trip between cells and yet **unstable enough** to open once it arrives. And viruses do not multiply by division: they are **assembled from parts**, so one infected cell can release many new particles at once.

## The virus particle

A complete particle outside the cell is called a **virion**. It has two or three components.

- **The genome** is either DNA or RNA. It may be single- or double-stranded, linear or circular, in one piece or in several **segments**. Sizes range from about 2 kilobases, coding for two proteins, in circoviruses, to about 2 megabases in pandoraviruses.
- **The capsid** is a shell of protein built from many copies of a few kinds of protein subunit, often grouped into visible clusters called **capsomeres**. Genome and capsid together form the **nucleocapsid**.
- **The envelope**, present in some viruses only, is a lipid membrane taken from a membrane of the host cell, into which viral proteins have been inserted. Viruses without one are **naked**.

Capsids follow two main geometries. In **helical** capsids the subunits wind around the nucleic acid, giving a rod or filament whose length depends on the length of the genome; tobacco mosaic virus is the standard example. In **icosahedral** capsids they form a closed, nearly spherical shell with twenty triangular faces. Some viruses, such as bacteriophage T4 with its tail, and the poxviruses, are more **complex**.

Most virions studied are $20$ to $300\unit{nm}$ in diameter, too small for a light microscope, although some filamentous ones exceed $1\unit{\mu m}$ in length and a few giant viruses are as big as small bacteria.

![Top: three plans of virion: a naked icosahedral capsid with the genome inside, a naked helical capsid around the genome, and a capsid inside a lipid envelope that carries spike proteins. Bottom: one infection cycle of an enveloped virus. Step 1, attachment to a receptor on the host cell membrane; 2, entry by fusion of the envelope with the membrane; 3, uncoating, which frees the genome; 4, synthesis of new genomes and viral proteins with the host's ribosomes; 5, assembly of new capsids; 6, release by budding, in which the particle takes its envelope from the host membrane.](../../../figures/microbiology/viruses/virus-replication-cycle.svg)

## Why capsids are built from repeated units

The genome must code for its own container, and it is too small to code for a large one-piece shell. Take a genome of $2000$ bases. Three bases specify one amino acid, so even if every base were used once it could code for at most $2000/3 \approx 670$ amino acids. With an average mass of about $110\unit{Da}$ each, that is some $73\unit{kDa}$ of protein, whereas $2000$ bases of single-stranded nucleic acid, at about $330\unit{Da}$ each, weigh $660\unit{kDa}$. **A genome always outweighs the protein it encodes, here by about nine to one**, so a single copy of its products could not wrap it. The way out is to make one small protein many times and let the copies fit together.

Symmetry fixes how many. If identical subunits are to sit in identical positions on a closed icosahedral shell, there are three on each of the twenty faces: $3 \times 20 = 60$. Larger shells use more subunits, in positions that are nearly, but not exactly, equivalent. Because the bonds between subunits form by themselves, a capsid can assemble spontaneously, and weak bonds in large numbers give a shell that is firm but can still be taken apart.

## The replication cycle

The details vary between virus families, but every virus passes through the same stages.

1. **Attachment.** A protein on the virion binds a particular molecule on the cell surface, the **receptor**. The fit is specific: the gp120 protein of HIV binds the CD4 molecule, so HIV attaches to cells that carry CD4. Attachment largely decides the **host range** of a virus and the tissues it infects.
2. **Entry.** An enveloped virus fuses its envelope with a host membrane, either at the cell surface or, after being taken up by endocytosis, from inside an endosome. A naked virus must break through or make an opening in a membrane. Many bacteriophages inject only their genome and leave the capsid outside.
3. **Uncoating.** The capsid comes apart and the genome is freed, often near the place where it will be copied. Large particles hardly diffuse through the crowded cytoplasm, so many viruses are carried by motor proteins along microtubules.
4. **Synthesis.** Viral messenger RNA is translated by the host's ribosomes. Early proteins usually take control of the cell and copy the genome; late proteins are mostly the structural parts. Most DNA viruses replicate in the nucleus and most RNA viruses in the cytoplasm, using a polymerase of their own.
5. **Assembly.** New genomes and capsid proteins come together. Some viruses, HIV among them, mature into an infectious form only after leaving the cell.
6. **Release.** Many naked viruses, and most bacteriophages, leave by **lysis**, which bursts and kills the cell. Enveloped viruses generally leave by **budding**: a patch of host membrane carrying viral proteins wraps around the nucleocapsid and pinches off. Budding need not kill the cell at once.

Between uncoating and assembly there is an **eclipse period**, in which no infectious particle can be recovered from the cell at all. The parent virion has been dismantled and its offspring do not yet exist. This is strong evidence that viruses are not cells that shrink and divide.

Not every infection runs straight through. Some viral genomes are inserted into the host's DNA as a **provirus** and are copied with it, silently, until something reactivates them.

## Worked example: a one-step growth curve

If many cells are infected at the same moment, the number of particles can be followed through a single cycle. In a 2016 study of HY01, a bacteriophage, in *Shigella flexneri*, the eclipse period was $5\unit{min}$, the cells burst after a latent period of $15\unit{min}$, and each released about $100$ infectious particles, the **burst size**.

Suppose $10^4$ cells are infected at time zero.

- At $15\unit{min}$ there are about $10^4 \times 100 = 10^6$ free particles.
- If plenty of uninfected cells remain and each particle finds one at once, a second cycle ends at $30\unit{min}$ with $10^6 \times 100 = 10^8$.

Compare a bacterium that doubles every $20\unit{min}$. To increase 100-fold it needs $\log_2 100 \approx 6.6$ doublings, or about $133\unit{min}$. The virus gets there in $15$.

![Idealised one-step growth curve on a logarithmic scale. No particles exist inside the cell during the eclipse, from 0 to 5 minutes; from 5 to 15 minutes they build up inside the cell to 100; at 15 minutes the cell lyses and 100 free particles appear. For comparison, one bacterium doubling every 20 minutes reaches only about 2.8 cells after 30 minutes.](../../../figures/microbiology/viruses/one-step-growth-curve.svg)

**Checks.** The same phage in *E. coli* O157:H7 had a latent period of $25\unit{min}$ and a burst of only about $25$: the numbers belong to a virus **and** its host, not to the virus alone. The second-cycle figure is an upper limit, since searching for a new cell takes time and some particles never find one. With a burst size of 1, infection would only replace each particle. The linear rise inside the cell in the figure is assumed for simplicity, not measured, and viruses of animal cells generally take hours rather than minutes.

## What the design explains

- **Drugs.** A virus offers few targets, because most of the machinery it uses belongs to the host. Antiviral drugs therefore aim at the steps that viral proteins perform. Aciclovir, for instance, is a false building block that stops the copying of herpesvirus DNA, and protease inhibitors prevent HIV particles from maturing. Antibiotics against walls or bacterial ribosomes have nothing to act on.
- **Variation.** RNA genomes are generally copied with more errors than DNA genomes, which keeps them small and makes them change quickly.
- **Damage.** Cells may be destroyed by lysis or triggered to die, but some infections leave them apparently unharmed, and a few viruses drive cells to proliferate.

## Common mistakes and limits

- **"The envelope is extra armour."** It is often the weak point. An enveloped virus needs its membrane intact to enter a cell, so losing the lipids, for example to detergent, inactivates it.
- **"Virus and virion mean the same."** The virion is the particle, one phase of the cycle. During the eclipse the virus is present without any virion.
- **"Viruses infect anything they touch."** Without the right receptor and the right internal conditions there is no cycle. HY01 formed plaques on *Shigella flexneri* but not on the laboratory strain *E. coli* K-12.

## Place in the wiki

This page builds on [prokaryotic and eukaryotic cells](../bacteria/prokaryotic-and-eukaryotic-cells.md), whose ribosomes every virus borrows. The step where viruses differ most, how each genome type gives messenger RNA, is the basis of the *Baltimore classification of viruses*. *Bacteriophages* treats lytic and lysogenic cycles, *Viral latency and persistence* the silent infections, and *Retroviruses* the viruses that write their RNA into the host's DNA. *Prions* describes infectious agents with no genome at all.
