---
id: biochemistry/metabolism/glycolysis
title: "Glycolysis"
summary: "The ten steps that split glucose into pyruvate, their energy balance, points of control, and the fate of pyruvate without oxygen."
prerequisites: [biochemistry/metabolism/atp-and-coupled-reactions, biochemistry/enzymes/enzyme-cofactors]
tags: [biochemistry, metabolism, glycolysis, glucose, fermentation]
aliases: [glicolisi, via di Embden-Meyerhof-Parnas]
references:
  - title: "Chemistry 2e, Free Energy"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68819/index.cnxml"
    license: "CC-BY-4.0"
    note: "Standard Gibbs energies of ATP hydrolysis (-30 kJ), of glucose phosphorylation by ATP (-17 kJ) and of the glucose 6-phosphate to fructose 6-phosphate step (+1.7 kJ)."
  - title: "Glucose Metabolism and Tumor Microenvironment: Mechanistic Insights and Therapeutic Implications"
    author: "Wiktoria Andryszkiewicz, Julia Gąsiorowska, Maja Kübler et al."
    url: "https://doi.org/10.3390/ijms26051879"
    license: "CC-BY-4.0"
    note: "Products of aldolase; glyceraldehyde 3-phosphate dehydrogenase as the reversible sixth step; pyruvate kinase as the irreversible last step."
  - title: "Cerebral Gluconeogenesis and Diseases"
    author: "Yip, Geng, Shen, Ding"
    url: "https://doi.org/10.3389/fphar.2016.00521"
    license: "CC-BY-4.0"
    note: "Seven glycolytic enzymes work reversibly in both pathways; fructose 2,6-bisphosphate activates phosphofructokinase-1."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Glycolysis is the pathway that cuts one molecule of glucose, with six carbon atoms, into two molecules of pyruvate, with three each. On the way a small part of the Gibbs energy of glucose is captured as ATP, and four electrons are handed to the carrier $\mathrm{NAD^+}$. No oxygen takes part, and in animals all ten enzymes work in the cytosol.

The picture to keep in mind is an investment that pays back. The cell first *spends* two ATP to load the sugar with phosphate groups. It then cuts the loaded chain in two halves, oxidises each half, and collects four ATP. Two were spent, so two are gained.

## The overall equation

With the species written in their main ionic forms near pH 7, and without the magnesium ions that accompany the nucleotides, the balance is

$$\mathrm{glucose + 2\,NAD^+ + 2\,ADP^{3-} + 2\,HPO_4^{2-} \rightarrow 2\,pyruvate^- + 2\,NADH + 2\,H^+ + 2\,ATP^{4-} + 2\,H_2O}$$

Here glucose is $\mathrm{C_6H_{12}O_6}$ and pyruvate is $\mathrm{CH_3COCOO^-}$. The free phosphate ion is often abbreviated $\mathrm{P_i}$. The charge is $-8$ on both sides.

The electrons can be counted from oxidation states. The six carbons of glucose have an average oxidation state of 0. In pyruvate, $\mathrm{C_3H_3O_3^-}$, three carbons share $+2$, because $3x + 3 - 6 = -1$ gives $3x = +2$. Two pyruvates have therefore lost four electrons in total, and each $\mathrm{NAD^+}$ accepts two of them as a hydride ion: two NADH, as the equation says.

## Steps 1 to 5: spending ATP and cutting the chain

1. **Hexokinase** transfers a phosphate group from ATP to the oxygen on carbon 6 of glucose, giving glucose 6-phosphate. The charged product does not cross the membrane on the glucose transporters, so the sugar is trapped in the cell.
2. **Phosphoglucose isomerase** turns this aldose into the ketose fructose 6-phosphate, by way of an enediol. The carbonyl group moves from carbon 1 to carbon 2.
3. **Phosphofructokinase-1** (PFK-1) spends a second ATP to give fructose 1,6-bisphosphate.
4. **Aldolase** breaks the bond between carbons 3 and 4, a retro-aldol reaction. This is why step 2 was needed: a retro-aldol reaction breaks the bond between the alpha and beta carbons of a carbonyl compound, so a carbonyl on carbon 2 gives two halves of three carbons. The products are dihydroxyacetone phosphate and glyceraldehyde 3-phosphate.
5. **Triose phosphate isomerase** interconverts these two. Only glyceraldehyde 3-phosphate goes on, so both halves of glucose end up on the same road.

From here every step happens twice for each glucose.

## Steps 6 to 10: oxidation and payment

6. **Glyceraldehyde 3-phosphate dehydrogenase** oxidises the aldehyde to the level of a carboxylic acid. A cysteine of the enzyme first adds to the aldehyde; hydride passes to $\mathrm{NAD^+}$ and leaves a thioester, which phosphate then attacks. The product, 1,3-bisphosphoglycerate, is a mixed anhydride. The energy of the oxidation is thus kept in a reactive phosphate compound instead of being lost as heat.
7. **Phosphoglycerate kinase** moves that phosphate to ADP: the first ATP, and 3-phosphoglycerate.
8. **Phosphoglycerate mutase** gives 2-phosphoglycerate.
9. **Enolase** removes water and gives phosphoenolpyruvate, a phosphate ester of the enol form of pyruvate.
10. **Pyruvate kinase** moves this phosphate to ADP: the second ATP, and pyruvate. The reaction lies far on the product side because the enol, once free of its phosphate, turns into the much more stable keto form.

Making ATP by direct transfer of a phosphate group from a metabolite, as in steps 7 and 10, is called **substrate-level phosphorylation**.

![Running balance of ATP (solid line) and NADH (dashed line) per molecule of glucose. ATP falls to minus two after step 3, returns to zero at step 7 and ends at plus two; two NADH appear at step 6. The dotted vertical line marks step 4, the cut into two three-carbon chains.](../../../figures/biochemistry/metabolism/glycolysis-ledger.svg)

## Energy balance: standard values and cell values

**Coupling in step 1.** The table value for the phosphorylation of glucose by ATP is $\Delta G^\circ = -17\unit{kJ/mol}$, and that for the hydrolysis of ATP is $-30\unit{kJ/mol}$. Subtracting, the direct reaction of glucose with phosphate has

$$\Delta G^\circ = -17 - (-30) = +13\unit{kJ/mol}$$

At $298\unit{K}$ the constant $K = e^{-\Delta G^\circ/RT}$ is about $5\times10^{-3}$ without ATP and about $1\times10^{3}$ with it. The coupling changes a reaction that hardly proceeds into one that is practically complete.

**A reaction near equilibrium, step 2.** Here $\Delta G^\circ = +1.7\unit{kJ/mol}$, so $K = 0.50$. The sign is positive, yet the step runs forward in the cell whenever the ratio $Q$ of fructose 6-phosphate to glucose 6-phosphate is below 0.50. Suppose $Q = 0.25$ at $310\unit{K}$:

$$\Delta G = \Delta G^\circ + RT\ln Q = 1.7 + (8.314\times10^{-3})(310)\ln 0.25 = -1.9\unit{kJ/mol}$$

Step 3 removes the product, keeps $Q$ low and so pulls step 2 forward.

**The effect of dilution, step 4.** The cleavage has a strongly positive standard value, about $+24\unit{kJ/mol}$ in textbook tables, or $K \approx 6\times10^{-5}$. But one molecule gives two, so $Q$ falls as everything is diluted. If fructose 1,6-bisphosphate is held at $30\unit{\mu mol/L}$, equal concentrations $x$ of the two products reach equilibrium at

$$x = c^\circ\sqrt{6.2\times10^{-5}\times 3.0\times10^{-5}} \approx 4\times10^{-5}\unit{mol/L}$$

This is more than the substrate itself. At $1\unit{mol/L}$ the reaction would hardly move; at micromolar concentrations it goes a long way.

Under cell conditions most steps are close to equilibrium, with $\Delta G$ of a few kJ/mol at most. Three have a large negative $\Delta G$ and are practically irreversible: 1, 3 and 10.

## Points of control

An enzyme near equilibrium runs fast in both directions, and changing its activity has little effect on the net flow. The flow is controlled mainly where the reaction is far from equilibrium, at the three one-way steps.

- **Hexokinase** is inhibited by its product, glucose 6-phosphate. The liver form, glucokinase, has a lower affinity for glucose and is not directly inhibited in this way.
- **PFK-1** is the main switch, because its product has little use outside the pathway, whereas glucose 6-phosphate also feeds glycogen synthesis and the pentose phosphate pathway. ATP, besides being a substrate, binds to a separate allosteric site and inhibits; citrate inhibits too. AMP activates, and so does fructose 2,6-bisphosphate, a signal molecule that is not an intermediate of the pathway.
- **Pyruvate kinase** is inhibited by ATP, and several of its forms are activated by fructose 1,6-bisphosphate, the product of step 3. An increase upstream thus prepares the enzyme downstream.

AMP is a sensitive signal because adenylate kinase keeps the reaction $\mathrm{2\,ADP \rightleftharpoons ATP + AMP}$ near equilibrium. ATP is much more abundant than AMP, so a small relative fall in ATP becomes a large relative rise in AMP.

## Pyruvate without oxygen

Step 6 consumes $\mathrm{NAD^+}$, and the cell holds only a small amount of it. With oxygen, NADH is reoxidised by the respiratory chain. Without it, or when glycolysis is faster than respiration, pyruvate itself takes the electrons back.

In **lactic fermentation**, lactate dehydrogenase catalyses

$$\mathrm{pyruvate^- + NADH + H^+ \rightleftharpoons lactate^- + NAD^+}$$

and the sum becomes $\mathrm{glucose + 2\,ADP^{3-} + 2\,HPO_4^{2-} \rightarrow 2\,lactate^- + 2\,ATP^{4-} + 2\,H_2O}$. NADH has disappeared from the balance: no net oxidation has occurred, and the carbons of lactate again average 0. In **alcoholic fermentation**, as in yeast, pyruvate loses carbon dioxide with the help of thiamine diphosphate and gives ethanal (acetaldehyde), which NADH reduces to ethanol.

Neither route yields any ATP beyond the two of glycolysis. Their use is to regenerate $\mathrm{NAD^+}$, so that step 6 can continue.

## Common mistakes

- *"Glycolysis yields four ATP."* Four are formed and two are spent: the net gain is two.
- *"Glycolysis happens only without oxygen."* The ten steps are the same in both cases; what changes is how NADH is reoxidised.
- *"A positive $\Delta G^\circ$ means the step cannot run."* Direction depends on $\Delta G$ at the actual concentrations, as steps 2 and 4 show.
- *"Fermentation makes extra ATP."* It makes $\mathrm{NAD^+}$ available.

The model has limits. Concentrations differ between tissues, enzymes have several forms, and some organisms use other routes or other phosphate donors. The kJ values used here refer to simplified reactions and depend on pH, magnesium and ionic strength.

## Connections

Glycolysis applies the idea of [ATP and coupled reactions](atp-and-coupled-reactions.md) and uses [enzyme cofactors](../enzymes/enzyme-cofactors.md) as carriers of hydride. With oxygen, pyruvate enters the mitochondrion, becomes acetyl-CoA and is oxidised in the *citric acid cycle*; the NADH is used in *oxidative phosphorylation*. The reverse task, making glucose from pyruvate, needs different reactions at steps 1, 3 and 10, and is the subject of *gluconeogenesis*.
