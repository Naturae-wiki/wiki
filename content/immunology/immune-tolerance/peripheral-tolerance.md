---
id: immunology/immune-tolerance/peripheral-tolerance
title: "Peripheral tolerance"
summary: "Mechanisms such as anergy, deletion and suppression that keep self-reactive lymphocytes that escaped central tolerance in check."
prerequisites: [immunology/immune-tolerance/central-tolerance]
tags: [immunology, tolerance, anergy, immune-checkpoints, autoimmunity]
aliases: [tolleranza periferica, anergia clonale]
references:
  - title: "Peripheral tolerance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Peripheral_tolerance"
    license: "CC-BY-SA-4.0"
    note: "Ignorance, anergy, deletion, regulatory T cells, immature dendritic cells, lymph node stromal cells, immune privilege, B cells."
  - title: "The PD1:PD-L1/2 Pathway from Discovery to Clinical Implementation"
    author: "K. Bardhan, T. Anagnostou, V. A. Boussiotis"
    url: "https://doi.org/10.3389/fimmu.2016.00550"
    license: "CC-BY-4.0"
    note: "Anergy after signal one without costimulation; mice lacking CTLA-4 compared with mice lacking PD-1."
  - title: "The Role of the CD28 Family Receptors in T-Cell Immunomodulation"
    author: "K. Ciesielska-Figlon, K. A. Lisowska"
    url: "https://doi.org/10.3390/ijms25021274"
    license: "CC-BY-4.0"
    note: "CTLA-4 binds CD80 and CD86 more tightly than CD28, death of deficient mice at 2 to 3 weeks, Fas and activation-induced cell death."
  - title: "Tolerance through Education: How Tolerogenic Dendritic Cells Shape Immunity"
    author: "M. P. Domogalla, P. V. Rostan, V. K. Raker, K. Steinbrink"
    url: "https://doi.org/10.3389/fimmu.2017.01764"
    license: "CC-BY-4.0"
    note: "Dendritic cells with little costimulation induce anergy and regulatory T cells; NFAT without AP-1; signals that favour tolerance."
  - title: "Plasma Cell Differentiation Pathways in Systemic Lupus Erythematosus"
    author: "S. Malkiel, A. N. Barlev, Y. Atisha-Fregoso, J. Suurmond, B. Diamond"
    url: "https://doi.org/10.3389/fimmu.2018.00427"
    license: "CC-BY-4.0"
    note: "Self-reactive B cells: anergy, exclusion from the follicle, lack of T cell help, short life."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The thymus and the bone marrow test lymphocytes before release, and the test has gaps. In every healthy person there are T and B cells in the blood that can recognise the body's own molecules. Yet most people never develop an autoimmune disease. Something outside the thymus holds these cells back.

The guiding idea is that a lymphocyte is not allowed to act on recognition alone. It must also be told that there is danger. Recognition without danger is taken as a sign that the target belongs here, and the cell is switched off, removed or restrained. This second net is **peripheral tolerance**.

## The principle: context decides

In the [thymus](central-tolerance.md), strong binding by an immature cell means "self". A mature cell can no longer rely on its age, so it reads the circumstances.

| | Harmless self | Infection |
|---|---|---|
| Signal 1, peptide on MHC | present | present |
| Signal 2, co-stimulation by CD80 and CD86 | low | high |
| Signal 3, cytokines | calming, such as TGF-β and IL-10 | inflammatory, such as IL-12 |
| Usual result | tolerance | response |

[Dendritic cells](../antigen-presentation/antigen-processing-and-presentation.md) are the main messengers. At rest they collect material from cells that die in the ordinary course of life, and present it with little co-stimulation. When their *pattern recognition receptors* detect a microbe, they raise CD80 and CD86. The same peptide then has the opposite meaning.

## Four mechanisms for T cells

**Ignorance.** The cell never meets its antigen in a form that counts. The antigen may be locked behind a barrier, too scarce, or bound too weakly. An ignorant cell is healthy and fully able to respond. If injury or infection exposes the antigen, ignorance can end.

**Anergy.** The cell receives signal 1 without signal 2. Inside it, the calcium pathway activates the transcription factor NFAT, but its usual partner AP-1 is missing. NFAT alone switches on a different set of genes. The cell survives, makes little IL-2 and does not respond properly to a later encounter, even a well-presented one. Anergy can be reversible.

**Deletion.** Some cells die. A T cell that is stimulated again and again displays the death receptor **Fas** and its ligand, which together trigger apoptosis: **activation-induced cell death**. Others die because the stimulus lacked the signals that sustain survival.

**Suppression.** *Regulatory T cells* act on other cells: they deprive them of IL-2, take co-stimulatory molecules from dendritic cells and release calming cytokines. The other mechanisms concern the self-reactive cell itself; this one works through a third party, and has its own page.

![Top, four panels. Ignorance: a barrier separates a T cell from its antigen. Anergy: signal 1 without signal 2 leaves the cell in place but silent. Deletion: a death signal, for example through Fas, breaks the cell up. Suppression: a regulatory T cell restrains two others. Bottom left, a model: share of CD80 and CD86 left to CD28 against the amount of CTLA-4 per CD28, from 0 to 0.5; with equal affinity it falls slowly to 0.67, with CTLA-4 binding 20 times more tightly it is one half already at 0.05. Bottom right: of 100 escaped cells, 10, 1 and 0.1 stay active behind one, two and three layers; if a common cause disables all layers in 1 percent of cases, 1.1 stay active.](../../../figures/immunology/immune-tolerance/peripheral-tolerance-mechanisms.svg)

## The brakes: CTLA-4 and PD-1

Two receptors on T cells act as brakes, introduced with [T cell activation](../adaptive-immunity/t-cell-receptor.md).

- **CTLA-4** appears after activation, and regulatory T cells carry it constantly. It binds the same CD80 and CD86 as CD28, but more tightly, and so takes them away from the accelerator. It works mainly in lymph nodes, where responses begin.
- **PD-1** also appears after activation. Its ligand PD-L1 is found on many tissue cells and increases in inflammation. It dampens signals from the T cell receptor and CD28, mainly later and in the tissues.

Mice show how the two differ. Without CTLA-4 they die at about 2 to 3 weeks of age, with lymphocytes multiplying and invading most organs. Without PD-1, disease comes later, affects particular organs, does not appear in every animal and depends on the strain: arthritis and kidney inflammation in one, heart disease in another. The first brake prevents a general fire; the second limits local ones.

Antibodies that block these brakes are used in the treatment of some cancers. Their unwanted effects include inflammation of the person's own organs, which is what this page would lead one to expect.

## B cells

About 10 to 20 % of mature naive B cells in healthy people are reported to bind self. Several things hold them back.

- **Lack of help.** Activation of a B cell by proteins (*B cell activation*) usually needs a T cell specific for the same particle. If T cells are tolerant, the B cell gets signal one alone.
- **Anergy and exclusion.** B cells chronically occupied by self antigen lower their response. In mouse models they are kept out of the follicles, compete badly for survival signals and live briefly.
- **Control in the germinal centre.** Mutation can create new self-reactivity. Such cells often fail to obtain help and die.

The weak point is a shortcut round the T cell. A B cell whose antigen also stimulates a Toll-like receptor, as the body's own DNA and RNA can, receives a second signal from the innate side. This is thought to contribute to systemic lupus erythematosus.

## Worked example: brake and layers

**A brake that wins with few molecules.** Let CD28 and CTLA-4 compete for a small number of CD80 molecules. If CTLA-4 binds $r$ times more tightly, and there are $c$ molecules of it for each CD28, the share of occupied CD80 held by CD28 is

$$
f = \frac{1}{1 + r c} .
$$

Take $r = 20$, an assumed value. With no CTLA-4, $f = 1$. With one CTLA-4 for every twenty CD28, $c = 0.05$ and $f = 1/2$. With one for every two, $c = 0.5$ and $f = 1/11 = 0.09$. At equal affinity, $r = 1$, the same $c = 0.5$ would leave $f = 0.67$. The tighter binding makes a scarce molecule decisive.

**Layers.** Suppose 100 self-reactive cells have escaped, and each of three mechanisms fails to stop a cell in 10 % of cases. If the failures are independent, $100\times 0.1^3 = 0.1$ cells remain active.

Now let an event that disables all three at once, such as a severe inflammation, occur in 1 % of cases. Then

$$
100\,(0.01 + 0.99 \times 0.001) = 1.1 .
$$

A rare common cause raises the number elevenfold, although each single layer is almost as good as before. The figures are invented; the lesson is general. Several nets protect well only as long as they do not tear together, and inflammation acts on several of them: it exposes hidden antigens, raises co-stimulation and can counteract suppression.

**Limiting cases.** If $c = 0$ or $r = 0$, there is no brake and $f = 1$. If the common cause never occurs, the second formula returns to 0.1; if it always does, all 100 cells are active, whatever the quality of each layer.

## What inherited defects show

- **Fas pathway.** People with variants in the genes for Fas, its ligand or related caspases can develop **autoimmune lymphoproliferative syndrome**: lymphocytes that should have died accumulate, lymph nodes and spleen enlarge, and autoimmunity follows, often against blood cells. Many carriers of a *FAS* variant stay well.
- **CTLA-4.** People with one defective copy of *CTLA4* can have autoimmune disease in several organs. The severity varies, and some carriers are well.
- **FOXP3.** Without functioning regulatory T cells, severe autoimmunity usually begins in infancy.

Each defect concerns one mechanism, and the others do not fully make up for it.

## Misconceptions and limits

- *"Central tolerance does the work and peripheral tolerance is a backup."* Both are needed. Some antigens, such as those of food, harmless gut microbes and tissues that mature after birth, are hardly accessible to the thymus test.
- *"Anergy is death."* The cell is alive, and may recover.
- *"Tolerance is the absence of a response."* Much of it is active: cells are engaged, reprogrammed, killed or restrained.
- *"Privileged sites such as the eye are invisible to the immune system."* They are regulated differently, by barriers and calming signals. Immune cells do reach them.
- **Limits.** Much evidence comes from mice in which most T cells share one receptor. The boundaries between anergy, exhaustion and suppression are not always sharp in people. The model of competition ignores that CD28 and CTLA-4 are pairs of chains and that CTLA-4 can also remove its ligands from the other cell.

## Place in the wiki

This page completes [central tolerance](central-tolerance.md). The third party has its own page, *regulatory T cells*. What happens when the nets tear is the subject of *autoimmunity*; what happens when tissue from another person meets the same rules belongs to *allorecognition*.
