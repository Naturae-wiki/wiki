---
id: immunology/transplant-immunology/histocompatibility-matching
title: "Histocompatibility matching"
summary: "HLA typing and crossmatching, which compare donor and recipient to estimate the risk of an immune response against a graft."
prerequisites: [immunology/transplant-immunology/allorecognition]
tags: [immunology, transplantation, hla, crossmatch, sensitisation, typing]
aliases: [compatibilità HLA, tipizzazione HLA, prova crociata (crossmatch)]
references:
  - title: "Does HLA matching matter in the modern era of renal transplantation?"
    author: "J. J. Kim, S. V. Fuggle, S. D. Marks"
    url: "https://doi.org/10.1007/s00467-019-04393-6"
    license: "CC-BY-4.0"
    note: "Registry results by number of mismatches in recipients under 18, living and deceased donors, crossmatch history, typing methods, eplets."
  - title: "Pathophysiology of Rejection in Kidney Transplantation"
    author: "C. L. Tamargo, S. Kant"
    url: "https://doi.org/10.3390/jcm12124130"
    license: "CC-BY-4.0"
    note: "Donor-specific antibodies, risk by detection method, MFI is semi-quantitative with laboratory cut-offs, new antibodies after transplantation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Before an organ or blood-forming cells pass from one person to another, two questions are asked. How *different* are the tissues? And is the recipient *already armed* against this donor? The first asks about a reaction that may develop. The second asks about one that could start as soon as blood flows through the graft.

**Histocompatibility matching** is the set of laboratory comparisons that answer them. HLA typing deals with the first question, antibody tests and the crossmatch with the second. Neither gives a simple yes or no. They estimate a risk, which is weighed against the risk of waiting.

## HLA typing: how different?

The [MHC molecules](../antigen-presentation/mhc-molecules.md), called HLA in humans, are the main target of [allorecognition](allorecognition.md). Typing finds out which versions a person has. It can be done at different sharpness:

- **Low resolution** names a family of similar molecules, such as HLA-A2. The older method gave this level: antibodies known to bind A2 were added to the person's lymphocytes with complement, and cells that died carried A2.
- **High resolution** names the protein in the region that holds the peptide, for example HLA-A\*02:01. The digits before the colon give the group, those after it the particular protein. This level comes from reading the DNA, today largely by next-generation sequencing.

The difference matters. HLA-A\*02:01 and HLA-A\*02:05 are both "A2", but they are different proteins, and T cells may tell them apart.

**Which genes are compared depends on the transplant.** For kidneys the traditional count uses three genes, HLA-A, HLA-B and HLA-DR (that is, DRB1). With two copies of each, it runs from 0 to 6 mismatches. For blood-forming stem cells, where the graft can attack the whole body, the comparison is stricter. It is made at high resolution over at least A, B, C and DRB1, written as 8 out of 8, and often DQB1 as well, 10 out of 10.

## Worked example: counting mismatches

| | Recipient | Donor | Donor antigens the recipient lacks |
|---|---|---|---|
| HLA-A | A1, A2 | A2, A3 | A3 |
| HLA-B | B8, B44 | B7, B8 | B7 |
| HLA-DR | DR4, DR17 | DR4, DR15 | DR15 |

The count is **3 of 6**. The rule is to ask what the *recipient* would see as foreign, because the recipient's T cells do the rejecting.

**The direction matters.** Suppose the donor had two copies of A2 and nothing else at that gene. The recipient, with A1 and A2, would see nothing foreign: 0 mismatches. Seen from the donor's cells, however, A1 is foreign: 1 mismatch. For a kidney the first count is the relevant one. For a stem cell graft, whose T cells can attack the recipient, the second counts as well.

**Check within a family.** The HLA genes lie close together and are usually inherited as a block. A child shares one block with each parent, so a graft from parent to child has at most 3 mismatches of 6. Between a brother and a sister the chances are 1/4 for both blocks, 1/2 for one and 1/4 for none. A relative who shares one block is called **haploidentical**.

![Top: antigens of recipient and donor at HLA-A, HLA-B and HLA-DR; A3, B7 and DR15 of the donor are framed in red because the recipient lacks them, 3 mismatches of 6. Bottom left: in a positive cytotoxic crossmatch, antibodies of the recipient bind a donor cell and complement makes holes in it; in a negative one the cell stays whole. Bottom right: chance of at least one donor without donor-specific antibodies against the number of donors offered; it rises almost at once for a cPRA of 50 %, reaches one half after about 14 donors for 95 % and after 69 for 99 %.](../../../figures/immunology/transplant-immunology/mismatches-crossmatch-and-cpra.svg)

## Antibodies: is the recipient already armed?

Unlike the antibodies against blood groups, those against HLA normally need a cause. The usual ones are pregnancy, blood transfusion and an earlier transplant, each of which shows the immune system someone else's HLA. A person who has formed such antibodies is **sensitised**. If they bind the HLA of a particular donor, they are **donor-specific antibodies**, DSA.

Three kinds of test look for them, in order of rising sensitivity.

1. **Cytotoxic crossmatch.** Serum of the recipient is mixed with lymphocytes of the donor, and complement is added. If the cells die, the serum contains antibodies that bind the donor and activate complement. A positive result, when due to antibodies against HLA, is generally treated as a reason not to go ahead without special measures.
2. **Flow cytometry crossmatch.** Serum and cells are mixed as before, but bound antibody is made visible with a fluorescent label. No killing is needed, so weaker antibodies and those that do not activate complement are found too.
3. **Single-antigen beads.** Each bead carries one kind of HLA molecule. No donor cells are used; the test lists *which* HLA molecules the serum binds. Compared with the donor's type, it predicts the crossmatch, a **virtual crossmatch**.

More sensitive is not the same as more important. Bead tests report a fluorescence that is only roughly related to the amount of antibody. Laboratories set their own cut-offs, and beads can carry damaged molecules that bind antibodies of no clinical meaning. An antibody seen only on beads carries a less certain risk than one that kills donor cells in a tube.

The introduction of the cytotoxic crossmatch, published in 1969, was followed by a fall in *hyperacute rejection*, in which antibodies present beforehand destroy a graft at once.

## Worked example: how hard is it to find a donor?

The **calculated panel reactive antibody**, cPRA, is the percentage of donors in a population against whom the recipient would have DSA. It joins the recipient's list of antibodies with the HLA frequencies of the donors.

If donors come independently, the chance that at least one of $n$ is free of DSA is

$$
P = 1 - c^{\,n},
$$

where $c$ is the cPRA as a fraction. For $c = 0.50$, two donors already give $P = 75\%$. For $c = 0.95$, twenty donors give $1 - 0.95^{20} = 64\%$. For $c = 0.99$ the same twenty give 18 %, and reaching one half takes $\ln 0.5/\ln 0.99 = 69$ donors.

**Checks.** With $c = 0$ any donor will do, $P = 1$. With $c = 1$ no number helps, $P = 0$. Note how unequal the scale is: from 95 to 99 % looks like a small step, but suitable donors become five times rarer, 1 in 100 instead of 1 in 20.

**What this leaves out.** Blood group, size and waiting-list rules cut the number further. That is why sensitised people can wait for years, and why national exchange schemes try to enlarge the pool.

## How much does matching matter?

A review of kidney transplantation in the young reports a United States registry of 18 602 recipients under 18, treated between 1987 and 2016. The risk of losing the graft rose with each mismatch. Compared with none, it was 16 % higher with one mismatch and 62 % higher with five or six, for kidneys from deceased donors. Median survival of the graft was 25 years with no mismatch, 18 with two and 12 with more than three.

Yet from *living* donors, kidneys with 4 to 6 mismatches did about as well as kidneys with 0 to 3 from deceased donors. The state of the organ, the age of the donor and the time without blood supply count too. A mismatched kidney now may be better than a matched one that never comes.

Two warnings about such figures. They come from registries, not from trials in which donors were assigned by chance, so other differences between the groups can contribute. And they average over decades in which treatment changed greatly.

## Misconceptions and limits

- *"A full match prevents rejection."* A match at A, B and DR says nothing about the other HLA genes, nor about minor histocompatibility antigens. Grafts with no counted mismatch can be rejected.
- *"All mismatches are equal."* The count gives each a value of 1. Two versions may differ in one amino acid or in many. Newer methods compare the small surface patches that antibodies can bind, called **eplets**. How best to use them in choosing donors is still being studied.
- *"A negative crossmatch means that antibodies will not be a problem."* It describes the serum on that day. New DSA may appear after transplantation, and memory B cells can be present without antibody in the blood.
- *"Two unrelated people with the same low-resolution type are identical."* They share family names, not necessarily proteins.
- **Unequal chances.** HLA versions and their combinations differ in frequency between populations. People whose ancestry is poorly represented among registered donors have a smaller chance of a full match.

## Place in the wiki

This page turns the principles of [allorecognition](allorecognition.md) into laboratory tests. What happens when the estimate fails is described in *graft rejection*, for the recipient's attack on the graft, and in *graft-versus-host disease*, for the opposite direction. The other barrier to be checked is that of the *ABO blood group antigens*. How complement kills the cells in the cytotoxic test is explained under *complement system*.
