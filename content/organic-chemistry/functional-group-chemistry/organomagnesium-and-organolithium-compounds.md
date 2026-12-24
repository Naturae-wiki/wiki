---
id: organic-chemistry/functional-group-chemistry/organomagnesium-and-organolithium-compounds
title: "Organomagnesium and organolithium compounds"
summary: "Carbon bound to an electropositive metal as a strong nucleophile and base, and carbon-carbon bond formation with carbonyl compounds."
prerequisites: [organic-chemistry/functional-group-chemistry/carbonyl-group-and-nucleophilic-addition]
tags: [organic-chemistry, organometallic-compounds, grignard-reagents, organolithium, carbon-carbon-bonds]
aliases: ["Reattivi di Grignard", "Composti organomagnesiaci", "Composti organolitio"]
references:
  - title: "Empowering alcohols as carbonyl surrogates for Grignard-type reactions"
    author: "Chen-Chen Li, Haining Wang, Malcolm M. Sim, Zihang Qiu, Zhang-Pei Chen, Rustam Z. Khaliullin, Chao-Jun Li"
    url: "https://doi.org/10.1038/s41467-020-19857-9"
    license: "CC-BY-4.0"
    note: "The Grignard reaction forms C–C bonds and gives secondary and tertiary alcohols; it tolerates few functional groups and is incompatible with the acidic proton of alcohols."
  - title: "Exploration of Mechanochemical Activation in Solid-State Fluoro-Grignard Reactions"
    author: "Isaiah R. Speight, Timothy P. Hanusa"
    url: "https://doi.org/10.3390/molecules25030570"
    license: "CC-BY-4.0"
    note: "Magnesium and organic halides in ethers; failure with fluorides and strength of the C–F bond; calculated charge near -0.63 on the carbon bound to Mg; carboxylic acids with carbon dioxide."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
In a haloalkane the carbon next to the halogen is short of electrons, and nucleophiles attack it. Replace the halogen by a metal such as magnesium or lithium and the polarity turns round: the same carbon becomes rich in electrons, and it does the attacking. This reversal is one of the most useful ideas in synthesis. Two carbon atoms that are both electron-poor do not combine, but once one of them carries a metal they do, and a new C–C bond forms.

## The carbon–metal bond

The electronegativities on the Pauling scale are $2.55$ for carbon, $1.31$ for magnesium and $0.98$ for lithium. In a C–Mg or C–Li bond the electron pair therefore lies mostly on carbon:

$$
\mathrm{\overset{\delta-}{C}{-}\overset{\delta+}{Mg}}\qquad\qquad \mathrm{\overset{\delta-}{C}{-}\overset{\delta+}{Li}}
$$

Calculations on naphthylmagnesium halides place a charge of about $-0.63$ (in units of the elementary charge) on the carbon bound to the metal. The number depends on how the charge is divided between atoms, but its size shows that the carbon is far from neutral, and also far from a free carbanion.

Two families are used most:

- **organomagnesium halides**, or **Grignard reagents**, written $\mathrm{RMgX}$ with X = Cl, Br or I;
- **organolithium compounds**, written $\mathrm{RLi}$, usually more reactive because the bond is more polar.

Here R may be alkyl, vinyl or aryl.

## How they form, and what they really look like

Both arise when the metal gives electrons to an organic halide:

$$
\mathrm{RX + Mg \rightarrow RMgX}\qquad\qquad \mathrm{RX + 2\,Li \rightarrow RLi + LiX}
$$

Count electrons. The C–X bond contains two. The products contain a carbon with an electron pair and a halide ion, which together need two more. One magnesium atom supplies both, passing from oxidation number $0$ to $+2$. A lithium atom has only one to give, so two atoms are needed. The change happens at the surface of the metal by transfer of single electrons, probably with short-lived radicals. As a consequence, a halide with its halogen on a stereocentre usually loses its configuration.

The strength of the C–X bond matters. Fluorides usually do not react with ordinary magnesium, because the C–F bond is much stronger than the others.

The formula $\mathrm{RMgX}$ is a simplification. Magnesium in it has only two bonds, four electrons, and is a strong [Lewis acid](../../general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases.md). In an ether the oxygen atoms of the solvent give it lone pairs, and this is why ethers are the usual solvents. In solution several species also exchange, a set of reactions known as the **Schlenk equilibrium**:

$$
\mathrm{2\,RMgX \rightleftharpoons R_2Mg + MgX_2}
$$

Organolithium compounds relieve the same shortage of electrons by joining into aggregates, often of four or six units, which ethers break into smaller ones. The simple formulas remain adequate to predict products.

## Addition to a carbonyl group

![Top: the electron pair of the carbon–magnesium bond of a methylmagnesium halide goes to the carbonyl carbon of propanone while the pi pair moves to oxygen; this gives a magnesium alkoxide, and aqueous acid turns it into 2-methylpropan-2-ol. Bottom: products after acid from five partners: methanal gives a primary alcohol, other aldehydes a secondary one, ketones a tertiary one, esters a tertiary one with two groups R from the reagent, carbon dioxide a carboxylic acid.](../../../figures/organic-chemistry/functional-group-chemistry/organomagnesium-addition-to-a-ketone.svg)

1. **Coordination.** The metal, a Lewis acid, approaches the carbonyl oxygen. This increases the positive character of the carbon.
2. **Attack.** The electron pair of the C–metal bond forms a bond with the carbonyl carbon, and the π pair moves on to oxygen. The product is a tetrahedral **alkoxide**, associated with the metal ion. More than one metal atom may take part in this step.
3. **Protonation.** Aqueous acid is added only after the addition is finished. It converts the alkoxide into the alcohol.

$$
\mathrm{R_2C{=}O \xrightarrow{\;R'MgX\;} R_2R'C{-}O^-\,MgX^+ \xrightarrow{\;H_3O^+\;} R_2R'C{-}OH}
$$

The page on [nucleophilic addition](carbonyl-group-and-nucleophilic-addition.md) explained why some additions can be undone. This one is practically irreversible: to go back, the alkoxide would have to expel a carbanion, an extremely poor leaving group.

**Esters react twice.** The first addition gives an intermediate with an $\mathrm{OR''}$ group, which leaves, and a ketone appears. The ketone is more electrophilic than the ester and consumes a second equivalent of reagent. The product is a tertiary alcohol with two identical groups. Stopping at the ketone is difficult.

**Carbon dioxide reacts once** with a Grignard reagent. The product is a carboxylate, $\mathrm{RCOO^-}$, whose negative charge discourages a second attack. After acid it gives a carboxylic acid with one carbon atom more than the halide used at the start. An excess of the more reactive organolithium compounds can attack the carboxylate as well, and a ketone then results.

**Epoxides** also react, at the less hindered carbon, and with ethylene oxide the chain grows by two carbons and ends in an OH group.

## Strong bases as well

The anion $\mathrm{R^-}$ is the conjugate base of a hydrocarbon, one of the weakest acids known. In DMSO, methane has $\mathrm pK_\mathrm a\approx56$ and ethanol $29.8$. As an estimate of the driving force, treat the reagent as a carbanion. For

$$
\mathrm{CH_3^- + C_2H_5OH \rightarrow CH_4 + C_2H_5O^-}
$$

the constant would be about $10^{56-30} = 10^{26}$, or $26\times5.71\approx150\unit{kJ/mol}$ in favour of the products. In the real reagent the metal stabilises the carbon, and the figure is smaller, but the transfer is still complete. The reagent is therefore destroyed by any fairly acidic hydrogen: water, alcohols, phenols, carboxylic acids, thiols, N–H bonds and terminal alkynes.

**Worked example: the cost of a little water.** The reaction $\mathrm{RMgX + H_2O \rightarrow RH + Mg(OH)X}$ uses one mole of reagent for each mole of water. One millilitre of water, $1.0\unit{g}$, is $1.0/18.0 = 0.056\unit{mol}$. It would destroy $0.056\unit{mol}$ of reagent, although it is only about twenty drops. Hence the need for dry solvents and dry apparatus, and for the absence of air, since oxygen also attacks the C–metal bond.

The same reaction has a use. With heavy water, $\mathrm{D_2O}$, the product is R–D: a deuterium atom is placed exactly where the halogen was.

## Planning an alcohol

An alcohol can be read backwards. One of the groups on the carbon bearing OH came from the reagent, and the rest from the carbonyl compound.

**Worked example: 2-phenylbutan-2-ol,** $\mathrm{C_6H_5C(OH)(CH_3)CH_2CH_3}$. The carbon has three different carbon groups, so there are three routes:

| Carbonyl compound | Reagent |
|---|---|
| 1-phenylpropan-1-one, $\mathrm{C_6H_5COC_2H_5}$ | $\mathrm{CH_3MgX}$ |
| 1-phenylethanone, $\mathrm{C_6H_5COCH_3}$ | $\mathrm{C_2H_5MgX}$ |
| butan-2-one, $\mathrm{CH_3COC_2H_5}$ | $\mathrm{C_6H_5MgX}$ |

*Check by counting atoms.* The first ketone is $\mathrm{C_9H_{10}O}$. Adding $\mathrm{CH_3}$ and H gives $\mathrm{C_{10}H_{14}O}$, the formula of the alcohol. The other two sums, $\mathrm{C_8H_8O + C_2H_5 + H}$ and $\mathrm{C_4H_8O + C_6H_5 + H}$, agree. The three routes differ in the cost of the materials and in side reactions, not in the product. All give a racemic mixture if nothing in the system is chiral, since both faces of the flat carbonyl group are attacked equally.

## Choosing between magnesium and lithium

Hindered ketones expose the competition between pathways. A bulky reagent may remove a proton next to the carbonyl group and give an enolate, or transfer a hydride from its own chain and reduce the ketone. Organolithium compounds, being more reactive, often give more addition in such cases. Their stronger basicity makes them the usual choice for removing protons from weakly acidic C–H bonds.

With conjugated ketones, $\mathrm{C{=}C{-}C{=}O}$, organolithium compounds attack mainly the carbonyl carbon. Grignard reagents often give mixtures of attack there and at the end of the C=C bond.

## Common mistakes and limits

- **Adding the acid together with the reagent.** The acid would destroy it. The two steps are separate in time.
- **Forgetting an acidic group in the molecule.** A halide that also carries OH or COOH cannot form a useful reagent unless that group is masked first.
- **Expecting ordinary substitution on haloalkanes.** Simple Grignard reagents couple poorly with alkyl halides without a catalyst.
- **Expecting a ketone from an ester.** The usual product is the tertiary alcohol.
- **Treating $\mathrm{RMgX}$ as free $\mathrm{R^-}$.** The carbanion is a bookkeeping device. The metal remains involved in structure, reactivity and selectivity.

## Connections

The page completes the irreversible additions introduced with the [carbonyl group](carbonyl-group-and-nucleophilic-addition.md) and gives new routes to [alcohols](alcohols-and-phenols.md). *Retrosynthetic analysis* turns the reading of an alcohol backwards into a general method. *Protecting groups* shows how to hide the acidic groups that destroy these reagents, and *cross-coupling reactions* passes the carbon group from magnesium or another metal to palladium.
