---
id: immunology/innate-immunity/cytokines
title: "Cytokines"
summary: "Small signalling proteins, including interleukins, chemokines and tumour necrosis factor, that coordinate immune cells and trigger inflammation."
prerequisites: [immunology/innate-immunity/pattern-recognition-receptors]
tags: [immunology, cytokines, interleukins, chemokines, signalling, inflammation]
aliases: [citochine, interleuchine, chemochine]
references:
  - title: "Cytokine"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cytokine"
    license: "CC-BY-SA-4.0"
    note: "Size, classes, redundancy and pleiotropy, comparison with hormones, receptor families, common gamma chain, history of the names."
  - title: "Interleukin-6 Signaling Pathway and Its Role in Kidney Disease: An Update"
    author: "H. Su, C.-T. Lei, C. Zhang"
    url: "https://doi.org/10.3389/fimmu.2017.00405"
    license: "CC-BY-4.0"
    note: "Interleukin 6, shared gp130, JAK and STAT3, membrane-bound and soluble receptor, acute-phase proteins, opposing effects."
  - title: "Toll-Like Receptors (TLRs), NOD-Like Receptors (NLRs), and RIG-I-Like Receptors (RLRs) in Innate Immunity. TLRs, NLRs, and RLRs Ligands as Immunotherapeutic Agents for Hematopoietic Diseases"
    author: "K. Wicherska-Pawłowska, T. Wróbel, J. Rybka"
    url: "https://doi.org/10.3390/ijms222413397"
    license: "CC-BY-4.0"
    note: "Release of cytokines after detection of microbes; maturation of interleukins 1 beta and 18 by caspase-1."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Immune cells are scattered through the body and mostly do not touch each other. When a macrophage finds bacteria, it has to tell the blood vessel to open, the neutrophils to come, the liver to change its output and the brain to raise the temperature. It does so with **cytokines**: small proteins, released by one cell, that change the behaviour of another cell which carries the matching receptor.

They resemble words more than commands. The same word means different things to different listeners, several words can say nearly the same thing, and the meaning depends on what else is being said.

## What defines a cytokine

Most cytokines weigh between about 5 and 25 kDa, too large and too water-soluble to pass through a cell membrane. They therefore act on receptors at the surface. They are usually not stored but made on demand, for example after a [pattern recognition receptor](pattern-recognition-receptors.md) has activated the factor NF-κB, and the production stops when the stimulus ends.

The border with hormones is blurred, but the typical cases differ.

| | Typical hormone | Typical cytokine |
|---|---|---|
| Made by | a specialised gland | many kinds of cell |
| Range | whole body, through the blood | mostly neighbours |
| Level in blood | nanomolar, changes less than about tenfold | picomolar, can rise up to a thousandfold in infection or injury |
| Presence | regular | mostly on demand |

By range, action is called **autocrine** when the producing cell itself responds, **paracrine** when neighbours do, and **endocrine** when the signal travels in the blood.

## The main groups

The names are historical and follow no single logic.

| Group | Examples | Typical role |
|---|---|---|
| **Interleukins** (IL) | IL-1, IL-2, IL-6, IL-10 | very diverse; numbered in order of discovery |
| **TNF family** | tumour necrosis factor (TNF) | inflammation, survival or death of cells |
| **Interferons** (IFN) | IFN-α, IFN-β, IFN-γ | antiviral state; activation of macrophages by IFN-γ |
| **Chemokines** | CXCL8, CCL19, CCL21 | attract cells along a gradient |
| **Growth factors of blood cells** | G-CSF, IL-7 | formation and survival of blood cells |

Two examples show the spread. **IL-2**, made by activated T cells, makes T cells divide. **IL-10** restrains macrophages and dendritic cells and so limits inflammation. Interferons have a page of their own, *interferons*.

## From receptor to gene

Cytokine receptors belong to a few families, and the family predicts the signal inside the cell.

- **Type I and II receptors** (many interleukins, interferons) have no enzyme of their own. When the cytokine draws the receptor chains together, enzymes attached to their tails, the **JAKs**, activate each other and mark the receptor. Proteins called **STATs** dock there, are marked in turn, pair up and enter the nucleus as transcription factors.
- **IL-1 receptors** share their inner part with Toll-like receptors and lead to NF-κB, as do many receptors of the **TNF** family. Some of the latter can also start programmed cell death.
- **Chemokine receptors** cross the membrane seven times and act through G proteins, which steer movement.

IL-6 shows the first route and a complication. Its own receptor chain is found on only a few cell types, such as liver cells and some white blood cells. The signal passes through a second chain, **gp130**, which almost all cells have. A soluble form of the first chain circulates; with IL-6 bound to it, it can activate cells that carry gp130 alone. Not all soluble receptors act like this: those for TNF and IL-1 capture the cytokine and *reduce* its effect.

## Four properties of the network

- **Pleiotropy:** one cytokine, several effects. IL-6 makes the liver produce acute-phase proteins, supports antibody production, and influences which helper T cells develop.
- **Redundancy:** several cytokines, similar effects. This often comes from **shared receptor chains**; gp130 serves a whole family.
- **Synergy and antagonism:** TNF and IL-1 together do more than either alone; IL-10 works against both.
- **Cascades:** one cytokine induces others, including those that end the response.

A shared chain is also a point of weakness. The receptors for IL-2, IL-4, IL-7, IL-9, IL-15 and IL-21 all use the **common γ chain**. Its gene lies on the X chromosome, and when it does not work, several signals fail at once. The result is a severe combined immunodeficiency with few T cells and natural killer cells. The breadth of the damage comes from the sharing. Without IL-2 alone T cells and natural killer cells still develop; without IL-7 signalling T cells fail, but the defect is narrower.

## The first hours of an infection

1. Macrophages detect bacteria and release TNF, IL-1, IL-6 and chemokines.
2. TNF and IL-1 make the walls of nearby vessels leaky and sticky for white blood cells.
3. Chemokines attached to the vessel wall and the tissue guide neutrophils to the site.
4. If enough reaches the blood, the three act at a distance: the brain raises the body temperature, the liver makes acute-phase proteins such as **C-reactive protein**, and the bone marrow releases more neutrophils.
5. As microbes are cleared, production falls and restraining signals prevail.

The same signals that help in a small space are dangerous in the whole body. If vessels leak everywhere, the blood pressure falls. An excessive release into the circulation is called **cytokine release syndrome** or, less precisely, cytokine storm. It is described with *systemic effects of inflammation*.

## Worked example: how far does a cytokine reach?

A molecule released by a cell wanders by diffusion until a cell with the right receptor binds it and takes it in. More consumers mean shorter journeys. Diffusion with uniform consumption gives a characteristic distance

$$
\lambda = \sqrt{\frac{D}{n k}} ,
$$

where $D$ is the diffusion coefficient, $n$ the number of consuming cells per volume and $k$ the rate of consumption per cell and concentration. Around one source the concentration falls as $e^{-r/\lambda}/r$.

In 2017 Oyler-Yaniv and colleagues measured this for IL-2 in layers of cells. When all cells could consume it, $\lambda$ was 3.5 cell diameters, about 35 μm. When only 10 % could, the formula predicts a distance greater by $\sqrt{10} = 3.2$, that is about 11 cell diameters. They found $13.5 \pm 1.6$, of the right size though somewhat larger than this simple estimate.

What does a cell 10 diameters away receive, relative to one next to the source at 1 diameter?

- All consume: $\frac{1}{10}\,e^{-9/3.5} = 0.0076$, below 1 %.
- One in ten consumes: $\frac{1}{10}\,e^{-9/13.5} = 0.051$, about 5 %, nearly seven times as much.

![Left: three ranges of action. Autocrine, the signal returns to the cell that made it; paracrine, it reaches neighbours; endocrine, it travels through the blood to distant organs. Right: concentration around one source on a logarithmic scale against distance from 1 to 30 cell diameters. With no consumers it falls slowly, with 10 percent consumers faster, and when all cells consume it falls below one thousandth within about 16 cell diameters.](../../../figures/immunology/innate-immunity/cytokine-range.svg)

**Checks.** If $n$ tends to 0, $\lambda$ becomes infinite and only the factor $1/r$ remains: without consumers the signal spreads until it leaks into the blood. The volume reached grows as $\lambda^3$, so the measured change of $\lambda$ by a factor of 3.9 corresponds to a volume about 57 times larger. A tissue can thus change the reach of a signal without changing its production, simply by changing the number of cells that take it up.

## Misconceptions and limits

- *"Interleukins act only between leukocytes."* The name suggests so, but many are made by, or act on, epithelium, vessels, liver and brain.
- *"Each cytokine is either inflammatory or anti-inflammatory."* The labels describe a usual tendency. IL-6 does both.
- *"A high level in the blood shows what happens in the tissue."* Most action is local, and levels change within hours. Laboratory methods differ, so values must be compared with the range of the laboratory concerned.
- *"Blocking a cytokine blocks only the disease."* The same molecules defend against infection, so drugs that block them can increase the risk of infections.
- **Limits.** The diffusion model assumes even consumption and no binding to the tissue between the cells. Chemokines in particular bind to it, and this shapes their gradients.

## Place in the wiki

This page describes the language that connects [detection of microbes](pattern-recognition-receptors.md) with the response of the [innate immune system](innate-immune-system.md). *Interferons*, *acute inflammation* and *systemic effects of inflammation* develop particular parts of it. On the adaptive side cytokines provide the third signal in *T cell receptor and T cell activation* and direct the *helper T cell subsets*.
