---
id: pathology/cell-injury/apoptosis
title: "Apoptosis"
summary: "Programmed cell death through the intrinsic mitochondrial and extrinsic death-receptor pathways, carried out by caspases without inflammation, in normal development and in disease."
prerequisites: [pathology/cell-injury/cell-injury-and-death]
tags: [pathology, cell-death, apoptosis, caspases, bcl-2, p53]
aliases: [apoptosi, morte cellulare programmata]
references:
  - title: "Apoptosis: A Comprehensive Overview of Signaling Pathways, Morphological Changes, and Physiological Significance and Therapeutic Implications"
    author: "M. Mustafa, R. Ahmad, I. Q. Tantry, W. Ahmad, S. Siddiqui, M. Alam, K. Abbas, Moinuddin, M. I. Hassan, S. Habib, S. Islam"
    url: "https://doi.org/10.3390/cells13221838"
    license: "CC-BY-4.0"
    note: "Initiator and executioner caspases, BCL-2 family, apoptosome, Smac and IAPs, DISC, BID cross-talk, granzyme B, p53, ATP loss turning apoptosis into necrosis."
  - title: "Apoptosis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Apoptosis"
    license: "CC-BY-SA-4.0"
    note: "History and name, both pathways, sequence of changes in shape, DNA laddering, estimates of cells lost per day, digits of the embryo, disease."
  - title: "Anti-Inflammatory Neutrophil Functions in the Resolution of Inflammation and Tissue Repair"
    author: "W. Loh, S. Vermeren"
    url: "https://doi.org/10.3390/cells11244076"
    license: "CC-BY-4.0"
    note: "Neutrophil production of 1 to 2 x 10^11 a day, constant count, find-me and eat-me signals, flippase and scramblase, secondary necrosis, cytokines after uptake."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A building can come down in two ways. An explosion scatters rubble over the neighbours; a planned demolition cuts the beams in order, wraps the debris and carts it away. A cell that dies by **apoptosis** is of the second kind. It contains, from the start, the enzymes that can take it apart, kept in an inactive form. When the decision falls, they are switched on, the cell is cut into parcels that stay wrapped in membrane, and phagocytes remove them. The neighbours hardly notice. This page explains how the decision is made, how it is carried out, and what happens when too many or too few cells take this road.

## Definition

Apoptosis is a regulated form of cell death that depends on signalling inside the cell, is normally carried out by **caspases**, and ends with the cell broken into membrane-bound fragments, the **apoptotic bodies**. The comparison with necrosis is made under [cell injury and cell death](cell-injury-and-death.md). The name, from a Greek word for the falling of petals or leaves, was given in 1972 by Kerr, Wyllie and Currie, who recognised it by its appearance long before the machinery was known.

**Caspases** are proteases with a cysteine in their active site that cut other proteins after an aspartate. They exist as inactive **procaspases** and are of two classes here:

- **initiators**, chiefly caspases 8 and 9, which start the process;
- **executioners**, caspases 3, 6 and 7, which are activated when an initiator, or another executioner, cuts them.

Because one enzyme activates many copies of the next, a small signal grows quickly into an all-out attack. That is why the first step must be so tightly guarded.

## The intrinsic pathway: judged from within

This route answers to trouble inside the cell: broken DNA, misfolded proteins, or the absence of survival signals from its surroundings.

1. Stress shifts the balance within the **BCL-2 family** of proteins. Some members, such as BCL-2 itself, prevent death. Others, **BAX** and **BAK**, cause it. A third group, the BH3-only proteins, senses damage and tips the balance towards BAX and BAK.
2. BAX and BAK assemble into pores in the outer membrane of the mitochondria.
3. Proteins from between the two mitochondrial membranes escape into the cytosol. Among them is **cytochrome c**, which in a healthy cell carries electrons in the respiratory chain.
4. Cytochrome c binds the protein APAF-1. With the help of ATP several such units join into a wheel, the **apoptosome**.
5. The apoptosome gathers procaspase 9 and activates it, and caspase 9 activates caspases 3 and 7.

Another escaping protein, SMAC, removes a second safety catch, the inhibitor of apoptosis proteins (IAPs), which otherwise hold caspases in check.

**p53** connects DNA damage to this route. It accumulates when DNA is broken and first halts the cell cycle so that repair can take place. If the damage is too great, it raises the production of pro-apoptotic proteins.

## The extrinsic pathway: judged from outside

Here the order comes from another cell. A ligand, such as Fas ligand or tumour necrosis factor, binds a **death receptor** on the surface. For Fas, the inner part of the receptor collects the adaptor FADD and procaspase 8 into a **death-inducing signalling complex** (DISC). Procaspase 8 molecules brought close together activate one another, and caspase 8 then cuts procaspase 3.

The two routes communicate. Caspase 8 also cuts **BID**, a protein of the BCL-2 family, whose fragment moves to the mitochondria and starts the intrinsic pathway. In some cells this amplification is needed for death. Cytotoxic lymphocytes have a further way in: they inject **granzyme B**, which cuts procaspase 3 and BID directly.

![Flow diagram. On the left, the intrinsic route: damage inside the cell leads BAX and BAK to open pores in the outer mitochondrial membrane, cytochrome c enters the cytosol, the apoptosome forms with APAF-1 and ATP, and caspase 9 becomes active; BCL-2 holds the pores shut. On the right, the extrinsic route: a signal from another cell, a receptor that gathers FADD and procaspase 8, and active caspase 8. A dashed arrow labelled BID leads from caspase 8 back to the pores. Both routes activate executioner caspases 3 and 7, after which the cell shrinks and is eaten.](../../../figures/pathology/cell-injury/apoptosis-pathways.svg)

## Execution and removal

Executioner caspases cut a limited set of proteins, and each cut has a visible effect. The skeleton of the cell gives way, so it rounds up and its membrane blebs. An inhibitor of a DNA-cutting enzyme is destroyed, and the DNA is cut between nucleosomes into regular lengths, seen in the laboratory as a "ladder". Chromatin condenses into dense clumps, and the nucleus breaks up.

At the same time the cell advertises its death. In a living cell the lipid **phosphatidylserine** is kept on the inner face of the membrane. Caspases switch off the enzyme that keeps it there and switch on one that mixes the two faces. On the outside it is an "eat me" signal. Macrophages take up the remains, a process called **efferocytosis**, and respond with anti-inflammatory cytokines such as IL-10 and TGF-β.

Silence depends on speed. If the bodies are not eaten in time, their membranes fail too. This is **secondary necrosis**, and the contents then leak out.

## Worked example: why so much death is so hard to see

The bone marrow makes about 1 to $2 \times 10^{11}$ neutrophils a day, and their number in the blood stays constant. So as many must disappear as are made, and ageing neutrophils are programmed to die by apoptosis. The lower figure gives

$$
\frac{10^{11}\unit{cells/day}}{86\,400\unit{s/day}} \approx 1.2 \times 10^{6}\unit{cells/s} :
$$

over a million a second from one cell type, if nearly all go this way. An often quoted total of 50 to 70 billion apoptotic cells a day for a whole adult is smaller than this, which shows how rough such estimates are.

Why, then, does a slide of healthy tissue show so few dying cells? Suppose that a fraction $f$ of cells dies each day and that each can be recognised for a time $\tau$ before it is eaten. In a steady state the share of visible dying cells is

$$
p = f\,\tau .
$$

With $f = 1\,\%$ a day and $\tau = 2\unit{h} = \tfrac{1}{12}\unit{day}$, values assumed for illustration, $p = 0.01/12 = 0.083\,\%$, or one cell in 1200. Yet if none were replaced, about $1 - 0.99^{100} = 63\,\%$ of the tissue would be gone in 100 days.

**Checks.** The product of a rate per day and a time in days is a pure number, as it should be. If clearance fails and $\tau$ grows tenfold, ten times more dying cells are seen although the death rate is unchanged. A count of apoptotic cells is therefore not a rate of death.

## In health and in disease

Apoptosis separates the fingers of the embryo, removes lymphocytes that react against the body, and ends the life of neutrophils after *acute inflammation*. Disease can lie on either side.

- **Too little.** Cells that should die survive. Many cancers have lost p53 function or make too much BCL-2.
- **Too much.** Excess apoptosis contributes to loss of tissue, as in some forms of atrophy, and is thought to take part in the loss of neurons in neurodegenerative disease.

Infected cells often kill themselves, which deprives a virus of its factory; many viruses in turn carry genes that block the process.

## Misconceptions and limits

**"Programmed means that the date is fixed."** The programme is always available, but whether it runs depends on signals.

**"Any programmed death is apoptosis."** Necroptosis and pyroptosis are regulated too, but they break the membrane and cause inflammation.

**"Cytochrome c is a poison."** It is essential in its proper place. Its meaning changes with its location.

**"Apoptosis and necrosis exclude each other."** The same injury can cause both. The apoptosome needs ATP, so a cell that begins apoptosis and then runs out of energy may finish by necrosis.

**Limits.** The two-route scheme is a simplification. Caspases have roles that have nothing to do with death, and blocking them does not always save a cell, since damaged mitochondria can kill it in other ways.

## Place in the wiki

This page develops one half of [cell injury and cell death](cell-injury-and-death.md); *patterns of necrosis* develops the other. *Hallmarks of cancer* uses the idea that tumour cells must learn to resist apoptosis, and *oncogenes and tumour suppressor genes* returns to p53.
