---
id: biochemistry/metabolism/citric-acid-cycle
title: "Citric acid cycle"
summary: "The oxidation of acetyl groups to carbon dioxide, the electrons it yields as reduced coenzymes, its control, and its role in biosynthesis."
prerequisites: [biochemistry/metabolism/glycolysis]
tags: [biochemistry, metabolism, citric-acid-cycle, mitochondria, coenzymes]
aliases: [ciclo di Krebs, ciclo dell'acido citrico, ciclo degli acidi tricarbossilici]
references:
  - title: "Mitochondrial TCA cycle metabolites control physiology and disease"
    author: "Inmaculada Martínez-Reyes, Navdeep S. Chandel"
    url: "https://doi.org/10.1038/s41467-019-13668-3"
    license: "CC-BY-4.0"
    note: "Sequence of intermediates, 2 CO2, 3 NADH, 1 reduced flavin and 1 GTP per turn, succinate dehydrogenase in the respiratory chain, inhibitors, anaplerosis, export of citrate."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The citric acid cycle, also called the Krebs cycle or tricarboxylic acid cycle, finishes the oxidation of the carbon that comes from food. Sugars, fatty acids and many amino acids are first cut down to a two-carbon acetyl group, carried by coenzyme A. The cycle turns the two carbons into carbon dioxide and hands eight electrons to carriers.

The picture to keep in mind is a loading dock that is used again and again. A four-carbon molecule, oxaloacetate, picks up the acetyl group. The six-carbon product loses two carbons as $\mathrm{CO_2}$ and is rebuilt, step by step, into oxaloacetate. The carrier is not used up, so a small amount can process a large amount of acetyl groups. Very little ATP is made directly: the main product is the set of electrons, which are worth most of the energy later on.

In eukaryotes the enzymes sit in the mitochondrial matrix, with one exception, succinate dehydrogenase, which is bound to the inner membrane.

## The entry: from pyruvate to acetyl-CoA

Pyruvate from [glycolysis](glycolysis.md) is carried into the mitochondrion, where the pyruvate dehydrogenase complex catalyses

$$\mathrm{pyruvate^- + CoA + NAD^+ \rightarrow acetyl\text{-}CoA + CO_2 + NADH}$$

Here CoA is the free coenzyme with its thiol group. The complex joins three catalytic activities and uses five cofactors: thiamine diphosphate, lipoamide, coenzyme A, FAD and $\mathrm{NAD^+}$. The energy of the oxidation is partly kept in the thioester bond of acetyl-CoA. The step is practically irreversible, and animals have no enzyme that turns acetyl-CoA back into pyruvate. The entry reaction is not part of the cycle itself: fatty acids reach acetyl-CoA without passing through pyruvate.

## The eight steps

1. **Citrate synthase.** The methyl carbon of acetyl-CoA attacks the keto group of oxaloacetate, and hydrolysis releases CoA. The hydrolysis of the thioester makes the step strongly favourable.
2. **Aconitase** removes water from citrate and adds it back the other way round, giving isocitrate. Citrate is a tertiary alcohol, which cannot be oxidised to a ketone; isocitrate is a secondary alcohol, which can.
3. **Isocitrate dehydrogenase** oxidises that alcohol. The resulting keto acid loses its beta carboxylate as $\mathrm{CO_2}$. Products: 2-oxoglutarate ($\alpha$-ketoglutarate) and NADH.
4. **2-Oxoglutarate dehydrogenase**, a complex built like pyruvate dehydrogenase, does the same chemistry on a longer chain: $\mathrm{CO_2}$, NADH and the thioester succinyl-CoA.
5. **Succinyl-CoA synthetase** uses the thioester to phosphorylate GDP or ADP, depending on the form of the enzyme. This is the one substrate-level phosphorylation of the cycle.
6. **Succinate dehydrogenase** removes two hydrogen atoms from neighbouring carbons, giving fumarate. The electrons go to FAD bound to the enzyme, and from there to ubiquinone (Q), which becomes $\mathrm{QH_2}$. The enzyme is also complex II of the respiratory chain.
7. **Fumarase** adds water to the double bond: (S)-malate.
8. **Malate dehydrogenase** oxidises malate to oxaloacetate and makes the third NADH.

Steps 6 to 8 follow a common pattern: make a C=C bond, add water, oxidise the alcohol to a ketone. The pattern turns a $\mathrm{CH_2}$ group into a carbonyl group, and it returns in the oxidation of fatty acids.

![The cycle with the number of carbon atoms of each intermediate. Carbon dioxide leaves at steps 3 and 4, reduced carriers form at steps 3, 4, 6 and 8, and GTP or ATP forms at step 5.](../../../figures/biochemistry/metabolism/citric-acid-cycle-map.svg)

## The balance, checked by electrons and oxygen

One turn, with GDP as the acceptor, adds up to

$$\mathrm{acetyl\text{-}CoA + 3\,NAD^+ + Q + GDP^{3-} + HPO_4^{2-} + 2\,H_2O \rightarrow 2\,CO_2 + 3\,NADH + 2\,H^+ + QH_2 + GTP^{4-} + CoA}$$

**Electrons.** In the acetyl group the methyl carbon has oxidation state $-3$ and the carbonyl carbon $+3$ (counting sulfur as the more electronegative partner), so the sum is 0. In two $\mathrm{CO_2}$ it is $+8$. Eight electrons must leave, and the carriers take $3\times2 + 1\times2 = 8$.

**Oxygen.** Two $\mathrm{CO_2}$ contain four oxygen atoms, and the acetyl group brings one. Two more come from the two water molecules, and the last from phosphate in step 5. None comes from $\mathrm{O_2}$: the carbon is oxidised by loss of electrons and by water. Oxygen is needed only further on, to take the electrons back from the carriers.

**Worked example: one glucose.** The complete oxidation of glucose, $\mathrm{C_6H_{12}O_6 + 6\,O_2 \rightarrow 6\,CO_2 + 6\,H_2O}$, moves 24 electrons, because six carbons go from 0 to $+4$. Each stage delivers:

| Stage, per glucose | NADH | $\mathrm{QH_2}$ | Electrons |
|---|---|---|---|
| Glycolysis | 2 | 0 | 4 |
| Two pyruvate to two acetyl-CoA | 2 | 0 | 4 |
| Two turns of the cycle | 6 | 2 | 16 |
| Total | 10 | 2 | 24 |

The sum agrees with the overall reaction, and two thirds of the electrons come from the cycle. Direct phosphorylation gives only two GTP or ATP from the two turns.

## Which carbons leave

The two $\mathrm{CO_2}$ of a given turn are not the two carbons that have just entered. Citrate has two identical $\mathrm{CH_2COO^-}$ arms, but it is prochiral: the asymmetric active site of aconitase tells them apart and always works on the arm that came from oxaloacetate. In the first turn the acetyl carbons therefore survive.

Suppose the *carbonyl* carbon of acetyl-CoA is labelled with $\mathrm{^{13}C}$. After step 5 it is in one carboxylate of succinate. Succinate is symmetric and its two ends are equivalent, so the label is spread equally over the two carboxylates of oxaloacetate. In the second turn both carboxylates are lost, and all the label leaves then. A label in the *methyl* carbon ends in the two inner carbons of oxaloacetate; none is lost in the second turn, and half is lost in the third. The *net* change per turn is still one acetyl group oxidised, since the amount of oxaloacetate does not change.

## Why the cycle keeps turning

Step 8 looks like an obstacle. Its transformed standard Gibbs energy, at pH 7, is about $+30\unit{kJ/mol}$ in textbook tables, so at $298\unit{K}$

$$K' = e^{-30/(8.314\times10^{-3}\times 298)} \approx 6\times10^{-6}$$

Take a malate concentration of $0.2\unit{mmol/L}$ and a ratio $[\mathrm{NAD^+}]/[\mathrm{NADH}] = 10$, chosen as an illustration. At equilibrium the oxaloacetate concentration would be about $6\times10^{-6}\times10\times0.2\unit{mmol/L} \approx 1\times10^{-5}\unit{mmol/L}$, that is $0.01\unit{\mu mol/L}$. It is tiny, but not zero. The very favourable step 1 consumes oxaloacetate even at such levels and so pulls step 8 forward. This is coupling through a shared intermediate.

## Control

The cycle follows the demand for energy, mainly in three ways.

- **Supply of oxidised carriers.** If the respiratory chain slows down, NADH accumulates and $\mathrm{NAD^+}$ falls. NADH also inhibits the regulated dehydrogenases, so the cycle stops soon after respiration does.
- **Allosteric signals of energy state.** ATP inhibits pyruvate dehydrogenase and isocitrate dehydrogenase, whereas ADP stimulates isocitrate dehydrogenase in many organisms. In animal mitochondria, calcium ions, which rise when a muscle contracts, activate the dehydrogenases.
- **Product inhibition.** Succinyl-CoA inhibits citrate synthase and 2-oxoglutarate dehydrogenase; acetyl-CoA inhibits pyruvate dehydrogenase.

## A source of building blocks

The intermediates are also raw materials. Citrate exported to the cytosol provides acetyl-CoA for fatty acids. 2-Oxoglutarate and oxaloacetate become glutamate and aspartate by gaining an amino group. Succinyl-CoA goes into haem in animals. Oxaloacetate is a starting point for glucose.

Every intermediate removed lowers the amount of oxaloacetate and would slow the cycle. Reactions that refill it are called **anaplerotic**. A main one in animals is pyruvate carboxylase, which makes oxaloacetate from pyruvate and hydrogencarbonate at the cost of one ATP. Acetyl-CoA activates it, which is logical: much acetyl-CoA means that more oxaloacetate is needed. Another route turns glutamine into 2-oxoglutarate.

## Common mistakes

- *"The cycle uses oxygen."* No step has $\mathrm{O_2}$ as a reactant. The dependence is indirect, through the reoxidation of NADH and $\mathrm{QH_2}$.
- *"Acetyl-CoA refills the cycle."* Two carbons enter and two leave, so acetyl-CoA alone gives no net oxaloacetate.
- *"$\mathrm{FADH_2}$ diffuses to the respiratory chain."* The flavin stays bound to succinate dehydrogenase; the mobile product is $\mathrm{QH_2}$. Books that count one $\mathrm{FADH_2}$ per turn mean the same two electrons.

The simple circle is a model. In real cells intermediates enter and leave all the time, parts of the cycle can run backwards, and some bacteria use modified versions.

## Connections

The cycle receives the pyruvate made by [glycolysis](glycolysis.md) and rests on the idea of [coupled reactions](atp-and-coupled-reactions.md). Its NADH and $\mathrm{QH_2}$ feed *oxidative phosphorylation*, where most of the ATP is made. *Fatty acid metabolism* supplies acetyl-CoA, *amino acid and nitrogen metabolism* exchanges carbon skeletons with the cycle, and *gluconeogenesis* starts from its oxaloacetate.
