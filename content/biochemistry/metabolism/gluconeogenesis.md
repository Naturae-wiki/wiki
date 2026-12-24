---
id: biochemistry/metabolism/gluconeogenesis
title: "Gluconeogenesis"
summary: "Making glucose from pyruvate and other precursors, the bypasses around the irreversible steps of glycolysis, and reciprocal regulation."
prerequisites: [biochemistry/metabolism/glycolysis, biochemistry/enzymes/cooperativity-and-allosteric-regulation]
tags: [biochemistry, metabolism, gluconeogenesis, glucose, allosteric-regulation]
aliases: [gluconeogenesi, neoglucogenesi]
references:
  - title: "Cerebral Gluconeogenesis and Diseases"
    author: "Yip, Geng, Shen, Ding"
    url: "https://doi.org/10.3389/fphar.2016.00521"
    license: "CC-BY-4.0"
    note: "The four enzymes of the bypasses, their location and cofactors, seven shared steps, acetyl-CoA, AMP and fructose 2,6-bisphosphate as regulators, no net glucose from acetyl groups."
  - title: "Chemistry 2e, Free Energy"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68819/index.cnxml"
    license: "CC-BY-4.0"
    note: "Standard Gibbs energies of glucose phosphorylation by ATP (-17 kJ) and of ATP hydrolysis (-30 kJ), used in the glucose 6-phosphate example."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Gluconeogenesis is the synthesis of glucose from molecules that are not sugars, mostly with three or four carbon atoms: pyruvate, lactate, glycerol and the carbon skeletons of many amino acids. In mammals it takes place mainly in the liver and also in the kidney. It matters because some cells, such as red blood cells, depend on glucose, and the glycogen store of the liver lasts only for a limited time without food.

The picture to keep in mind is a mountain road with three one-way stretches. Going down is [glycolysis](glycolysis.md). To go up, the cell uses the same road wherever traffic can run both ways, and builds a different road around each one-way stretch. The detours cost more energy, and that is what makes the climb possible.

## Why glycolysis cannot simply run backwards

Seven of the ten steps of glycolysis work near equilibrium in the cell. A small change of concentrations reverses them, and the same enzymes serve both directions. Steps 1, 3 and 10 have a large negative $\Delta G$ in the cell and block the way back.

**Example: reversing hexokinase.** The standard value for glucose + ATP $\rightarrow$ glucose 6-phosphate + ADP is $-17\unit{kJ/mol}$. For the reverse reaction it is $+17\unit{kJ/mol}$, and at $298\unit{K}$

$$K_\text{rev} = \frac{[\text{glucose}][\mathrm{ATP}]}{[\text{glucose 6-phosphate}][\mathrm{ADP}]} = e^{-17/(8.314\times10^{-3}\times298)} \approx 1.1\times10^{-3}$$

Assume glucose at $5\unit{mmol/L}$ and $[\mathrm{ATP}]/[\mathrm{ADP}] = 10$, values of the right order for a cell. To push the reaction backwards, glucose 6-phosphate would have to exceed

$$\frac{5\times10^{-3}\times 10}{1.1\times10^{-3}}\unit{mol/L} \approx 5\times10^{1}\unit{mol/L}$$

No solution can hold that much. The cell needs another reaction, not another concentration.

That other reaction is hydrolysis. Subtracting the hydrolysis of ATP ($-30\unit{kJ/mol}$), one finds for glucose 6-phosphate + water $\rightarrow$ glucose + phosphate

$$\Delta G^\circ = -30 - (-17) = -13\unit{kJ/mol}$$

It is favourable, because the phosphate is released into solution and is not used to rebuild ATP. The ATP spent on the way down is not recovered.

![Glycolysis, with arrows pointing down on the left, and gluconeogenesis, with arrows pointing up on the right. The double-headed arrows in the centre stand for the seven shared steps. The three bypasses replace hexokinase, phosphofructokinase-1 and pyruvate kinase; the last one needs two enzymes and passes through oxaloacetate.](../../../figures/biochemistry/metabolism/gluconeogenesis-bypasses.svg)

## Bypass 1: from pyruvate to phosphoenolpyruvate

Phosphoenolpyruvate (PEP) is a phosphate ester of an enol, and making it from pyruvate takes more energy than one ATP supplies. Two enzymes share the task.

**Pyruvate carboxylase**, in the mitochondrion, adds a carboxylate group:

$$\mathrm{pyruvate^- + HCO_3^- + ATP^{4-} \rightarrow oxaloacetate^{2-} + ADP^{3-} + HPO_4^{2-} + H^+}$$

Its cofactor is biotin, bound to the enzyme by a flexible arm. ATP first activates hydrogencarbonate, and the carboxylate is loaded on biotin. The arm then carries it to a second site, where it is transferred to the methyl carbon of pyruvate.

**PEP carboxykinase** removes the same carbon again:

$$\mathrm{oxaloacetate^{2-} + GTP^{4-} \rightarrow PEP^{3-} + CO_2 + GDP^{3-}}$$

Adding a carbon only to lose it seems pointless, but the loss is the driving force. Decarboxylation of a beta-keto acid leaves the electrons of the broken C–C bond in an enolate; GTP traps this enolate by phosphorylating its oxygen. ATP is spent to install a good leaving group, $\mathrm{CO_2}$, and its departure helps to pay for the enol phosphate.

Oxaloacetate does not cross the inner mitochondrial membrane easily. Where the carboxykinase is in the cytosol, oxaloacetate is commonly reduced to malate, which is exported and oxidised again. This also carries NADH equivalents to the cytosol, where the reversal of step 6 needs them. In the human liver the carboxykinase is present in both compartments.

## Bypasses 2 and 3: two hydrolyses

**Fructose 1,6-bisphosphatase** hydrolyses the phosphate ester on carbon 1:

$$\text{fructose 1,6-bisphosphate} + \mathrm{H_2O} \rightarrow \text{fructose 6-phosphate} + \mathrm{P_i}$$

**Glucose 6-phosphatase** does the same on carbon 6 of glucose 6-phosphate and frees glucose. It sits in the membrane of the endoplasmic reticulum. Muscle has too little of it to release glucose into the blood, so glucose 6-phosphate made in muscle is used there; the liver and the kidney can export glucose.

## What it costs

Starting from pyruvate, the sum is

$$\mathrm{2\,pyruvate^- + 4\,ATP^{4-} + 2\,GTP^{4-} + 2\,NADH + 6\,H_2O \rightarrow glucose + 4\,ADP^{3-} + 2\,GDP^{3-} + 6\,HPO_4^{2-} + 2\,NAD^+ + 2\,H^+}$$

The charge is $-26$ on both sides. The six nucleoside triphosphates come from three steps, each occurring twice: pyruvate carboxylase (ATP), PEP carboxykinase (GTP) and phosphoglycerate kinase running backwards (ATP).

Glycolysis yields 2 ATP per glucose. Going down and up again therefore costs $6 - 2 = 4$ triphosphates. Under cell conditions each hydrolysis is worth very roughly $-50\unit{kJ/mol}$, so the four extra ones add about $-200\unit{kJ/mol}$. This turns an unfavourable path into a favourable one. Glycolysis and gluconeogenesis can thus *both* be favourable under the same conditions. That is no paradox, since their net reactions differ by four hydrolyses.

**The lactate loop.** Muscle working faster than its oxygen supply allows, and red blood cells at all times, send lactate to the blood. The liver oxidises it to pyruvate and makes glucose, which returns to them: this is the Cori cycle. The oxidation of lactate gives the two NADH that gluconeogenesis needs. The peripheral cell gains 2 ATP per glucose, the liver spends 6, and the body as a whole pays 4 to move the work of regenerating ATP to an organ with plenty of oxygen.

## Where the carbon comes from

- **Lactate and alanine** become pyruvate in a single step, by oxidation and by transamination.
- **Glycerol** from fats is phosphorylated and oxidised to dihydroxyacetone phosphate. It enters above PEP and avoids bypass 1, so it costs less.
- **Many amino acids** give pyruvate or intermediates of the citric acid cycle, and leave it as oxaloacetate.

Acetyl-CoA is *not* on the list in animals. Pyruvate dehydrogenase is irreversible, and for every two acetyl carbons that enter the citric acid cycle two leave as $\mathrm{CO_2}$. Hence fatty acids with an even number of carbons give no net glucose, apart from minor side routes. Plants and many bacteria have two extra enzymes, the glyoxylate cycle, which skip the losses of $\mathrm{CO_2}$.

## Reciprocal regulation

If both pathways ran at full speed in the same cell, the net result would be the hydrolysis of ATP and heat. The cell avoids most of this waste by using signals that push the two directions in opposite ways.

| Signal | Meaning | Glycolysis | Gluconeogenesis |
|---|---|---|---|
| AMP high | energy is low | activates phosphofructokinase-1 | inhibits fructose 1,6-bisphosphatase |
| Fructose 2,6-bisphosphate high | glucose is plentiful | activates phosphofructokinase-1 | inhibits fructose 1,6-bisphosphatase |
| Acetyl-CoA high | fuel is plentiful | inhibits pyruvate dehydrogenase, the exit to the cycle | activates pyruvate carboxylase |

Fructose 2,6-bisphosphate is made and destroyed by one protein with two active sites, a kinase and a phosphatase. In the liver, glucagon leads to phosphorylation of this protein. The kinase is switched off, the phosphatase on, the signal molecule disappears and gluconeogenesis wins. Insulin has the opposite effect. Over hours, hormones also change how much of the key enzymes is made.

**A worked example of sensitivity.** Suppose that phosphofructokinase-1 runs at 10 units and fructose 1,6-bisphosphatase at 9, so the net flow downward is 1. Let a signal raise the first by 20 % and lower the second by 20 %. The rates become 12 and 7.2, and the net flow 4.8: almost five times greater, from changes of one fifth. If the opposing reaction were absent, the same signal would raise the flow only from 1 to 1.2. A little cycling is the price of a sensitive control.

## Common mistakes

- *"Gluconeogenesis is glycolysis in reverse."* Seven steps are shared; three are replaced by four other enzymes.
- *"The phosphatases regenerate ATP."* They release phosphate. Running phosphofructokinase-1 backwards would make ATP, and that is why it does not go.
- *"Fat turns into glucose."* In animals the glycerol part can; the acetyl-CoA from fatty acids gives no net glucose.
- *"The pathway supplies energy to the liver."* It consumes ATP, which is provided largely by the oxidation of fatty acids.

The numbers above use simplified standard values and assumed concentrations. They show orders of magnitude and not the state of a particular cell, and the distribution of enzymes between compartments differs among species.

## Connections

The page completes [glycolysis](glycolysis.md) and applies [allosteric regulation](../enzymes/cooperativity-and-allosteric-regulation.md) and [coupled reactions](atp-and-coupled-reactions.md) to a pair of opposite pathways. Oxaloacetate links it to the *citric acid cycle*, the alanine and other amino acids to *amino acid and nitrogen metabolism*, and the ATP it spends to *fatty acid metabolism*. A similar series of reactions, with NADPH in place of NADH, builds sugars in the Calvin cycle of *photosynthesis*.
