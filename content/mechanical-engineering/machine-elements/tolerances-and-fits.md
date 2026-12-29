---
id: mechanical-engineering/machine-elements/tolerances-and-fits
title: "Tolerances and fits"
summary: "Dimensional limits, clearance and interference fits, tolerance grades, and how tolerances add up in an assembly."
prerequisites: [experimental-methods/measurement-and-uncertainty/random-and-systematic-errors]
tags: [tolerance, fits, interference, manufacturing, stack-up]
aliases: [tolleranze dimensionali, accoppiamenti con gioco e con interferenza, catena di tolleranze]
references:
  - title: Engineering fit
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Engineering_fit
    license: CC-BY-SA-4.0
    note: "Checked: types of fit, hole and shaft basis, letter codes, and the 50 mm limits of holes H7 and H8 and shafts f7, k6 and p6."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Ask a workshop for a hundred shafts of diameter 50 mm and you will receive a hundred slightly different shafts. Tools wear, metal warms up, and every machine has some play. The scatter cannot be removed, only made smaller, and making it smaller costs money. So a drawing does not ask for one size. It gives two limits, and any part between them is accepted. The distance between the limits is the **tolerance**. When two parts go together, the position of their two tolerance zones decides whether they slide, or must be pressed into each other. This relation is the **fit**. Good limits allow a shaft made in one factory to go into a hub made in another without filing or sorting.

## Limits, deviations and grades

The **nominal size** $D$ is the size from which the limits are measured. The **upper deviation** is the largest permitted size minus the nominal size, and the **lower deviation** is the smallest permitted size minus the nominal size. Both carry a sign and are usually given in micrometres. The tolerance is their difference and is always positive.

In the ISO system a zone is written with a letter and a number, such as H7 or f7. Capital letters are for holes, small letters for shafts. The letter fixes the *position* of the zone relative to the nominal size. The number is the **grade** and fixes its *width*. A larger grade number means a wider zone, which is easier to make.

A big part is harder to hold to a given error than a small one, so for one grade the tolerance grows with size. For nominal sizes up to 500 mm the standard values come from a tolerance unit $i$, in micrometres:

$$
i = 0.45\,D^{1/3} + 0.001\,D ,
$$

where $D$, in millimetres, is the geometric mean of the ends of a size range. The equation is empirical, and its coefficients hold only for these units. Grade IT6 is $10\,i$, IT7 is $16\,i$ and IT8 is $25\,i$. For the range from 30 to 50 mm, $D = \sqrt{30\times50} = 38.7\unit{mm}$ and $i = 1.56\unit{\mu m}$. The three grades are then $15.6$, $25.0$ and $39.0\unit{\mu m}$, and the tables list $16$, $25$ and $39$.

## Three kinds of fit

Let $D_\text{h}$ be the actual diameter of the hole and $d_\text{s}$ that of the shaft. The **clearance** is $c = D_\text{h} - d_\text{s}$. If it is negative, its size $\delta = -c$ is the **interference**. The extreme values follow from the limits:

$$
c_\text{max} = D_\text{h,max} - d_\text{s,min}, \qquad
c_\text{min} = D_\text{h,min} - d_\text{s,max} .
$$

Subtracting them shows that the possible variation of the clearance equals the sum of the two tolerances:

$$
c_\text{max} - c_\text{min} = (D_\text{h,max} - D_\text{h,min}) + (d_\text{s,max} - d_\text{s,min}) .
$$

- **Clearance fit:** $c_\text{min} \ge 0$. The shaft can turn or slide in every accepted pair.
- **Interference fit:** $c_\text{max} \le 0$. The parts must be pressed together, or the hub heated.
- **Transition fit:** $c_\text{min} < 0 < c_\text{max}$. Some pairs have a small clearance and others a small interference.

In the **hole basis** system the hole has the letter H, whose lower deviation is zero, and the fit is chosen through the shaft. This is common because holes are often finished with tools of fixed size, while a shaft can be ground to any diameter. For a nominal size of 50 mm:

| Fit | Hole ($\mathrm{\mu m}$) | Shaft ($\mathrm{\mu m}$) | Clearance ($\mathrm{\mu m}$) | Kind |
|---|---|---|---|---|
| H7/f7 | $0$ to $+25$ | $-50$ to $-25$ | $+25$ to $+75$ | clearance |
| H7/h6 | $0$ to $+25$ | $-16$ to $0$ | $0$ to $+41$ | clearance |
| H7/k6 | $0$ to $+25$ | $+2$ to $+18$ | $-18$ to $+23$ | transition |
| H7/p6 | $0$ to $+25$ | $+26$ to $+42$ | $-42$ to $-1$ | interference |

![Left: tolerance zones of a hole H7 and four shafts at nominal size 50 mm, as deviations in micrometres. A shaft zone below zero always gives clearance with this hole; one above the dotted line always gives interference. Right: distribution of the gap in the four-part assembly of the example, with the statistical and the worst-case limits.](../../../figures/mechanical-engineering/machine-elements/fits-and-tolerance-stack.svg)

## What an interference fit can carry

Press a solid shaft into a hub of outer diameter $D_\text{o}$, both of the same elastic material with modulus $E$ and Poisson's ratio $\nu$. A contact pressure $p$ appears at the common diameter $d$. A solid shaft under uniform pressure has equal stresses $-p$ in all directions of its cross-section, so its radius shrinks by $(1-\nu)\,pd/(2E)$. A thick ring under internal pressure expands, by Lamé's solution, by

$$
\frac{pd}{2E}\left(\frac{D_\text{o}^2 + d^2}{D_\text{o}^2 - d^2} + \nu\right) .
$$

The two radial movements together must absorb half the diametral interference, $\delta/2$. In the sum $\nu$ cancels:

$$
\frac\delta2 = \frac{pd}{2E}\cdot\frac{2D_\text{o}^2}{D_\text{o}^2 - d^2}
\quad\Rightarrow\quad
p = \frac{E\,\delta}{2d}\left(1 - \frac{d^2}{D_\text{o}^2}\right) .
$$

With friction coefficient $\mu$ and contact length $b$, the largest torque before slipping is pressure times area times friction times lever arm: $T = \mu p\,(\pi d b)\,d/2$.

**Example.** A steel hub, $D_\text{o} = 100\unit{mm}$ and $b = 60\unit{mm}$, sits on a 50 mm shaft with fit H7/p6. Take $E = 206\unit{GPa}$ and $\mu = 0.12$. The greatest interference, $42\unit{\mu m}$, gives $p = 64.9\unit{MPa}$ and $T = 1830\unit{N\,m}$. The smallest, $1\unit{\mu m}$, gives $1.5\unit{MPa}$ and only $44\unit{N\,m}$. Both assemblies obey the drawing, and one holds 42 times more than the other. A design must rely on the smallest value, and check the hub stress at the largest. If the torque must pass by friction alone, a shaft zone further above the hole is needed.

To assemble the tightest pair without force, heat the hub until it has, say, $20\unit{\mu m}$ of clearance. The bore must grow by $62\unit{\mu m}$. With an expansion coefficient $12\times10^{-6}\unit{K^{-1}}$, [thermal expansion](../../thermodynamics/temperature-and-heat/thermal-expansion.md) requires $\Delta T = 0.062/(50\times12\times10^{-6}) = 103\unit{K}$.

## How tolerances add up

An assembly forms a chain of dimensions. Let the gap be $g = \sum a_i x_i$, where the $x_i$ are the lengths and each $a_i$ is $+1$ or $-1$. Each length may vary by $\pm t_i$ about its middle value. Two estimates of the variation of $g$ are in use.

**Worst case.** All parts sit at their least favourable limits together, so $t_g = \sum t_i$. No accepted set of parts can exceed this.

**Statistical.** If the lengths are independent, their variances add, as for [independent random errors](../../experimental-methods/measurement-and-uncertainty/random-and-systematic-errors.md). If each $t_i$ is the same multiple of its standard deviation, then

$$
t_g = \sqrt{\sum t_i^2} .
$$

This is the rule used in [error propagation](../../experimental-methods/measurement-and-uncertainty/error-propagation.md). For $N$ equal tolerances the worst case is $Nt$ and the statistical value $\sqrt N\,t$.

**Example.** A hub and two spacers sit between the walls of a housing. The housing opening is $80.20 \pm 0.08\unit{mm}$, the hub $50 \pm 0.06$ and each spacer $15 \pm 0.04$. The middle gap is $80.20 - 50 - 15 - 15 = 0.20\unit{mm}$. The worst case is $\pm(0.08 + 0.06 + 0.04 + 0.04) = \pm0.22\unit{mm}$: the gap could reach $-0.02\unit{mm}$, and such a set does not fit. The statistical estimate is $\pm\sqrt{0.0132} = \pm0.115\unit{mm}$, so the gap is expected between $0.085$ and $0.315\unit{mm}$. If each $t_i$ equals three standard deviations of a centred normal distribution, the gap has $\sigma_g = 0.038\unit{mm}$. Zero gap is then $5.2$ standard deviations away, with a probability of about $10^{-7}$.

## Common mistakes and limits

- **Adding statistically what is systematic.** A worn tool shifts a whole batch the same way. The square-root rule covers random, independent, centred variation. A shift of the mean adds directly.
- **Tightening everything.** The largest tolerances dominate a sum of squares. Halving one spacer's $\pm0.04$ changes the total only from $0.115$ to $0.110\unit{mm}$.
- **Reading H7/p6 as one interference.** It is a range, here from $1$ to $42\unit{\mu m}$.
- **Forgetting temperature and shape.** Parts that warm differently change their fit. A shaft can have the right diameter everywhere and still be bent, which is why drawings also carry geometrical tolerances.
- **Checking the formulas.** In $p$, the ratio $\delta/d$ is a pure number, so $p$ has the unit of $E$. As $D_\text{o} \to d$ the hub becomes a thin ring that cannot grip, and $p \to 0$. The formula also assumes elastic behaviour and smooth surfaces.

The clearance chosen here sets the film thickness in [hydrodynamic lubrication](hydrodynamic-lubrication.md), where $c$ denotes the *radial* clearance, half of the one used here. Fits hold [rolling bearings](rolling-bearings.md) on their [shafts](shaft-design.md). Whether a process can hold a tolerance is judged with [statistical process control](../manufacturing-and-reliability/statistical-process-control.md).
