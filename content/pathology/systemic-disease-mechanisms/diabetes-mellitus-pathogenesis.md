---
id: pathology/systemic-disease-mechanisms/diabetes-mellitus-pathogenesis
title: "Pathogenesis of diabetes mellitus"
summary: "How autoimmune loss of insulin-producing beta cells in type 1 and insulin resistance with beta-cell failure in type 2 cause hyperglycaemia, and how glucose damages small and large vessels."
prerequisites: [physiology/endocrine-physiology/hormone-signalling]
tags: [pathology, diabetes, insulin-resistance, beta-cell, autoimmunity, hyperglycaemia, microangiopathy]
aliases: [patogenesi del diabete mellito, diabete mellito, fisiopatologia del diabete]
references:
  - title: "Pathophysiology of Type 2 Diabetes Mellitus"
    author: "Unai Galicia-Garcia et al."
    url: "https://doi.org/10.3390/ijms21176275"
    license: "CC-BY-4.0"
    note: "Insulin resistance in muscle, liver and fat, beta-cell stress, amyloid, risk factors, share of type 2, hazard ratios for coronary disease and stroke."
  - title: "T Cell-Mediated Beta Cell Destruction: Autoimmunity and Alloimmunity in the Context of Type 1 Diabetes"
    author: "K. H. Burrack, T. Martinov, B. T. Fife"
    url: "https://doi.org/10.3389/fendo.2017.00343"
    license: "CC-BY-4.0"
    note: "T cells in the islets, HLA class II risk alleles, autoantigens and autoantibodies as predictors."
  - title: "The Physiology of Insulin Clearance"
    author: "R. N. Bergman, M. Kabir, M. Ader"
    url: "https://doi.org/10.3390/ijms23031826"
    license: "CC-BY-4.0"
    note: "Hyperbolic relation between insulin secretion and sensitivity, and their product, the disposition index."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Imagine a town whose doors open only when a messenger brings a key. If the messengers disappear, food piles up in the street while people go hungry indoors. If the locks grow stiff, more messengers are needed for the same doors, and trouble starts when no more can be found. **Diabetes mellitus** is a group of diseases in which blood glucose is too high because insulin, the messenger, is missing, or acts too weakly for the amount available, or both. This page explains how each failure arises, puts the balance into numbers, and follows the excess glucose to the vessels it harms.

## What insulin normally does

[Insulin is a peptide hormone](../../physiology/endocrine-physiology/hormone-signalling.md) from the beta cells of the pancreatic islets. It restrains the release of glucose by the liver, lets muscle and fat take glucose up, and keeps fat in store. Its receptor passes the signal through the kinase AKT, which brings the transporter GLUT4 to the surface of muscle and fat cells. *Glucagon*, from the alpha cells, opposes it in the liver. *Regulation of blood glucose* describes the healthy loop.

## Type 1: the messengers are lost

In type 1 diabetes the immune system destroys the beta cells. T cells invade the islets. CD8 T cells attack beta cells directly, while CD4 T cells help them, help B cells to make antibodies, and activate macrophages. Certain variants of the tissue-type genes, HLA class II **DR4, DQ8 and DQ2**, carry the highest inherited risk. Most people who have them never develop the disease, so something else must contribute. What starts the attack is not known.

The process begins well before symptoms, and three stages are distinguished:

1. two or more kinds of **autoantibodies** against islet proteins, such as insulin or GAD65, with normal glucose;
2. the same with abnormal glucose, still without symptoms;
3. symptomatic diabetes.

The autoantibodies are mainly *markers* of the attack. The killing is thought to be done chiefly by T cells. Among 280 young children found by screening in Bavaria to have at least two autoantibodies, about 25 % had reached stage 3 after three years. Type 1 can begin at any age.

## Type 2: stiff locks, then too few messengers

More than 90 % of people with diabetes have type 2. Two defects meet.

**Insulin resistance.** The same amount of insulin achieves less. In *muscle* less GLUT4 reaches the surface. In the *liver* insulin no longer restrains the making of glucose. In *fat tissue* it no longer holds back the release of fatty acids. These travel to liver and muscle, where products such as diacylglycerol interfere with the insulin signal, so that resistance feeds on itself. Excess body fat, especially in the abdomen, physical inactivity and inherited susceptibility all favour it.

**Beta-cell failure.** Many people are resistant and never develop diabetes, because their beta cells secrete more. Diabetes appears when they cannot keep up. High glucose and fatty acids stress the beta cells, misfolded proteins and *amyloid* accumulate in the islets, and some cells die. In an autopsy study the relative volume of beta cells was 63 % lower in obese people with type 2 diabetes than in obese people without it, and 41 % lower in lean people with the disease than in lean people without it.

**Glucagon** often adds to both types. Without enough insulin nearby, alpha cells go on secreting it, and the liver releases glucose into blood that already has too much.

![Left: insulin secretion against insulin sensitivity, both 1 when normal. A solid curve marks a product of 1. A, healthy, lies at 1 and 1; B, resistant but compensated, on the same curve at sensitivity 0.5 and secretion 2; C, type 2, at 0.4 and 1, on a dashed curve with product 0.4; D, type 1, at 1 and 0.1. Right: glucose in the kidney in grams per day against blood glucose. The filtered amount rises in a straight line; the amount taken back stops at 450; above a threshold of about 14 mmol/L the difference is lost in the urine.](../../../figures/pathology/systemic-disease-mechanisms/diabetes-mellitus-pathogenesis.svg)

## The balance in numbers

In people with normal glucose, those who are more resistant secrete more insulin. Roughly, the product stays the same:

$$
\text{secretion} \times \text{sensitivity} = \text{disposition index}.
$$

Set each to 1 in a healthy person, A in the figure. The other values are invented for illustration.

- **B.** Sensitivity falls to 0.5, as may happen with weight gain or pregnancy. Secretion doubles to 2. The product is $0.5\times2 = 1$, and glucose stays normal.
- **C.** Sensitivity falls to 0.4, which would require a secretion of $1/0.4 = 2.5$. The failing beta cells manage 1. The product is 0.4: type 2 diabetes.
- **D.** Sensitivity is normal, but secretion is 0.1. The product is 0.1: type 1 diabetes.

C deserves attention. Its secretion is *the same as in a healthy person*, yet far too low for its resistance. An insulin level means little unless sensitivity is known. **Check:** with sensitivity 1 the secretion required is 1; as sensitivity approaches 0 it grows without limit, which no gland can supply. The hyperbola is an average over groups, and individuals scatter around it.

## Why sugar appears in the urine

The kidneys filter glucose and take it back, but only up to a limit of about $450\unit{g}$ per day. Assume a filtration of $180\unit{L}$ per day. One mmol of glucose weighs $0.18\unit{g}$.

- **At $5\unit{mmol/L}$:** $180\times5\times0.18 = 162\unit{g}$ are filtered. All is taken back.
- **The limit** is reached at $450/(180\times0.18) \approx 14\unit{mmol/L}$.
- **At $20\unit{mmol/L}$:** $648\unit{g}$ are filtered, and $648-450 = 198\unit{g}$ are lost per day.

Those $198\unit{g}$, about $1.1\unit{mol}$, hold water with them. If each litre of urine carried $300\unit{mmol}$ of glucose, that would mean about $3.7\unit{L}$ of urine. Hence the classic signs: much urine, thirst, and loss of weight, since nearly $800\unit{kcal}$ leave the body each day. In reality the nephrons are not all alike, so some glucose appears below 14, and the threshold differs between people. Diabetes can be present for years with glucose too low to cause any of these signs.

## When insulin is almost absent

Very little insulin is enough to hold back the breakdown of fat. When even that is missing, with glucagon and stress hormones high, fatty acids flood the liver, which turns them into **ketone bodies**. Two of these are acids. Together with the loss of water this produces **diabetic ketoacidosis**, a life-threatening emergency. It is typical of type 1, because in type 2 some insulin usually remains, but severe illness can bring it about in type 2 as well.

## How glucose harms vessels

**Small vessels (microangiopathy).** Some cells, such as those lining vessels, cannot shut glucose out. When blood glucose is high, so is theirs. The surplus is pushed into side routes:

- the **polyol** pathway, which turns it into sorbitol and uses up NADPH needed against oxidation;
- **advanced glycation end-products** (AGEs), formed when sugars react with proteins; they alter the matrix and trigger inflammation through a receptor called RAGE;
- activation of **protein kinase C**;
- the **hexosamine** pathway, which changes the function of proteins.

All are linked to an excess of *reactive oxygen species*. Basement membranes thicken, supporting cells called pericytes are lost, and capillaries leak or close. The organs that suffer most visibly are the **retina**, the **kidney** and the **nerves**.

**Large vessels (macroangiopathy).** Here the process is *atherosclerosis*, earlier and more extensive. Glucose is only one cause beside abnormal blood lipids, high blood pressure and inflammation. In a meta-analysis diabetes was associated with about twice the risk of coronary heart disease (hazard ratio 2.0) and of ischaemic stroke (2.3).

**The evidence that glucose is a cause** comes from trials. In a systematic review of type 1 diabetes, lower glucose targets reduced new retinopathy from 23.2 to 6.2 % and new nephropathy from 28.4 to 16.3 %. Severe hypoglycaemia is an important risk of such targets. For large vessels the same review found no firm evidence either way, because heart attacks and strokes were very rare in its trials.

## Misconceptions and limits

**"Type 1 is the disease of the young, type 2 of the old."** Both occur at all ages from childhood on.

**"Type 2 means plenty of insulin."** Early on the level may be high. It is still too low for the resistance, and it tends to fall over the years.

**"Eating sugar causes diabetes."** No single food does. Type 1 is autoimmune. In type 2, diet acts mainly through body fat, together with inactivity and genes.

**"Two types cover everything."** There are also diabetes of pregnancy, forms due to a single gene, and forms that follow disease of the pancreas or certain drugs. Even within type 2, the share of resistance and of secretory failure varies greatly.

**Limits of the models.** The disposition index and the sharp kidney threshold are simplifications. Much of the detail on the side routes comes from cells and animals, and drugs aimed at single routes have mostly disappointed.

## Place in the wiki

The page shows what happens when the signal described in [hormone signalling](../../physiology/endocrine-physiology/hormone-signalling.md) fails at its source or at its target. *Regulation of blood glucose* gives the normal state, and *atherosclerosis* the disease of large vessels that diabetes accelerates.
