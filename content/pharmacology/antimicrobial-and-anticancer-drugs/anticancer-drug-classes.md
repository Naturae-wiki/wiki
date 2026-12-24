---
id: pharmacology/antimicrobial-and-anticancer-drugs/anticancer-drug-classes
title: "Cytotoxic and targeted anticancer drugs"
summary: "How cytotoxic drugs damage DNA or block division in rapidly dividing cells, and how targeted drugs and immunotherapies act on specific oncogenic proteins or immune checkpoints."
prerequisites: [pathology/neoplasia/oncogenes-and-tumour-suppressor-genes, pharmacology/pharmacodynamics/drug-target-families]
tags: [pharmacology, oncology, chemotherapy, targeted-therapy, kinase-inhibitors, immune-checkpoints, drug-resistance]
aliases: [farmaci antitumorali, farmaci antineoplastici, chemioterapici antitumorali]
references:
  - title: "Chemotherapy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Chemotherapy"
    license: "CC-BY-SA-4.0"
    note: "Classes of cytotoxic drugs and the phase of the cycle they act in, partial killing at each treatment, adverse effects, resistance."
  - title: "Evolution of Cancer Pharmacological Treatments at the Turn of the Third Millennium"
    author: "L. Falzone, S. Salomone, M. Libra"
    url: "https://doi.org/10.3389/fphar.2018.01300"
    license: "CC-BY-4.0"
    note: "Nitrogen mustard and DNA cross-links, antifolates and dihydrofolate reductase, topoisomerase drugs, imatinib and BCR-ABL, therapeutic antibodies."
  - title: "Small molecules in targeted cancer therapy: advances, challenges, and future perspectives"
    author: "L. Zhong, Y. Li, L. Xiong, W. Wang, M. Wu, T. Yuan, W. Yang, C. Tian, Z. Miao, T. Wang, S. Yang"
    url: "https://doi.org/10.1038/s41392-021-00572-w"
    license: "CC-BY-4.0"
    note: "Kinase, CDK4/6 and PARP inhibitors, synthetic lethality, EGFR T790M and C797S resistance, off-target effects."
  - title: "Immune Checkpoint Inhibitor-Induced Diabetes Mellitus: Potential Role of T Cells in the Underlying Mechanism"
    author: "D. Mourad, N. S. Azar, A. A. Eid, S. T. Azar"
    url: "https://doi.org/10.3390/ijms22042093"
    license: "CC-BY-4.0"
    note: "CTLA-4 acts early in lymph nodes, PD-1 in the tissues; antibodies and their targets; organs affected by immune-related adverse events."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A bacterium differs from a human cell in its wall, its ribosomes and much of its chemistry, so a drug can tell them apart. A cancer cell is a human cell. It uses the same enzymes and the same spindle as its healthy neighbours. What can a drug aim at?

Three answers have been found. Tumours contain many cells that are **dividing**: strike division. Tumours often lean on a few **altered proteins**: strike those. And tumours survive under the eyes of the **immune system**: remove what holds it back. The first answer gave the cytotoxic drugs, the second the targeted drugs, the third the immunotherapies. None separates cancer from health perfectly, and the adverse effects show where the separation fails.

## Definitions

- **Cytotoxic drugs**, the classic chemotherapy, damage DNA or block the machinery of division. They act on dividing cells in general.
- **Targeted drugs** bind a chosen protein that the tumour depends on. They are small molecules, which can enter cells, or antibodies, which act from outside.
- **Checkpoint inhibitors** are antibodies that bind proteins of the immune system, or their partners on the tumour. The immune cells do the killing.

## Cytotoxic drugs, along the cell cycle

A cell that divides passes through G1, copies its DNA in S, checks it in G2 and separates the copies in M.

![Top: a tumour cell with the phases G1, S, G2 and M in a row. Signals to divide come from HER2, blocked from outside by trastuzumab, and from BCR-ABL1, blocked by imatinib. Under the phases: palbociclib acts on CDK4/6 at the end of G1, antimetabolites in S, topoisomerase drugs around S and G2, vinca and taxane drugs in M; alkylating and platinum drugs damage DNA in any phase. Right, a T cell whose attack is held back while its PD-1 is bound by PD-L1; nivolumab blocks PD-1. Bottom, a model on a logarithmic scale: sensitive cells fall in steps from a thousand million to 4 after six courses, while 1000 resistant cells grow to 4 million.](../../../figures/pharmacology/antimicrobial-and-anticancer-drugs/cancer-drug-targets.svg)

**Alkylating and platinum drugs**, such as cyclophosphamide and cisplatin, form strong bonds with DNA, above all with guanine. When one molecule grips both strands, the strands can no longer part and copying fails. These drugs react with DNA in any phase, though the damage usually becomes fatal when the cell tries to divide.

**Antimetabolites** imitate the raw materials of DNA. Methotrexate resembles folic acid and blocks dihydrofolate reductase, so that thymidylate and purines run short. A product of fluorouracil blocks thymidylate synthase. They act mainly in S.

**Topoisomerase drugs** exploit an enzyme that every cell needs. Topoisomerases cut DNA, let it unwind and seal the cut. Irinotecan and topotecan act on type I, etoposide and doxorubicin on type II. The enzyme is caught with the cut open, and a useful tool becomes a source of breaks. Doxorubicin, an anthracycline, also slips between the base pairs and generates free radicals.

**Drugs on microtubules** act in M. Vinca alkaloids such as vincristine prevent the fibres of the spindle from forming; taxanes such as paclitaxel prevent them from coming apart. The effects are opposite, yet the result is the same, because a spindle has to grow *and* shrink to move chromosomes.

The drug itself seldom destroys the cell. The cell detects the damage and answers by stopping or by apoptosis. A tumour that has lost p53, one of the main sensors on the page about [oncogenes and tumour suppressor genes](../../pathology/neoplasia/oncogenes-and-tumour-suppressor-genes.md), may answer less.

### The price

Bone marrow, the lining of mouth and gut, and hair follicles also divide quickly. Hence the common adverse effects: low blood counts with risk of infection and bleeding, inflamed mucosa and hair loss. Others belong to single classes and have little to do with division: damage to the heart with anthracyclines, to the kidney with cisplatin, to peripheral nerves with vinca alkaloids, taxanes and platinum drugs. Damage to DNA in healthy cells can reduce fertility and, in some people years later, contribute to a second cancer, notably a leukaemia.

## Worked example: killing by fractions

Each course of a cytotoxic drug kills roughly a constant *fraction* of the sensitive cells, not a constant number. Let a share $s$ survive each course, and let the survivors multiply by $g$ before the next. After $n$ courses, each with its regrowth,

$$
N_n = N_0\,(s\,g)^n .
$$

Take invented but simple values: $N_0 = 10^9$ cells, $s = 0.01$ (99 % killed) and $g = 4$ (two doublings). Then $sg = 0.04$, and

$$
N_1 = 4\times10^7,\quad N_2 = 1.6\times10^6,\quad N_3 = 6.4\times10^4,\quad N_6 \approx 4 .
$$

If $10^9$ cells weigh about a gram, then after two courses less than two milligrams remain. No scan would show them, but there are over a million cells. This is the argument for repeating treatment after a tumour has vanished from view.

**Limiting case.** The tumour shrinks only if $sg < 1$. With $g = 4$, a course must kill more than 75 %. At exactly 75 % it only holds its size.

**What the model hides.** Now suppose that 1000 of the cells, one in a million, are resistant from the start. They grow by 4 at each step: $1000 \times 4^3 = 6.4\times10^4$ after three courses, exactly as many as the sensitive ones, and $4\times10^6$ after six, when only about 4 sensitive cells are left. The tumour first shrinks, then returns, and the same drug now does nothing. Combining drugs with different mechanisms answers this problem: a cell resistant to both is much rarer than a cell resistant to one, unless a single change protects from both.

One such change is well known. The pump **P-glycoprotein** expels many unrelated drugs from the cell. Others are an altered target, more of the target, or better DNA repair.

## Targeted drugs

**Kinase inhibitors.** In chronic myeloid leukaemia a translocation creates BCR-ABL1, a kinase that is always on. Imatinib competes with ATP for its pocket and switches it off. It was the first inhibitor of a tyrosine kinase to be approved, in the United States in 2001. Erlotinib and osimertinib act on mutated EGFR in some lung cancers. Palbociclib inhibits CDK4/6, the kinases that inactivate RB, and so holds the cell in G1.

**Antibodies.** Trastuzumab binds HER2, a receptor made in excess in some breast and stomach cancers. Bevacizumab catches the growth factor VEGF-A and acts on the tumour's blood supply. Some antibodies carry a cytotoxic drug to the cell: in trastuzumab emtansine, the two approaches meet.

**PARP inhibitors** use a loss instead of a gain. PARP helps to mend breaks in one strand of DNA. Olaparib blocks it, and unrepaired damage turns into breaks of both strands. A normal cell repairs these with the help of BRCA1 and BRCA2. A tumour cell without working BRCA cannot, and dies. Two defects, tolerable alone, are fatal together: **synthetic lethality**.

**Hormone therapies**, such as tamoxifen at the oestrogen receptor, follow the same logic and are older; see [families of drug targets](../pharmacodynamics/drug-target-families.md).

Targeted does not mean harmless. The target is often at work in healthy tissue too: EGFR in skin and gut, so that rash and diarrhoea are frequent with drugs that block the normal receptor. Many kinases also have similar pockets, and one inhibitor hits several.

Resistance returns here in a precise form. After the first EGFR inhibitors, over half of the relapses show one further mutation, T790M, in the drug's own pocket. Osimertinib was designed to work in spite of it; a later mutation, C797S, removes the point to which osimertinib binds.

## Immune checkpoint inhibitors

T cells carry brakes that prevent them from attacking the body. **CTLA-4** restrains them mainly when they are first activated. **PD-1** restrains them later, in the tissue, when it meets PD-L1. Many tumours display PD-L1 and so press the brake. Ipilimumab blocks CTLA-4; nivolumab and pembrolizumab block PD-1; atezolizumab blocks PD-L1.

The adverse effects follow from the mechanism. Released T cells may attack healthy tissue and cause inflammation of the skin, bowel, liver, lungs or endocrine glands. How often drugs of this group cause harm of any kind was counted in a [meta-analysis of 125 trials](https://doi.org/10.1001/jamaoncol.2019.0393) of PD-1 and PD-L1 inhibitors given alone: 66 % of participants had some treatment-related adverse event, and 14 % one of grade 3 or above. These figures include general complaints such as fatigue and not just immune inflammation. Inflammation of the heart muscle is rare but can be fatal.

## Common mistakes and limits

- **"Chemotherapy kills cancer cells and spares the others."** It favours cells that divide. Resting tumour cells may escape, and dividing healthy cells are hit.
- **"A targeted drug works against the cancer of that organ."** It depends on the alteration, not on the organ alone.
- **"Checkpoint inhibitors attack the tumour."** They bind a brake. Without T cells able to recognise the tumour, there is little to release.
- The model above assumes a constant fraction, equal growth and no new mutations. Real tumours are mixed, badly perfused in places and slower as they grow.
- This page explains mechanisms. It does not say how well a drug works in a given cancer, which only trials can show.

## Place in the wiki

This page applies [Oncogenes and tumour suppressor genes](../../pathology/neoplasia/oncogenes-and-tumour-suppressor-genes.md) and [Families of drug targets](../pharmacodynamics/drug-target-families.md) to treatment. Methotrexate and other drugs of the first group return, for another purpose, in *Immunosuppressive and biologic drugs*. *Therapeutic index* gives a measure of the narrow gap between effect and harm, and *Phases of clinical drug trials* tells how benefit is tested.
