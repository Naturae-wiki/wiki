---
id: organic-chemistry/functional-group-chemistry/claisen-condensation-and-michael-addition
title: "Claisen condensation and Michael addition"
summary: "Enolates attacking esters and conjugated carbonyl compounds, two routes to dicarbonyl compounds and to larger carbon skeletons."
prerequisites: [organic-chemistry/functional-group-chemistry/aldol-reaction, organic-chemistry/functional-group-chemistry/nucleophilic-acyl-substitution]
tags: [organic-chemistry, claisen-condensation, michael-addition, enolates, dicarbonyl-compounds, conjugate-addition]
aliases: ["Condensazione di Claisen", "Addizione di Michael", "Addizione coniugata"]
references:
  - title: "Mechanochemistry and Eco-Bases for Sustainable Michael Addition Reactions"
    author: "Yvette Lock Toy Ki, Armelle Garcia, Franck Pelissier, Tomasz K. Olszewski, Alicja Babst-Kostecka, Yves-Marie Legrand, Claude Grison"
    url: "https://doi.org/10.3390/molecules27103306"
    license: "CC-BY-4.0"
    note: "Michael donors and acceptors, weak bases in small amount, malonates and beta-keto esters adding to enones, full atom economy. The Claisen condensation is not in this source."
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Average bond energies used to compare addition to C=O with addition to C=C."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In the [aldol reaction](aldol-reaction.md) an enolate attacks the C=O group of an aldehyde or ketone. Two other targets are equally important. If the enolate meets an **ester**, the ester loses its alkoxy group and a β-dicarbonyl compound forms: this is the **Claisen condensation**. If it meets a C=C bond **conjugated** with a carbonyl group, it can add to the far end of that bond: this is the **Michael addition**. Both make a carbon–carbon bond, and both leave carbonyl groups at predictable distances.

## Claisen condensation

Two molecules of ethyl ethanoate, treated with ethoxide and then with acid, give ethyl 3-oxobutanoate, a **β-keto ester**:

$$
\mathrm{2\,CH_3COOC_2H_5 \rightarrow CH_3COCH_2COOC_2H_5 + C_2H_5OH}
$$

The mechanism joins two known pieces, enolate chemistry and [acyl substitution](nucleophilic-acyl-substitution.md).

1. **Enolate formation.** Ethoxide removes an α proton of the ester. With $\mathrm pK_\mathrm a\approx25$ for the ester and $16$ for ethanol, the equilibrium constant is only about $10^{-9}$.
2. **Attack.** The α carbon of the enolate adds to the carbonyl carbon of a second ester molecule and gives a tetrahedral intermediate.
3. **Loss of alkoxide.** Here the path departs from the aldol. The intermediate carries an $\mathrm{OC_2H_5}$ group that can leave, so C=O forms again and ethoxide is expelled. The product is the β-keto ester.
4. **Deprotonation of the product.** The hydrogens between the two carbonyl groups are far more acidic, $\mathrm pK_\mathrm a\approx11$. Ethoxide removes one of them.
5. **Acid, added at the end,** returns the neutral β-keto ester.

![Top: in the Claisen condensation the tetrahedral intermediate forms the carbon-oxygen double bond again and expels ethoxide; the beta-keto ester obtained is then deprotonated by ethoxide at the carbon between the two carbonyl groups. Bottom: in the Michael addition a malonic ester enolate attacks the beta carbon of but-3-en-2-one, the pi electrons shift towards the carbonyl oxygen, and after protonation a 1,5-dicarbonyl compound results.](../../../figures/organic-chemistry/functional-group-chemistry/claisen-and-michael-bond-formation.svg)

### Why step 4 decides

Steps 1 to 3 together are close to balanced or somewhat unfavourable: an ester loses its internal stabilisation and becomes a ketone. Step 4 pulls the whole sequence forward.

**Worked example.** For

$$
\mathrm{CH_3COCH_2COOC_2H_5 + C_2H_5O^- \rightleftharpoons CH_3CO\overset{-}{C}HCOOC_2H_5 + C_2H_5OH}
$$

the constant is $K=10^{16-11}=10^{5}$, that is $\Delta_\mathrm rG^\circ=-RT\ln K=-28.5\unit{kJ/mol}$ at $298\unit{K}$. The first proton transfer, by contrast, costs $+51\unit{kJ/mol}$. It is unfavourable, but its product is consumed as it forms, and the overall balance is what counts. The exponents are approximate and refer to water, so only the orders of magnitude matter.

Two consequences follow, and both are observed.

- The base is consumed. A full equivalent is needed, not a catalytic amount as in the aldol reaction.
- The nucleophilic ester normally needs **two** α hydrogens. With only one, as in ethyl 2-methylpropanoate, the β-keto ester has no acidic hydrogen left between its carbonyl groups. Step 4 is impossible, and with ethoxide the reaction does not proceed usefully. A much stronger base, which makes the enolate irreversibly, is required.

### Choosing the base and the partners

The alkoxide should match the ester: ethoxide for ethyl esters, methoxide for methyl esters. If it attacks the carbonyl group instead of the α hydrogen, it only exchanges a group for an identical one. Hydroxide would hydrolyse the ester to a carboxylate, which is unreactive.

A **crossed** Claisen condensation works cleanly when one ester has no α hydrogens, such as a benzoate, a methanoate or a carbonate, and serves only as the electrophile. The enolate of a ketone can also attack such an ester, giving a β-diketone or a related compound.

If the two ester groups belong to the same molecule, the reaction closes a ring and is called the **Dieckmann condensation**. Hexanedioate esters give a five-membered ring and heptanedioate esters a six-membered ring. For diethyl hexanedioate the ring contains carbons 2, 3, 4, 5 and 6: C2 is the nucleophile, C6 the carbonyl carbon attacked, and C1 remains outside the ring as the ester group.

## Michael addition

In an α,β-unsaturated ketone the polarity of C=O extends along the conjugated system:

$$
\mathrm{CH_2{=}CH{-}CO{-}R \;\longleftrightarrow\; {}^{+}CH_2{-}CH{=}C(O^-){-}R}
$$

There are thus *two* electrophilic positions, the carbonyl carbon and the β carbon. Attack at the first is **1,2 addition**, or direct addition. Attack at the second is **1,4 addition**, or conjugate addition. In the 1,4 case the π pair of C=C moves to form a new C=C next to the oxygen, and the immediate product is an *enolate*. Protonation of its α carbon gives back the ketone, so that overall H and the nucleophile have added to C=C.

The Michael addition in the strict sense is the conjugate addition of a stabilised enolate. The enolate is the **donor** and the unsaturated compound the **acceptor**. Typical donors are malonic esters, β-keto esters and β-diketones. Acceptors have a C=C bond attached to an electron-withdrawing group: C=O, $\mathrm{CO_2R}$, CN or $\mathrm{NO_2}$. Since the enolate formed in the addition takes a proton from the donor or from the alcohol, the base is regenerated, and a small amount is enough.

### Why the β carbon?

Mean bond energies give a rough comparison of the two products after protonation. With C–H 415, C–C 345, C=C 611, C–O 350, C=O 741 and O–H 464, all in $\mathrm{kJ/mol}$:

- **1,2 addition** breaks C–H and C=O and makes C–C, C–O and O–H: $1156-1159=-3\unit{kJ/mol}$;
- **1,4 addition** breaks C–H and C=C and makes two C–C and one C–H: $1026-1105=-79\unit{kJ/mol}$.

The estimate ignores the loss of conjugation and is not precise, but the message is clear. The conjugate product, which keeps the strong C=O bond, is much more stable. The entropy change is unfavourable and similar in the two cases.

The attack on C=O is often faster, but with a *stabilised* enolate it is easily reversed. The mixture then drifts to the 1,4 product. This is thermodynamic control. Very reactive nucleophiles, such as organolithium compounds, add irreversibly and mostly at C=O, while organocopper reagents prefer the β carbon.

## Counting carbons between the carbonyl groups

The distance between two carbonyl groups reveals which reaction can make a molecule.

| Reaction | Pattern in the product |
|---|---|
| aldol | β-hydroxy, or α,β-unsaturated, carbonyl |
| Claisen | 1,3-dicarbonyl |
| Michael | 1,5-dicarbonyl |

*Check for the last line:* in the product of diethyl malonate and but-3-en-2-one, count from the ester C=O (1), the CH between the esters (2), the former β carbon (3), the former α carbon (4) and the ketone C=O (5).

Both types of product are useful for further steps. β-Keto esters and malonic esters can be alkylated, and after hydrolysis they lose $\mathrm{CO_2}$ on heating. Esters thus lend their activating effect and then disappear.

A 1,5-diketone can close to a six-membered ring by an intramolecular aldol condensation. The sequence of Michael addition and aldol ring closure is the **Robinson annulation**. From cyclohexanone and but-3-en-2-one it builds a second ring fused to the first:

$$
\mathrm{C_6H_{10}O + C_4H_6O \rightarrow C_{10}H_{14}O + H_2O}
$$

The atoms balance: ten carbons, sixteen hydrogens and two oxygens on each side.

## Common mistakes and limits

- **Stopping the Claisen mechanism at the alkoxide.** That is the aldol pattern. With an ester the leaving group departs.
- **Using a catalytic amount of base** for a Claisen condensation. The product is an acid and neutralises it.
- **Attacking the α carbon of an enone.** The electron-poor position is β.
- **Expecting 1,4 addition from every nucleophile.** The outcome depends on reversibility, metal and crowding. Bulky groups at the β carbon slow the Michael addition.
- **Forgetting that the Michael addition is reversible,** and that the product may still have an acidic hydrogen and add to a second acceptor. An excess of donor limits this.
- **Confusing names.** The Claisen condensation is unrelated to the Claisen *rearrangement*, which is a pericyclic reaction of allyl ethers.

## Connections

The page completes the chemistry of [enolates](enols-and-enolates.md): the electrophile is an aldehyde or ketone in the [aldol reaction](aldol-reaction.md), an ester here, and a conjugated system in the Michael addition. Loss of alkoxide is the second step of [acyl substitution](nucleophilic-acyl-substitution.md). Reading the 1,3 and 1,5 patterns backwards is a basic tool of *retrosynthetic analysis*. Cells use a variant of the Claisen condensation, with thioesters, in *fatty acid synthesis*.
