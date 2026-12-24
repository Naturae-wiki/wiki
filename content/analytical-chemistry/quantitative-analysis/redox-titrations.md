---
id: analytical-chemistry/quantitative-analysis/redox-titrations
title: "Redox titrations"
summary: "Titration curves from the Nernst equation, redox indicators, and the use of permanganate, dichromate and iodine."
prerequisites: [physical-chemistry/electrochemistry/nernst-equation, general-chemistry/equilibrium-acids-and-bases/acid-base-titrations]
tags: [analytical-chemistry, redox-titration, nernst-equation, permanganate, iodometry, redox-indicator]
aliases: ["Titolazioni redox", "Permanganometria", "Iodometria"]
references:
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "Standard potentials of the iron, cerium, permanganate, dichromate, iodine, chlorine and copper(II)/copper(I) couples."
  - title: "Chemistry 2e, Solubility Products"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68868/index.cnxml"
    license: "CC-BY-4.0"
    note: "Solubility product of copper(I) iodide."
  - title: "Redox indicator"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Redox_indicator"
    license: "CC-BY-SA-4.0"
    note: "Need for a fast reversible couple, metal complexes of phenanthroline and bipyridine, pH dependence of organic indicators."
  - title: "Ferroin"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ferroin"
    license: "CC-BY-SA-4.0"
    note: "Potential of 1.06 V in 1 mol/L sulfuric acid, red reduced form, fast reversible one-electron change, use with cerium(IV)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In an [acid-base titration](../../general-chemistry/equilibrium-acids-and-bases/acid-base-titrations.md) protons are handed over, and the pH jumps when the last acid is gone. In a redox titration electrons are handed over. The titrant is an oxidant (or a reductant) of known concentration, and the quantity that jumps is the potential of an inert electrode, such as a platinum wire, dipped in the solution.

The parallel is close. While some of the reductant is left, the solution contains both forms of its couple, and the potential is held near the standard potential of that couple, just as a buffer holds the pH near $\mathrm{p}K_\text{a}$. When it is used up, the potential leaps to the region of the titrant's couple. The larger the distance between the two standard potentials, the larger the leap.

## Two couples, one potential

Take iron(II) titrated with cerium(IV) in strong acid:

$$
\mathrm{Fe^{2+} + Ce^{4+} \rightarrow Fe^{3+} + Ce^{3+}}
$$

The solution now holds two couples, each with its own [Nernst equation](../../physical-chemistry/electrochemistry/nernst-equation.md). At $25\unit{^\circ C}$, writing $s = 2.303RT/F = 0.05916\unit{V}$ and concentrations for activities,

$$
E = E_1^\circ + s\log\frac{[\mathrm{Fe^{3+}}]}{[\mathrm{Fe^{2+}}]}, \qquad
E = E_2^\circ + s\log\frac{[\mathrm{Ce^{4+}}]}{[\mathrm{Ce^{3+}}]}
$$

with $E_1^\circ = +0.771\unit{V}$ and $E_2^\circ = +1.61\unit{V}$. After each addition the reaction reaches equilibrium. The driving force is then zero, so both couples have *the same* potential $E$, and either equation may be used. One chooses the more convenient one.

The equilibrium constant tells whether the reaction is complete enough. Equating the two expressions gives $\log K = (E_2^\circ-E_1^\circ)/s = 14.2$. To convert $99.9\%$ of the iron at equivalence, when $[\mathrm{Fe^{3+}}]/[\mathrm{Fe^{2+}}]$ and $[\mathrm{Ce^{3+}}]/[\mathrm{Ce^{4+}}]$ are both about $10^3$, $K = 10^6$ suffices. This needs a difference of $6s = 0.35\unit{V}$ for a one-electron reaction.

## The curve

Let $\tau$ be the amount of titrant divided by the amount needed for equivalence.

**Before equivalence** ($0<\tau<1$) practically all the added cerium has been reduced. A fraction $\tau$ of the iron is oxidised, so the iron equation gives

$$
E = E_1^\circ + s\log\frac{\tau}{1-\tau}
$$

At half-way, $\tau = 0.5$, $E = E_1^\circ$, the counterpart of $\mathrm{pH} = \mathrm{p}K_\text{a}$. At $\tau = 0$ the formula diverges to $-\infty$. This is not physical: traces of iron(III) are always present, and the starting potential is simply undefined.

**After equivalence** ($\tau>1$) the solution contains one part of cerium(III) and $\tau-1$ parts of cerium(IV), so

$$
E = E_2^\circ + s\log(\tau-1)
$$

and at $\tau = 2$, $E = E_2^\circ$.

**At equivalence** neither ratio is known directly, but the two are linked. Add the two Nernst equations:

$$
2E = E_1^\circ + E_2^\circ + s\log\frac{[\mathrm{Fe^{3+}}][\mathrm{Ce^{4+}}]}{[\mathrm{Fe^{2+}}][\mathrm{Ce^{3+}}]}
$$

At equivalence the total amounts of iron and cerium are equal, and so are the amounts of the products: $[\mathrm{Fe^{3+}}]=[\mathrm{Ce^{3+}}]$, hence also $[\mathrm{Fe^{2+}}]=[\mathrm{Ce^{4+}}]$. The logarithm vanishes, and $E_\text{eq} = (0.771+1.61)/2 = 1.19\unit{V}$.

| $\tau$ | 0.10 | 0.50 | 0.99 | 0.999 | 1 | 1.001 | 1.01 | 2.00 |
|---|---|---|---|---|---|---|---|---|
| $E$ / V | 0.715 | 0.771 | 0.889 | 0.948 | 1.19 | 1.433 | 1.492 | 1.61 |

From $0.1\%$ before to $0.1\%$ after equivalence the potential rises by almost half a volt. The volume does not appear anywhere: for couples like these, with one ion on each side, dilution cancels, and the curve is the same for dilute and concentrated solutions.

![Calculated curves at 25 °C for iron(II) titrated with cerium(IV) (solid) and with permanganate at pH 0 (dashed). Both follow the iron couple up to equivalence and coincide there. The equivalence potentials are 1.19 V and 1.38 V: the cerium curve is symmetric, the permanganate curve is not. The shaded band is the range in which ferroin, with a potential of 1.06 V, changes colour.](../../../figures/analytical-chemistry/quantitative-analysis/redox-titration-curves-of-iron.svg)

## Unequal numbers of electrons: permanganate

In acid solution permanganate takes up five electrons:

$$
\mathrm{MnO_4^- + 8\,H^+ + 5\,Fe^{2+} \rightarrow Mn^{2+} + 5\,Fe^{3+} + 4\,H_2O}
$$

Its Nernst equation is

$$
E = E_2^\circ + \frac{s}{5}\log\frac{[\mathrm{MnO_4^-}][\mathrm{H^+}]^8}{[\mathrm{Mn^{2+}}]}, \qquad E_2^\circ = 1.507\unit{V}
$$

Multiply it by 5 and add the iron equation. At equivalence $[\mathrm{Fe^{3+}}] = 5[\mathrm{Mn^{2+}}]$ and $[\mathrm{Fe^{2+}}] = 5[\mathrm{MnO_4^-}]$, so the ratios cancel again, and only the acid remains:

$$
E_\text{eq} = \frac{E_1^\circ + 5E_2^\circ}{6} - \frac{8s}{6}\,\mathrm{pH}
$$

At $\mathrm{pH}\ 0$ this is $1.38\unit{V}$. The equivalence point is a mean *weighted by the numbers of electrons*. It lies near the top of the leap, not in the middle, because the five-electron branch is flatter. With $n_1 = n_2 = 1$ and no $\mathrm{H^+}$ the formula returns the cerium result.

The potential of permanganate depends strongly on acidity: each unit of pH lowers it by $8s/5 = 0.095\unit{V}$. In neutral or moderately basic solution the product is no longer $\mathrm{Mn^{2+}}$ but solid $\mathrm{MnO_2}$, with three electrons instead of five, and the calculation changes. Hence the rule to keep the solution strongly acidic.

## Seeing the end point

**The titrant itself.** Permanganate is so intensely coloured that the first drop in excess turns the solution pink, while $\mathrm{Mn^{2+}}$ is almost colourless.

**Redox indicators.** An indicator is a couple, $\mathrm{In_{ox}} + n\,\mathrm{e^-} \rightleftharpoons \mathrm{In_{red}}$, whose two forms have different colours. Its ratio follows the potential of the solution. If the eye needs a ratio of about ten to one, the change takes place within

$$
E = E_\text{In}^\circ \pm \frac{s}{n}
$$

This range must fall on the steep part of the curve. The complex of iron(II) with 1,10-phenanthroline, called ferroin, changes from red to pale blue at about $1.06\unit{V}$ in $1\unit{mol/L}$ sulfuric acid. In the figure its whole range corresponds to little more than $0.01\%$ of the titrant for either curve. The exchange of electrons must also be fast and reversible, which excludes many dyes. Organic indicators that take up protons with the electrons have a potential that shifts with pH.

**A specific reagent.** Starch forms a deep blue complex with iodine in the presence of iodide, and reveals traces of it.

**An electrode.** Recording $E$ itself needs no colour; the end point is the steepest point.

## The common titrants

- **Potassium permanganate** is strong and needs no indicator. It is not a primary standard, because its solutions slowly decompose and deposit $\mathrm{MnO_2}$. They must be standardised, for instance against sodium oxalate. Chloride is a problem: $E^\circ(\mathrm{Cl_2/Cl^-}) = 1.358\unit{V}$ lies below $1.507\unit{V}$, so permanganate can oxidise it and too much titrant is used.
- **Potassium dichromate** is weaker: $\mathrm{Cr_2O_7^{2-} + 14\,H^+ + 6\,e^- \rightarrow 2\,Cr^{3+} + 7\,H_2O}$, with $E^\circ = 1.232\unit{V}$. This is below the chlorine couple, so chloride is tolerated in moderately acid solution. It can be weighed as a pure, stable solid. Its orange colour is too weak to mark the end point against green $\mathrm{Cr^{3+}}$, so an indicator is used. Chromium(VI) compounds are toxic and carcinogenic, and this has reduced its use.
- **Iodine** is a mild oxidant, $E^\circ(\mathrm{I_2/I^-}) = 0.536\unit{V}$. Being in the middle of the table, it works both ways. Strong reductants can be titrated *with* iodine (**iodimetry**). Oxidants are made to react with an excess of iodide, and the iodine set free is titrated with thiosulfate (**iodometry**):

$$
\mathrm{I_2 + 2\,S_2O_3^{2-} \rightarrow 2\,I^- + S_4O_6^{2-}}
$$

## Worked examples

**Iron in an ore.** A sample of $0.3520\unit{g}$ is dissolved and all its iron is reduced to iron(II). It needs $24.35\unit{mL}$ of $0.02000\unit{mol/L}$ permanganate. The amount of permanganate is $0.4870\unit{mmol}$, that of iron five times as much, $2.435\unit{mmol}$. With $M = 55.845\unit{g/mol}$ this is $136.0\unit{mg}$, or $38.6\%$ of the ore.

**Copper in a brass.** Copper(II) from $0.2500\unit{g}$ of alloy is treated with excess iodide:

$$
\mathrm{2\,Cu^{2+} + 4\,I^- \rightarrow 2\,CuI(s) + I_2}
$$

The iodine consumes $26.30\unit{mL}$ of $0.1000\unit{mol/L}$ thiosulfate, $2.630\unit{mmol}$. Two $\mathrm{Cu^{2+}}$ give one $\mathrm{I_2}$, which takes two thiosulfate ions, so copper and thiosulfate are in the ratio $1:1$. The mass is $2.630\times63.546 = 167.1\unit{mg}$, and the brass contains $66.9\%$ copper.

**Why does this reaction go at all?** With $E^\circ(\mathrm{Cu^{2+}/Cu^+}) = 0.153\unit{V}$, copper(II) should be unable to oxidise iodide. But copper(I) is removed as an insoluble iodide, with $K_{sp} = 1.27\times10^{-12}$. At $[\mathrm{I^-}] = 1\unit{mol/L}$ the concentration of $\mathrm{Cu^+}$ equals $K_{sp}$, and

$$
E = 0.153 + 0.05916\log\frac{1}{1.27\times10^{-12}} = 0.86\unit{V}
$$

well above $0.536\unit{V}$. A side reaction has turned an impossible titration into a standard one.

## Common mistakes and limits

- **Averaging without weights.** $(E_1^\circ+E_2^\circ)/2$ is the equivalence potential only when both couples exchange the same number of electrons and no $\mathrm{H^+}$ or other species enters the equations.
- **Forgetting the pretreatment.** All of the analyte must be in one oxidation state before the titration, and the excess of the reagent used for this must be removed.
- **Trusting $E^\circ$ in real media.** The formulas use activities. In concentrated acids the ions are also bound in complexes, which can shift a potential by a tenth of a volt or more. One then uses **formal potentials**, measured in that medium.
- **Confusing favourable with fast.** The reaction of permanganate with oxalate has a large driving force and yet starts slowly. It is catalysed by the $\mathrm{Mn^{2+}}$ it produces, so it speeds up after the first drops.
- **Losing iodine.** Iodine is volatile, and in acid solution oxygen from the air slowly oxidises iodide. Iodometric titrations are done without delay.

## Connections

The curve is an application of the [Nernst equation](../../physical-chemistry/electrochemistry/nernst-equation.md) to two [electrode potentials](../../physical-chemistry/electrochemistry/standard-electrode-potentials.md) at once, and its logic repeats that of [acid-base titrations](../../general-chemistry/equilibrium-acids-and-bases/acid-base-titrations.md). *Complexometric titrations* follow a metal ion instead. *Potentiometry and ion-selective electrodes* explains how the potential is measured, and *voltammetry* what happens when a current flows.
