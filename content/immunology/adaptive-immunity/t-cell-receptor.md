---
id: immunology/adaptive-immunity/t-cell-receptor
title: "T cell receptor and T cell activation"
summary: "The T cell receptor, which recognises peptide bound to MHC, and the co-stimulatory signals needed to activate a naive T cell."
prerequisites: [immunology/adaptive-immunity/vdj-recombination, immunology/antigen-presentation/antigen-processing-and-presentation]
tags: [immunology, t-cells, t-cell-receptor, co-stimulation, signalling]
aliases: [recettore dei linfociti T, attivazione dei linfociti T, TCR]
references:
  - title: "T-cell receptor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/T-cell_receptor"
    license: "CC-BY-SA-4.0"
    note: "Chains and domains, CDR loops, CD3 and zeta chains, ten ITAMs, affinity range, signalling from Lck to NFAT, NF-kB and AP-1."
  - title: "The Role of Molecular Flexibility in Antigen Presentation and T Cell Receptor-Mediated Signaling"
    author: "K. Natarajan, J. Jiang, N. A. May, M. G. Mage, L. F. Boyd, A. C. McShan, N. G. Sgourakis, A. Bax, D. H. Margulies"
    url: "https://doi.org/10.3389/fimmu.2018.01657"
    license: "CC-BY-4.0"
    note: "Eight-chain receptor complex, ITAMs phosphorylated by Lck, recognition of peptide and MHC together."
  - title: "The Role of the CD28 Family Receptors in T-Cell Immunomodulation"
    author: "K. Ciesielska-Figlon, K. A. Lisowska"
    url: "https://doi.org/10.3390/ijms25021274"
    license: "CC-BY-4.0"
    note: "Three signals, CD28 with CD80 and CD86, anergy, needs of memory cells, CTLA-4 and PD-1, mice without CTLA-4."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A naive T cell has a difficult job. It must notice a handful of foreign peptides among many thousands of harmless ones on the surface of another cell, and do so with a receptor that binds weakly. It must almost never be wrong, because a mistake means an attack on the body.

It manages with two precautions. The first is to measure *how long* a contact lasts rather than merely whether there is one. The second is the rule used for opening a bank vault: two different keys are needed. The antigen is one key; a sign of danger, supplied by the presenting cell, is the other.

## The receptor

The **T cell receptor**, or TCR, is made of two chains joined by a disulfide bond. In about 95 % of the T cells of human blood they are called **α and β**; the others carry γ and δ and follow partly different rules, not treated here. Each chain has a variable domain, produced by [V(D)J recombination](vdj-recombination.md), a constant domain, a segment through the membrane, and a very short tail inside the cell.

Each variable domain has three loops that touch the target. **CDR1** and **CDR2** are encoded in the V segment and lie mostly over the walls of the MHC groove. **CDR3**, formed at the random joint, lies over the middle of the peptide. The most variable part of the receptor thus faces the most variable part of the target. This division is a tendency, not a law.

The TCR reads peptide and MHC as one surface. A T cell that responds to a peptide on one HLA molecule usually ignores the same peptide on another, a fact known as **MHC restriction**. The TCR also differs from an antibody in that it is never released and does not bind free antigen.

## Partners: CD3, ζ and the co-receptor

The α and β chains have no way to signal on their own. They are assembled with three pairs of partners: **CD3** γε, CD3 δε and ζζ. The complex has eight chains. The tails of the partners contain signalling motifs called **ITAMs**: one on each of the four CD3 chains and three on each ζ chain, $4 \times 1 + 2 \times 3 = 10$ in total.

A **co-receptor** binds the MHC molecule at a site away from the peptide: **CD8** binds class I, **CD4** binds class II. It brings along the enzyme **Lck**, attached to its tail.

![Left: the contact between a T cell, above, and a dendritic cell, below. The receptor chains alpha and beta point down at a peptide in the groove of an MHC molecule; at their sides are CD3 chains and in the middle two zeta tails, with red dots for the ITAMs, inside the T cell. CD4 or CD8 touches the MHC molecule from the side: signal 1. Further right CD28 meets CD80 or CD86: signal 2. Right: chance of completing N steps against mean binding time from 0.1 to 100 seconds, for N of 1, 3 and 10; the more steps, the further right and steeper the rise.](../../../figures/immunology/adaptive-immunity/tcr-complex-and-proofreading.svg)

## Signal 1, step by step

1. The TCR binds a peptide-MHC complex, and the co-receptor brings Lck close.
2. Lck attaches phosphate groups to the ITAMs.
3. The enzyme **ZAP-70** docks on the phosphorylated ITAMs and is activated by Lck.
4. ZAP-70 phosphorylates the scaffold protein **LAT**, on which other enzymes gather.
5. Three branches follow. A rise in calcium activates the transcription factor **NFAT**; other branches activate **NF-κB** and **AP-1**.
6. Together, these factors switch on genes for activation, among them the one for the growth signal **interleukin 2**.

NFAT, NF-κB and AP-1 work best in combination. This is one place where the cell checks that all conditions are met.

## Signals 2 and 3

**Signal 2, co-stimulation.** The T cell protein **CD28** binds **CD80** or **CD86** on the presenting cell. A dendritic cell displays these in quantity only after it has detected microbes or damage, as explained in [antigen processing and presentation](../antigen-presentation/antigen-processing-and-presentation.md). Signal 2 strengthens the activating pathways and supports survival and the production of interleukin 2.

**Signal 1 without signal 2** does not merely fail to activate. It can leave the T cell in a lasting state of unresponsiveness, called **anergy**. This is useful: a T cell that recognises a harmless peptide of the body on a quiet cell is disarmed.

**Signal 3** is the mixture of *cytokines* present, which steers what kind of effector cell develops.

| Signal | Carried by | Question answered |
|---|---|---|
| 1 | TCR with peptide-MHC, plus CD4 or CD8 | Is my epitope here? |
| 2 | CD28 with CD80 or CD86 | Is there danger? |
| 3 | cytokines | What kind of response is needed? |

Once activated, T cells no longer need signal 2 to the same degree. An infected liver cell, which normally has little or no CD80 or CD86, can therefore be killed by a CD8 T cell that was activated earlier in a lymph node.

## Brakes

Activated T cells put a second receptor on their surface, **CTLA-4**. It binds CD80 and CD86 more tightly than CD28 does, so it takes them away and dampens the response. Mice without CTLA-4 die within a few weeks of birth from uncontrolled multiplication of lymphocytes. Another brake, **PD-1**, acts mainly later, in peripheral tissues. Antibodies that block these brakes are used in the treatment of some cancers. As the mechanism suggests, their typical adverse effects are inflammatory reactions against the body's own tissues.

## Worked example: a clock that rejects brief contacts

TCRs bind their targets weakly, with dissociation constants commonly of 1 to 100 μmol/L. Why does a harmless peptide, which binds only somewhat less well, not trigger the cell? One answer is **kinetic proofreading**. The signal counts only if a series of $N$ steps, such as the phosphorylations above, is finished before the complex falls apart; if it falls apart, the count starts again.

Let each step occur at rate $k_p$ and unbinding at rate $k_\text{off}$. At each stage the step wins the race with probability $k_p/(k_p + k_\text{off})$, so

$$
P = \left( \frac{k_p}{k_p + k_\text{off}} \right)^{N} .
$$

Take $k_p = 1$ s⁻¹ and $N = 3$, round values chosen for illustration. They imply a delay of about 3 s; a study of human T cells published in 2021 estimated 2.8 s and between 2 and 3 steps.

| $k_\text{off}$ (s⁻¹) | mean binding time | $P$ |
|---|---|---|
| 0.1 | 10 s | $(1/1.1)^3 = 0.75$ |
| 1 | 1 s | $(1/2)^3 = 0.125$ |
| 10 | 0.1 s | $(1/11)^3 = 0.00075$ |

Between the first and the last line the binding time falls by a factor of 100, the chance of a signal by a factor of 1000.

**Checks.** With $N = 0$ there is no proofreading and $P = 1$ for every ligand: any contact would count. If $k_\text{off}$ tends to 0, $P$ tends to 1. If $k_\text{off} \gg k_p$, $P \approx (k_p/k_\text{off})^N$, so more steps discriminate more sharply. They also cost sensitivity, since even the good ligand is lost more often: with $N = 10$ its $P$ drops from 0.75 to 0.39.

The model shows a principle and is not a complete description. The same 2021 study found that human T cells separate strong from weak ligands less sharply than had been believed. Mechanical force and the clustering of receptors are thought to matter as well.

## What follows activation

The two cells hold each other by adhesion molecules, such as LFA-1 on the T cell, and form an organised contact area, the **immunological synapse**. If the signals suffice, the T cell enlarges, makes interleukin 2 and its high-affinity receptor, and divides many times: the expansion of [clonal selection](clonal-selection.md). The daughters become helper or cytotoxic effector cells, and some become memory cells.

## Misconceptions and limits

- *"T cells recognise the microbe."* They recognise a peptide on an MHC molecule of the body, often from an internal protein of the microbe.
- *"A stronger bond is always better."* T cells with receptors that bind self too tightly are removed in the thymus, and some models hold that very long binding stops one complex from triggering many receptors in turn.
- *"CD3 is the receptor for antigen."* It transmits; α and β recognise.
- *"Self peptides are ignored."* Weak contacts with them give a faint signal that helps naive T cells to survive.
- **Limits.** How binding outside the cell first changes the tails inside is still debated. The two-signal scheme is a simplification of many stimulating and inhibiting contacts.

## Place in the wiki

This page joins the receptor made by [V(D)J recombination](vdj-recombination.md) to the display described in [antigen processing and presentation](../antigen-presentation/antigen-processing-and-presentation.md). What the activated cells do is the subject of *helper T cell subsets* and *cytotoxic T lymphocytes*; the control of self-reactive cells, of *central tolerance* and *peripheral tolerance*.
