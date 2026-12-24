---
id: pharmacology/anti-inflammatory-drugs/immunosuppressive-and-biologic-drugs
title: "Immunosuppressive and biologic drugs"
summary: "How calcineurin inhibitors, antiproliferative agents and monoclonal antibodies against cytokines such as TNF dampen immune responses in transplantation and autoimmune disease."
prerequisites: [pathology/inflammation-and-repair/chronic-inflammation, immunology/adaptive-immunity/antibodies]
tags: [pharmacology, immunosuppression, calcineurin, mtor, monoclonal-antibodies, tnf, transplantation]
aliases: [farmaci immunosoppressori, farmaci biologici, anticorpi monoclonali terapeutici]
references:
  - title: "Recent Topics on The Mechanisms of Immunosuppressive Therapy-Related Neurotoxicities"
    author: "W. Zhang, N. Egashira, S. Masuda"
    url: "https://doi.org/10.3390/ijms20133210"
    license: "CC-BY-4.0"
    note: "Table 1: targets, mechanisms and adverse effects of calcineurin and mTOR inhibitors, antimetabolites, antibodies, belatacept, tofacitinib, tocilizumab."
  - title: "Immunogenicity of TNF-Inhibitors"
    author: "S. Atiqi, F. Hooijberg, F. C. Loeff, T. Rispens, G. J. Wolbink"
    url: "https://doi.org/10.3389/fimmu.2020.00312"
    license: "CC-BY-4.0"
    note: "Structure of the five TNF inhibitors, chimeric and human antibodies, FcRn and half-lives, anti-drug antibodies, abatacept and CD80/86."
  - title: "Effects of Antirejection Drugs on Innate Immune Cells After Kidney Transplantation"
    author: "G. Zaza, J. Leventhal, L. Signorini, G. Gambaro, P. Cravedi"
    url: "https://doi.org/10.3389/fimmu.2019.02978"
    license: "CC-BY-4.0"
    note: "NFAT and IL-2, IMPDH in lymphocytes, mTOR complexes, effects of the same drugs on innate cells, opportunistic infections."
  - title: "Risk of Adverse Events After Anti-TNF Treatment for Inflammatory Rheumatological Disease. A Meta-Analysis"
    author: "J. Li, Z. Zhang, X. Wu, J. Zhou, D. Meng, P. Zhu"
    url: "https://doi.org/10.3389/fphar.2021.746396"
    license: "CC-BY-4.0"
    note: "Odds ratios for serious infection, cancer and tuberculosis; risk of bias; membrane TNF, infliximab and etanercept."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Sometimes the immune system does its job perfectly and must still be stopped. It attacks a transplanted kidney because the kidney is foreign, which is correct, and fatal for the kidney. In autoimmune disease it attacks the body's own joints or bowel. In neither case can the target be taken away, so the inflammation of the page on [chronic inflammation](../../pathology/inflammation-and-repair/chronic-inflammation.md) would go on for good.

There are two ways to quieten a noisy hall. One can turn down the main volume, which silences the useful announcements too. Or one can unplug a single loudspeaker. The older **immunosuppressive drugs** do the first, more or less finely. The **biologic drugs** try to do the second. Neither is free of cost, because every loudspeaker was there for a reason.

## Definitions

- **Immunosuppressive drugs** reduce immune responses. The word covers all the drugs on this page, but it is often kept for the small molecules that act inside cells.
- **Biologic drugs** are large proteins made by living cells, usually [antibodies](../../immunology/adaptive-immunity/antibodies.md) or parts of them joined to a receptor. They act outside cells or on their surface, and are injected, since digestion would destroy them.

Most of the first group aim at one event: the moment when a T cell that has met its antigen wakes up and multiplies.

## Three signals, and where they are cut

1. **Signal 1.** The T cell receptor recognises antigen. Calcium rises and switches on **calcineurin**, an enzyme that removes phosphate from the protein NFAT. NFAT enters the nucleus and starts the gene of IL-2, among others.
2. **Signal 2.** CD28 on the T cell must meet CD80 or CD86 on the presenting cell. Without it the response fails.
3. **Signal 3.** IL-2 returns to the cell through its receptor. Through JAK and **mTOR** it gives the order to divide, and the cell must then copy its DNA.

![Top: a presenting cell and a T cell. Signal 1 runs from antigen on MHC through the T cell receptor, calcium, calcineurin and NFAT to the IL-2 gene; ciclosporin and tacrolimus block calcineurin. Signal 2 runs from CD80 and CD86 to CD28; belatacept and abatacept block it. Signal 3: IL-2 returns to its receptor, then JAK, mTOR, new DNA and two cells; blocked in order by basiliximab, tofacitinib, sirolimus and everolimus, azathioprine and mycophenolate. Right, targets outside: TNF by infliximab and etanercept, IL-6 receptor by tocilizumab, CD20 on B cells by rituximab, complement C5 by eculizumab. Bottom: a clone reaches 1024 cells in 5 days if it divides every 12 hours and 32 cells if every 24 hours.](../../../figures/pharmacology/anti-inflammatory-drugs/t-cell-drug-targets.svg)

**Calcineurin inhibitors.** Ciclosporin and tacrolimus first bind a helper protein in the cell, cyclophilin and FKBP12 respectively. The pair then blocks calcineurin. NFAT stays outside the nucleus, and little IL-2 is made.

**mTOR inhibitors.** Sirolimus and everolimus also bind FKBP12, yet this pair blocks mTOR, not calcineurin. IL-2 is still made, but the cell does not answer it by dividing. The same helper protein thus leads to different targets, depending on the drug it holds.

**Antiproliferative drugs.** Mycophenolate inhibits IMPDH, an enzyme for making guanine nucleotides from scratch. Activated lymphocytes lean on this route more than most cells, which gives some selectivity. Azathioprine is turned into 6-mercaptopurine, which disturbs purine synthesis and enters DNA as a false building block. It is less selective.

**Glucocorticoids** act on the genes of many cytokines at once and have a page of their own.

**JAK inhibitors**, such as tofacitinib, are small molecules as well. They block the enzymes behind the receptors of several cytokines, so they lie between the two groups.

## The biologics

The ending of a name often tells what the molecule is: *-mab* for a monoclonal antibody, *-cept* for a piece of receptor joined to the Fc part of an antibody.

| Target | Drug | What it does |
|---|---|---|
| TNF | infliximab, adalimumab, golimumab; certolizumab pegol (a fragment); etanercept (a receptor) | catches TNF before it reaches its receptor |
| IL-6 receptor | tocilizumab | keeps IL-6 out |
| IL-2 receptor (CD25) | basiliximab | acts on activated T cells |
| CD80 and CD86 | abatacept, belatacept | withhold signal 2 |
| CD20 | rituximab | removes B cells, but not plasma cells, which lack CD20 |
| complement C5 | eculizumab | prevents the membrane attack complex |

Binding a target can have different results. An antibody may *neutralise* a messenger, *occupy* a receptor, or, with its Fc part, *mark a cell for destruction*, as rituximab does.

**TNF** makes a good target in several diseases because it stands high in the cascade: it induces other cytokines, adhesion molecules and COX-2. It also has a duty. Macrophages need it to build and maintain the granulomas that wall off tuberculosis.

## Worked example 1: slowing division

A T cell clone starts from one cell and doubles every time $T$. After a time $t$ it has

$$
N = 2^{t/T}
$$

cells. Take $T = 12\unit{h}$, an illustrative value, and $t = 5$ days, which is 120 h. Then $N = 2^{10} = 1024$. If a drug doubles the division time to 24 h, $N = 2^5 = 32$, which is 32 times fewer.

**Checks.** At $t = 0$ both clones have one cell. If division stops, $T \to \infty$ and $N \to 1$: the cell is still there. Such drugs restrain expansion; they do not erase the memory of the antigen. The advantage grows with time, since it lies in the exponent. It also explains why these drugs harm other tissues that divide quickly, bone marrow and gut above all.

## Worked example 2: how long an antibody stays

IgG is rescued from digestion by the receptor FcRn, so its half-life is about three weeks. Drugs that lack this help disappear sooner. One review gives a mean of 102 h (4.25 days) for etanercept, and about two weeks for certolizumab pegol, which has no Fc part but carries a chain of polyethylene glycol. After 14 days

$$
\text{etanercept: } 2^{-14/4.25} = 0.10, \qquad \text{certolizumab pegol: } 2^{-14/14} = 0.50
$$

of the initial amount remains, against $2^{-14/21} = 0.63$ for ordinary IgG. The unit cancels in the exponent, as it must.

The body may also make **antibodies against the drug**. They can block it and speed its removal, and an effect that was present is lost. Infliximab, whose variable parts come from the mouse, provokes them more readily than etanercept. Fully human antibodies provoke them too, because the binding site is new to the person's immune system.

## The price

**Infection** is the common risk, since the same cells defend against microbes. A meta-analysis of TNF inhibitors in inflammatory joint disease found an odds ratio of 1.72 for serious infection (95 % interval 1.56 to 1.90). If the risk without the drug were 2 % (assumed), the odds would be $0.02/0.98 = 0.0204$. Multiplied by 1.72 they become 0.0351, which is a risk of $0.0351/1.0351 = 3.4\,\%$.

For tuberculosis the same study gives 2.55, but with an interval from 0.40 to 16.23. That does not show safety. It shows that the trials were too few and too small to tell. Monitoring after approval did find more tuberculosis.

**Cancer.** Broad immunosuppression after transplantation raises the risk of some cancers, partly because viruses that favour them are less well controlled. For TNF inhibitors the meta-analysis reports an odds ratio of 1.36, from studies with an unclear to high risk of bias, so the size of the effect is uncertain.

**Harms peculiar to each drug.** These follow from the target in other tissues.

- *Ciclosporin and tacrolimus:* damage to the kidney, tremor and other effects on the nervous system, high blood pressure (more with ciclosporin), diabetes (more with tacrolimus).
- *Sirolimus and everolimus:* raised blood lipids, mouth ulcers, poor wound healing.
- *Azathioprine and mycophenolate:* fewer blood cells, disturbance of the gut.
- *Biologics:* reactions to the infusion or injection.

A calcineurin inhibitor that protects a transplanted kidney can thus also injure it. Several drugs with different targets are often combined, so that each can be used at a lower exposure.

## Misconceptions and limits

- **"Biologics are natural and therefore mild."** The name refers to how they are made.
- **"A targeted drug has no general effect."** One cytokine has many tasks, as TNF shows.
- **"Suppressing immunity cures autoimmune disease."** It restrains the response. Often the disease returns when the drug is stopped, though some people have long remissions.
- **Limits.** The three signals are a simplification. The drugs also act on innate cells, and the example ignores cell death. Why one person responds and another does not is mostly unknown.

## Place in the wiki

The page uses the structure of [antibodies](../../immunology/adaptive-immunity/antibodies.md) and the loops of [chronic inflammation](../../pathology/inflammation-and-repair/chronic-inflammation.md). *Transplant rejection* and *autoimmunity* describe the problems, *glucocorticoids as anti-inflammatory drugs* the broader tool, and *cytotoxic and targeted anticancer drugs* the opposite aim: antibodies that release the brakes of T cells.
