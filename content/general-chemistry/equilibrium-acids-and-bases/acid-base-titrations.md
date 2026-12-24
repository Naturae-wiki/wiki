---
id: general-chemistry/equilibrium-acids-and-bases/acid-base-titrations
title: "Acid-base titrations"
summary: "How pH changes as a base is added to an acid, the equivalence and half-equivalence points, and how to choose an indicator."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/buffer-solutions, general-chemistry/chemical-reactions/stoichiometry]
tags: [acids-and-bases, titration, equivalence-point, indicators, ph]
aliases: ["Titolazioni acido-base", "Curva di titolazione", "Indicatori acido-base"]
references:
  - title: "Chemistry 2e, Acid-Base Titrations"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68809/index.cnxml"
    license: "CC-BY-4.0"
    note: "Stages of a titration curve, equivalence above pH 7 for a weak acid, pH = pKa at half-equivalence, indicators as weak acids. Method of calculation compared, own numbers."
  - title: "Chemistry 2e, Ionization Constants of Weak Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68866/index.cnxml"
    license: "CC-BY-4.0"
    note: "Ka of ethanoic acid at 25 °C, used for the curve."
  - title: "pH indicator"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/PH_indicator"
    license: "CC-BY-SA-4.0"
    note: "Transition ranges and colours of methyl orange, methyl red, bromothymol blue and phenolphthalein; the pKa plus or minus one rule."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
How much acid is in a sample of vinegar? One way to find out is to add a base of known concentration, a little at a time, until the acid is exactly used up, and to read off the volume needed. This is a **titration**. The solution of known concentration is the **titrant**, usually delivered from a burette; the sample is the **analyte**.

The method works because the pH gives a clear signal. While acid remains, each portion of base is consumed and the pH creeps upward. When the last of the acid has reacted, there is nothing left to consume the base, and the pH leaps by several units within a few drops. The volume at the leap tells how much acid was there. The shape of the curve before the leap tells something more: whether the acid is weak, and how weak.

## The equivalence point

Titrating with a strong base, the reaction is

$$
\mathrm{HA + OH^- \rightarrow A^- + H_2O}
$$

for a weak acid $\mathrm{HA}$, and $\mathrm{H_3O^+ + OH^- \rightarrow 2\,H_2O}$ for a strong one. In both cases it is practically complete. The **equivalence point** is reached when the amount of base added equals the amount needed by the [stoichiometry](../chemical-reactions/stoichiometry.md) of the reaction. For a monoprotic acid of concentration $c_\text{a}$ and volume $V_\text{a}$, titrated with a base of concentration $c_\text{b}$ that supplies one $\mathrm{OH^-}$ per formula unit,

$$
c_\text{a}V_\text{a} = c_\text{b}V_\text{eq}
$$

with concentrations in $\mathrm{mol/L}$ and both volumes in the same unit. The strength of the acid does not appear: a weak acid needs as much base as a strong one of equal concentration.

**Example: vinegar.** A vinegar is diluted tenfold, and $20.0\unit{mL}$ of the diluted solution need $16.8\unit{mL}$ of $0.100\unit{mol/L}$ sodium hydroxide. The diluted solution contains $0.100\times16.8/20.0 = 0.0840\unit{mol/L}$ of ethanoic acid (acetic acid), so the vinegar contains $0.840\unit{mol/L}$. With a molar mass of $60.05\unit{g/mol}$ this is $50.4\unit{g/L}$.

## The curve of a weak acid, stage by stage

Take $20.0\unit{mL}$ of $0.150\unit{mol/L}$ ethanoic acid, $K_\text{a}=1.8\times10^{-5}$ and $\mathrm{p}K_\text{a}=4.745$ at $25\unit{^\circ C}$, titrated with $0.100\unit{mol/L}$ sodium hydroxide. The sample holds $3.00\unit{mmol}$ of acid, so $V_\text{eq} = 30.0\unit{mL}$. Concentrations in the constants are divided by $1\unit{mol/L}$ as usual.

**Before any base.** This is a [weak acid](weak-acids-and-bases.md) alone: $[\mathrm{H_3O^+}]\approx\sqrt{K_\text{a}c_\text{a}} = \sqrt{1.8\times10^{-5}\times0.150} = 1.64\times10^{-3}$, so $\mathrm{pH}\approx2.78$. The quadratic gives 2.79.

**Between the start and equivalence.** Base turns $\mathrm{HA}$ into $\mathrm{A^-}$, so the flask contains a [buffer](buffer-solutions.md). After a volume $V$, the amount of $\mathrm{A^-}$ is $c_\text{b}V$ and that of $\mathrm{HA}$ is $c_\text{b}(V_\text{eq}-V)$. The Henderson-Hasselbalch equation becomes

$$
\mathrm{pH} = \mathrm{p}K_\text{a} + \log_{10}\frac{V}{V_\text{eq}-V}
$$

At $10.0\unit{mL}$ this is $4.745+\log_{10}(10.0/20.0) = 4.44$. At the **half-equivalence point**, $V = V_\text{eq}/2 = 15.0\unit{mL}$, the logarithm vanishes and

$$
\mathrm{pH} = \mathrm{p}K_\text{a}
$$

This gives a direct way to measure a dissociation constant: record the curve, find $V_\text{eq}$, and read the pH at half that volume.

**At equivalence.** All the acid has become ethanoate, $3.00\unit{mmol}$ in $50.0\unit{mL}$, or $0.0600\unit{mol/L}$. Ethanoate is a weak base with $K_\text{b} = K_\text{w}/K_\text{a} = 5.56\times10^{-10}$, so

$$
[\mathrm{OH^-}]\approx\sqrt{5.56\times10^{-10}\times0.0600} = 5.77\times10^{-6}
$$

and $\mathrm{pH} = 14.00-5.24 = 8.76$. The solution is basic, although neither reactant is in excess.

**After equivalence.** Excess strong base decides. At $40.0\unit{mL}$ there is $1.00\unit{mmol}$ of $\mathrm{OH^-}$ in $60.0\unit{mL}$, so $[\mathrm{OH^-}] = 0.0167$ and $\mathrm{pH} = 12.22$.

## Comparison with a strong acid

![Calculated titration curves at 25 °C for 20.0 mL of 0.150 mol/L ethanoic acid (solid) and hydrochloric acid (dashed) with 0.100 mol/L sodium hydroxide. Both reach equivalence at 30.0 mL, at pH 8.76 and 7.00. The shaded bands are the colour-change ranges of methyl orange and phenolphthalein; the steep part of the ethanoic acid curve crosses only the upper one.](../../../figures/general-chemistry/equilibrium-acids-and-bases/titration-curves-and-indicators.svg)

For hydrochloric acid of the same concentration, the pH before equivalence follows from the acid left over. After $15.0\unit{mL}$, for example, $1.50\unit{mmol}$ of $\mathrm{H_3O^+}$ in $35.0\unit{mL}$ gives pH 1.37. At equivalence only sodium and chloride ions remain, which do not react with water, and the pH is 7.00.

| $V\ /\ \mathrm{mL}$ | pH, ethanoic acid | pH, hydrochloric acid |
|---|---|---|
| 0 | 2.79 | 0.82 |
| 15.0 | 4.745 | 1.37 |
| 29.0 | 6.21 | 2.69 |
| 29.9 | 7.22 | 3.70 |
| 30.0 | 8.76 | 7.00 |
| 30.1 | 10.30 | 10.30 |
| 40.0 | 12.22 | 12.22 |

Three differences stand out. The weak acid starts at a higher pH. Its curve climbs quickly at first and then flattens into a buffer region centred on the half-equivalence point; the curve of the strong acid is flat from the start. And its jump is smaller: between $29.9$ and $30.1\unit{mL}$ the pH rises by 3.1 units instead of 6.6. After equivalence the two curves merge, because the same excess of base controls both.

All stages come from one equation. Charge balance requires $[\mathrm{Na^+}]+[\mathrm{H_3O^+}] = [\mathrm{A^-}]+[\mathrm{OH^-}]$. Write $h=[\mathrm{H_3O^+}]$ and $\Delta = h-K_\text{w}/h$, and allow for dilution to the volume $V_\text{a}+V$:

$$
\frac{c_\text{b}V}{V_\text{a}+V} + \Delta = \frac{c_\text{a}V_\text{a}}{V_\text{a}+V}\cdot\frac{K_\text{a}}{K_\text{a}+h}
$$

Multiplying by $V_\text{a}+V$ and solving for $V$,

$$
V = V_\text{a}\,\frac{c_\text{a}\dfrac{K_\text{a}}{K_\text{a}+h}-\Delta}{c_\text{b}+\Delta}
$$

Choosing the pH and computing the volume gives the entire curve without approximations beyond ideal behaviour. The figure and the table were made this way. As a check, let $K_\text{a}\to\infty$: the fraction becomes 1 and, at $h = 10^{-7}$, $\Delta=0$, so $V = c_\text{a}V_\text{a}/c_\text{b}$. A strong acid is at pH 7 exactly at equivalence.

## Choosing an indicator

An **indicator** is itself a weak acid, $\mathrm{HIn}$, whose conjugate base $\mathrm{In^-}$ has a different colour. Its ratio follows the pH of the solution:

$$
\frac{[\mathrm{In^-}]}{[\mathrm{HIn}]} = 10^{\,\mathrm{pH}-\mathrm{p}K_\text{In}}
$$

where $K_\text{In}$ is the dissociation constant of the indicator. The eye sees a pure colour when one form outnumbers the other by about ten to one, so the change spreads over roughly $\mathrm{p}K_\text{In}\pm1$. Real ranges depend on the colours too:

| Indicator | Range of pH | Colour change |
|---|---|---|
| methyl orange | 3.1–4.4 | red to yellow |
| methyl red | 4.4–6.2 | red to yellow |
| bromothymol blue | 6.0–7.6 | yellow to blue |
| phenolphthalein | 8.3–10.0 | colourless to pink |

The rule is that the range should lie on the steep part of the curve. For the ethanoic acid above, phenolphthalein changes between $29.99$ and $30.05\unit{mL}$, so the error is at most about $0.05\unit{mL}$, comparable with the reading error of a burette. Methyl orange would turn fully yellow at $9.3\unit{mL}$, less than a third of the way. For hydrochloric acid even methyl orange is acceptable: it completes its change at $29.98\unit{mL}$.

The colour change marks the **end point**. It is what is observed; the equivalence point is what is wanted. A good indicator makes the difference negligible. A pH electrode avoids the choice, since the point of steepest slope can be found from the recorded curve.

## Limits and common mistakes

- **"Equivalence means pH 7."** That holds for a strong acid with a strong base at $25\unit{^\circ C}$. With a weak acid the equivalence point is basic; when a weak base is titrated with a strong acid it is acidic.
- **Using Henderson-Hasselbalch at the ends.** At $V=0$ and $V=V_\text{eq}$ the logarithm diverges, and near those points the equation fails. Use the weak-acid and weak-base formulas there.
- **Forgetting dilution.** The total volume grows. It cancels in the buffer region but not at or after equivalence.
- **Titrating acids that are too weak or too dilute.** For $20.0\unit{mL}$ of a $0.100\unit{mol/L}$ acid with a titrant of equal concentration, going from 0.1% before to 0.1% after equivalence raises the pH from 7.99 to 9.71 if $K_\text{a}=10^{-5}$, but only from 9.70 to 10.00 if $K_\text{a}=10^{-7}$. The second change is too small for an indicator to show the end point sharply.
- **Adding too much indicator.** Being an acid or a base, it consumes some titrant.

The calculation takes activities equal to concentrations. It also ignores carbon dioxide from the air, which reacts with the base and can shift the end point.

## Connections

The curve strings together the earlier pages of this section: a [weak acid](weak-acids-and-bases.md), then a [buffer](buffer-solutions.md), then the solution of a salt (*acid-base properties of salts*). An acid with several well-separated constants shows one step for each (*polyprotic acids*). In analytical chemistry the same logic, a sudden change of one concentration at equivalence, returns in *potentiometric* and *complexometric titrations*, where the measured quantity is an electrode potential or a metal ion concentration.
