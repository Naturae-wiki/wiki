---
id: immunology/adaptive-immunity/vdj-recombination
title: "V(D)J recombination"
summary: "The gene rearrangement in developing lymphocytes that assembles receptor genes from segments and creates a vast receptor repertoire."
prerequisites: [immunology/adaptive-immunity/clonal-selection]
tags: [immunology, vdj-recombination, repertoire, lymphocyte-development, genetics]
aliases: [ricombinazione V(D)J, riarrangiamento genico delle immunoglobuline e del TCR, ricombinazione somatica]
references:
  - title: "The ESC: The Dangerous By-Product of V(D)J Recombination"
    author: "A. L. Smith, J. N. F. Scott, J. Boyes"
    url: "https://doi.org/10.3389/fimmu.2019.01572"
    license: "CC-BY-4.0"
    note: "RAG1 and RAG2, signal sequences, 12/23 rule, hairpins, end joining, excised circles and their persistence, misplaced cuts and leukaemia."
  - title: "V(D)J recombination"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/V(D)J_recombination"
    license: "CC-BY-SA-4.0"
    note: "Number of heavy chain segments, order of rearrangements, Artemis, P and N nucleotides, TdT, ligase IV, Tonegawa."
  - title: "Estimating the Diversity, Completeness, and Cross-Reactivity of the T Cell Repertoire"
    author: "V. I. Zarnitsyna, B. D. Evavold, L. N. Schoettle, J. N. Blattman, R. Antia"
    url: "https://doi.org/10.3389/fimmu.2013.00485"
    license: "CC-BY-3.0"
    note: "Potential and realised T cell repertoire, CDR3 at the junction, two alpha chains, shared (public) receptors."
  - title: "A New Take on V(D)J Recombination: Transcription Driven Nuclear and Chromatin Reorganization in Rag-Mediated Cleavage"
    author: "J. Chaumeil, J. A. Skok"
    url: "https://doi.org/10.3389/fimmu.2013.00423"
    license: "CC-BY-3.0"
    note: "Seven receptor loci, accessibility model, looping that brings segments together, allelic exclusion."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
[Clonal selection](clonal-selection.md) needs an enormous stock of lymphocytes, each with a different receptor, made before any microbe arrives. A gene is a recipe for a protein, and the human genome holds only about 20,000 of them. How can it encode millions of receptors?

It does not store the receptors. It stores a box of parts. While a lymphocyte matures, it picks a few parts at random, cuts them out of its own DNA and glues them together, carelessly, so that each joint is unique. The result is a new gene that no parent had. This process is **V(D)J recombination**. Susumu Tonegawa received the Nobel Prize in 1987 for discovering how antibody genes gain their diversity.

## The parts

Each receptor chain has a **variable** region, which touches the antigen, and a **constant** region. The DNA for the variable region is split into segments of three kinds: **V** (variable), **D** (diversity) and **J** (joining).

| Chain | Segments joined | Partner chain |
|---|---|---|
| Antibody heavy chain | V, D, J | light chain |
| Antibody light chain (κ or λ) | V, J | heavy chain |
| T cell receptor β | V, D, J | α |
| T cell receptor α | V, J | β |

The γ and δ chains of the second kind of T cell receptor are assembled in the same way, γ without and δ with D segments. That makes seven sets of segments, or **loci**, in all. The brackets in the name V(D)J record that D is not always present.

The human heavy chain locus, on chromosome 14, has about 44 usable V, 27 D and 6 J segments. The numbers vary somewhat between people.

## The mechanism, step by step

1. **Opening the locus.** The enzyme can reach only DNA that is loosely packed and being transcribed. The cell opens each locus at the right stage, so B cells complete antibody genes and T cells complete T cell receptor genes, although both use the same enzyme.
2. **Recognition.** Beside every segment lies a **recombination signal sequence**: seven conserved base pairs, a spacer of about 12 or 23, and nine more conserved base pairs. The enzyme **RAG**, made of the proteins RAG1 and RAG2, binds one signal of each spacer length and holds the two together. This is the **12/23 rule**. In the heavy chain locus the V and J segments carry one length and the D segments the other, so V hardly ever joins directly to J and skips D.
3. **Cutting.** RAG nicks one strand exactly between segment and signal. The free end then attacks the opposite strand. The result is a closed **hairpin** at the end of each segment and a clean, blunt end on each signal.
4. **Processing.** The enzyme Artemis opens the hairpins, usually off centre, which leaves a few extra letters (**P nucleotides**). Letters may be nibbled away. Then **TdT** adds random letters without a template (**N nucleotides**).
5. **Joining.** The general repair machinery for broken DNA, called **non-homologous end joining**, seals the segments. The two signal ends are joined precisely to each other. The DNA between them usually leaves the chromosome as a small circle; in some cases, mainly at the κ locus, it is turned round and stays.

![Three rows show a heavy chain locus with few segments. Row 1 is the inherited order V1 V2 V3, D1 D2 D3, J1 J2, C. In row 2 D2 has been joined to J1 and a circle with D3 is lost. In row 3 V2 has been joined to D2 and J1, and a circle with V3 and D1 is lost. Below, a close-up of the two joints: end of V2, P and N letters, D2, P and N letters, start of J1; the bracket over the joints marks CDR3, the loop that varies most.](../../../figures/immunology/adaptive-immunity/vdj-recombination-steps.svg)

The circles do not replicate, so they are diluted as the cells divide. Their presence in blood cells marks lymphocytes that have recently been made. Laboratories measure them under the names **TREC**, for T cells, and **KREC**, for B cells.

## Where the diversity comes from

Four sources multiply each other.

- **Choice of segments** within one locus.
- **Imprecise joints**, with lost, P and N letters. The joint encodes the loop called **CDR3**, which lies at the centre of the binding site.
- **Pairing** of two independently made chains.
- In B cells only, later *somatic hypermutation*, described in *affinity maturation and class switching*. It is a different process and happens after contact with antigen.

The second source is by far the largest, as the example shows.

## Worked example: counting a heavy chain

Choosing one segment of each kind gives

$$
44 \times 27 \times 6 = 7128
$$

combinations. Suppose now that exactly 3 random letters are added at each of the two joints. Six positions with four possible letters give $4^6 = 4096$ versions of every combination, and the product is $7128 \times 4096 \approx 2.9\times10^7$. Six letters have done nearly as much as the whole box of parts. With 6 at each joint the factor is $4^{12} \approx 1.7\times10^7$, which dwarfs it. Real joints vary in length as well, which raises the number further, while different DNA sequences that encode the same protein lower it.

**The price of carelessness.** The genetic code is read in groups of three. If the number of letters at the joints is random, only about 1 rearrangement in 3 keeps the reading frame of J, and the others give no working chain. A cell has two copies of the locus and so two attempts. If it uses the second only when the first has failed,

$$
P(\text{success}) = 1 - \left(\tfrac{2}{3}\right)^2 = \tfrac{5}{9} \approx 0.56 .
$$

**Checks.** Of the successful cells, the fraction that needed only one attempt is $\frac{1/3}{5/9} = \frac{3}{5}$; the remaining 2/5 carry one useless and one useful rearrangement. If both copies rearranged regardless, a cell would have two working heavy chains with probability $1/9$. The estimate ignores stop codons and defective V segments, so the true success rate is lower. With one attempt the formula gives 1/3, and with very many it tends to 1, as it should.

## Order, checkpoints and one receptor per cell

The cell does not assemble everything at once. In B cells the heavy chain comes first, D to J, then V to DJ, and the light chain later. In T cells β comes before α. After the first chain the cell tests whether it works, multiplies if it does, and then builds the partner. One successful β chain is thus tried with many different α chains. A cell that fails dies.

A successful chain also stops rearrangement of the second copy of the gene. This **allelic exclusion** gives most lymphocytes receptors of a single specificity, the condition on which clonal selection rests. It is strict for heavy and β chains and loose for α: by some estimates up to 30 % of T cells contain two different α chains.

RAG can also be switched on again. A developing B cell whose receptor binds the body's own molecules may replace its light chain, a rescue called **receptor editing**, treated under *central tolerance*.

## Possible and actual repertoire

For the T cell receptor the number of possible sequences was long put at about $10^{15}$, and newer estimates exceed $10^{20}$. A person has far fewer: at least $2.5\times10^7$ different receptors, by a method that gives only a lower limit. Every body therefore holds a tiny sample. The sampling is also uneven. Sequences with few added letters arise so often that unrelated people share them; these are called **public** receptors.

## When it goes wrong

Cutting one's own chromosomes is dangerous. RAG is therefore made only in developing lymphocytes, and RAG2 is destroyed when the cell prepares to divide. Even so, RAG sometimes cuts at sequences that merely resemble its signals, and wrongly joined breaks are found in some leukaemias and lymphomas.

The opposite failure is too little recombination. When inherited variants abolish RAG or Artemis, neither B nor T cells can complete a receptor, which causes a form of **severe combined immunodeficiency**. Variants that leave part of the RAG activity can cause infections together with autoimmunity. The conditions are described in *primary immunodeficiencies*.

## Misconceptions and limits

- *"The antigen causes the right rearrangement."* Rearrangement happens in the bone marrow and thymus, without foreign antigen. The antigen only selects.
- *"All body cells rearrange these genes."* Only lymphocytes do. A skin cell and a sperm cell keep the inherited order, so the new genes are not passed to children.
- *"It is the same as class switching or hypermutation."* Those act later, in mature B cells, with another enzyme.
- *"All combinations are equally likely."* Some segments are used far more often than others. The count of combinations is a number of possibilities, not of equal chances.
- **Limits.** Published repertoire sizes differ by many powers of ten, because they rest on models and small blood samples. Trust the ratio, possible far above actual, more than any single number.

## Place in the wiki

This page supplies the random variety that [clonal selection](clonal-selection.md) requires. The finished products are described in *T cell receptor and T cell activation*, *B cell activation* and *antibodies*; the removal of dangerous ones in *central tolerance*.
