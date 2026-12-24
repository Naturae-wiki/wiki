---
id: pharmacology/pharmacokinetics/bioavailability-and-first-pass-effect
title: "Bioavailability and the first-pass effect"
summary: "The fraction of an administered drug that reaches the systemic circulation unchanged, and how routes of administration and metabolism in the gut wall and liver before it gets there reduce it."
prerequisites: [pharmacology/pharmacokinetics/drug-absorption-and-distribution]
tags: [pharmacology, pharmacokinetics, bioavailability, first-pass, liver, cyp3a4]
aliases: [biodisponibilità, effetto di primo passaggio, metabolismo di primo passaggio]
references:
  - title: "Bioavailability"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bioavailability"
    license: "CC-BY-SA-4.0"
    note: "Definition, absolute and relative bioavailability from areas under the curve, influences, bioequivalence limits, theophylline above 100 %."
  - title: "First pass effect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/First_pass_effect"
    license: "CC-BY-SA-4.0"
    note: "Sites of first-pass loss, drugs affected, routes that avoid it, reduced liver function, variation between people."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Swallow a drug, and only part of it may ever reach the body at large. Some stays in the gut. Some is destroyed while crossing the gut wall. What remains flows straight to the liver, the main chemical workshop of the body, which may destroy more. Only the survivors enter the general circulation.

The picture to keep in mind is a traveller who must pass three customs posts, each of which keeps a share of the luggage. The share that comes out at the end is the **bioavailability**. The losses at the second and third posts are the **first-pass effect**: metabolism that happens before the drug has gone round the body even once.

## Definitions

**Bioavailability**, $F$, is the fraction of the administered drug that reaches the systemic circulation unchanged. For an injection into a vein $F = 1$ by definition.

- **Absolute** bioavailability compares a route with the intravenous one.
- **Relative** bioavailability compares two forms of the same drug by a route other than the vein, for example two tablets.

Bioavailability says *how much* arrives. *How fast* it arrives is a separate matter, visible in the peak concentration and in the time at which it occurs.

## Measuring it: the area under the curve

After entering the blood, drug is removed at a rate $CL \cdot C$, where $C$ is the concentration in plasma and $CL$ the **clearance**, the volume of plasma freed of drug per unit time. Assume that $CL$ is constant. Over the whole time everything that reached the circulation is also removed, so

$$
\text{amount that arrived} = \int_0^\infty CL\,C\,\dd t = CL \cdot AUC ,
$$

where $AUC$ is the area under the curve of $C$ against time. The amount that arrived is also $F D$, with $D$ the dose. Write this for the mouth and for the vein:

$$
F D_\text{oral} = CL \cdot AUC_\text{oral}, \qquad D_\text{iv} = CL \cdot AUC_\text{iv} .
$$

If the clearance is the same on both occasions, division removes it:

$$
F = \frac{AUC_\text{oral}/D_\text{oral}}{AUC_\text{iv}/D_\text{iv}} .
$$

The peak does not appear in this formula. Slow absorption lowers the peak and stretches the curve, but leaves the area unchanged as long as the same amount gets in.

## Three posts in series

Let $F_a$ be the fraction that is absorbed into the gut wall, $F_g$ the fraction of this that survives the wall, and $F_h$ the fraction of this that survives the liver. Each acts on what the last one let through, so they multiply:

$$
F = F_a \, F_g \, F_h .
$$

- **$F_a$, the lumen.** The drug may not dissolve, may not [cross the membrane](drug-absorption-and-distribution.md), or may be destroyed first. Insulin, a protein, is digested. Benzylpenicillin is largely destroyed by acid.
- **$F_g$, the gut wall.** Its cells contain the enzyme **CYP3A4**. The pump **P-glycoprotein** pushes some drugs back into the lumen.
- **$F_h$, the liver.** Blood from the stomach and intestine collects in the **portal vein** and passes through the liver before it reaches the heart.

Drugs with a marked first-pass effect include propranolol, lidocaine, morphine and glyceryl trinitrate.

## Why some drugs are lost and others not

Let blood flow through the liver at rate $Q$, enter at concentration $C_\text{in}$ and leave at $C_\text{out}$. Treat the liver as one well-stirred vessel in balance with the blood that leaves. Its enzymes then remove drug at the rate $f_u\,CL_\text{int}\,C_\text{out}$, where $f_u$ is the fraction not bound to blood proteins and $CL_\text{int}$, the **intrinsic clearance**, expresses the power of the enzymes. In a steady state, what is removed equals what disappears from the blood:

$$
Q\,(C_\text{in} - C_\text{out}) = f_u\,CL_\text{int}\,C_\text{out} .
$$

Collect the terms with $C_\text{out}$ and divide:

$$
F_h = \frac{C_\text{out}}{C_\text{in}} = \frac{Q}{Q + f_u\,CL_\text{int}} = \frac{1}{1+x}, \qquad x = \frac{f_u\,CL_\text{int}}{Q} .
$$

**Limits.** If the enzymes are weak, $x \to 0$ and $F_h \to 1$. If they are very strong, $F_h \approx 1/x$: little passes, and that little is sensitive to every change. Compare what happens when the enzymes are half blocked, with $Q$ unchanged:

| | $x$ | $F_h$ before | $F_h$ after halving $x$ | Rise |
|---|---|---|---|---|
| Weakly extracted | 0.1 | 0.91 | 0.95 | 5 % |
| Strongly extracted | 9 | 0.10 | 0.18 | 82 % |

This is one reason why drugs with a large first-pass effect can vary much from person to person when swallowed, and why their interactions can be large.

## Worked example: midazolam

Midazolam, a sedative, is broken down by CYP3A enzymes in both gut wall and liver. [Gorski and colleagues](https://doi.org/10.1016/S0009-9236(98)90146-1) studied it in 16 volunteers, before and after clarithromycin, which inhibits these enzymes. The urine measurements indicated that absorption into the gut wall was complete, $F_a = 1$. The mean values were:

| | $F_g$ | $F_h$ | Product | $F$ reported |
|---|---|---|---|---|
| Midazolam alone | 0.42 | 0.74 | 0.31 | 0.31 |
| With clarithromycin | 0.83 | 0.90 | 0.75 | 0.75 |

- The drug alone was *completely absorbed*, yet less than a third arrived. More was lost in the gut wall (58 % of what entered) than in the liver (26 % of what came to it).
- With the inhibitor, $F$ rose by $0.75/0.31 = 2.4$ times: twofold in the gut wall and 1.2-fold in the liver.
- Clearance fell too, from about 28 to 10 L/h, a factor of 2.8. Since $AUC = FD/CL$, the area after the same swallowed amount should rise by about $2.4 \times 2.8 \approx 7$ times, but after an injection only 2.8 times.

**A second study agrees.** The same group [repeated the experiment](https://doi.org/10.1111/j.1365-2125.2007.02970.x) in 16 people aged 65 to 75. The inhibitor raised $F_g$ from 0.47 to 0.79, $F_h$ from 0.73 to 0.91 and $F$ from 0.34 to 0.72. The area rose 8.0-fold for the swallowed drug and 3.2-fold for the injected drug, close to the 7 and 2.8 estimated above.

![Left: share of swallowed midazolam that is left. Alone: 100 percent enters the gut wall, 42 is left after it and 31 after the liver. With an inhibitor of CYP3A: 100, 83 and 75. Right: computed concentration curves for the same amount of a drug with a bioavailability of 0.31. Given into a vein it starts at 100 percent and falls, with area 250; swallowed, it rises to a peak of about 21 percent near 1 hour and falls, with area 78. The ratio of the areas is 0.31.](../../../figures/pharmacology/pharmacokinetics/first-pass-losses.svg)

**Check.** The right-hand curves are computed, not measured, for a drug eliminated at $0.4$ per hour and absorbed at $2$ per hour. The areas in per cent times hours are $100/0.4 = 250$ and $0.31 \times 250 = 77.5$, whatever the speed of absorption. The ratio returns $F$.

A similar case is grapefruit juice, which blocks CYP3A4 in the gut wall. In [a study of ten volunteers](https://doi.org/10.1067/mcp.2001.113185) diluted grapefruit juice raised the area for swallowed felodipine by 93 % compared with ordinary orange juice, and left the half-life unchanged. That is what one expects from a change in first-pass loss and not in later elimination.

## Ways round the liver

| Route | First pass through the liver |
|---|---|
| Vein, muscle, under the skin | avoided |
| Under the tongue, through the skin | avoided for the part absorbed there |
| Inhaled | avoided for the part absorbed in the lung; swallowed drug is not spared |
| Rectum | partly avoided, and variable |
| Mouth, swallowed | applies to nearly all that is absorbed from the stomach and small intestine |

Avoiding the first pass does not make $F = 1$: a drug may still fail to cross the skin, or be broken down where it was placed.

A **prodrug** turns the matter round. It is given in an inactive form and converted in the body, in some cases by the first pass itself. A low bioavailability of the parent drug then does not mean a weak effect. Active metabolites, as with morphine, have a similar consequence.

## When the liver is diseased

In **cirrhosis** there is less enzyme, and some portal blood passes the liver through side channels. A drug that is normally lost in large part may then arrive almost whole. In [a small study](https://doi.org/10.1097/00005344-199219001-00028) with six patients, the bioavailability of the S-form of carvedilol was 71 %, against the 15 % that the authors quote as usual. They thought that side channels were the probable cause. So large a rise is possible only because the first-pass loss is normally large.

## Misconceptions and limits

- *"Bioavailability means absorption."* Midazolam shows the difference.
- *"Low bioavailability means a bad drug."* A constant loss can be allowed for in the design of the product. *Variable* loss is the harder problem.
- *"$F$ is a fixed property of the molecule."* It depends on the product, food, other drugs, genes and disease, and published values are averages.
- *"$F$ cannot exceed 100 %."* The true fraction cannot, but the ratio of areas can if clearance differs between the two occasions or if drug given into a vein is partly lost in the lungs first.
- *"Bioequivalent means identical."* It is a statistical statement. Regulators commonly ask that the 90 % confidence interval for the ratio of mean areas, and of mean peaks, lie within 80 to 125 %.
- **Limits.** The formula for $F$ needs a constant clearance, and fails if enzymes are saturated. The well-stirred liver is a simplification.

## Place in the wiki

This page follows the drug from the gut, where [drug absorption and distribution](drug-absorption-and-distribution.md) leaves it, to the general circulation. *Drug metabolism* describes the enzymes, *clearance and half-life* what happens afterwards, and *drug interactions* the consequences of blocking or increasing them. What the drug does once it arrives belongs to [drug–receptor interactions](../pharmacodynamics/drug-receptor-interactions.md).
