---
id: immunology/innate-immunity/pattern-recognition-receptors
title: "Pattern recognition receptors"
summary: "Receptors such as Toll-like receptors that detect conserved microbial molecules and signs of tissue damage and trigger innate responses."
prerequisites: [immunology/innate-immunity/innate-immune-system, microbiology/bacteria/bacterial-cell-wall]
tags: [immunology, innate-immunity, toll-like-receptors, inflammasome, pamp, damp]
aliases: [recettori per il riconoscimento di pattern, recettori Toll-like, PRR]
references:
  - title: "Toll-Like Receptors (TLRs), NOD-Like Receptors (NLRs), and RIG-I-Like Receptors (RLRs) in Innate Immunity. TLRs, NLRs, and RLRs Ligands as Immunotherapeutic Agents for Hematopoietic Diseases"
    author: "K. Wicherska-Pawłowska, T. Wróbel, J. Rybka"
    url: "https://doi.org/10.3390/ijms222413397"
    license: "CC-BY-4.0"
    note: "Families, positions, ligands, MyD88 and TRIF pathways, NOD1 and NOD2, inflammasome, RIG-I and MDA5, DAMPs, brakes, evasion."
  - title: "Pattern Recognition Receptors and Autophagy"
    author: "J. E. Oh, H. K. Lee"
    url: "https://doi.org/10.3389/fimmu.2014.00300"
    license: "CC-BY-3.0"
    note: "Position of the Toll-like receptors; cGAS, cGAMP and STING as sensors of DNA in the cytosol."
  - title: "Innate Immunity Crosstalk with Helicobacter pylori: Pattern Recognition Receptors and Cellular Responses"
    author: "Y. Y. Cheok, G. M. Y. Tan, C. Y. Q. Lee, S. Abdullah, C. Y. Looi, W. F. Wong"
    url: "https://doi.org/10.3390/ijms23147561"
    license: "CC-BY-4.0"
    note: "C-type lectin receptors and microbial sugars, Toll-like receptor 5 on epithelium, inflammasome in one bacterial infection."
  - title: "The NLRP3 Inflammasome: An Overview of Mechanisms of Activation and Regulation"
    author: "N. Kelley, D. Jeltema, Y. Duan, Y. He"
    url: "https://doi.org/10.3390/ijms20133328"
    license: "CC-BY-4.0"
    note: "Two-signal model (priming, activation), ASC and caspase-1, triggers such as urate crystals and ATP, gasdermin D and pyroptosis, periodic syndromes, monocytes as an exception."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A smoke detector knows nothing about fires. It responds to one thing that fires produce and that a normal kitchen mostly does not. The [innate immune system](innate-immune-system.md) detects microbes in the same way. Its cells carry a small set of inherited sensors, the **pattern recognition receptors** (PRRs), each tuned to a kind of molecule that means trouble.

Two kinds of molecule set them off:

- **PAMPs**, pathogen-associated molecular patterns: parts of microbes, such as pieces of the bacterial wall.
- **DAMPs**, damage-associated molecular patterns: the body's own molecules in the wrong place, such as ATP outside cells, or in an abnormal form, such as crystals of urate.

## What makes a good target

A useful pattern has three properties. It is **shared** by many microbes, so a few receptors suffice. It is **important** to the microbe, which therefore cannot easily change it. And it is **absent from healthy tissue**, or at least from the place where the sensor sits.

The [bacterial cell wall](../../microbiology/bacteria/bacterial-cell-wall.md) meets all three. Peptidoglycan occurs in almost all bacteria and in no human cell. Lipopolysaccharide holds together the outer membrane of Gram-negative bacteria. Flagellin is the building block of the flagellum by which many bacteria swim.

Nucleic acids are harder, because our own cells are full of them. The sensors use chemical details and, above all, **position**. DNA belongs in the nucleus and mitochondria, so DNA in the cytosol is suspicious.

## The main families

| Family | Position | Typical targets |
|---|---|---|
| **Toll-like receptors** (TLRs) | surface or endosome membrane | lipopeptides, lipopolysaccharide, flagellin, microbial RNA and DNA |
| **C-type lectin receptors** | mostly surface | sugars of fungi and other microbes |
| **NOD-like receptors** (NLRs) | cytosol | pieces of peptidoglycan; signs of damage |
| **RIG-I-like receptors** (RLRs) | cytosol | viral RNA |
| **cGAS**, **AIM2** | mainly cytosol | DNA in the wrong place |

![A cell with its sensors. In the surface membrane: TLR2 with TLR1 or TLR6 for lipoproteins, TLR4 with MD-2 for lipopolysaccharide, TLR5 for flagellin, C-type lectins for microbial sugars. In the endosome: TLR3 for double-stranded RNA, TLR7 and TLR8 for single-stranded RNA, TLR9 for CpG DNA. In the cytosol: NOD1 and NOD2 for peptidoglycan pieces, NLRP3 for crystals and ATP, RIG-I and MDA5 for viral RNA, cGAS for DNA. Letters show the main outputs: A, NF-kappa-B and inflammatory cytokines; B, caspase-1 and active interleukins 1 beta and 18; C, IRF factors and type I interferons.](../../../figures/immunology/innate-immunity/pattern-recognition-receptor-map.svg)

**Toll-like receptors.** Humans have ten. The part that detects is shaped like a horseshoe; the part inside the cell, called TIR, passes the signal on. TLR1, 2, 4, 5 and 6 sit at the cell surface and meet the outer parts of bacteria. TLR3, 7, 8 and 9 sit in **endosomes** and meet nucleic acids that are released when an ingested microbe is digested. TLR9 responds to DNA in which the sequence CG lacks a methyl group, common in bacteria and rare in vertebrates. The name comes from *Toll*, a gene of the fruit fly, in which a related receptor takes part in the defence against fungi.

**RIG-I and MDA5.** They look at RNA in the cytosol of almost any cell. RIG-I prefers short double strands with three phosphates at the end, a mark that the cell removes or covers on its own RNA. MDA5 prefers long double strands, which form when many viruses copy themselves.

**NOD1 and NOD2** detect two different fragments of peptidoglycan that reach the cytosol. NOD2 recognises **muramyl dipeptide**, found in nearly all bacteria; the target of NOD1 is found mainly in Gram-negative ones.

## From detection to response

Take a macrophage that meets Gram-negative bacteria.

1. Lipopolysaccharide binds **MD-2**, the partner protein of TLR4, and two such receptors come together.
2. Their inner parts attract the adaptor **MyD88**, which gathers a chain of enzymes.
3. The last enzyme marks an inhibitor for destruction. The inhibitor had been holding the transcription factor **NF-κB** in the cytosol; NF-κB now enters the nucleus.
4. Genes for inflammatory signals are switched on, among them tumour necrosis factor and interleukin 6.
5. TLR4 is also taken into endosomes, where a second adaptor, **TRIF**, activates the factor **IRF3** and thus the genes for type I *interferons*.

All TLRs except TLR3 use MyD88. TLR3 uses TRIF, and TLR4 uses both. RIG-I and MDA5 signal through a protein on mitochondria, **MAVS**, and cGAS makes a small messenger molecule that activates **STING**. All three lead mainly to interferons. Bacteria outside cells thus tend to cause inflammation, and nucleic acids of viruses an antiviral state, though the two overlap.

In dendritic cells the same signals trigger maturation. In this way the innate system decides when the adaptive system may act.

## The inflammasome: a trigger with a safety catch

Some very potent signals are kept ready but inactive. Interleukin 1β is made as a longer precursor that must be cut. The cut is made by **caspase-1**, which becomes active only on a large protein assembly, the **inflammasome**. The best-known one contains the NLR called **NLRP3**, the adaptor ASC and caspase-1.

In macrophages it usually takes two steps; human monocytes can manage with the first alone. A first signal, for example through a TLR, makes the cell produce the precursor and more NLRP3. A second, such as extracellular ATP or crystals of urate or cholesterol, makes the assembly form. Caspase-1 then releases active interleukins 1β and 18, and can cause **pyroptosis**, a form of cell death in which pores open in the membrane, the cell bursts and its contents alarm the neighbours. The second trigger need not be microbial. This explains how urate crystals inflame a joint without any infection.

## Worked example: why two steps?

Consider a tissue with $10^6$ macrophages. Suppose, purely for illustration, that on a normal day each of two sensors gives a false signal in a given cell with probability 0.01, independently, and that during an infection each responds correctly with probability 0.9.

| Rule | False alarms per day | Correct response |
|---|---|---|
| one sensor is enough | $10^6 \times 0.01 = 10\,000$ cells | 0.90 |
| both are required | $10^6 \times 0.01^2 = 100$ cells | $0.9^2 = 0.81$ |

The second rule removes 99 % of the false alarms and loses only a tenth of the true ones. With many macrophages present, the loss hardly matters: the probability that ten infected cells *all* fail is $(1-0.81)^{10} \approx 6\times10^{-8}$.

**Checks.** If the sensors never erred, both rules would give no false alarms and the second step would be useless. If they always erred together, the second would remove nothing: the benefit depends on independence. That fits a design in which the two signals differ in kind, one microbial and one about the state of the cell.

## Brakes, evasion and faults

A sensor of this power needs brakes. Cells that have been stimulated make proteins that interrupt the pathways, and become less responsive for a time.

Microbes evade detection as well. Some Gram-negative bacteria alter their lipopolysaccharide so that TLR4 responds weakly. *Helicobacter pylori* has a flagellin that seems to escape TLR5 to a large extent, although reports differ. Hepatitis C virus makes a protease that cuts the adaptor TRIF.

Both too little and too much detection cause disease. Rare inherited defects in these pathways make people prone to particular infections. Excess activation contributes to *sepsis*, in which lipopolysaccharide is one of several triggers, and overactive variants of NLRP3 cause inherited fevers with inflammation.

## Misconceptions and limits

- *"PRRs distinguish harmful from harmless microbes."* They detect molecules, and harmless bacteria carry them too. Location, dose and signs of damage help to decide.
- *"Only immune cells have them."* Epithelium, endothelium and fibroblasts carry many, and almost every cell can sense viral RNA.
- *"Toll-like receptors engulf microbes."* They give the alarm. Ingestion depends on other receptors, described in *phagocytosis*.
- *"Each microbe has its receptor."* A single bacterium sets off several at once.
- **Limits.** Many sensors were characterised with purified molecules in cultured mouse cells. Ligands and responses differ between species, and for some receptors, including human TLR10, the ligand is still uncertain. Some effects credited to the body's own molecules were probably due to traces of lipopolysaccharide in the preparations.

## Place in the wiki

This page explains the first step, detection, of the response outlined in the [innate immune system](innate-immune-system.md). Its immediate products are treated in *cytokines* and *interferons*, its consequences in the tissue in *acute inflammation*, and its effect on dendritic cells in *antigen processing and presentation*.
