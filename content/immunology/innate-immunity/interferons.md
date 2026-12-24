---
id: immunology/innate-immunity/interferons
title: "Interferons"
summary: "Cytokines released by virus-infected cells that put neighbouring cells into an antiviral state and activate other immune cells."
prerequisites: [immunology/innate-immunity/cytokines, microbiology/viruses/virus-structure-and-replication]
tags: [immunology, innate-immunity, interferons, cytokines, viruses, antiviral-state]
aliases: [interferoni, interferone, IFN]
references:
  - title: "Interferon"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Interferon"
    license: "CC-BY-SA-4.0"
    note: "Types, producing cells and receptors, STAT signalling, PKR and RNase L, effects on MHC and immune cells, side effects, history."
  - title: "Chasing Virus Replication and Infection: PAMP-PRR Interaction Drives Type I Interferon Production, Which in Turn Activates ISG Expression and ISGylation"
    author: "I. Muhammad, K. Contes, M. T. Bility, Q. Tang"
    url: "https://doi.org/10.3390/v17040528"
    license: "CC-BY-4.0"
    note: "Sensors, IRF3 and IRF7, JAK1 and TYK2, more than 300 induced genes, effectors, brakes, viral countermeasures."
  - title: "The Key Roles of Interferon Lambda in Human Molecular Defense against Respiratory Viral Infections"
    author: "A. Lozhkov, S. Klotchenko, E. Ramsay, H. Moshkoff, D. Moshkoff, A. Vasin, M. Salvato"
    url: "https://doi.org/10.3390/pathogens9120989"
    license: "CC-BY-4.0"
    note: "Number of genes, distribution of the receptors for types I and III, sources and role at mucosae, side effects of type I."
  - title: "Unlocking life-threatening COVID-19 through two types of inborn errors of type I IFNs"
    author: "J.-L. Casanova, M. S. Anderson"
    url: "https://doi.org/10.1172/JCI166283"
    license: "CC-BY-4.0"
    note: "People without working type I interferon, autoantibodies against interferons, share of critical COVID-19 pneumonia."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A cell that a virus has entered is often lost. It can still be useful: it can warn the others. Within hours it releases proteins that tell the cells around it to prepare, so that the next generation of virus finds doors harder to open and workshops ready to shut. These proteins are the **interferons**, so named because they *interfere* with the multiplication of viruses.

The picture to keep in mind is a firebreak. Nobody puts out the tree that is already burning; the trees around it are made hard to light. The outcome depends on a race between the fire and the people who clear the ground.

## Three types

Interferons are [cytokines](cytokines.md). They are sorted by the receptor they use.

| | Type I | Type II | Type III |
|---|---|---|---|
| Members in humans | IFN-α (13 genes), IFN-β, and others | IFN-γ | IFN-λ |
| Main sources | nearly all nucleated cells; for IFN-α above all **plasmacytoid dendritic cells** | T cells and natural killer cells | epithelium, dendritic cells and others |
| Receptor | IFNAR, on almost all cells | IFNGR, on most cells | IFNLR1 with IL10R2, mainly on epithelium |
| Main job | antiviral state everywhere | activation of macrophages and of antigen display | antiviral state at mucosal surfaces |

The summary at the top of this page describes types I and III. **IFN-γ** shares the name but differs in role: it is made mainly by lymphocytes, not by the infected tissue cell, and is chiefly a signal between immune cells.

## Raising the alarm

1. **Detection.** The infected cell notices nucleic acid that is of the wrong kind or in the wrong place. The [sensors](pattern-recognition-receptors.md) are RIG-I and MDA5 for RNA in the cytosol, cGAS for DNA there, and some Toll-like receptors in endosomes.
2. **Relay.** Each works through its own adaptor. The paths converge on the transcription factors **IRF3**, **IRF7** and NF-κB, which enter the nucleus.
3. **Release.** The genes for type I and type III interferons are read, and the proteins leave the cell.

The infected cell also hears its own message (autocrine action), but the main benefit lies with the neighbours (paracrine action).

## The antiviral state

In a neighbour the signal takes the route from receptor to gene described for [cytokines](cytokines.md).

1. IFN-α or IFN-β binds IFNAR and holds its two chains together.
2. The kinases **JAK1** and **TYK2**, attached to the chains, add phosphate groups to **STAT1** and **STAT2**.
3. These two join with a third protein, **IRF9**. The complex enters the nucleus and binds a short DNA sequence in front of its target genes.
4. More than 300 **interferon-stimulated genes** become more active.

IFN-λ has a different receptor but uses the same complex. IFN-γ mainly makes pairs of STAT1, which bind another sequence and so favour other genes.

The products attack several stages of the [viral cycle](../../microbiology/viruses/virus-structure-and-replication.md):

- **Entry:** IFITM proteins hinder the fusion of virus and cell membranes.
- **Early steps:** MX proteins trap components of some viruses.
- **Synthesis:** **PKR** stops the start of protein synthesis by adding phosphate to the factor eIF2. **OAS** makes a small messenger that switches on **RNase L**, which cuts RNA, both viral and cellular.
- **Release:** tetherin holds budding particles at the surface.

There is an elegant safety catch. PKR and OAS are present in larger amounts after the warning, but need **double-stranded RNA**, a common by-product of viral multiplication, to work. The neighbour is armed and lives on nearly normally. It shuts down only if the virus arrives, and may die as a result, which also stops the virus.

![Left, an infected cell: viral RNA or DNA is found by sensors such as RIG-I, MDA5, cGAS and Toll-like receptors; IRF3, IRF7 and NF-κB enter the nucleus; interferon genes are switched on and IFN-β is released. Right, a neighbour: IFN-β binds the receptor IFNAR; JAK1 and TYK2 activate the STATs; STAT1, STAT2 and IRF9 enter the nucleus and switch on hundreds of genes, such as PKR, which stops protein synthesis, OAS with RNase L, which cut RNA, MX proteins, which trap parts of some viruses, and IFITM proteins, which hinder entry. PKR and OAS wait until viral double-stranded RNA appears in this cell.](../../../figures/immunology/innate-immunity/interferon-pathway.svg)

## Calling the immune cells

- All types raise the display of [MHC class I molecules](../antigen-presentation/mhc-molecules.md), so that cytotoxic T cells can see infected cells better.
- Type I interferons activate [natural killer cells](natural-killer-cells.md).
- **IFN-γ** also raises MHC class II and makes macrophages better at killing what they have swallowed (see *phagocytosis*). [T helper 1 cells](../adaptive-immunity/helper-t-cell-subsets.md) are an important source.

## Worked example: the value of a head start

Consider a sheet of cells packed like honeycomb. One cell is infected at time 0. Suppose that the virus needs $T = 8\unit{h}$ to pass from one ring of cells to the next, so ring $k$ is infected at time $kT$. Suppose also that at time $a$ all cells within reach of the interferon become fully protected. The numbers are chosen for illustration.

Ring $k$ contains $6k$ cells. Up to ring $k$ there are

$$
N(k) = 1 + 6\,(1 + 2 + \dots + k) = 1 + 3k(k+1)
$$

cells. The last ring infected is the largest $k$ with $kT < a$.

- **Protection at 12 h.** Ring 1 falls at 8 h, ring 2 would fall at 16 h. So $k = 1$ and $N = 7$.
- **Protection at 36 h.** Ring 4 falls at 32 h, ring 5 would fall at 40 h. So $k = 4$ and $N = 1 + 3 \times 4 \times 5 = 61$.

A delay three times as long costs almost nine times as many cells, because the area grows roughly as the square of time. This is why many viruses gain much by merely *delaying* the alarm.

![Two sheets of 91 hexagonal cells with the first infected cell in the centre. Left, protection begins at 12 hours: 7 cells are infected, marked by crosses, and the other 84, marked by rings, are protected in time. Right, protection begins at 36 hours: 61 cells are infected and only the outer ring of 30 is protected.](../../../figures/immunology/innate-immunity/interferon-race.svg)

**Checks.** If $a$ is shorter than 8 h, only the first cell is lost. If the signal never comes, $N$ grows without limit in the model. The signal must also reach further than the virus: in the second case at least to ring 5. Real protection is neither complete nor simultaneous, and viruses can also travel by blood.

## Viruses answer back

Many viruses carry proteins against this system. The NS1 protein of **influenza A virus** [disturbs detection by RIG-I](https://doi.org/10.1016/j.chom.2009.04.006). A protease of **hepatitis C virus** cuts MAVS, the adaptor behind RIG-I and MDA5. **Zika virus** has a protein that leads to the destruction of human STAT2, so that the cell no longer hears the message.

People in whom the system fails show what it is worth. [Casanova and Anderson](https://doi.org/10.1172/JCI166283) reviewed studies of critical COVID-19 pneumonia in unvaccinated people. In about 15 to 20 % of cases they attribute it to inherited defects of type I interferon or to antibodies of the person's own that neutralise these interferons. Such antibodies become more common with age. Yet people born without a working IFNAR resist many common viruses, while a few, such as influenza virus, herpes simplex virus in the brain, or live yellow fever vaccine, can be very dangerous to them. Other defences evidently cover much of the ground.

## Misconceptions and limits

- *"Interferon kills viruses."* It does not touch the particle. It changes cells.
- *"More is better."* Interferons cause fever, muscle pain and tiredness, much of what is felt as "flu". Lasting excess is harmful: in rare inherited **interferonopathies** it goes with inflammation, often of the brain. Cells have brakes, among them the proteins SOCS and USP18.
- *"They act only against viruses."* IFN-γ is important against bacteria that live inside macrophages. The effect of type I interferons in bacterial infection varies, and in tuberculosis they may do harm.
- *"They are a general antiviral medicine."* Manufactured interferons have been used in chronic viral hepatitis, and IFN-β in multiple sclerosis, which is not a viral infection being cleared. Side effects limit their use.
- **Limits.** Much of the detail comes from cultured cells and mice, and the set of genes switched on differs between cell types.

## Place in the wiki

In 1957 Alick Isaacs and Jean Lindenmann, in London, described a substance from cells treated with inactivated influenza virus that protected fresh cells, and named it interferon. In Japan, Yasuichi Nagano and Yasuhiko Kojima had reported a "viral inhibitory factor" in 1954. This page applies [cytokines](cytokines.md) to viral infection. It links [pattern recognition](pattern-recognition-receptors.md), which starts the alarm, with [natural killer cells](natural-killer-cells.md) and [cytotoxic T lymphocytes](../adaptive-immunity/cytotoxic-t-lymphocytes.md), which remove the cells already lost.
