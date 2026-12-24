---
id: pharmacology/anti-inflammatory-drugs/anti-inflammatory-glucocorticoids
title: "Glucocorticoids as anti-inflammatory drugs"
summary: "How synthetic glucocorticoids act through a nuclear receptor to switch off genes for cytokines and other inflammatory mediators, and why prolonged use suppresses the adrenal axis and immunity."
prerequisites: [pathology/inflammation-and-repair/inflammatory-mediators, pharmacology/pharmacodynamics/drug-target-families]
tags: [pharmacology, glucocorticoids, nuclear-receptors, transcription, adrenal-suppression, immunosuppression]
aliases: [glucocorticoidi, corticosteroidi antinfiammatori, cortisonici]
references:
  - title: "Clinical Use and Molecular Action of Corticosteroids in the Pediatric Age"
    author: "G. Ferrara, M. G. Petrillo, T. Giani, E. Marrani, C. Filippeschi, T. Oranges, G. Simonini, R. Cimaz"
    url: "https://doi.org/10.3390/ijms20020444"
    license: "CC-BY-4.0"
    note: "Entry into the cell, response elements, cytokines and enzymes repressed (COX-2 among them), effects on immune cells, list of adverse effects."
  - title: "The Biologist's Guide to the Glucocorticoid Receptor's Structure"
    author: "N. Deploey, L. Van Moortel, I. Rogatsky, F. Peelman, K. De Bosscher"
    url: "https://doi.org/10.3390/cells12121636"
    license: "CC-BY-4.0"
    note: "Chaperones, dimers on response elements, tethering to NF-kB and direct repression, genomic (hours) and non-genomic (minutes) effects, history of 1949-1950."
  - title: "Glucocorticoids and Glucocorticoid-Induced-Leucine-Zipper (GILZ) in Psoriasis"
    author: "L. M. Sevilla, P. Pérez"
    url: "https://doi.org/10.3389/fimmu.2019.02220"
    license: "CC-BY-4.0"
    note: "Genes switched on (GILZ, DUSP1, IkBa, TTP), repression through NF-kB and AP-1; both needed for the full anti-inflammatory action."
  - title: "Glucocorticoid Therapy in Inflammatory Bowel Disease: Mechanisms and Clinical Practice"
    author: "S. Bruscoli, M. Febo, C. Riccardi, G. Migliorati"
    url: "https://doi.org/10.3389/fimmu.2021.691480"
    license: "CC-BY-4.0"
    note: "Cytoplasmic receptor and its release, lipocortin-1, budesonide and beclometasone with high first-pass effect."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An inflamed tissue is a factory running at full speed. Under orders from a few master switches, its cells copy the genes for cytokines, chemokines, adhesion molecules and enzymes, hour after hour. An NSAID removes one product from the loading bay. A glucocorticoid goes to the office and changes the orders.

The body has such a messenger of its own, **cortisol**, made by the adrenal cortex. Synthetic relatives such as prednisolone, dexamethasone, budesonide and beclometasone use the same receptor. This explains why they are so widely active, and also why they bring trouble with them: the receptor is found in nearly every tissue, and the gland that makes cortisol listens to it too.

## Definition

**Glucocorticoids** are steroids that activate the **glucocorticoid receptor** (GR), a [nuclear receptor](../pharmacodynamics/drug-target-families.md). The name recalls their effect on glucose. As anti-inflammatory drugs they are used at an exposure above that which the body's own cortisol provides. Most synthetic ones have little of the salt-retaining (*mineralocorticoid*) activity that belongs to aldosterone and, in part, to cortisol.

## From the membrane to the gene, step by step

1. The drug is fat-soluble and crosses the cell membrane.
2. In the cytosol it binds GR, which waits there in a complex with chaperones such as Hsp90. The complex keeps the receptor inactive but ready to bind.
3. The receptor changes shape, is released and enters the nucleus.
4. There it changes the reading of genes in two main ways.

**Switching on.** Two receptors sit together on a stretch of DNA called a **glucocorticoid response element** (GRE). Among the genes activated are several brakes on inflammation: *IκBα*, which holds the master switch NF-κB inactive; *GILZ*, which interferes with NF-κB and other pathways; *DUSP1*, which removes phosphate from kinases of the MAPK family; and *TTP*, which speeds up the destruction of messenger RNA of cytokines. Annexin A1, formerly called lipocortin-1, is another product.

**Switching off.** The receptor also attaches to **NF-κB** or **AP-1**, proteins that are already sitting on inflammatory genes, and silences them. In some genes it binds DNA close by and represses directly. The list of what falls is long: TNF, IL-1, IL-2, IL-6, chemokines, adhesion molecules and the enzyme COX-2.

It used to be said that switching off gives the benefit and switching on the harm. The division is too neat. The brakes listed above are products of switching *on*, and both ways are needed for the full effect.

![Top left: a glucocorticoid enters the cell, binds a receptor in the cytosol that is then freed from its chaperones, and moves with it into the nucleus. Two receptors on DNA switch on IκBα, GILZ, DUSP1 and TTP; a receptor on NF-κB or AP-1 switches off TNF, IL-1, IL-6 and COX-2. Top right: hypothalamus, pituitary and adrenal cortex in a chain, joined by CRH and ACTH, ending in cortisol; a synthetic glucocorticoid blocks the hypothalamus and the pituitary, ACTH falls and the cortex shrinks. Bottom: messenger RNA of a cytokine over 5 hours, falling towards 20 percent if synthesis is cut to 20 percent, and faster towards 10 percent if its life is also halved.](../../../figures/pharmacology/anti-inflammatory-drugs/glucocorticoid-action.svg)

## What the tissue sees

Compare this with the table of [inflammatory mediators](../../pathology/inflammation-and-repair/inflammatory-mediators.md). Each row there has several causes, so blocking one mediator rarely stops an event. A glucocorticoid lowers many of them together, in several cell types.

- **Vessels** show fewer adhesion molecules, so fewer leukocytes leave the blood.
- **Macrophages and dendritic cells** make fewer cytokines, and present antigen less well.
- **T cells** receive less IL-2, and some die by apoptosis.
- **Neutrophils** live longer. Their number in the blood can rise during treatment, which should not be read by itself as a sign of infection.

The drugs are used in asthma, in many autoimmune diseases, in allergic reactions and after transplantation. They do not remove the cause of any of these.

## Worked example: two ways to lower a messenger

Let $M$ be the amount of messenger RNA for a cytokine in a cell. It is made at a rate $s$ and destroyed at a rate $kM$:

$$
\frac{\dd M}{\dd t} = s - kM .
$$

**Step 1, the steady state.** Setting the derivative to zero gives $M^* = s/k$: synthesis times mean lifetime.

**Step 2, the drug arrives.** Let synthesis fall to $s'$ and the rate constant of decay become $k'$. The solution that starts from $M_0$ is

$$
M(t) = \frac{s'}{k'} + \left(M_0 - \frac{s'}{k'}\right)e^{-k't} .
$$

**Step 3, numbers.** Take $M_0 = 100\,\%$ and a half-life of 60 min. All values here are chosen for illustration.

- *Less synthesis only*, $s' = 0.2\,s$. The new plateau is 20 %. After 1 h, one half-life, $M = 20 + 80/2 = 60\,\%$. After 4 h it is $20 + 80/16 = 25\,\%$.
- *Less synthesis and faster decay*, with a half-life of 30 min, as TTP might bring about. The plateau is $20/2 = 10\,\%$. After 1 h, two half-lives, $M = 10 + 90/4 = 32.5\,\%$.

**Checks.** At $t = 0$ both formulas return 100 %. If $s' = s$ and $k' = k$, nothing changes. The factors *multiply*: a fivefold and a twofold change give a tenfold fall. This is one reason why acting on many weak points can have a strong effect.

The example also explains the delay. Even if a gene fell silent at once, its messenger and then its protein would have to wear out first. Effects through genes typically take hours. Some effects appear within minutes and do not pass through genes; how much they matter in treatment is less clear.

## Why the adrenal axis falls asleep

Normally the hypothalamus releases CRH, the pituitary answers with ACTH, and ACTH makes the adrenal cortex produce cortisol. Cortisol restrains the first two, which is **negative feedback**.

A synthetic glucocorticoid is read as cortisol. CRH and ACTH fall. Without ACTH, which also maintains the gland, the cortex shrinks over time. While the drug is taken nothing seems amiss. If it stops suddenly, the drug is gone and the gland cannot yet replace it. The result can be **adrenal insufficiency**: tiredness, nausea, low blood pressure, and, under the stress of an infection or an operation, a dangerous crisis.

Duration and dose matter. A meta-analysis quoted in the [European and American guideline of 2024](https://doi.org/10.1210/clinem/dgae250) found laboratory signs of insufficiency in 1.4 % of people with asthma treated for less than 28 days and in 27.4 % of those treated for more than a year, with wide intervals (0.3 to 7.4 % and 17.7 to 39.8 %). The route counts as well: the pooled figure was 4.2 % for nasal sprays and 48.7 % for tablets. The gland usually recovers, but the time varies greatly between people. This is why long treatments are usually reduced step by step rather than ended at once.

## The other costs

The same receptor governs metabolism in healthy tissue, so most harms are exaggerated actions of cortisol.

| Tissue | Effect of long exposure |
|---|---|
| Liver, muscle, fat | more glucose made, less used: raised blood glucose, sometimes diabetes; loss of muscle; fat redistributed to face and trunk |
| Bone | less bone formed, osteoporosis; slower growth in children |
| Immune system | infections more frequent, and easily masked, since fever and redness are damped |
| Eye | cataract, raised pressure and glaucoma |
| Vessels, brain | higher blood pressure; changes of mood and sleep |

**Local use** limits these costs. An inhaled, nasal or cutaneous preparation gives a high concentration where it is wanted. For budesonide, the part that is swallowed or absorbed from the gut is largely destroyed in the liver before it reaches the general circulation. "Largely" is not "entirely", as the 4.2 % above shows.

## Misconceptions and limits

- **"Glucocorticoids are stronger NSAIDs."** They act at a different level. NSAIDs block an enzyme that is already there; glucocorticoids change which proteins are made, COX-2 among them.
- **"They are the steroids used to build muscle."** Those are *androgens*, which act on another receptor. Glucocorticoids in excess waste muscle.
- **"Inhaled means harmless."** Exposure of the body is lower, not nil.
- **"Side effects could be separated by a cleverer molecule."** Compounds that favour repression over activation have been sought for decades. Because the two are intertwined, success has been limited.
- **Limits.** The response differs between people and diseases, and resistance occurs. The model has one gene and constant rates, while a real cell adjusts both.

## A note on history

In the late 1940s Philip Hench gave a hormone of the adrenal cortex, later named cortisone, to people with rheumatoid arthritis. In 1950 he shared the Nobel Prize with Edward Kendall and Tadeus Reichstein, who had worked out the hormones of the gland.

## Place in the wiki

The page builds on [families of drug targets](../pharmacodynamics/drug-target-families.md) and on the [mediators of inflammation](../../pathology/inflammation-and-repair/inflammatory-mediators.md). *Adrenal hormones and the stress response* describes cortisol in health, *cyclooxygenase inhibitors* the narrower approach, and *immunosuppressive and biologic drugs* the more selective ones.
