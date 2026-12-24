---
id: biochemistry/metabolism/fatty-acid-metabolism
title: "Fatty acid metabolism"
summary: "Beta-oxidation of fatty acids to acetyl-CoA and its energy yield, compared with the separate pathway that builds them."
prerequisites: [biochemistry/metabolism/citric-acid-cycle, biochemistry/biomolecules/lipids]
tags: [biochemistry, metabolism, fatty-acids, beta-oxidation, lipogenesis]
aliases: [metabolismo degli acidi grassi, beta-ossidazione, sintesi degli acidi grassi]
references:
  - title: "Metabolic Contrasts: Fatty Acid Oxidation and Ketone Bodies in Healthy Brains vs. Glioblastoma Multiforme"
    author: "Corina Tamas, Flaviu Tamas, Attila Kovecsi, Alina Cehan, Adrian Balasa"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC11122426/"
    license: "CC-BY-4.0"
    note: "Sections on β-oxidation, carnitine shuttle and ketone bodies: activation, CPT I and II, four reactions and enzymes, acetoacetate and 3-hydroxybutyrate. Yields and synthesis not covered."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A fatty acid is a long hydrocarbon chain with a carboxyl group at one end. Cells take it apart as one might take apart a chain of paired beads: always from the same end, two carbons at a time. Each pair leaves as acetyl-CoA, the same molecule that carbohydrates supply to the [citric acid cycle](citric-acid-cycle.md), and each cut hands over four electrons. The pathway is called **β-oxidation**, because the carbon that gets oxidised is the second one after the carboxyl carbon, the β carbon (C-3). Building a fatty acid also proceeds two carbons at a time, but with other enzymes, other coenzymes and in another part of the cell.

## Getting the fatty acid into the mitochondrion

Fatty acids are stored as triglycerides (see [lipids](../biomolecules/lipids.md)) and released by hydrolysis. A carboxylate is a poor starting point for the chemistry to come, so the first step is **activation**: an enzyme on the outer mitochondrial membrane or the endoplasmic reticulum joins the acid to coenzyme A.

$$
\mathrm{RCOO^- + ATP + CoA\text{-}SH \rightarrow RCO\text{-}SCoA + AMP + PP_i}
$$

The diphosphate $\mathrm{PP_i}$ is then hydrolysed, which pulls the reaction forward. Since ATP is taken down to AMP, and a second ATP is needed to turn that AMP back into ADP, the cost is counted as **two ATP**.

Long-chain acyl-CoA cannot cross the inner membrane. The enzyme carnitine palmitoyltransferase 1 (CPT1) moves the acyl group to a small carrier, **carnitine**; a translocase takes acylcarnitine in and carnitine out; and a second transferase (CPT2) restores acyl-CoA in the matrix. This entry is the main point at which the use of long-chain fatty acids is controlled.

## The four reactions of one round

![One round of beta-oxidation. An acyl-CoA with n carbons is oxidised by FAD to a trans double bond between C-2 and C-3, water is added to give an alcohol on C-3, NAD oxidises the alcohol to a ketone, and coenzyme A cuts the bond between C-2 and C-3. The products are acetyl-CoA and an acyl-CoA shorter by two carbons, which starts the next round.](../../../figures/biochemistry/metabolism/beta-oxidation-spiral.svg)

1. **Oxidation.** An acyl-CoA dehydrogenase removes a hydrogen from C-2 and one from C-3, leaving a *trans* double bond. The electrons go to FAD bound to the enzyme and from there, through carrier proteins, to ubiquinone.
2. **Hydration.** Water adds across the double bond, with the hydroxyl group on C-3.
3. **Oxidation.** The alcohol on C-3 becomes a ketone, and $\mathrm{NAD^+}$ becomes NADH.
4. **Cleavage.** The sulfur of a new coenzyme A attacks the ketone, and the bond between C-2 and C-3 breaks. This *thiolysis* gives acetyl-CoA and an acyl-CoA with two carbons fewer.

The logic lies in the third step. A plain carbon-carbon bond in a chain is hard to break. Once C-3 is a ketone, the two electrons of the bond can leave onto the acetyl-CoA fragment, where the carbonyl group of the thioester spreads the negative charge. Reactions 1 to 3 repeat, on a different molecule, the sequence from succinate to oxaloacetate in the citric acid cycle: a double bond, an alcohol, a ketone.

## Worked example: the yield from palmitate

Palmitate has 16 carbons. The last round cuts a four-carbon chain into two acetyl-CoA, so 7 rounds give 8 acetyl-CoA:

$$
\mathrm{C_{15}H_{31}CO\text{-}SCoA + 7\,CoA\text{-}SH + 7\,FAD + 7\,NAD^+ + 7\,H_2O \rightarrow 8\,CH_3CO\text{-}SCoA + 7\,FADH_2 + 7\,NADH + 7\,H^+}
$$

Use the approximate yields of *Oxidative phosphorylation*, 2.5 ATP per NADH and 1.5 per $\mathrm{FADH_2}$. An acetyl-CoA in the citric acid cycle gives 3 NADH, 1 $\mathrm{FADH_2}$ and 1 GTP, that is $7.5+1.5+1=10$.

| Source | ATP |
|---|---|
| 8 acetyl-CoA, 10 each | 80 |
| 7 NADH, 2.5 each | 17.5 |
| 7 FADH₂, 1.5 each | 10.5 |
| activation | −2 |
| **net** | **106** |

Glucose, with 6 carbons, gives at most about 32, so palmitate yields $106/16=6.6$ ATP per carbon against $32/6=5.3$. Per gram the gap is wider. With molar masses of $256.4\unit{g/mol}$ for palmitic acid and $180.2\unit{g/mol}$ for glucose, the yields are 0.41 and $0.18\unit{mol}$ of ATP per gram, a factor of 2.3. Carbon in glucose is already partly oxidised, and its oxygen atoms add mass without adding fuel. Fat is moreover stored almost without water.

**Check by counting electrons.** Complete combustion is

$$
\mathrm{C_{16}H_{32}O_2 + 23\,O_2 \rightarrow 16\,CO_2 + 16\,H_2O}
$$

Each $\mathrm{O_2}$ accepts four electrons, so $23\times4=92$ electrons, or 46 pairs, must leave the fuel. The coenzymes carry $7+7=14$ pairs from β-oxidation and $8\times4=32$ from the citric acid cycle, in total 46. The equation also gives the ratio of $\mathrm{CO_2}$ produced to $\mathrm{O_2}$ consumed, $16/23=0.70$; for glucose it is 1. Measuring this ratio in breath indicates which fuel is being used.

## Chains that need extra steps

- **Unsaturated acids.** The *cis* double bonds of natural fatty acids do not suit the second enzyme. An isomerase moves them to the *trans* position between C-2 and C-3, and a reductase using NADPH helps with some polyunsaturated acids. A bond already present means one $\mathrm{FADH_2}$ fewer.
- **Odd chains.** The last cut leaves propionyl-CoA, with three carbons. It is carboxylated and rearranged to succinyl-CoA, which enters the citric acid cycle.
- **Very long chains** are first shortened in peroxisomes. There the first oxidation passes its electrons directly to $\mathrm{O_2}$, giving hydrogen peroxide, and their energy is lost as heat.

## When acetyl-CoA exceeds what the cycle can take

During fasting the liver oxidises much fat while its oxaloacetate is drawn off to make glucose. Acetyl-CoA then accumulates and is converted into **ketone bodies**, chiefly acetoacetate and 3-hydroxybutyrate. These are soluble, travel in the blood, and are turned back into acetyl-CoA by tissues such as brain and muscle.

## Building fatty acids is a separate pathway

Synthesis takes place in the cytosol in animals. Acetyl-CoA, exported from the mitochondrion as citrate, is first carboxylated by **acetyl-CoA carboxylase**, at the cost of one ATP, to malonyl-CoA. The large enzyme **fatty acid synthase** then adds two carbons per round to a chain held on a flexible arm, the acyl carrier protein. The $\mathrm{CO_2}$ attached in malonyl-CoA leaves again as the new bond forms, and its loss drives the condensation. A reduction, a dehydration and a second reduction follow, the reverse order of the chemistry above. For palmitate:

$$
\mathrm{8\,acetyl\text{-}CoA + 7\,ATP + 14\,NADPH + 6\,H^+ \rightarrow palmitate + 8\,CoA + 7\,ADP + 7\,P_i + 14\,NADP^+ + 6\,H_2O}
$$

| | β-oxidation | Synthesis |
|---|---|---|
| Place (animals) | mitochondrial matrix | cytosol |
| Carrier of the chain | coenzyme A | acyl carrier protein |
| Electron carriers | FAD, $\mathrm{NAD^+}$ | NADPH |
| Two-carbon unit | leaves as acetyl-CoA | arrives as malonyl-CoA |

Separate pathways can both be favourable, and they can be controlled in opposite directions. **Malonyl-CoA**, the first product committed to synthesis, inhibits CPT1. When synthesis runs, newly made chains are kept out of the mitochondrion and are not burnt at once.

## Common mistakes and limits

- *Sixteen carbons need seven rounds, not eight*, since the final cut makes two acetyl-CoA.
- *Animals cannot turn acetyl-CoA from fat into a net amount of glucose.* Two carbons enter the citric acid cycle and two leave as $\mathrm{CO_2}$. Plants and many bacteria can, through the glyoxylate cycle.
- *β-oxidation has no step that uses ATP*; the cost lies in the activation.
- The figure of 106 ATP depends on the rounded yields per coenzyme, and it is a ceiling: leaks and transport lower it.

## Connections

β-Oxidation is a feeder of the [citric acid cycle](citric-acid-cycle.md) and of the respiratory chain. The use of coenzyme A, FAD and $\mathrm{NAD^+}$ is that described in [enzyme cofactors](../enzymes/enzyme-cofactors.md). The amino acids provide a third stream of fuel, treated in *Amino acid and nitrogen metabolism*.
