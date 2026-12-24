---
id: biochemistry/metabolism/nitrogen-metabolism
title: "Amino acid and nitrogen metabolism"
summary: "Removal of amino groups by transamination, the urea cycle, and the fate of the carbon skeletons of amino acids."
prerequisites: [biochemistry/metabolism/citric-acid-cycle, biochemistry/biomolecules/amino-acids]
tags: [biochemistry, metabolism, amino-acids, urea-cycle, transamination]
aliases: [metabolismo degli amminoacidi, ciclo dell'urea, metabolismo dell'azoto]
references:
  - title: "Amino Acid Metabolism in Liver Mitochondria: From Homeostasis to Disease"
    author: "Ranya Erdal, Kıvanç Birsoy, Gokhan Unlu"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC12300550/"
    license: "CC-BY-4.0"
    note: "Glutamate dehydrogenase and its control, carbamoyl phosphate synthetase 1 and N-acetylglutamate, ornithine transcarbamoylase, arginase, glutamine as nitrogen carrier, aspartate export."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Carbohydrates and fats can be burnt to carbon dioxide and water. An [amino acid](../biomolecules/amino-acids.md) also contains nitrogen, for which the citric acid cycle has no use, and which would be released as toxic ammonia. The breakdown of amino acids is therefore a job in two parts. First the amino group is taken off and turned into something harmless; then the remaining carbon skeleton is burnt or reused like any other fuel. Animals do this with the amino acids they eat in excess and with those from their own proteins, because there is no separate store of amino acids.

## Collecting the amino groups: transamination

Most amino acids lose their amino group by exchange. An **aminotransferase** moves it to 2-oxoglutarate (α-ketoglutarate), a member of the [citric acid cycle](citric-acid-cycle.md). The amino acid becomes a 2-oxo acid, and 2-oxoglutarate becomes glutamate. For alanine:

$$
\mathrm{alanine + 2\text{-}oxoglutarate \rightleftharpoons pyruvate + glutamate}
$$

No ammonia is set free, and the number of amino groups does not change. The value of the reaction lies in collection: nitrogen from many amino acids ends up on one, glutamate.

The coenzyme is **pyridoxal phosphate**, derived from vitamin $\mathrm{B_6}$. Its aldehyde group forms an imine with the amino group. In this state the bond between C-2 and its hydrogen is weakened, because the electrons it leaves behind spread into the ring of the coenzyme. A proton moves from C-2 to the carbon of the coenzyme, and hydrolysis then releases the oxo acid. The amino group stays on the coenzyme, now pyridoxamine phosphate, until 2-oxoglutarate arrives and the steps run backwards. Reactants and products have the same kinds of bonds, so the equilibrium constant is near 1, and the direction depends on the concentrations.

## Releasing ammonium in the right place

In the mitochondria of the liver **glutamate dehydrogenase** frees the nitrogen by oxidation:

$$
\mathrm{glutamate^- + NAD^+ + H_2O \rightleftharpoons 2\text{-}oxoglutarate^{2-} + NADH + NH_4^+ + H^+}
$$

The enzyme can also use $\mathrm{NADP^+}$. It is activated by ADP and inhibited by GTP, so it works faster when the cell is short of energy. Its product 2-oxoglutarate is ready to collect another amino group.

Free ammonium is toxic, above all to the brain, so most tissues send little of it into the general circulation. They attach it to glutamate, at the cost of one ATP, and export **glutamine**, which is neutral and harmless; the liver removes the amide nitrogen again. Muscle also exports nitrogen as alanine, made from pyruvate, and the liver can turn its carbon back into glucose.

## The urea cycle

Urea, $\mathrm{CO(NH_2)_2}$, is neutral, very soluble in water and of low toxicity. It is made in the liver by five enzymes, two in the mitochondrial matrix and three in the cytosol.

![The urea cycle. In the mitochondrial matrix ammonium and hydrogencarbonate form carbamoyl phosphate at the cost of two ATP (1), which converts ornithine to citrulline (2). In the cytosol citrulline joins aspartate, using a third ATP, to give argininosuccinate (3), which splits into fumarate and arginine (4). Water cuts arginine into urea and ornithine (5), which returns to the matrix. Nitrogen enters at two places, as ammonium and as aspartate.](../../../figures/biochemistry/metabolism/urea-cycle.svg)

1. **Carbamoyl phosphate synthetase 1** joins ammonium and hydrogencarbonate and spends two ATP. The product, $\mathrm{H_2N\text{-}CO\text{-}OPO_3^{2-}}$, carries an activated $\mathrm{H_2N\text{-}CO}$ group.
2. **Ornithine transcarbamoylase** transfers this group to the side-chain amino group of ornithine, an amino acid that does not occur in the genetic code. The product, citrulline, leaves for the cytosol.
3. **Argininosuccinate synthetase** joins citrulline to aspartate. ATP is split into AMP and diphosphate.
4. **Argininosuccinate lyase** releases the carbon chain of aspartate as fumarate; the nitrogen stays behind, giving arginine.
5. **Arginase** hydrolyses arginine to urea and ornithine, which goes back to step 2.

Ornithine is thus a carrier, like oxaloacetate in the citric acid cycle. Leaving out ATP, the sum of the five steps is

$$
\mathrm{NH_4^+ + HCO_3^- + aspartate^- \rightarrow CO(NH_2)_2 + fumarate^{2-} + 2\,H_2O + H^+}
$$

**The energy bill.** Three molecules of ATP are used, but one ends as AMP, and the diphosphate is hydrolysed too. Counted as conversions of ATP to ADP, a molecule of urea costs *four*. Part of this returns. Fumarate is hydrated to malate and oxidised to oxaloacetate, which gives one NADH, and transamination of oxaloacetate with glutamate makes a new aspartate. The second nitrogen of urea therefore also comes from the pool of glutamate.

The first enzyme is the main point of control. It works only when *N*-acetylglutamate is bound, and this activator is made faster when glutamate is plentiful, that is, when many amino acids are being broken down.

## Where the carbon skeletons go

The carbon skeletons of the twenty amino acids are funnelled into a few molecules of central metabolism.

| Entry point | Examples |
|---|---|
| pyruvate | alanine, serine, cysteine |
| 2-oxoglutarate | glutamate, glutamine, proline, arginine, histidine |
| succinyl-CoA | valine, methionine, isoleucine (part) |
| fumarate | phenylalanine, tyrosine (part) |
| oxaloacetate | aspartate, asparagine |
| acetyl-CoA or acetoacetate | leucine, lysine, and part of isoleucine, phenylalanine, tyrosine, tryptophan |

Entries that lead to pyruvate or to an intermediate of the cycle can give a net amount of glucose, and such amino acids are called **glucogenic**. Those that give only acetyl-CoA or acetoacetate are **ketogenic**: in animals just leucine and lysine. Several amino acids are both.

## Worked example 1: nitrogen from protein

Protein is about 16% nitrogen by mass. Breaking down $100\unit{g}$ completely releases $16\unit{g}$ of nitrogen, that is $16/14.007=1.14\unit{mol}$. With two nitrogen atoms per molecule this makes $0.571\unit{mol}$ of urea, or $34\unit{g}$ (molar mass $60.06\unit{g/mol}$), at a cost of $4\times0.571=2.3\unit{mol}$ of ATP.

## Worked example 2: ATP from alanine

Take two molecules of alanine, one supplying each nitrogen of a molecule of urea, with 2.5 ATP per NADH.

- Two pyruvate give, through acetyl-CoA, $2\times(2.5+10)=25$ ATP.
- Glutamate dehydrogenase gives one NADH: 2.5.
- Fumarate returning to oxaloacetate gives one NADH: 2.5.
- Urea costs 4.

The net is 26, or 13 ATP per alanine, against 12.5 for pyruvate alone. The electrons confirm the count:

$$
\mathrm{2\,C_3H_7NO_2 + 6\,O_2 \rightarrow CO(NH_2)_2 + 5\,CO_2 + 5\,H_2O}
$$

Six $\mathrm{O_2}$ take up 24 electrons, or 12 pairs. The coenzymes carry $2\times5=10$ pairs from pyruvate and 2 from the other two NADH.

## Common mistakes and limits

- *Transamination does not remove nitrogen from the body.* It only moves it.
- *The two nitrogen atoms of urea do not both come from free ammonium.* One enters with aspartate.
- *The carbon of urea comes from hydrogencarbonate*, not from an amino acid skeleton.
- Not every amino acid follows the general scheme. Serine and threonine can lose ammonia directly, and lysine is not degraded by a simple transamination of C-2.
- Urea is one solution among several. Many fish release ammonia into the water, and birds excrete uric acid, which needs little water.

## Connections

The page completes the picture of the [citric acid cycle](citric-acid-cycle.md) as a meeting point: amino acids fill it up as well as drain it, since the transaminations run both ways and also make amino acids. The glucogenic skeletons feed *Gluconeogenesis*, and the ketogenic ones join the products of *Fatty acid metabolism*. The energy of the NADH is recovered in *Oxidative phosphorylation*.
