---
id: biochemistry/metabolism/atp-and-coupled-reactions
title: "ATP and coupled reactions"
summary: "Why the hydrolysis of ATP releases Gibbs energy under cell conditions, and how a favourable reaction drives an unfavourable one."
prerequisites: [general-chemistry/thermochemistry/gibbs-energy-of-reaction, general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition, biochemistry/biomolecules/nucleotides-and-nucleic-acids]
tags: [atp, bioenergetics, coupled-reactions, gibbs-energy, phosphorylation]
aliases: ["ATP e reazioni accoppiate", "idrolisi dell'ATP", "accoppiamento energetico"]
references:
  - title: "Chemistry 2e, Free Energy"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68819/index.cnxml
    license: CC-BY-4.0
    note: "Standard values -30 kJ/mol (ATP to ADP) and -17 kJ/mol (glucose phosphorylation by ATP), coupling. The cell concentrations on the page are illustrative and not from this source."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A cell must run many reactions that are uphill in Gibbs energy: joining amino acids into proteins, pumping ions against a gradient, attaching phosphate to sugars. It pays for much of this with one reaction, the hydrolysis of adenosine triphosphate (ATP) to adenosine diphosphate (ADP) and phosphate. ATP is therefore often called the energy currency of the cell.

The phrase hides two questions. Why does this reaction release so much Gibbs energy? And how can energy released by one reaction be used by another, when both take place in the same water? The answers are a concentration ratio held far from equilibrium, and a shared intermediate.

## The reaction and its standard state

ATP is a [nucleotide](../biomolecules/nucleotides-and-nucleic-acids.md): adenine, ribose and a chain of three phosphate groups. The bond from ribose to the first phosphorus is a phosphate ester; the two P–O–P links are phosphoanhydrides. Hydrolysis splits the outer one. Written with the most highly charged forms,

$$
\mathrm{ATP^{4-} + H_2O \rightarrow ADP^{3-} + HPO_4^{2-} + H^+}
$$

Near pH 7 each of these species is mixed with its protonated form, and inside cells most of the ATP and part of the ADP are bound to $\mathrm{Mg^{2+}}$. Biochemists therefore use total concentrations and write

$$
\mathrm{ATP + H_2O \rightarrow ADP + P_i}
$$

where $\mathrm{P_i}$ (inorganic phosphate) stands for all the protonation states of phosphate together. The matching **transformed standard Gibbs energy** $\Delta_r G'^\circ$, in $\mathrm{kJ/mol}$, refers to total concentrations of $1\unit{mol/L}$ but to a fixed pH of 7, with water at unit activity. The prime matters: because the reaction releases $\mathrm{H^+}$, the ordinary standard state, with $1\unit{mol/L}$ of $\mathrm{H^+}$, would give a very different number.

A rounded value is $\Delta_r G'^\circ \approx -30\unit{kJ/mol}$. Tables differ by a few $\mathrm{kJ/mol}$, because the result depends on temperature, ionic strength and the concentration of $\mathrm{Mg^{2+}}$. With $RT = 2.479\unit{kJ/mol}$ at $298.15\unit{K}$, the corresponding equilibrium constant is

$$
K' = \mathrm e^{-\Delta_r G'^\circ/RT} = \mathrm e^{30/2.479} \approx 1.8\times10^5
$$

## Why the products are favoured

No single bond "contains" the energy. Breaking the P–O bond by itself costs energy, as breaking any bond does. The negative sign comes from comparing the whole set of reactants with the whole set of products, all of them in water:

- **Charge repulsion.** The triphosphate chain carries three to four negative charges close together. Hydrolysis separates them onto two ions.
- **Delocalisation.** Free phosphate spreads its charge over its oxygen atoms better than the bridged phosphate can, where two phosphorus atoms compete for the electrons of the same bridging oxygen.
- **Solvation.** Water interacts strongly with the separated ions.
- **Release of a proton.** At pH 7 the concentration of $\mathrm{H^+}$ is $10^{-7}\unit{mol/L}$, and a product kept so dilute pulls the reaction forward.

These contributions partly overlap, and their relative weight is still discussed. The old name "high-energy bond" means only that hydrolysis of the group has a strongly negative Gibbs energy.

## In the cell: far from equilibrium

What counts for the direction is not the standard value but the actual one, through the [reaction quotient](../../general-chemistry/equilibrium-acids-and-bases/reaction-quotient-and-equilibrium-composition.md):

$$
\Delta_r G = \Delta_r G'^\circ + RT\ln\frac{[\mathrm{ADP}][\mathrm{P_i}]}{[\mathrm{ATP}]}
$$

Here $[\mathrm X]$ is the total concentration divided by $c^\circ = 1\unit{mol/L}$. Take round values of the order found in cells: $3\unit{mmol/L}$ ATP, $0.3\unit{mmol/L}$ ADP and $5\unit{mmol/L}$ phosphate. Then

$$
Q = \frac{(0.3\times10^{-3})(5\times10^{-3})}{3\times10^{-3}} = 5.0\times10^{-4}
$$

$$
\Delta_r G = -30 + 2.479\times\ln(5.0\times10^{-4}) = -30 - 18.8 = -48.8\unit{kJ/mol}
$$

The concentrations contribute more than a third of the total. Notice that $Q$ is smaller than $K'$ by a factor of $3.6\times10^8$. This displacement is the real source of the drive. If the reaction were allowed to reach equilibrium, $\Delta_r G$ would be zero, and ATP, with the same bonds as before, could do no work at all.

![Gibbs energy of ATP hydrolysis at pH 7 and 298 K against the ratio of ATP to ADP, for phosphate at 1 mmol/L (solid) and 10 mmol/L (dashed). Each tenfold rise of the ratio lowers the value by 5.7 kJ/mol. The lines reach zero, equilibrium, only when ATP is tens to hundreds of millions of times scarcer than ADP; the shaded band marks ratios typical of cells, near −50 kJ/mol.](../../../figures/biochemistry/metabolism/atp-hydrolysis-gibbs-energy-against-ratio.svg)

ATP survives in this state because its hydrolysis is slow without an enzyme. The phosphorus atoms are shielded by negatively charged oxygens, which hinder the approach of a nucleophile. ATP is thermodynamically unstable toward hydrolysis but kinetically persistent, and so the cell can decide, through its enzymes, where the Gibbs energy is spent.

## Coupling needs a shared intermediate

Consider the phosphorylation of glucose:

$$
\mathrm{glucose + P_i \rightarrow glucose\ 6\text{-}phosphate + H_2O}
\qquad \Delta_r G'^\circ = +13\unit{kJ/mol}
$$

Add the hydrolysis of ATP. Water and $\mathrm{P_i}$ cancel:

$$
\mathrm{glucose + ATP \rightarrow glucose\ 6\text{-}phosphate + ADP}
\qquad \Delta_r G'^\circ = 13 - 30 = -17\unit{kJ/mol}
$$

The sum is legitimate because $G$ is a state function, but the arithmetic alone does not make it happen. If ATP were simply hydrolysed beside the glucose, the result would be heat, ADP and unchanged glucose. Coupling requires a mechanism in which neither half can run alone. The enzyme hexokinase provides it: it binds glucose and ATP together, and the oxygen on carbon 6 of glucose attacks the terminal phosphorus of ATP directly. The phosphoryl group, $\mathrm{PO_3^{2-}}$, passes from one molecule to the other without ever becoming free phosphate. The hydrolysis is a step in the bookkeeping, not in the flask.

In other cases the group is first attached to the substrate or to the enzyme, and the activated intermediate reacts in a second step. In motor proteins and ion pumps the link is mechanical: binding ATP, splitting it and releasing the products each change the shape of the protein, so that the cycle cannot turn without the movement.

### How far coupling shifts an equilibrium

Compare the ratio of glucose 6-phosphate to glucose at equilibrium by the two routes, with the concentrations above.

1. Direct reaction with phosphate: $K' = \mathrm e^{-13/2.479} = 5.3\times10^{-3}$, so the ratio is $K'[\mathrm{P_i}] = 5.3\times10^{-3}\times5\times10^{-3} = 2.6\times10^{-5}$.
2. Coupled reaction: $K' = \mathrm e^{17/2.479} = 9.5\times10^{2}$, so the ratio is $K'[\mathrm{ATP}]/[\mathrm{ADP}] = 9.5\times10^{2}\times10 = 9.5\times10^{3}$.

Coupling to one ATP raises the ratio by $9.5\times10^3/2.6\times10^{-5} \approx 3.6\times10^8$. This is the same factor as $K'/Q$ for hydrolysis, and it must be: dividing the two expressions leaves $K'_\text{hyd}[\mathrm{ATP}]/([\mathrm{ADP}][\mathrm{P_i}])$. The displacement of ATP from equilibrium is handed on to the other reaction, whatever that reaction is. A process coupled to two ATP gains the square of the factor.

## A carrier in the middle of the scale

ATP is not the compound with the most negative Gibbs energy of hydrolysis. Some metabolites release more, and can transfer a phosphoryl group *to* ADP; many simple phosphate esters, such as glucose 6-phosphate, release less, and are made *from* ATP. Being in the middle is what makes ATP useful as a carrier. The first direction, called substrate-level phosphorylation, appears in *Glycolysis*; most ATP in cells that use oxygen is made instead by *Oxidative phosphorylation*.

## Common mistakes

- **"Energy is stored in the bond and released when it breaks."** Breaking bonds absorbs energy. The release belongs to the overall reaction in water.
- **Using $\Delta_r G'^\circ$ to judge direction in a cell.** Only $\Delta_r G$, with the actual concentrations, does so.
- **Treating coupling as a transfer of heat.** At uniform temperature heat cannot drive the second reaction; a common mechanism can.
- **Confusing drive with speed.** A very negative $\Delta_r G$ says nothing about the rate.

The calculation also has limits. It used a standard value for $298\unit{K}$, while many cells are warmer, and it ignored the changes caused by different $\mathrm{Mg^{2+}}$ concentrations. The total concentrations in a cell also include molecules bound to proteins, which do not count in $Q$. The result is therefore good to several $\mathrm{kJ/mol}$, not to the decimal shown.

## Connections

This page combines the [Gibbs energy of reaction](../../general-chemistry/thermochemistry/gibbs-energy-of-reaction.md) with the reaction quotient, and applies both to a mixture that never reaches equilibrium. *Glycolysis* spends ATP in its first steps and recovers more later. *Oxidative phosphorylation* shows how the ratio of ATP to ADP is kept high, by coupling the synthesis of ATP to a proton gradient.
