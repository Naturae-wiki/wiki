---
id: organic-chemistry/functional-group-chemistry/organic-oxidations-and-reductions
title: "Oxidation and reduction in organic chemistry"
summary: "Oxidation levels of carbon, and the reagents that move between alcohols, carbonyl compounds and carboxylic acids."
prerequisites: [organic-chemistry/functional-group-chemistry/carbonyl-group-and-nucleophilic-addition, general-chemistry/chemical-reactions/oxidation-numbers]
tags: [organic-chemistry, oxidation, reduction, oxidation-level, hydride-reagents, chemoselectivity]
aliases: ["Ossidazioni e riduzioni in chimica organica", "Ossidazione degli alcoli", "Riduzione dei composti carbonilici"]
references:
  - title: "Carbonyl reduction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbonyl_reduction"
    license: "CC-BY-SA-4.0"
    note: "Scope of sodium borohydride, lithium aluminium hydride and DIBAL-H, order of reactivity, 4 ketones per borohydride, reaction with protic solvents, Luche conditions."
  - title: "Chemistry 2e, Aldehydes, Ketones, Carboxylic Acids, and Esters"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68848/index.cnxml"
    license: "CC-BY-4.0"
    note: "Oxidation as replacement of C–H by C–O, oxidation numbers of the one-carbon series, products from each class of alcohol."
  - title: "Alcohol (chemistry)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Alcohol_(chemistry)"
    license: "CC-BY-SA-4.0"
    note: "Dess–Martin reagent for aldehydes, permanganate and Jones reagent for acids, role of the aldehyde hydrate, resistance of tertiary alcohols."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Gibbs energies of formation of ethanol, ethanoic acid and water."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Wine left open turns to vinegar: ethanol, $\mathrm{CH_3CH_2OH}$, becomes ethanoic acid, $\mathrm{CH_3COOH}$. No ion with a visibly changed charge appears, as it does when a metal corrodes, yet this is an oxidation in the same sense. The carbon atom that carries oxygen has given up electrons. In organic molecules the exchange is hidden in the bonds, and there is a quick way to see it: **a carbon is oxidised when it trades bonds to hydrogen for bonds to oxygen, and reduced when it does the opposite.**

Alcohols, aldehydes, ketones and carboxylic acids are steps on one staircase. This page shows how to number the steps, how electrons move from one to the next, and how to choose a reagent that stops on the desired one.

## Oxidation levels

The [oxidation number](../../general-chemistry/chemical-reactions/oxidation-numbers.md) of a carbon atom can be read from its bonds. Carbon ($\chi=2.55$) takes the pair of each bond to hydrogen ($2.20$), loses the pair to oxygen, nitrogen or a halogen, and shares the pair with another carbon evenly. Therefore

$$
\mathrm{ON(C)} = (\text{bonds to O, N, halogen}) - (\text{bonds to H})
$$

for a neutral carbon atom with four bonds. Double bonds count twice and C–C bonds count zero. The series with one carbon atom covers the whole range:

| Molecule | Bonds to O | Bonds to H | ON(C) |
|---|---|---|---|
| methane, $\mathrm{CH_4}$ | 0 | 4 | $-4$ |
| methanol, $\mathrm{CH_3OH}$ | 1 | 3 | $-2$ |
| methanal, $\mathrm{HCHO}$ | 2 | 2 | $0$ |
| methanoic acid, $\mathrm{HCOOH}$ | 3 | 1 | $+2$ |
| carbon dioxide, $\mathrm{CO_2}$ | 4 | 0 | $+4$ |

Each step is worth **two electrons**. In longer chains the numbers are shifted, because C–C bonds replace C–H bonds. The reacting carbon is at $-1$ in ethanol and at $0$ in propan-2-ol. For this reason organic chemists prefer the **oxidation level**, which is the number of bonds from the carbon to more electronegative atoms: 0 for alkanes, 1 for alcohols, alkyl halides and amines, 2 for aldehydes, ketones, acetals and imines, 3 for carboxylic acids, esters, amides and nitriles, 4 for carbon dioxide.

Compounds on the same level are converted into one another *without* an oxidant or a reductant. The hydrolysis of an ester to an acid is not a redox reaction. A net change of level, added up over all the carbon atoms of the molecule, needs a reagent that accepts or supplies electrons.

**A check with addition reactions.** Adding water to ethene, $\mathrm{CH_2{=}CH_2}$, gives ethanol. The two carbons go from $-2$ and $-2$ to $-3$ and $-1$. The sum is unchanged: one was reduced, the other oxidised, and overall there is no redox reaction. Adding $\mathrm{H_2}$ gives ethane, $-3$ and $-3$: a reduction by two electrons.

## The staircase

![Staircase of oxidation levels, counting a double bond as two. Top row: primary alcohol, carbon at −1; aldehyde, +1; carboxylic acid, +3. Solid arrows to the right are oxidations: Swern or Dess–Martin to the aldehyde, chromium(VI) or permanganate with water to the acid. Dashed arrows to the left are reductions: sodium borohydride from the aldehyde, lithium aluminium hydride from the acid. Middle row: secondary alcohol, 0, and ketone, +2, where oxidation stops. Bottom: tertiary alcohol, not oxidised in this way.](../../../figures/organic-chemistry/functional-group-chemistry/oxidation-ladder-of-alcohols.svg)

## How an alcohol is oxidised

Different reagents share one mechanism in outline.

1. The oxygen of the alcohol attaches itself to an atom Z that can accept an electron pair: chromium(VI), iodine(V) or a positively charged sulfur. It loses its proton and becomes $\mathrm{R_2CH{-}O{-}Z}$.
2. A base removes the hydrogen from *carbon*. The C–H pair becomes the π bond of C=O, and the O–Z pair leaves with Z.

$$
\mathrm{B{:} + H{-}CR_2{-}O{-}Z \rightarrow BH^+ + O{=}CR_2 + Z{:}^-}
$$

This is an elimination that forms C=O instead of C=C. Z takes away the two electrons and is reduced. The scheme explains the behaviour of the three classes of [alcohols](alcohols-and-phenols.md): a tertiary alcohol can complete step 1 but has no hydrogen for step 2.

**Where the aldehyde goes on.** In water an aldehyde is in equilibrium with its [hydrate](carbonyl-group-and-nucleophilic-addition.md), $\mathrm{RCH(OH)_2}$. The hydrate has an OH group *and* a hydrogen on the same carbon, so for the oxidant it is another alcohol. The same two steps turn it into the carboxylic acid. Hence the practical rule:

- **with water present** (chromium(VI) in aqueous acid, permanganate): primary alcohol to carboxylic acid;
- **without water** (the Dess–Martin reagent, based on iodine(V); the Swern method, based on activated dimethyl sulfoxide): primary alcohol to aldehyde.

Ketones have no hydrogen on the carbonyl carbon, and any of these reagents can be used. Chromium(VI) compounds explain the mechanism well but are toxic and carcinogenic, and laboratories and industry increasingly replace them, for instance by hypochlorite with a nitroxyl catalyst, or by oxygen with a metal catalyst.

## Balancing: ethanol with dichromate

**Worked example.** The half-reactions in acidic solution are

$$
\mathrm{CH_3CH_2OH + H_2O \rightarrow CH_3COOH + 4\,H^+ + 4\,e^-}
$$

$$
\mathrm{Cr_2O_7^{2-} + 14\,H^+ + 6\,e^- \rightarrow 2\,Cr^{3+} + 7\,H_2O}
$$

The first agrees with the oxidation numbers: the carbon goes from $-1$ to $+3$, four electrons. The smallest common multiple of 4 and 6 is 12, so three times the first plus twice the second gives

$$
\mathrm{3\,CH_3CH_2OH + 2\,Cr_2O_7^{2-} + 16\,H^+ \rightarrow 3\,CH_3COOH + 4\,Cr^{3+} + 11\,H_2O}
$$

*Check of the charge:* $-4+16=+12$ on the left, $4\times3=+12$ on the right. *Oxygen:* $3+14=17$ and $6+11=17$. The orange dichromate becomes green chromium(III), a colour change once used to detect alcohol in breath.

**Is it favourable?** With oxygen as the final acceptor,

$$
\mathrm{C_2H_5OH(l) + O_2(g) \rightarrow CH_3COOH(l) + H_2O(l)}
$$

tabulated Gibbs energies of formation at $298\unit{K}$ give

$$
\Delta_\text{r}G^\circ = (-389.9) + (-237.1) - (-174.8) = -452.2\unit{kJ/mol}
$$

The reaction is overwhelmingly downhill, yet ethanol can be kept in contact with air, because the uncatalysed path is very slow. Vinegar bacteria supply the catalysts. The hard part of an organic oxidation is rarely the driving force. It is the *rate* and the *selectivity*.

## Reduction with hydrides

Going down the staircase, the usual reagents deliver hydride, $\mathrm{H^-}$, that is, a proton with two electrons. **Sodium borohydride**, $\mathrm{NaBH_4}$, and **lithium aluminium hydride**, $\mathrm{LiAlH_4}$, carry hydrogen bound to boron or aluminium, which are less electronegative than hydrogen. The pair of the B–H or Al–H bond attacks the carbonyl carbon, and a proton is added to the oxygen from the solvent or at the end:

$$
\mathrm{4\,R_2C{=}O + BH_4^- + 4\,H_2O \rightarrow 4\,R_2CHOH + B(OH)_4^-}
$$

All four hydrogens can be used. Only one of the two hydrogens gained by each C=O comes from boron, and the other from the solvent, as experiments with deuterium show.

**Worked example.** For $10.0\unit{g}$ of cyclohexanone ($98.15\unit{g/mol}$), or $0.102\unit{mol}$, the theoretical need is $0.102/4 = 0.0255\unit{mol}$ of $\mathrm{NaBH_4}$ ($37.83\unit{g/mol}$), only $0.96\unit{g}$. In practice more is used, because the reagent also reacts slowly with protic solvents.

The two hydrides differ in strength. The Al–H bond is more polar and more reactive than B–H, and the small lithium ion binds to the carbonyl oxygen and activates it.

| Compound | $\mathrm{NaBH_4}$ | $\mathrm{LiAlH_4}$ | Product |
|---|---|---|---|
| aldehyde | yes | yes | primary alcohol |
| ketone | yes | yes | secondary alcohol |
| ester | usually very slow | yes | two alcohols |
| carboxylic acid | no | yes | primary alcohol |
| amide | no | yes | amine |

The order follows the electrophilicity of the carbon. In esters and acids an oxygen with a lone pair is conjugated with C=O and makes it less reactive. $\mathrm{LiAlH_4}$ reacts violently with water and alcohols, and is used in dry ethers.

**Why an ester does not stop at the aldehyde.** Hydride adds to the ester, and the tetrahedral intermediate expels $\mathrm{R'O^-}$, which leaves an aldehyde. The aldehyde is *more* reactive than the ester that is still there, and is reduced at once. To stop halfway, the intermediate must survive until the hydride has been destroyed. Diisobutylaluminium hydride, one equivalent at low temperature, makes this possible.

## Choosing: chemoselectivity

A reagent is **chemoselective** if it changes one functional group and leaves another. A molecule with a ketone and an ester gives, with $\mathrm{NaBH_4}$, a hydroxy ester. To reduce the ester alone, one must first hide the ketone, for instance by turning it into an *acetal*, $\mathrm{R_2C(OR')_2}$, which hydrides do not attack, then use $\mathrm{LiAlH_4}$, and finally remove the acetal with aqueous acid.

Hydrogen gas with a metal catalyst has a different preference. It reduces isolated C=C bonds faster than C=O, while hydrides, which are nucleophiles, attack C=O and leave isolated C=C bonds alone.

In cells the part of the hydride reagent is played by the coenzyme NADH, which hands over a hydride ion from carbon, and $\mathrm{NAD^+}$ takes it back when alcohols are oxidised.

## Common mistakes and limits

- **Treating every gain of oxygen as an oxidation.** Hydration adds oxygen and hydrogen together, with no net change.
- **Expecting an aldehyde from aqueous permanganate.** The hydrate carries the reaction on to the acid.
- **Writing $\mathrm{[O]}$ or $\mathrm{[H]}$ and forgetting the electrons.** The shorthand is convenient, but the amounts come from the electron count.
- **Taking the oxidation number for a real charge.** At $+3$, the carbon of ethanoic acid carries only a partial charge.
- **Saying that tertiary alcohols and ketones can never be oxidised.** Harsh conditions and special reagents break C–C bonds. Combustion takes every carbon to $\mathrm{CO_2}$.
- **Trusting the table of hydrides blindly.** Additives, solvent, temperature and neighbouring groups shift the limits. Conjugated ketones, for example, may also be reduced at C=C.

## Connections

The page applies [oxidation numbers](../../general-chemistry/chemical-reactions/oxidation-numbers.md) carbon by carbon and [nucleophilic addition](carbonyl-group-and-nucleophilic-addition.md) to hydride. *Carboxylic acids* and *nucleophilic acyl substitution* treat the third level in detail, *hydrogenation of alkenes* the reduction of C=C, and *protecting groups* the strategy of hiding one carbonyl from the reagent. In biochemistry, the *citric acid cycle* climbs the same staircase up to carbon dioxide.
