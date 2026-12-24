---
id: general-chemistry/equilibrium-acids-and-bases/ph-and-autoionisation-of-water
title: "pH and the autoionisation of water"
summary: "The ion product of water and its temperature dependence, the definition of pH, and the pH of strong acids and bases."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/bronsted-lowry-acids-and-bases, general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition]
tags: [acids-and-bases, ph, ion-product-of-water, strong-acids]
aliases: ["pH", "prodotto ionico dell'acqua", "autoprotolisi dell'acqua"]
references:
  - title: "Chemistry 2e, pH and pOH"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68804/index.cnxml
    license: CC-BY-4.0
    note: "Definitions of pH and pOH, their sum, neutral pH below 7 in warm water, complete ionisation of strong acids and bases."
  - title: "Chemistry 2e, Water Properties"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68863/index.cnxml
    license: CC-BY-4.0
    note: "Ion product of water from 0 to 100 °C, used in the text and in panel A (the 15 °C entry, off the trend, is left out)."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml
    license: CC-BY-4.0
    note: "Enthalpies and Gibbs energies of formation of water and hydroxide, for the check of the ion product and its temperature dependence."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The purest water still conducts electricity a little. Now and then one water molecule takes a proton from another, so that a few hydronium ions $\mathrm{H_3O^+}$ and hydroxide ions $\mathrm{OH^-}$ are always present. The two concentrations are linked: at a given temperature their product is fixed. Add acid, and hydroxide becomes scarcer; add base, and hydronium does. An aqueous solution is never without either.

Between a strongly acidic and a strongly basic solution the hydronium concentration changes by a factor of $10^{13}$ or more. A logarithmic scale makes such numbers manageable, and that scale is the pH.

## The ion product of water

The autoionisation is a proton transfer in which water is both acid and base:

$$
\mathrm{2H_2O(l) \rightleftharpoons H_3O^+(aq) + OH^-(aq)}
$$

In a dilute solution the activity of the solvent is close to $1$, so water does not appear in the equilibrium constant. What remains is the **ion product of water**,

$$
K_w = \frac{[\mathrm{H_3O^+}]}{c^\circ}\,\frac{[\mathrm{OH^-}]}{c^\circ}
$$

with $c^\circ = 1\unit{mol/L}$. $K_w$ has no units; below, $[\mathrm{H_3O^+}]$ in formulas stands for the number of moles per litre. At $25\,^\circ\mathrm{C}$, $K_w = 1.0\times10^{-14}$.

In pure water every transfer makes one ion of each kind, so the two concentrations are equal:

$$
[\mathrm{H_3O^+}] = [\mathrm{OH^-}] = \sqrt{K_w} = 1.0\times10^{-7}\unit{mol/L}
$$

A solution is **neutral** if the two concentrations are equal, **acidic** if $[\mathrm{H_3O^+}] > [\mathrm{OH^-}]$ and **basic** if $[\mathrm{H_3O^+}] < [\mathrm{OH^-}]$. This definition holds at every temperature.

## Definition of pH

The pH is minus the decimal logarithm of the hydronium activity. For a dilute solution, where the activity is nearly the concentration divided by $c^\circ$,

$$
\mathrm{pH} = -\log_{10}\frac{[\mathrm{H_3O^+}]}{c^\circ}, \qquad [\mathrm{H_3O^+}] = 10^{-\mathrm{pH}}\unit{mol/L}
$$

The minus sign makes most values positive, and it also turns the scale around: *a lower pH means more hydronium*. One unit is a factor of $10$, two units a factor of $100$. The pOH is defined in the same way from $[\mathrm{OH^-}]$. Taking $-\log_{10}$ of the expression for $K_w$ gives

$$
\mathrm{pH} + \mathrm{pOH} = \mathrm{p}K_w
$$

which is $14.00$ at $25\,^\circ\mathrm{C}$. Neutral water then has $\mathrm{pH} = 7.00$. The scale has no walls at $0$ and $14$: a $2\unit{mol/L}$ solution of a strong acid has a pH slightly below zero.

Decimals of a pH correspond to significant figures of the concentration. $\mathrm{pH} = 3.40$, with two decimals, means $4.0\times10^{-4}\unit{mol/L}$, with two figures.

## Neutral is not always pH 7

Breaking an O–H bond and separating the charges costs more energy than the hydration of the ions gives back, so the autoionisation is endothermic. Heating therefore increases $K_w$: it is $0.11\times10^{-14}$ at $0\,^\circ\mathrm{C}$, $5.3\times10^{-14}$ at $50\,^\circ\mathrm{C}$ and $56\times10^{-14}$ at $100\,^\circ\mathrm{C}$. The neutral pH, $\tfrac12\mathrm{p}K_w$, falls from $7.48$ to $6.64$ and $6.13$.

Hot pure water with a pH of $6.13$ is not acidic. It holds more hydronium than cold water, but exactly as much more hydroxide. The number $7$ is the neutral point only near $25\,^\circ\mathrm{C}$.

**Check.** The van 't Hoff equation connects the table to the reaction enthalpy. With $K_w = 0.671\times10^{-14}$ at $20\,^\circ\mathrm{C}$ and $1.432\times10^{-14}$ at $30\,^\circ\mathrm{C}$,

$$
\Delta_r H^\circ = \frac{R\ln(1.432/0.671)}{\dfrac{1}{293.15} - \dfrac{1}{303.15}} = 56.0\unit{kJ/mol}
$$

Tables of formation enthalpies give, independently, $-230.0 - (-285.83) = +55.8\unit{kJ/mol}$. The Gibbs energies of formation, $-157.2 - (-237.1) = +79.9\unit{kJ/mol}$, reproduce $K_w = e^{-79\,900/(8.314\times298.15)} = 1.0\times10^{-14}$. (In such tables the entries for hydronium and one water molecule are replaced by $\mathrm{H^+(aq)}$, with the value zero.)

![Panel A: pH of neutral water against temperature, falling from 7.48 at 0 °C to 6.13 at 100 °C; the dashed line marks pH 7. Panel B: pH of a strong acid and a strong base at 25 °C against concentration. The exact curves follow the dashed simple formulas above about one millionth of a mole per litre and level off at 7 below it.](../../../figures/general-chemistry/equilibrium-acids-and-bases/neutral-ph-and-strong-acid-ph.svg)

## The pH of strong acids and bases

A strong acid with one acidic proton, such as $\mathrm{HCl}$ or $\mathrm{HNO_3}$, transfers it to water practically completely. If its concentration $c$ is much larger than $10^{-7}\unit{mol/L}$, the acid supplies nearly all the hydronium:

$$
[\mathrm{H_3O^+}] \approx c, \qquad \mathrm{pH} \approx -\log_{10}(c/c^\circ)
$$

A soluble hydroxide gives $[\mathrm{OH^-}]$ directly, and the pH follows from $K_w$.

**Hydrochloric acid, $0.025\unit{mol/L}$.** $\mathrm{pH} = -\log_{10}0.025 = 1.60$. The hydroxide concentration is $10^{-14}/0.025 = 4.0\times10^{-13}\unit{mol/L}$: tiny, not zero.

**Calcium hydroxide, $0.0040\unit{mol/L}$.** Each formula unit releases two hydroxide ions, so $[\mathrm{OH^-}] = 0.0080\unit{mol/L}$, $\mathrm{pOH} = 2.10$ and $\mathrm{pH} = 14.00 - 2.10 = 11.90$ at $25\,^\circ\mathrm{C}$.

**A mixture.** Combine $50.0\unit{mL}$ of $0.040\unit{mol/L}$ $\mathrm{HCl}$ with $30.0\unit{mL}$ of $0.050\unit{mol/L}$ $\mathrm{NaOH}$. The amounts are $2.00\unit{mmol}$ of $\mathrm{H_3O^+}$ and $1.50\unit{mmol}$ of $\mathrm{OH^-}$, which react one to one. The remaining $0.50\unit{mmol}$ in $80.0\unit{mL}$ is $6.25\times10^{-3}\unit{mol/L}$, so $\mathrm{pH} = 2.20$. Amounts must be combined before taking the logarithm; pH values cannot be averaged.

## Reading and combining pH values

Because the scale is logarithmic, ordinary intuition about numbers fails, and it helps to go back to concentrations.

**Dilution.** Diluting a strong acid tenfold divides $[\mathrm{H_3O^+}]$ by ten and raises the pH by one unit. A second tenfold dilution raises it by one more. The rule stops working when the pH comes close to neutral: no dilution with pure water can turn an acid into a base.

**Mixing.** Mix equal volumes of two solutions of the same strong acid, one of $\mathrm{pH}$ $3.00$ and one of $\mathrm{pH}$ $5.00$. The average of the numbers would be $4.00$. The concentrations are $1.0\times10^{-3}$ and $1.0\times10^{-5}\unit{mol/L}$, and their mean is $5.05\times10^{-4}\unit{mol/L}$, so the mixture has $\mathrm{pH} = 3.30$. The more acidic solution dominates, and the other acts almost like pure water.

## Very dilute solutions: the exact formula

What is the pH of $1.0\times10^{-8}\unit{mol/L}$ $\mathrm{HCl}$? The simple formula says $8$, a basic solution made by adding acid. The error is that water itself now supplies most of the ions.

Two conditions hold at once. The solution is electrically neutral, with all the chloride coming from the acid, and the ion product is satisfied:

$$
[\mathrm{H_3O^+}] = c + [\mathrm{OH^-}], \qquad [\mathrm{OH^-}] = \frac{K_w}{[\mathrm{H_3O^+}]}
$$

Put the second into the first and multiply by $h = [\mathrm{H_3O^+}]$:

$$
h^2 - ch - K_w = 0 \quad\Rightarrow\quad h = \frac{c + \sqrt{c^2 + 4K_w}}{2}
$$

The other root is negative and has no meaning. For $c = 1.0\times10^{-8}$ this gives $h = 1.05\times10^{-7}\unit{mol/L}$ and $\mathrm{pH} = 6.98$, just on the acidic side. The limits are right: for $c^2 \gg 4K_w$, $h \to c$; for $c \to 0$, $h \to \sqrt{K_w}$. At $c = 10^{-6}\unit{mol/L}$ the simple formula is already good to $1\%$ in the concentration. For a strong base the same equation gives $[\mathrm{OH^-}]$. In practice, carbon dioxide from the air disturbs such dilute solutions far more than this correction.

## Common mistakes and limits

- **Using 14 at any temperature.** The sum of pH and pOH is $\mathrm{p}K_w$, which is $13.03$ at $60\,^\circ\mathrm{C}$.
- **Reading pH as acid strength.** A dilute strong acid can have a higher pH than a concentrated weak one.
- **Applying $\mathrm{pH} = -\log_{10}(c/c^\circ)$ to weak acids**, which are only partly dissociated.
- **Forgetting the number of hydroxide ions** per formula unit.
- **Ignoring activity.** A pH meter responds to activity. In solutions more concentrated than about $0.01\unit{mol/L}$, attraction between ions makes activity and concentration differ noticeably, and the values calculated here are approximations.

## Connections

This page applies the [reaction quotient at equilibrium](reaction-quotient-and-equilibrium-composition.md) to the [proton transfer](bronsted-lowry-acids-and-bases.md) between water molecules. The charge balance and the ion product return in every later calculation: with *weak acids and bases* a dissociation constant is added, and *buffer solutions* and *acid-base titrations* follow the pH as acid and base are combined. The charge of proteins, and hence their motion in *electrophoresis*, also depends on it.
