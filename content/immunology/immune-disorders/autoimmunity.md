---
id: immunology/immune-disorders/autoimmunity
title: "Autoimmunity"
summary: "Immune responses against self antigens that arise when tolerance fails, and the genetic and environmental factors involved."
prerequisites: [immunology/immune-tolerance/regulatory-t-cells, immunology/immune-disorders/hypersensitivity]
tags: [immunology, autoimmunity, tolerance, hla, genetics]
aliases: [autoimmunità, malattie autoimmuni, rottura della tolleranza]
references:
  - title: "Autoimmunity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Autoimmunity"
    license: "CC-BY-SA-4.0"
    note: "Autoimmunity in healthy people, HLA-B27 and other associations, sex ratios, mimicry, cryptic epitopes, epitope spreading, smoking, history."
  - title: "From genome-wide association studies to disease mechanisms: celiac disease as a model for autoimmune diseases"
    author: "V. Kumar, C. Wijmenga, S. Withoff"
    url: "https://doi.org/10.1007/s00281-012-0312-1"
    license: "CC-BY-4.0"
    note: "Coeliac disease: HLA odds ratio 12, 57 other loci, 54 % of heritability explained, loci shared between autoimmune diseases."
  - title: "Meta-Analysis and Systematic Review of HLA DQ2/DQ8 in Adults with Celiac Disease"
    author: "S. Aboulaghras, D. Piancatelli, K. Taghzouti, et al."
    url: "https://doi.org/10.3390/ijms24021188"
    license: "CC-BY-4.0"
    note: "HLA-DQ2 and DQ8 in people with coeliac disease, prevalence 0.5 to 1 %, pooled odds ratio 2.39 with great heterogeneity."
  - title: "Association Between Celiac Disease and Cancer"
    author: "I. Marafini, G. Monteleone, C. Stolfi"
    url: "https://doi.org/10.3390/ijms21114155"
    license: "CC-BY-4.0"
    note: "Most people with the predisposing HLA type do not develop coeliac disease; deamidation of gluten by transglutaminase 2."
  - title: "Mechanisms of Autoantibody-Induced Pathology"
    author: "R. J. Ludwig, K. Vanhoorelbeke, F. Leypoldt, et al."
    url: "https://doi.org/10.3389/fimmu.2017.00603"
    license: "CC-BY-4.0"
    note: "Graves disease, myasthenia gravis and its association with thymoma, pathogenic autoantibodies."
  - title: "Immune Checkpoint Inhibitor-Induced Diabetes Mellitus: Potential Role of T Cells in the Underlying Mechanism"
    author: "D. Mourad, N. S. Azar, A. A. Eid, S. T. Azar"
    url: "https://doi.org/10.3390/ijms22042093"
    license: "CC-BY-4.0"
    note: "Blocking CTLA-4 or PD-1/PD-L1: immune-related inflammation of skin, bowel, liver and endocrine glands, including autoimmune diabetes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Every healthy person carries lymphocytes that can recognise the body's own molecules. The remarkable fact is not that they exist but that they so rarely do harm. **Autoimmunity** is the response of the adaptive immune system to self antigens. **Autoimmune disease** is what follows when this response is strong and lasting enough to damage tissue.

The pages on tolerance described several safety nets, each with gaps. This page asks how the nets fail together. The short answer: usually an inherited tendency, an event from outside and some chance have to meet. No single one is sufficient in the common diseases.

## Autoimmunity and autoimmune disease

Traces of autoimmunity are normal. T cells need a weak bond to self to survive, many naive B cells bind self, and low levels of autoantibodies are found in healthy people, more often with age. A finding of autoantibodies is therefore not a diagnosis. To show that a disease *is* autoimmune, one looks for three kinds of evidence:

- **direct**: antibodies or T cells transfer the disease, as when a mother's IgG affects her newborn;
- **indirect**: the disease can be reproduced in animals by immunisation with the self antigen;
- **circumstantial**: association with HLA types, lymphocytes in the affected tissue, response to suppression of immunity.

Autoimmune diseases are often divided into **organ-specific** ones, such as type 1 diabetes, in which the beta cells of the pancreas are destroyed, or Graves disease, and **systemic** ones, such as systemic lupus erythematosus, whose targets, for example nuclear proteins, are present in all tissues. They are common as a group. In health records of 22 million people in the UK, Conrad and colleagues found in 2023 that 19 autoimmune diseases together affected 10.2 % of the population: 13.1 % of women and 7.4 % of men.

## How damage is done

The mechanisms are those of [hypersensitivity](hypersensitivity.md), aimed at self. Antibodies against receptors or cells give type II injury, as in Graves disease and myasthenia gravis. Immune complexes give type III injury, as in lupus. T cells give type IV injury, as in type 1 diabetes. Many diseases combine them.

The attack tends to last because self antigen cannot be cleared away like a microbe. Damage releases more of it, together with alarm signals. New targets join in, first on the same molecule, then on its neighbours: **epitope spreading**. By the time a disease is noticed, the first target may be hard to find.

![Top: genes, such as HLA type and PTPN22; environment, such as infection, smoke and altered self proteins; and weak control, such as gaps in the thymus test or in regulatory T cells, together activate self-reactive T and B cells that are usually quiet. Tissue damage follows and feeds back by releasing more self antigen and by epitope spreading. Bottom, a calculation for coeliac disease: of 1000 people with the risk HLA type about 28 develop the disease, of 1000 without it about 2. Assumed: 1 percent of all people affected, 30 percent carry the type, odds ratio 12.](../../../figures/immunology/immune-disorders/autoimmunity-causes.svg)

## How tolerance fails

1. **The test in the thymus or bone marrow is incomplete.** In its extreme form this is the lack of AIRE, described under [central tolerance](../immune-tolerance/central-tolerance.md).
2. **The brakes are weak.** Defects of FOXP3, CTLA-4 or Fas cause rare inherited autoimmune diseases, as explained under [peripheral tolerance](../immune-tolerance/peripheral-tolerance.md) and [regulatory T cells](../immune-tolerance/regulatory-t-cells.md).
3. **Hidden antigen is exposed.** Injury can release molecules that lymphocytes have rarely met.
4. **Self is altered.** Enzymes, smoke or drugs change a protein, and T cells were never tested against the new form. In rheumatoid arthritis the amino acid arginine in some proteins is turned into citrulline, and antibodies against such proteins are typical.
5. **A microbe resembles self.** This is **molecular mimicry**. In rheumatic fever, antibodies and T cells raised against group A streptococci cross-react with proteins of the heart.
6. **Inflammation lowers the threshold.** Infection raises co-stimulation in the neighbourhood, so that a bystander T cell that recognises self gets the second signal it had lacked.

## Genes

**HLA** is the strongest inherited factor in most autoimmune diseases, which fits its role in showing peptides to T cells. HLA-B27 is associated with ankylosing spondylitis, some HLA-DR4 types with rheumatoid arthritis. In coeliac disease the reason is known in detail. The enzyme transglutaminase changes gluten peptides so that they fit the groove of HLA-DQ2 or DQ8, and T cells respond to them.

**Other genes** contribute little each. In coeliac disease 57 variants outside the HLA region had been found by 2012, and many of the regions are shared with other autoimmune diseases. A variant of *PTPN22*, a gene that adjusts signals from lymphocyte receptors, raises the risk of several.

**Sex.** Women are affected more often in many of these diseases, about 9 to 1 in lupus and 2 or 3 to 1 in multiple sclerosis. Hormones and genes on the X chromosome are both under study. There are exceptions: primary sclerosing cholangitis is more frequent in men.

## Environment

- **Infections.** Rheumatic fever is the classical example. In a study of over 10 million young adults in the US military, the risk of multiple sclerosis rose 32-fold after infection with Epstein-Barr virus, and did not rise after infection with cytomegalovirus. Most adults carry this virus and few develop the disease, so it is at most one necessary part.
- **Smoking** raises the risk of rheumatoid arthritis, most clearly in people with certain HLA types.
- **Drugs.** Antibodies that block CTLA-4 or PD-1, used against cancer, can set off autoimmune inflammation, which tests the theory of the brakes in people.

## Worked example: a strong factor and a small risk

**Twins.** If genes decided everything, identical twins would always share the disease. In a [Swedish registry study](https://doi.org/10.1093/brain/awt356) of multiple sclerosis, the twin of an affected identical twin had an age-adjusted risk of 17 % (95 % confidence interval 8 to 26 %, since only 78 such twins could be studied). So about 83 in 100 stay free of it. The risk is far above that of the general population, hence genes matter; it is far below 100 %, hence they do not suffice.

**HLA.** Suppose 1 % of a population has coeliac disease, a share $q = 0.30$ carries a risk HLA type (an assumed value), and the odds ratio is 12. Let $p_1$ and $p_0$ be the risks with and without the type. For rare diseases the odds ratio is close to $p_1/p_0$, so

$$
q\,p_1 + (1-q)\,p_0 = (0.30\times 12 + 0.70)\,p_0 = 4.3\,p_0 = 0.01 ,
$$

which gives $p_0 = 0.23\,\%$ and $p_1 = 2.8\,\%$. (Without the approximation: 0.24 % and 2.8 %.) The factor is strong, and yet 97 of 100 carriers never get the disease.

**Is this robust?** Published odds ratios differ widely between populations and definitions. A pooled analysis for HLA-DQ2 gave 2.39, with great differences between studies. With that value $p_1 = 1.7\,\%$. **Limiting case:** if *every* patient were a carrier, $p_0 = 0$ and $p_1 = 0.01/0.30 = 3.3\,\%$. That is close to reality, since almost all people with coeliac disease carry DQ2 or DQ8. Even then 29 of 30 carriers are free of the disease. This is why such a test is more useful for making the disease unlikely, when the type is absent, than for predicting it.

## Misconceptions and limits

- *"Autoimmune disease means that immunity is too strong."* It is misdirected. Some people with inherited immune *deficiency* have autoimmune disease as well.
- *"It is inherited."* A tendency is inherited. Most people with an affected relative stay well.
- *"Mimicry explains most cases."* It is well supported in a few diseases. Resemblances between microbes and self are easy to find and hard to prove relevant.
- *"Any chronic inflammation is autoimmune."* In *autoinflammatory* diseases the innate system is overactive, without specific T cells or antibodies as the main cause.
- *"The trigger can be found by asking what happened last month."* Autoantibodies can precede symptoms by years.
- **Limits.** Association is not cause, and the calculation is about groups. The assumed carrier share varies strongly between populations.

## History

Around 1900 Paul Ehrlich coined the phrase *horror autotoxicus* for the body's reluctance to attack itself. It was often read as a denial that autoimmune disease could exist, although a serum factor that attacks the person's own red cells was described as early as 1904. In the 1950s Noel Rose and Ernest Witebsky in Buffalo, and Ivan Roitt and Deborah Doniach in London, showed autoimmunity to the thyroid, and the subject gained wide acceptance.

## Place in the wiki

This page joins the chapters on tolerance to those on damage. *Primary immunodeficiencies* describes defects in which too little and too much immunity occur together. *Graft rejection* shows the same weapons aimed at tissue that really is foreign.
