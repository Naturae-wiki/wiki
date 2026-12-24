---
id: organic-chemistry/functional-group-chemistry/aldol-reaction
title: "Aldol reaction"
summary: "Addition of an enolate to an aldehyde or ketone, loss of water to give conjugated products, and crossed and intramolecular versions."
prerequisites: [organic-chemistry/functional-group-chemistry/enols-and-enolates]
tags: [organic-chemistry, aldol-reaction, enolates, carbon-carbon-bond-formation, condensation]
aliases: ["Reazione aldolica", "Condensazione aldolica", "Addizione aldolica"]
references:
  - title: "Application of Polyamines and Amino Acid Derivatives Based on 2-Azabicycloalkane Backbone in Enantioselective Aldol Reaction"
    author: "Dominika Iwan, Karolina Kamińska, Elżbieta Wojaczyńska"
    url: "https://doi.org/10.3390/molecules26175166"
    license: "CC-BY-4.0"
    note: "The aldol reaction as a C–C bond-forming tool, two stereocentres formed in one step, syn and anti products, proline as catalyst. The mechanism in base is not in this source."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Add a little base to ethanal, and its molecules join in pairs. No other carbon compound is needed, because a carbonyl compound with α hydrogens has two personalities. Its carbonyl carbon is an electrophile, and its α carbon, once deprotonated, is a nucleophile. One molecule attacks another. The product has an aldehyde and an alcohol group, hence the name **aldol**.

$$
\mathrm{2\,CH_3CHO \rightleftharpoons CH_3CH(OH)CH_2CHO}
$$

The product is 3-hydroxybutanal. In general the reaction gives a **β-hydroxy carbonyl compound**: the OH group is on the second carbon from C=O. This pattern is the signature by which an aldol product is recognised.

## The mechanism in base

1. **Enolate formation.** A base such as $\mathrm{OH^-}$ removes an α proton. With a simple aldehyde or ketone only a small fraction is converted, as explained under [enols and enolates](enols-and-enolates.md).
2. **Attack.** The α carbon of the enolate adds to the carbonyl carbon of a second molecule, most of which are still intact. The π pair of that C=O moves to oxygen, and an alkoxide forms.
3. **Protonation.** The alkoxide takes a proton from water. Hydroxide is regenerated, so the base is a catalyst.

![Mechanism of the aldol reaction of ethanal in base. The enolate, drawn with a negative oxygen, sends its pair through the carbon-carbon double bond to the carbonyl carbon of a second ethanal, whose pi pair goes to oxygen. The alkoxide is protonated to 3-hydroxybutanal. Loss of water then gives but-2-enal, in which the carbon-carbon and carbon-oxygen double bonds are conjugated.](../../../figures/organic-chemistry/functional-group-chemistry/aldol-mechanism-of-ethanal.svg)

In acid the roles are played by neutral or positive species. The enol, not the enolate, is the nucleophile, and it attacks a carbonyl group activated by protonation of its oxygen. The connectivity of the product is the same.

## An equilibrium that may lie either way

Each step can go backwards. The reverse reaction, in which a β-hydroxy carbonyl compound splits into two carbonyl compounds, is the **retro-aldol** reaction.

One C=O π bond is replaced by a C–C σ bond, which lowers the enthalpy, but two molecules become one, which lowers the entropy. For aldehydes the balance is usually favourable. For ketones the C=O group is more stabilised and the product is more crowded, and the equilibrium often lies on the side of the starting material.

**Worked example.** Let $\mathrm{2A \rightleftharpoons B}$ with $K=[\mathrm B]/[\mathrm A]^2$, concentrations being divided by $1\unit{mol/L}$. If the initial concentration is $c_0$, then $[\mathrm A]+2[\mathrm B]=c_0$ and

$$
2K[\mathrm A]^2+[\mathrm A]-c_0=0,\qquad [\mathrm A]=\frac{-1+\sqrt{1+8Kc_0}}{4K}.
$$

Take $c_0=1.0$ and two values of $K$ chosen to illustrate the two situations. With $K=100$, $[\mathrm A]=0.068$: 93% of A has reacted. With $K=0.01$, $[\mathrm A]=0.981$: only 1.9% has reacted. *Check:* for small $K$ the reacted fraction should be close to $2Kc_0=2\%$, as found. Dilution favours the separate molecules, since it lowers $c_0$ in the product $Kc_0$. A poor equilibrium can be overcome by removing the product as it forms or by a later step that is favourable. The usual one is loss of water.

## Loss of water: aldol condensation

On heating, or with stronger acid or base, the aldol loses water:

$$
\mathrm{CH_3CH(OH)CH_2CHO \rightarrow CH_3CH{=}CH{-}CHO + H_2O}
$$

The product, but-2-enal, is an **α,β-unsaturated** aldehyde. Its C=C and C=O bonds are conjugated, and this stabilisation, with the release of a second molecule, pulls the whole sequence forward. Addition followed by dehydration is called **aldol condensation**.

In base, hydroxide is normally too poor a leaving group for elimination. Here it can leave, because the hydrogen on the α carbon is acidic. The base removes it first, forming a new enolate, and the enolate then expels $\mathrm{OH^-}$ from the β carbon. This route, through a carbanion-type intermediate, is called **E1cB** (elimination, unimolecular, conjugate base). In acid the OH group is protonated and leaves as water.

The aldol must have had two α hydrogens at the nucleophilic carbon of the starting compound: one is used to form the enolate, the second is lost with OH. If only one was present, as in 2-methylpropanal, the reaction stops at the addition. The E isomer of the alkene usually prevails, because it is less crowded.

## Crossed aldol reactions

Two different aldehydes, both with α hydrogens, can each act as nucleophile and as electrophile. Ethanal and propanal give four products: two self-aldols and two crossed ones. The mixture is seldom useful. One product can be made to dominate in three ways.

- **A partner without α hydrogens.** Benzaldehyde and 2,2-dimethylpropanal can only be electrophiles. If the other partner is added slowly to a mixture of the first and the base, its enolate meets mainly the intended electrophile. With a ketone as the nucleophile the choice is even clearer, since aldehydes are attacked faster than ketones. Benzaldehyde and propanone give, after loss of water,

$$
\mathrm{C_6H_5CHO + CH_3COCH_3 \rightarrow C_6H_5CH{=}CHCOCH_3 + H_2O}.
$$

- **A preformed enolate.** One carbonyl compound is converted completely into its enolate with a strong, bulky base such as LDA in the cold, and the second is added afterwards. The roles are fixed by the order of addition.
- **A much more acidic partner.** A compound with two carbonyl groups on the same carbon, such as a malonic ester, forms its enolate selectively even with a weak amine base. This variant is the *Knoevenagel condensation*.

## Intramolecular aldol reactions

When one molecule contains two carbonyl groups at a suitable distance, the enolate of one can attack the other and close a ring. Joining two ends of the same molecule costs less entropy than joining two molecules, and rings of five and six atoms form most readily.

**Worked example: which ring?** In hexane-2,5-dione, $\mathrm{CH_3COCH_2CH_2COCH_3}$, number the carbons 1 to 6. If C1 (a methyl) attacks C5, the ring contains C1, C2, C3, C4 and C5: five atoms. If C3 attacks C5, it contains C3, C4 and C5 only: a strained three-membered ring. The first route wins, and loss of water gives 3-methylcyclopent-2-enone. The formulas agree: $\mathrm{C_6H_{10}O_2 - H_2O = C_6H_8O}$, with three degrees of unsaturation, one ring, one C=C and one C=O. In the same way heptane-2,6-dione gives a six-membered ring, 3-methylcyclohex-2-enone. The additions are reversible, so even if a strained ring were formed, it would open again.

## Stereochemistry in brief

The attack can create two stereocentres at once: the α carbon, if it carries a substituent, and the carbon with OH. The two diastereomers are called *syn* and *anti*, according to whether the two groups lie on the same side of the extended chain. With preformed enolates the geometry of the enolate double bond strongly influences the ratio, because the reaction often passes through an ordered six-membered transition state containing the metal ion. Without a chiral influence each diastereomer is racemic. Chiral catalysts, among them the amino acid proline, can favour one enantiomer.

## Common mistakes and limits

- **Attacking with the carbonyl carbon.** The new bond joins the *α carbon* of one molecule and the *carbonyl carbon* of the other.
- **Counting carbons wrongly.** No carbon is lost: two molecules with $n$ carbons give $2n$.
- **Placing the C=C bond away from C=O.** Dehydration gives the conjugated isomer, between the α and β carbons.
- **Expecting an aldol from any aldehyde.** Without α hydrogens there is no enolate. Such aldehydes, in concentrated base, can undergo another reaction, in which one molecule is reduced and another oxidised.
- **Treating the reaction as irreversible.** Heating an aldol with base may give the starting materials back.

## Connections

The aldol reaction joins the two halves of carbonyl chemistry, the [nucleophilic addition](carbonyl-group-and-nucleophilic-addition.md) and the [enolate](enols-and-enolates.md). With an ester as the electrophile, the *Claisen condensation* takes its place, and the unsaturated products are partners for the *Michael addition*. In *retrosynthetic analysis* a β-hydroxy or α,β-unsaturated carbonyl group suggests a cut at the bond between the α and β carbons.
