---
id: immunology/adaptive-immunity/b-cell-activation
title: "B cell activation"
summary: "How B cells bind antigen through their receptor, receive T cell help or respond independently, and become antibody-secreting plasma cells."
prerequisites: [immunology/adaptive-immunity/vdj-recombination, immunology/adaptive-immunity/helper-t-cell-subsets]
tags: [immunology, b-cells, b-cell-receptor, plasma-cells, t-cell-help]
aliases: [attivazione dei linfociti B, cooperazione T-B, plasmacellule]
references:
  - title: "The Coordination Between B Cell Receptor Signaling and the Actin Cytoskeleton During B Cell Activation"
    author: "J. Li, W. Yin, Y. Jing, D. Kang, L. Yang, J. Cheng, et al."
    url: "https://doi.org/10.3389/fimmu.2018.03096"
    license: "CC-BY-4.0"
    note: "Parts of the B cell receptor, Lyn and Syk, soluble and membrane-bound antigen, which cells show antigen in vivo, uptake and processing."
  - title: "Plasma Cell Differentiation Pathways in Systemic Lupus Erythematosus"
    author: "S. Malkiel, A. N. Barlev, Y. Atisha-Fregoso, J. Suurmond, B. Diamond"
    url: "https://doi.org/10.3389/fimmu.2018.00427"
    license: "CC-BY-4.0"
    note: "T-dependent and T-independent antigens, B cell subsets, extrafollicular and germinal centre routes, markers and life span of plasma cells."
  - title: "The Antigen Presenting Cells Instruct Plasma Cell Differentiation"
    author: "W. Xu, J. Banchereau"
    url: "https://doi.org/10.3389/fimmu.2013.00504"
    license: "CC-BY-3.0"
    note: "First wave of short-lived plasma cells, delay of cognate help, long-lived plasma cells from germinal centres, intact antigen shown to B cells."
  - title: "Regulation of the Germinal Center Response"
    author: "M. Stebegg, S. D. Kumar, A. Silva-Cayetano, V. R. Fonseca, M. A. Linterman, L. Graca"
    url: "https://doi.org/10.3389/fimmu.2018.02469"
    license: "CC-BY-4.0"
    note: "Steps from antigen binding to the three fates: extrafollicular plasma cell, memory B cell, germinal centre."
  - title: "To B or Not to B: Understanding B Cell Responses in the Development of Malaria Infection"
    author: "E. L. V. Silveira, M. R. Dominguez, I. S. Soares"
    url: "https://doi.org/10.3389/fimmu.2018.02961"
    license: "CC-BY-4.0"
    note: "Specific antibody detectable in serum in less than two weeks; antibody-secreting cells settle in the bone marrow."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A B cell carries on its surface a sample of the antibody it could make. As long as nothing fits the sample, it circulates and waits. When something does fit, the cell faces a decision with large consequences: it may multiply and turn its descendants into factories that pour the antibody into the blood. A wrong decision can produce antibodies against the body itself.

The system therefore usually asks for a second opinion. The B cell shows a piece of what it has caught to a helper T cell. If the T cell recognises the piece, it gives its consent. Two cells, tested separately for tolerance and looking at different parts of the same object, must agree. Some microbial molecules can do without this consent, and the price and the benefit of that shortcut are part of the story.

## The receptor

The **B cell receptor** has two parts.

- An **antibody anchored in the membrane** binds the antigen. Naive B cells carry the forms called IgM and IgD. The binding site is the product of [V(D)J recombination](vdj-recombination.md).
- Two companion chains, **Igα and Igβ** (CD79a and CD79b), carry the signal inwards. They are needed because the tail of membrane IgM or IgD inside the cell is only three amino acids long.

This division of labour resembles that of the [T cell receptor](t-cell-receptor.md) with CD3. What is bound is very different. A B cell receptor binds an [epitope](../antigen-presentation/antigens-and-epitopes.md) on the intact molecule, and needs no MHC to do so. The antigen may float freely. In the living lymph node, however, most of it seems to be shown to B cells on the surface of other cells: macrophages, dendritic cells and *follicular dendritic cells*. Antigen fixed on a membrane activates B cells at a lower threshold than the same antigen in solution.

When antigen gathers receptors together, the kinase Lyn phosphorylates the tails of Igα and Igβ. The kinase Syk docks there and passes the signal on. This is **signal one**.

## With T cell help

Most proteins are **T-dependent antigens**. The response runs in steps.

1. **Binding.** The antigen binds receptors on a B cell in a follicle of a [lymphoid organ](../antigen-presentation/lymphoid-organs.md), and signal one begins.
2. **Uptake and presentation.** The B cell takes in receptor and antigen, cuts the antigen up and displays its peptides on MHC class II, as described in [antigen processing and presentation](../antigen-presentation/antigen-processing-and-presentation.md). Because the receptor collects its own antigen, the cell presents this antigen in particular.
3. **Meeting.** The B cell raises the receptor CCR7 and moves to the border between follicle and T cell zone. There it meets [helper T cells](helper-t-cell-subsets.md) already activated by dendritic cells showing the same peptide.
4. **Help, or signal two.** The T cell recognises the peptide on the B cell. Its **CD40L** binds **CD40** on the B cell, and it releases cytokines, among them IL-21.
5. **Multiplication and choice.** Some daughters become plasma cells at once, outside the follicle. They make a first wave of antibody and mostly die within days. Others return to the follicle and form a **germinal centre**, where the receptor is improved. From it come **memory B cells** and most of the **long-lived plasma cells**, many of which settle in the bone marrow.

![Top, four steps with T cell help. The antigen gathers the receptors of a B cell; the cell takes the antigen up and shows one of its peptides on MHC class II; a helper T cell recognises the peptide, binds CD40 with CD40L and gives cytokines such as IL-21; the B cell multiplies and gives quick plasma cells outside the follicle, or a germinal centre from which memory B cells and long-lived plasma cells come. Bottom left: a long molecule that repeats one epitope binds many receptors of one B cell, which leads without help to plasma cells within days, mostly making IgM. Bottom right: chance that two or more epitopes bind against the number of epitopes, from 1 to 30, for binding chances of 0.2 and 0.05; both curves start at zero for one epitope.](../../../figures/immunology/adaptive-immunity/b-cell-activation-routes.svg)

The condition in step 4 is called **linked recognition**. The B cell and the T cell need not see the same epitope, and usually do not. But the two epitopes must enter the B cell together, on one particle or molecule.

## Without T cell help

A T cell receptor of the usual kind sees peptides. A pure polysaccharide yields none, so as a rule it cannot obtain help in this way. Two kinds of **T-independent antigen** can nevertheless start a response.

- **Type 1** antigens engage the B cell receptor and, on the same cell, a [pattern recognition receptor](../innate-immunity/pattern-recognition-receptors.md) such as a Toll-like receptor. Bacterial lipopolysaccharide is the classic example. Here the innate signal takes the place of help.
- **Type 2** antigens carry the same motif many times and cross-link many receptors at once. The polysaccharide capsules of some bacteria belong here.

Such antigens find rapid partners in the **marginal zone B cells** of the spleen, which stand by in a partly activated state and meet microbes in the blood early. The response is fast. The antibody is mostly IgM, and there is usually little of the improvement that a germinal centre brings.

## From B cell to plasma cell

A plasma cell is rebuilt for a single purpose. Under the control of the transcription factor Blimp-1 it enlarges its machinery for making and exporting protein. It gradually loses MHC class II and much of its surface receptor, so that it consults T cells less and less. The antibody it secretes has the same binding site as the receptor of the B cell it came from. Dividing cells on the way to this state are called **plasmablasts**.

Life spans differ widely. Studies often call plasma cells short-lived if they last less than about a week and long-lived if they last more than four, but the borders are conventions. In a first response, specific antibody becomes detectable in the serum in less than about two weeks.

## Worked example: why repetition matters

Gathering receptors needs at least two bound at once. Suppose an antigen carries $n$ identical epitopes, and that at a given moment each is bound by a receptor with probability $p$, independently. The chance that two or more are bound is one minus the chances of none and of exactly one:

$$
P_{\ge 2} = 1 - (1-p)^n - n p (1-p)^{n-1} .
$$

Take an invented value, $p = 0.2$.

| Epitopes $n$ | None bound | Exactly one | Two or more |
|---|---|---|---|
| 1 | 0.80 | 0.20 | 0 |
| 2 | 0.64 | 0.32 | 0.04 |
| 5 | 0.328 | 0.410 | 0.263 |
| 20 | 0.012 | 0.058 | 0.931 |

Ten times more epitopes, from 2 to 20, raise the chance about 23 times. This helps to explain why a repetitive capsule or the regular coat of a virus can be a strong stimulus, and a small soluble protein, with one copy of each epitope, a weak one.

**Checks.** For $n = 1$ the chance is zero whatever $p$ is, and for $p = 0$ it is zero whatever $n$ is. For small $np$ the formula approaches $\tfrac{n(n-1)}{2}p^2$, the number of pairs times the chance of each: with $n = 2$ this gives exactly 0.04.

**The gap in the model.** It says that an antigen with one epitope can do nothing. In solution this fits experiments. Fixed on a membrane, however, single-epitope antigens *can* activate B cells, perhaps because the contact between two surfaces brings the receptors together.

**Who gets help?** Attach a sugar S to a protein P. A B cell that binds S swallows both and shows peptides of P. A T cell specific for P then helps it, and antibodies to S appear. Mix S and P without joining them: the B cell that binds S takes up S alone, shows no peptide of P, and gets no help. The components are the same, and the link decides. *Vaccine types* returns to this idea.

## Misconceptions and limits

- *"B cells need antigen to be presented on MHC."* The MHC works in the other direction: the B cell presents to the T cell. Other cells may show it antigen, but intact.
- *"The B cell and the T cell recognise the same epitope."* They usually see different ones on the same particle.
- *"Every antibody response needs T cells."* T-independent responses do not. Conversely, the border is not sharp: some type 2 antigens induce a brief germinal centre, and a few responses without help are long-lasting.
- *"Plasma cells find the microbe."* They stay in tissue or marrow. Their product travels.
- **When help is missing.** People with inherited defects of *CD40LG*, the gene for CD40L, have too little IgG and usually too little IgA, while IgM is normal or raised. This shows how much of the human response depends on step 4.
- **Limits.** Much of this sequence was worked out in mice, and marginal zone B cells differ between mice and humans. The worked example ignores the shape of the antigen and the movement of receptors in the membrane.

## Place in the wiki

This page puts the scheme of [clonal selection](clonal-selection.md) into practice for B cells. The product is described in *antibodies*, the work of the germinal centre in *affinity maturation and class switching*, and the lasting result in *immunological memory*. That a self-reactive B cell mostly fails for want of help is one pillar of *peripheral tolerance*.
