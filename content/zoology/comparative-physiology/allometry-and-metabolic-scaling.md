---
id: zoology/comparative-physiology/allometry-and-metabolic-scaling
title: "Allometry and metabolic scaling"
summary: "How metabolic rate and other traits change with body mass, Kleiber's law, log-log plots and the debate on the exponent."
prerequisites: [physiology/homeostasis/energy-balance-and-metabolic-rate, cell-biology/organelles-and-compartments/cell-size-and-surface-to-volume-ratio]
tags: [zoology, comparative-physiology, allometry, metabolic-rate, scaling]
aliases: [allometria, legge di Kleiber, scala metabolica]
references:
  - title: "Sizing up allometric scaling theory"
    author: "V. M. Savage, E. J. Deeds, W. Fontana"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC2518954/"
    license: "CC-BY-4.0"
    note: "Network model: 3/4 only for infinite size, approached from below when branching preserves area; 0.81 for the full model; maximal rate 0.88; heart-rate exponents."
  - title: "How Metabolic Rate Relates to Cell Size"
    author: "D. S. Glazier"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC9332559/"
    license: "CC-BY-4.0"
    note: "Mean scaling exponents of fishes, amphibians, reptiles, birds and mammals; lack of consensus on the cause; lower metabolic level of ectotherms."
  - title: "Mass, phylogeny, and temperature are sufficient to explain differences in metabolic scaling across mammalian orders?"
    author: "E. M. Griebeler, J. Werner"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC5167101/"
    license: "CC-BY-4.0"
    note: "519 mammal species: exponent between 2/3 and 3/4 with temperature and phylogeny corrected; differences between orders; curvature depends on the method."
  - title: "Kleiber's law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kleiber%27s_law"
    license: "CC-BY-SA-4.0"
    note: "Kleiber 1932, coefficient 70 kcal/day or 3.4 W, Rubner 1883 and the surface law, assumptions of the network model, curvature."
  - title: "Biology 2e, Animal Form and Function"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66611/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definitions of basal and standard metabolic rate; human basal rates used as a comparison."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An elephant eats far more than a mouse, but far less than an elephant's weight of mice. Doubling the body mass of a mammal does not double the energy it needs at rest; it multiplies it by about 1.7. **Allometry** is the study of how traits change with body size when they do not simply grow in proportion to it. The picture to keep in mind is a straight line on a graph with logarithmic axes, whose slope says how a trait responds to size. This page explains how to read that line, applies it to metabolic rate, and shows why its slope is still debated.

## Power laws and log-log plots

Many traits $Y$ follow, approximately and over a wide range of body mass $M$, a power law

$$
Y = a\,M^{b} .
$$

The **scaling exponent** $b$ has no units. The coefficient $a$ is the value of $Y$ at one unit of mass, so its number depends on the units chosen. Taking logarithms of both sides gives

$$
\log Y = \log a + b \log M ,
$$

a straight line of slope $b$ and intercept $\log a$. That is why data that span a mouse and an elephant are drawn on log-log axes: small animals are not squashed into a corner, and the exponent can be read as a slope.

Only the exponent matters for ratios. If one animal is $k$ times heavier than another, then

$$
\frac{Y_2}{Y_1} = \frac{a\,(kM)^b}{a\,M^b} = k^b .
$$

- $b = 1$ is **isometry** (for a trait measured as mass, volume or power): the trait is a fixed fraction of the body. Blood volume in mammals is close to this.
- $0 < b < 1$: the trait grows, but more slowly than the body.
- $b < 0$: the trait falls as the body grows.

What counts as "in proportion" depends on the trait. For bodies of the same shape and density, a length $L$ scales as $M^{1/3}$, because $M \propto L^3$, and an area as $L^2 \propto M^{2/3}$. An area with $b = 2/3$ therefore shows no change of shape.

## Kleiber's law

Rates must be compared under the same conditions. For birds and mammals this is the *basal* metabolic rate, described in [energy balance and metabolic rate](../../physiology/homeostasis/energy-balance-and-metabolic-rate.md). For animals whose temperature follows the surroundings, it is the **standard metabolic rate**, at rest, fasting and at a stated temperature.

In 1932 Max Kleiber reported that the resting rate $B$ of mammals varied roughly as the three-quarters power of mass. **Kleiber's law** is commonly written

$$
B \approx 3.4\,M^{0.75} ,
$$

with $B$ in watts and $M$ in kilograms, or about $70\,M^{0.75}$ in $\mathrm{kcal/day}$. Dividing by $M$ gives the **mass-specific rate**, the power used by each kilogram:

$$
\frac{B}{M} \approx 3.4\,M^{-0.25} .
$$

The two statements are one law seen from two sides: a larger mammal spends more in total and less per kilogram.

![Two graphs with logarithmic axes. Left: resting power B against body mass M. The solid Kleiber line of slope 3/4 runs between a dashed line of slope 1 and a dotted line of slope 2/3, all three meeting at 1 kilogram; the dots on it are the values predicted for a mouse, a cat, a human and an elephant. The lines of slope 3/4 and 2/3 stay close together over the whole range. Right: predicted power per kilogram falls along a line of slope minus 1/4, from 9 watts per kilogram for the mouse to 0.43 for the elephant.](../../../figures/zoology/comparative-physiology/kleiber-log-log.svg)

## Worked example: mouse, human, elephant

Take masses of $0.02$, $70$ and $4000\unit{kg}$. For the human,

$$
B = 3.4 \times 70^{0.75} = 3.4 \times 24.2 = 82\unit{W} .
$$

| | $M$ (kg) | $B$ (W) | $B/M$ (W/kg) |
|---|---|---|---|
| mouse | 0.02 | 0.18 | 9.0 |
| human | 70 | 82 | 1.2 |
| elephant | 4000 | 1710 | 0.43 |

The elephant is $200\,000$ times heavier than the mouse, but the law gives it only $200\,000^{0.75} \approx 9500$ times the power. Each gram of mouse runs about $21$ times faster than each gram of elephant.

**Check against measurement.** For $70\unit{kg}$ the other form of the law gives $70 \times 24.2 \approx 1690\unit{kcal/day}$. Textbook basal rates are $1600$ to $1800\unit{kcal/day}$ for men and $1300$ to $1500$ for women, who are lighter on average. The agreement is good for a line drawn through all mammals, but such a line cannot replace a measurement on one person or one species.

**Heart rate.** Suppose oxygen delivery must follow $M^{0.75}$, and the blood pumped per beat follows heart size, $M^{1}$. Then the beats per minute should follow $M^{0.75}/M^{1} = M^{-0.25}$, and fits to mammals over six orders of magnitude of mass do give about $-0.25$, though fits to the small species alone are steeper. From a human value of $70$ per minute, a $20\unit{g}$ mouse should have $70 \times 3500^{0.25} \approx 540$, and a $4000\unit{kg}$ elephant about $25$.

## Where could the exponent come from?

**Surface area gives 2/3.** The oldest argument starts from the falling [surface-to-volume ratio](../../cell-biology/organelles-and-compartments/cell-size-and-surface-to-volume-ratio.md) of larger bodies. A warm animal loses heat through its surface, $A \propto M^{2/3}$. If temperature is steady, production equals loss, so $B \propto M^{2/3}$, provided that all the animals have the same shape, the same body temperature and the same heat loss per unit area. The idea goes back to Max Rubner in 1883 and was tested on dogs. The weak points are those conditions, since large mammals can carry thicker fur, and the fact that animals which do not heat themselves also have exponents below $1$.

**Supply networks give 3/4.** West, Brown and Enquist proposed that metabolism is limited by the branching vessels that supply the tissues. A simplified version runs as follows.

1. Every vessel splits into $n$ daughters, $N$ times, ending in $n^N$ capillaries. Capillaries have the same size in all species, so $B \propto n^N$.
2. The network fills the body volume, which makes each daughter shorter than its parent by a factor $n^{-1/3}$.
3. Total cross-section is preserved at each branching, so each level has the same total area. The blood volume of a level is area times length, and it therefore grows by $n^{1/3}$ for each step from the capillaries towards the heart.
4. Adding the levels, $V_\text{blood} \propto n^N\left(1 + n^{1/3} + \dots + n^{N/3}\right)$. For large $N$ the last terms dominate, and $V_\text{blood} \propto n^N \times n^{N/3} = (n^N)^{4/3}$.
5. If blood is a fixed fraction of the body, $M \propto V_\text{blood} \propto B^{4/3}$, that is $B \propto M^{3/4}$.

The result holds only in the limit of many levels. Evaluating the sum in step 4 for $n = 2$ gives a local exponent of $0.69$ at $5$ levels, $0.734$ at $10$ and $0.749$ at $20$. The full model also treats the smallest vessels, where friction dominates and total cross-section increases; for the sizes of real mammals it then predicts about $0.81$, which is higher than most data.

The model has serious critics. At rest, demand by the tissues rather than supply seems to set the rate. If supply were the limit, the *maximal* rate should have the same exponent, yet a value of about $0.88$ has been reported for mammals. Other authors look to demand, to cell size, or to several causes acting together. No single explanation is accepted.

## Why the exponent is hard to settle

Compare the two candidates over a range of masses $k$. Their predictions drift apart by $k^{3/4 - 2/3} = k^{1/12}$. Over a tenfold range that is a factor of $1.21$; even from mouse to elephant it is only $2.8$. Species of equal mass differ considerably around any fitted line, so the answer depends on which species are included and on how the fit is made:

- **Shared ancestry.** Related species resemble each other and are not independent points. Statistical methods must allow for the evolutionary tree.
- **Body temperature.** It differs between species and affects the rate.
- **Curvature.** Some analyses find that the mammalian line bends slightly upwards, so that no single slope describes it.

A study of $519$ mammal species that allowed for ancestry and temperature found a slope between $2/3$ and $3/4$ for mammals as a whole, with different exponents in different orders. Other groups differ again: one compilation gives mean exponents of about $0.64$ for birds, $0.68$ for mammals, $0.76$ for reptiles and $0.88$ for both fishes and amphibians.

The coefficient $a$ varies too. At equal mass, fishes, amphibians and reptiles, which mostly do not heat themselves, lie far below birds and mammals.

## Common mistakes and limits

- **"Large animals have a slow metabolism."** Per kilogram, yes; in total they use more.
- **"A straight log-log line means a precise law."** Logarithmic axes shrink scatter. A point that looks close to the line may lie a factor of two away from it.
- **"The line predicts growth within a species."** Kleiber's line compares adults of different species. Exponents among individuals, or during growth, need not match it.
- **"3/4 is a law of nature."** It is a useful summary for mammals over wide ranges of mass, not a constant shared by all animals.
- **Extrapolation.** An empirical power law says nothing reliable beyond the masses to which it was fitted.

## Connections

This page combines the [metabolic rate](../../physiology/homeostasis/energy-balance-and-metabolic-rate.md) of one body with the geometry of [surface and volume](../../cell-biology/organelles-and-compartments/cell-size-and-surface-to-volume-ratio.md). *Ectothermy and endothermy* explains why animals of the same mass can differ so widely in the coefficient $a$, and why small endotherms live on a tight energy budget. *Animal locomotion* applies the same log-log reasoning to the cost of moving.
