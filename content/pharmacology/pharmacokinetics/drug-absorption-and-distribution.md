---
id: pharmacology/pharmacokinetics/drug-absorption-and-distribution
title: "Drug absorption and distribution"
summary: "How a drug crosses membranes from its site of administration into the blood and then into tissues, governed by lipid solubility, ionisation, blood flow and barriers such as the blood-brain barrier."
prerequisites: [physiology/cell-physiology/membrane-transport]
tags: [pharmacology, pharmacokinetics, drug-absorption, drug-distribution, ion-trapping, blood-brain-barrier]
aliases: [assorbimento e distribuzione dei farmaci, assorbimento dei farmaci, distribuzione dei farmaci]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Food Effects on Oral Drug Absorption: Application of Physiologically-Based Pharmacokinetic Modeling as a Predictive Tool"
    author: "L. Cheng, H. Wong"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC7408216/"
    license: "CC-BY-4.0"
    note: "pH of stomach and small intestine fasted and after food, slower gastric emptying with food, solubility and permeability as the two limits on oral absorption."
  - title: "Pharmaceutical Formulations with P-Glycoprotein Inhibitory Effect as Promising Approaches for Enhancing Oral Drug Absorption and Bioavailability"
    author: "T.-T.-L. Nguyen, V.-A. Duong, H.-J. Maeng"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8309061/"
    license: "CC-BY-4.0"
    note: "P-glycoprotein: where it is found (gut, brain, placenta, liver, kidney) and how it limits absorption by pumping drugs out of cells."
  - title: "Blood-Brain Barrier in Brain Tumors: Biology and Clinical Relevance"
    author: "F. Mo, A. Pellerino, R. Soffietti, R. Rudà"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8657947/"
    license: "CC-BY-4.0"
    note: "Tight junctions, passive entry of small lipophilic molecules, efflux pumps, over 98 % of small molecules kept out."
  - title: "Uptake Transporters at the Blood-Brain Barrier and Their Role in Brain Drug Disposition"
    author: "M. M. Parvez, A. Sadighi, Y. Ahn, S. F. Keller, J. O. Enoru"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC10610385/"
    license: "CC-BY-4.0"
    note: "Carriers that bring some drugs and nutrients across the blood-brain barrier."
---
A drug acts only where it arrives. A swallowed tablet has to dissolve, cross the lining of the gut and enter the blood: this is **absorption**. The blood then carries it round the body, and it leaves the vessels for the tissues: this is **distribution**. Both steps are journeys across membranes, and the drug knows nothing of its target. It goes wherever membranes, blood flow and chemistry allow.

The picture to keep in mind is mail in a town with walls. Some letters pass through any wall, some need a doorkeeper, and some are handed straight back. The delivery vans visit the main streets every minute and the outskirts rarely. Which letters reach which houses, and when, depends on both the walls and the vans.

## Crossing the wall

Most drugs are small molecules that cross cells by dissolving in the lipid. The flux of [simple diffusion](../../physiology/cell-physiology/membrane-transport.md) is

$$
J = P\,(c_1 - c_2),
$$

and the amount crossing per second is $J$ times the area. Four properties raise the permeability $P$: small size, high solubility in lipid, few groups that bind water, and absence of charge.

There is a balance to strike. A molecule that loves lipid too much does not dissolve in the watery gut contents, and cannot reach the membrane at all. Oral absorption therefore depends on two independent things, **solubility** and **permeability**.

Other routes exist. Some drugs resemble nutrients and travel on carriers. Others are recognised by **P-glycoprotein**, a pump that uses ATP to push many unrelated drugs back out of cells. It sits in the gut lining, the vessels of the brain, the placenta, the liver and the kidney, all places where the body defends a border.

## Weak acids and bases: the effect of pH

Many drugs are weak acids or weak bases. They exist in two forms, and as a rule only the uncharged one crosses lipid well. For an acid, $\mathrm{HA \rightleftharpoons H^+ + A^-}$, with dissociation constant

$$
K_a = \frac{[\mathrm{H^+}][\mathrm{A^-}]}{[\mathrm{HA}]} .
$$

Dividing by $[\mathrm{H^+}]$ and using $\mathrm{pH} = -\log_{10}[\mathrm{H^+}]$ and $\mathrm{p}K_a = -\log_{10}K_a$,

$$
\frac{[\mathrm{A^-}]}{[\mathrm{HA}]} = \frac{K_a}{[\mathrm{H^+}]} = 10^{\,\mathrm{pH}-\mathrm{p}K_a} .
$$

This is the Henderson–Hasselbalch equation. The un-ionised fraction of an acid is thus

$$
f_\text{acid} = \frac{1}{1 + 10^{\,\mathrm{pH}-\mathrm{p}K_a}}, \qquad\text{and for a base}\qquad f_\text{base} = \frac{1}{1 + 10^{\,\mathrm{p}K_a-\mathrm{pH}}} .
$$

*Checks:* at $\mathrm{pH} = \mathrm{p}K_a$ both are one half. In strong acid $f_\text{acid} \to 1$ and $f_\text{base} \to 0$.

**Ion trapping.** Let only HA cross a membrane between two fluids. It moves until its concentration $h$ is equal on both sides. The *total* on each side is $h\,(1 + 10^{\,\mathrm{pH}-\mathrm{p}K_a})$, so at equilibrium

$$
\frac{c_\text{total,1}}{c_\text{total,2}} = \frac{1 + 10^{\,\mathrm{pH}_1-\mathrm{p}K_a}}{1 + 10^{\,\mathrm{pH}_2-\mathrm{p}K_a}} .
$$

An acid collects on the more alkaline side, a base on the more acidic side. No pump is needed; the energy comes from whatever keeps the pH different.

### Worked example: a weak acid in the gut

Take an imaginary acid with $\mathrm{p}K_a = 4$. In a fasting stomach at pH $2$, $f = 1/(1+10^{-2}) = 99\,\%$. In the small intestine at pH $6.5$, $f = 1/(1 + 10^{2.5}) = 0.32\,\%$. In blood at $7.4$ it is $0.04\,\%$.

Does this mean that the stomach absorbs it best? Usually not. The small intestine has folds, villi and microvilli that enlarge its surface to tens of square metres, a rich blood supply and hours of contact. Besides, the balance between the two forms is re-established almost at once: as each HA leaves, another $\mathrm{A^-}$ becomes HA. The small permeable share is constantly refilled. So most drugs, acids included, are absorbed mainly in the small intestine, and anything that slows the emptying of the stomach, such as a meal, tends to delay them.

The base **lidocaine**, a local anaesthetic, has a $\mathrm{p}K_a$ of about $7.6$ (published values differ slightly). At pH $7.4$, $39\,\%$ is un-ionised and able to enter the nerve; at pH $6.9$, a value chosen to stand for inflamed tissue, only $17\,\%$. Local anaesthetics are indeed known to work less well in inflamed tissue, and this is one of the reasons proposed.

![Left, a weak acid of pKa 4 in stomach, intestine and blood. The un-ionised form HA is 1 in each and crosses the gut lining both ways; the charged form is 0.01 at pH 2, 316 at pH 6.5 and 2512 at pH 7.4 and cannot cross, so the drug gathers in the blood. Right, computed share of a drug in four places after it enters the blood, on a logarithmic time axis: blood falls within minutes, brain peaks at about 2.5 minutes, muscle at about 17 minutes with 0.6 of the total, and fat rises over hours to 0.8](../../../figures/pharmacology/pharmacokinetics/absorption-distribution.svg)

## The route matters

A drug injected into a vein is fully in the blood at once: there is no absorption step. After injection into muscle or under the skin it must diffuse to capillaries, at a rate that depends on local blood flow. A swallowed drug passes the gut lining and then the liver before reaching the rest of the body, and may be lost at each stage; see *Bioavailability and the first-pass effect*. Drugs taken up under the tongue, through the skin or in the lungs avoid that first passage, wholly or in large part.

## Distribution limited by flow

Suppose that a drug passes capillary walls easily. Blood then leaves a tissue in balance with it. Let the tissue have volume $V_T$ and blood flow $Q$, and let $K_p$ be the ratio of tissue to blood concentration at equilibrium. The drug content changes by what arrives minus what leaves:

$$
V_T\,\frac{\dd C_T}{\dd t} = Q\left(C_b - \frac{C_T}{K_p}\right).
$$

At constant blood concentration $C_b$, starting from zero,

$$
C_T(t) = K_pC_b\left(1 - e^{-t/\tau}\right), \qquad \tau = \frac{K_pV_T}{Q}.
$$

*Dimensions:* litres divided by litres per minute give minutes. A tissue fills slowly if it is large, poorly perfused or has a great liking for the drug.

With round illustrative values for an adult and a lipid-soluble drug:

| Tissue | $V_T$ (L) | $Q$ (L/min) | $K_p$ | $\tau$ |
|---|---|---|---|---|
| brain | 1.4 | 0.7 | 1 | $2\unit{min}$ |
| muscle | 30 | 1 | 1 | $30\unit{min}$ |
| fat | 14 | 0.3 | 10 | $470\unit{min}$, about $8\unit{h}$ |

The right-hand graph solves the three equations together for one amount placed in $5\unit{L}$ of blood, with nothing eliminated. The brain fills first and then *loses* the drug again as muscle and fat take it from the blood. This is **redistribution**. It is why the effect of some lipid-soluble anaesthetics given into a vein can end within minutes, long before the body has eliminated them.

**Check.** In the end the amounts must stand in the ratio of the products $K_pV_T$: $5 : 1.4 : 30 : 140$. The total is $176.4$, so fat holds $140/176.4 = 79\,\%$ and muscle $17\,\%$, as the curves show.

## Distribution limited by the barrier

If the capillary wall is tight, flow no longer decides. Along a capillary let the drug leave in proportion to its concentration, with a total permeability times area $PS$ and an empty tissue outside. Then $Q\,\dd C = -C\,\dd(PS)$, which integrates to $C_\text{end} = C_b\,e^{-PS/Q}$. The rate of uptake is

$$
Q\,(C_b - C_\text{end}) = Q\,C_b\left(1 - e^{-PS/Q}\right).
$$

*Limits:* for $PS \gg Q$ it is $QC_b$, set by flow alone. For $PS \ll Q$ it is $PS\,C_b$, set by the wall, and more blood brings no more drug.

The extreme case is the **blood–brain barrier**. Its capillary cells are joined by tight junctions, so a drug must go *through* the cells. Small, uncharged, lipid-soluble molecules can; charged and large ones hardly; and P-glycoprotein and related pumps expel many that would otherwise pass. It is often stated that over $98\,\%$ of small-molecule drugs do not enter the brain in useful amounts. Some medicines get in on a carrier, LAT1, whose normal passengers are large amino acids and thyroid hormones.

## Common mistakes and limits

- **"Acids are absorbed in the stomach, bases in the intestine."** The equation describes shares, not rates. Area and time favour the intestine for both.
- **"The charged form never crosses."** It crosses much more slowly, not never, and carriers may take it.
- **"Once absorbed, a drug is evenly spread."** Fat, muscle and brain can differ greatly.
- **"High level in blood means high level at the target."** Only drug *not* bound to plasma proteins crosses membranes, and barriers and pumps may keep the two apart.
- The gut pH values vary with meals, age and other medicines. The tissue model leaves out elimination, protein binding and all other organs.

## Place in the wiki

This page applies [Membrane transport](../../physiology/cell-physiology/membrane-transport.md) to medicines. *Volume of distribution and protein binding* turns distribution into one measurable number. *Drug metabolism* and *Renal drug excretion* describe how drugs leave; ion trapping returns there, in the urine. *Blood–brain barrier* treats that border in its own right.
