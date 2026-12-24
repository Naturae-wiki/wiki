---
id: general-chemistry/chemical-reactions/precipitation-reactions
title: "Precipitation reactions and net ionic equations"
summary: "Reactions between ions that form an insoluble solid, the general solubility trends, and the net ionic equation that shows what really changes."
prerequisites: [general-chemistry/chemical-reactions/electrolytes-in-solution, general-chemistry/chemical-reactions/chemical-equations]
tags: [general-chemistry, precipitation, net-ionic-equation, solubility, aqueous-solutions]
aliases: [reazioni di precipitazione, equazione ionica netta, ioni spettatori]
references:
  - title: "Chemistry 2e, Classifying Chemical Reactions"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68710/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of precipitation reactions and the solubility trends of common ionic compounds with their exceptions."
  - title: "Chemistry 2e, Writing and Balancing Chemical Equations"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68709/index.cnxml"
    license: "CC-BY-4.0"
    note: "Meaning of molecular, complete ionic and net ionic equations and of spectator ions."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies and Gibbs energies of formation and entropies of AgCl(s), Ag+(aq) and Cl-(aq) used for the precipitation of silver chloride."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Pour a clear solution of silver nitrate into a clear solution of calcium chloride and the mixture turns milky at once: a white solid, silver chloride, has formed and will slowly settle. Nothing was heated and no gas was involved. Two solutions of ions met, and one new pairing of ions, silver with chloride, turned out to be far less soluble than either of the salts we started from.

A **precipitation reaction** is a reaction in which dissolved species combine into a solid that leaves the solution; the solid is the **precipitate**. The picture to keep in mind is that a salt solution does not contain "molecules of salt". It contains separate hydrated ions, as the page on [electrolytes in solution](electrolytes-in-solution.md) explains, and each ion meets every other kind of ion present, wherever it came from. So the question on mixing two solutions is simple: among all the possible pairs of cation and anion, is there one that cannot stay dissolved at these concentrations?

## Three equations for the same reaction

The reaction above can be written at three levels of detail.

The **formula equation** (many books say *molecular equation*) names the substances taken from the bottles:

$$
\mathrm{CaCl_2(aq) + 2\,AgNO_3(aq) \rightarrow 2\,AgCl(s) + Ca(NO_3)_2(aq)}
$$

The **complete ionic equation** writes every dissolved strong electrolyte as the ions that are really there, and leaves the solid whole:

$$
\mathrm{Ca^{2+} + 2\,Cl^- + 2\,Ag^+ + 2\,NO_3^- \rightarrow 2\,AgCl(s) + Ca^{2+} + 2\,NO_3^-}
$$

where all ions are aqueous. Calcium and nitrate ions appear unchanged on both sides. They are **spectator ions**: needed to keep each solution electrically neutral, but not altered by the reaction. Cancelling them and dividing by two leaves the **net ionic equation**

$$
\mathrm{Ag^+(aq) + Cl^-(aq) \rightarrow AgCl(s)}
$$

This is the shortest and also the most general statement. It says that a source of silver ions and a source of chloride ions, for example sodium, potassium or calcium chloride, give the same solid by the same change.

To write one reliably:

1. List the species actually present. Soluble salts, strong acids and strong bases are written as ions. Solids, gases, pure liquids and *weak* electrolytes such as water or ethanoic acid are written as whole formulas, because most of the substance is in that form.
2. Balance the equation as described in [chemical equations and balancing](chemical-equations.md).
3. Cancel what is identical on both sides, including its state.
4. Check atoms **and charge**. Here the left side has charge $(+1)+(-1)=0$ and so has the solid. A net ionic equation may carry a charge different from zero, but it must be the same on both sides.

## Which salts are insoluble

No simple formula predicts solubility from the charges and radii of the ions, so chemists rely on observed trends. The table holds for common salts in water near room temperature.

| Ion in the salt | Usual behaviour | Main exceptions |
|---|---|---|
| $\mathrm{Na^+}$, $\mathrm{K^+}$, $\mathrm{NH_4^+}$ | soluble | few |
| $\mathrm{NO_3^-}$, $\mathrm{CH_3COO^-}$ | soluble | few |
| $\mathrm{Cl^-}$, $\mathrm{Br^-}$, $\mathrm{I^-}$ | soluble | with $\mathrm{Ag^+}$, $\mathrm{Pb^{2+}}$, $\mathrm{Hg_2^{2+}}$ |
| $\mathrm{SO_4^{2-}}$ | soluble | with $\mathrm{Ba^{2+}}$, $\mathrm{Sr^{2+}}$, $\mathrm{Pb^{2+}}$; slightly soluble with $\mathrm{Ca^{2+}}$, $\mathrm{Ag^+}$ |
| $\mathrm{CO_3^{2-}}$, $\mathrm{PO_4^{3-}}$ | insoluble | with $\mathrm{Na^+}$, $\mathrm{K^+}$, $\mathrm{NH_4^+}$ |
| $\mathrm{OH^-}$ | insoluble | with $\mathrm{Na^+}$, $\mathrm{K^+}$, $\mathrm{Ba^{2+}}$; slightly soluble with $\mathrm{Ca^{2+}}$ |

"Insoluble" is shorthand for "very little dissolves", not for "nothing dissolves". There is no sharp border between the two columns, which is why sources disagree on cases such as calcium sulfate. How much stays in solution is measured by an equilibrium constant, the subject of *solubility equilibria*.

## Why a solid forms at all

Two large effects compete. In the crystal each ion is held by neighbours of opposite charge. In solution each ion is held by a shell of oriented water molecules. Both attractions are strong, and both grow when the ions are small or highly charged, so the balance is a small difference between large quantities. This explains why the trends have exceptions: a modest change in either term can reverse the outcome. With doubly and triply charged ions on both sides, as in calcium carbonate or phosphate, the crystal often wins.

Entropy matters too. For silver chloride at $25\unit{°C}$, tabulated data for the reaction $\mathrm{Ag^+(aq)+Cl^-(aq)\rightarrow AgCl(s)}$ give

$$
\Delta H^\circ = -127.0 - (105.6 - 167.2) = -65.4\unit{kJ/mol}
$$

$$
\Delta S^\circ = 96.3 - (72.68 + 56.5) = -32.9\unit{J/(mol\,K)}
$$

The solid is more ordered than the free ions, so the entropy change of the solution and solid is negative, though not hugely so, since the water released from the hydration shells gains freedom. At $298\unit{K}$ the entropy term is worth only $T\Delta S^\circ=-9.8\unit{kJ/mol}$, much less than the heat released, so $\Delta G^\circ=\Delta H^\circ-T\Delta S^\circ\approx-55.6\unit{kJ/mol}$ and the precipitation is strongly favoured. For other salts the signs can differ: this one example is not a general rule.

## Worked example: following every ion

Take $50.0\unit{mL}$ of calcium chloride, $0.0400\unit{mol/L}$, and add silver nitrate, $0.100\unit{mol/L}$, a little at a time. The starting amounts are $2.00\unit{mmol}$ of $\mathrm{Ca^{2+}}$ and $4.00\unit{mmol}$ of $\mathrm{Cl^-}$. Each millilitre added brings $0.100\unit{mmol}$ of $\mathrm{Ag^+}$ and as much $\mathrm{NO_3^-}$.

![Amounts of each ion and of solid silver chloride as 0.100 mol/L silver nitrate is added to 50.0 mL of 0.0400 mol/L calcium chloride, treating the precipitation as complete. Chloride falls to zero at 40 mL while the solid grows to 4 mmol; calcium stays constant and nitrate only accumulates, because both are spectators (up to 40 mL the nitrate line lies under that of the solid); silver ions appear in solution only after the chloride is used up.](../../../figures/general-chemistry/chemical-reactions/ion-amounts-during-precipitation.svg)

Chloride is used up when the added silver equals $4.00\unit{mmol}$, at $V = 4.00/0.100 = 40.0\unit{mL}$. The solid then amounts to $4.00\unit{mmol}\times143.32\unit{g/mol}=573\unit{mg}$, and further silver nitrate makes no more of it.

The graph contains its own check, charge neutrality of the solution. At $60\unit{mL}$ the positive charge is $2(2.00)+2.00=6.00\unit{mmol}$ and the negative charge, all nitrate, is $6.00\unit{mmol}$. At $20\unit{mL}$ it is $4.00\unit{mmol}$ against $2.00$ (chloride) plus $2.00$ (nitrate). The spectators do nothing in the reaction, yet the solution could not exist without them.

## Worked example: predict, then calculate

Mix $40.0\unit{mL}$ of $\mathrm{MgSO_4}$, $0.125\unit{mol/L}$, with $60.0\unit{mL}$ of $\mathrm{NaOH}$, $0.150\unit{mol/L}$. The new pairs are $\mathrm{Na_2SO_4}$, soluble, and $\mathrm{Mg(OH)_2}$, insoluble. The net equation is

$$
\mathrm{Mg^{2+}(aq) + 2\,OH^-(aq) \rightarrow Mg(OH)_2(s)}
$$

There are $5.00\unit{mmol}$ of $\mathrm{Mg^{2+}}$ and $9.00\unit{mmol}$ of $\mathrm{OH^-}$. Hydroxide would need $4.50\unit{mmol}$ of magnesium and there is more than that, so hydroxide runs out first. The solid is $4.50\unit{mmol}\times58.32\unit{g/mol}=262\unit{mg}$, and $0.50\unit{mmol}$ of $\mathrm{Mg^{2+}}$ remain. In the final $100.0\unit{mL}$ the concentrations are

$$
[\mathrm{Mg^{2+}}]=0.0050,\quad [\mathrm{Na^+}]=0.0900,\quad [\mathrm{SO_4^{2-}}]=0.0500\unit{mol/L}
$$

Check: $2(0.0050)+0.0900=0.1000$ and $2(0.0500)=0.1000$. The charges balance, apart from a trace of hydroxide that the "complete precipitation" assumption ignores.

## The same idea run backwards

A net ionic equation also shows how a precipitate can dissolve again. Magnesium hydroxide, almost insoluble in water, dissolves in a strong acid because hydrogen ions remove the hydroxide as water:

$$
\mathrm{Mg(OH)_2(s) + 2\,H^+(aq) \rightarrow Mg^{2+}(aq) + 2\,H_2O(l)}
$$

Here water, a very weak electrolyte, plays the part that the solid played before: ions are taken out of the mixture. With ethanoic acid the acid must be written whole, since most of it is not ionised: $\mathrm{CaCO_3(s) + 2\,CH_3COOH(aq) \rightarrow Ca^{2+}(aq) + 2\,CH_3COO^-(aq) + CO_2(g) + H_2O(l)}$.

## Common mistakes and limits

- **Splitting the solid into ions.** Silver chloride is built of ions, but they are no longer free in solution. In the ionic equation it is written $\mathrm{AgCl(s)}$.
- **Breaking up polyatomic ions.** Sulfate stays $\mathrm{SO_4^{2-}}$; it does not split into sulfur and oxygen.
- **Writing a reaction when nothing happens.** Mixing sodium chloride and potassium nitrate leaves four kinds of ion as they were. Every ion cancels, and there is no net equation.
- **Applying the table to any concentration.** A pair marked insoluble gives no precipitate if the solution is dilute enough, and a soluble salt crystallises if enough water evaporates.
- **Expecting a pure and immediate solid.** Precipitates can carry down other ions, and some solutions stay supersaturated for a long time before crystals appear. The equation gives the overall change, not its speed.

## Connections

This page uses the picture of free hydrated ions from [electrolytes in solution](electrolytes-in-solution.md) and the balance of atoms and charge from [chemical equations and balancing](chemical-equations.md). The page *solubility equilibria* replaces the words soluble and insoluble with a number, the solubility product, and *gravimetric analysis* uses precipitates to find how much of an ion a sample contains. The scale that hard water leaves in pipes and the shells of many marine organisms are both formed by precipitation of calcium carbonate. The other large family of ionic reactions, *oxidation-reduction reactions*, differs in one essential point: there electrons pass from one species to another, while in a simple precipitation every ion keeps the charge it had.
