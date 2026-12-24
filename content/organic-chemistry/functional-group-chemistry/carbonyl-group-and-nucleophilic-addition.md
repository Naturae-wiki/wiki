---
id: organic-chemistry/functional-group-chemistry/carbonyl-group-and-nucleophilic-addition
title: "Carbonyl group and nucleophilic addition"
summary: "The polar C=O bond of aldehydes and ketones, addition of nucleophiles through a tetrahedral intermediate, and trends in reactivity."
prerequisites: [organic-chemistry/reaction-mechanisms/nucleophiles-electrophiles-and-curved-arrows, organic-chemistry/functional-group-chemistry/alcohols-and-phenols]
tags: [organic-chemistry, carbonyl-group, aldehydes, ketones, nucleophilic-addition, tetrahedral-intermediate]
aliases: ["Gruppo carbonilico", "Aldeidi e chetoni", "Addizione nucleofila al carbonile"]
references:
  - title: "Chemistry 2e, Aldehydes, Ketones, Carboxylic Acids, and Esters"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68848/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of aldehydes and ketones, planar sp2 carbon, polarity of the C=O bond, attack of Lewis bases on carbon."
  - title: "Geminal diol"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Geminal_diol"
    license: "CC-BY-SA-4.0"
    note: "Orders of magnitude of the hydration constants of methanal, propanone and hexafluoropropanone, and the effect of electron-withdrawing groups."
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Average bond energies and lengths of C–O, C=O, C–C and C=C."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
If one functional group had to represent organic chemistry, it would be $\mathrm{C{=}O}$. The **carbonyl group** occurs in sugars, proteins, fats, solvents and plastics, and a large share of the methods for joining carbon atoms relies on it. Its behaviour follows from one fact: oxygen pulls the bonding electrons towards itself and leaves the carbon atom short of them. Nucleophiles add there.

This page treats **aldehydes**, $\mathrm{RCHO}$, where the carbonyl carbon bears at least one hydrogen, and **ketones**, $\mathrm{RCOR'}$, where it bears two carbon groups. Neither has a group on that carbon that can leave easily, so the nucleophile *adds*. Acids, esters and amides do have such a group, and end in substitution; they come later.

## The bond

The carbonyl carbon is $sp^2$ hybridised: three σ bonds in a plane, at about $120^\circ$, and a $p$ orbital at right angles that forms a π bond with oxygen. Oxygen keeps two lone pairs. The bond is about $123\unit{pm}$ long, against $143\unit{pm}$ for C–O.

Two resonance forms describe the polarity:

$$
\mathrm{R_2C{=}O \;\longleftrightarrow\; R_2C^+{-}O^-}
$$

The first dominates, but the second shows where reagents go. The carbon, $\delta+$, is attacked by nucleophiles. The oxygen, $\delta-$, is attacked by protons and other [Lewis acids](../../general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases.md).

An orbital picture agrees. The π bonding orbital is concentrated on oxygen. The empty antibonding orbital π* is concentrated on *carbon*, and this is the orbital that receives the pair of the nucleophile. As it fills, the π bond breaks.

Energies tell a second part of the story. The average energy of C=O, $741\unit{kJ/mol}$, is slightly more than that of *two* C–O bonds ($2\times350=700\unit{kJ/mol}$). For carbon–carbon bonds it is the other way round: C=C, $611\unit{kJ/mol}$, is worth less than two C–C ($2\times345=690\unit{kJ/mol}$). Additions to C=C are usually strongly favourable, while many additions to C=O have equilibrium constants near one and are easily reversed.

## The mechanism

![Left: a nucleophile approaches the flat carbonyl carbon at about 107 degrees from the carbon-oxygen axis; its pair goes to carbon and the pi pair goes to oxygen, giving a tetrahedral alkoxide. Right: percentage of hydrate in water as a function of the logarithm of the equilibrium constant, an S-shaped curve through 50 per cent at zero, with propanone near 0 per cent and methanal and hexafluoropropanone near 100 per cent.](../../../figures/organic-chemistry/functional-group-chemistry/carbonyl-attack-and-hydration.svg)

**With a strong nucleophile**, in neutral or basic medium:

1. **Addition.** The nucleophile gives its pair to carbon, and the π pair moves on to oxygen. Carbon passes from three neighbours to four, from $sp^2$ to $sp^3$. The product is the **tetrahedral intermediate**, an alkoxide ion.
2. **Protonation.** The alkoxide takes a proton from water, an alcohol, or an acid added at the end.

The nucleophile does not come in at a right angle. The best path makes an angle of roughly $107^\circ$ with the C=O axis. There it meets the large lobe of π* and stays away from the electron density on oxygen.

**With a weak nucleophile** such as water or an alcohol, acid helps by reversing the order. The oxygen is protonated first:

$$
\mathrm{R_2C{=}O + H_3O^+ \rightleftharpoons R_2C{=}OH^+ + H_2O}
$$

The protonated group is much more electrophilic. The neutral nucleophile adds to it, and then loses its own proton. The acid is recovered, so it is a catalyst. The intermediate is neutral or positive throughout, never an alkoxide.

## The rate law of the basic route

Let $C$ be the carbonyl compound, $\mathrm{Nu^-}$ the nucleophile, $T^-$ the tetrahedral alkoxide and HA the proton donor:

$$
C + \mathrm{Nu^-} \underset{k_\mathrm r}{\overset{k_\mathrm f}{\rightleftharpoons}} T^-,\qquad T^- + \mathrm{HA} \xrightarrow{k_2} \text{product} + \mathrm{A^-}
$$

If $T^-$ is reactive and stays scarce, its rates of formation and loss balance:

$$
k_\mathrm f[C][\mathrm{Nu^-}] = k_\mathrm r[T^-] + k_2[T^-][\mathrm{HA}]
$$

Solving for $[T^-]$ and inserting it in $v = k_2[T^-][\mathrm{HA}]$ gives

$$
v = \frac{k_\mathrm f\,k_2\,[C][\mathrm{Nu^-}][\mathrm{HA}]}{k_\mathrm r + k_2[\mathrm{HA}]}
$$

There are two limits. If protonation is fast ($k_2[\mathrm{HA}]\gg k_\mathrm r$), then $v = k_\mathrm f[C][\mathrm{Nu^-}]$: the attack decides. If the alkoxide usually returns to the reactants first ($k_2[\mathrm{HA}]\ll k_\mathrm r$), then $v = (k_\mathrm f/k_\mathrm r)k_2[C][\mathrm{Nu^-}][\mathrm{HA}]$, and the proton donor enters the rate law. The units agree: $k_\mathrm f$ and $k_2$ are in $\mathrm{L\,mol^{-1}\,s^{-1}}$ and $k_\mathrm r$ in $\mathrm{s^{-1}}$, so $v$ is in $\mathrm{mol\,L^{-1}\,s^{-1}}$.

## Reversible or not

Whether an addition goes to completion depends on how good a leaving group the nucleophile is when the alkoxide collapses again.

- **Practically irreversible:** hydride, delivered by borohydride or aluminium hydride reagents, and carbon groups from organomagnesium compounds. Free $\mathrm{H^-}$ or $\mathrm{R^-}$ would be an extremely poor leaving group. Hydride turns an aldehyde into a primary alcohol and a ketone into a secondary one.
- **Reversible:** water, alcohols, amines and hydrogensulfite. These leave as easily as they arrive, and the position of equilibrium must be managed.

**Worked example: hydration.** In water a carbonyl compound is in equilibrium with its **hydrate**, or geminal diol:

$$
\mathrm{R_2C{=}O + H_2O \rightleftharpoons R_2C(OH)_2},\qquad K = \frac{[\text{hydrate}]}{[\text{carbonyl}]}
$$

where the activity of the solvent water is taken as 1. The hydrated fraction is $x = K/(1+K)$, and $\Delta_\text{r}G^\circ = -RT\ln K$. At $298\unit{K}$:

| Compound | $K$, order of magnitude | Hydrated | $\Delta_\text{r}G^\circ$ ($\mathrm{kJ/mol}$) |
|---|---|---|---|
| methanal, $\mathrm{HCHO}$ | $10^{3}$ | 99.9% | $-17$ |
| propanone, $\mathrm{(CH_3)_2CO}$ | $10^{-3}$ | 0.1% | $+17$ |
| hexafluoropropanone, $\mathrm{(CF_3)_2CO}$ | $10^{6}$ | 99.9999% | $-34$ |

Ethanal lies between the first two, with roughly half of its molecules hydrated. Replacing the two hydrogens of methanal by methyl groups costs $34\unit{kJ/mol}$. Replacing six hydrogens of propanone by fluorine gains $51\unit{kJ/mol}$.

Even when almost no hydrate is present, it can be detected. If propanone is left in water enriched in $\mathrm{^{18}O}$ with a trace of acid or base, the isotope gradually appears in the ketone. The hydrate has two equivalent OH groups, and when it loses water either oxygen can go. Isotopes thus reveal an intermediate that is present at about one part in a thousand.

## Trends in reactivity

The table contains the general rules, which hold for rates as well as for equilibria in most cases.

1. **Aldehydes react faster and more completely than ketones.** Two effects act together. *Steric:* the angles between substituents close from about $120^\circ$ to about $109^\circ$ during the addition, and a hydrogen takes less room than a carbon group. *Electronic:* alkyl groups donate electron density to the $\delta+$ carbon and stabilise the carbonyl compound more than the product.
2. **Electron-withdrawing groups near the carbonyl increase reactivity.** They make the carbon more positive and stabilise the negative charge that develops on oxygen.
3. **Conjugation lowers reactivity.** In benzaldehyde the ring is conjugated with C=O, and addition destroys this stabilisation. Benzaldehyde is generally less reactive than an aliphatic aldehyde of similar size.
4. **Ring strain can raise it.** In cyclopropanone the angle at the carbonyl carbon is forced to about $60^\circ$, which suits $sp^3$ carbon a little less badly than $sp^2$. Addition relieves strain.

## Stereochemistry

A carbonyl group with two different substituents is flat and has two faces. Attack on one face gives one configuration at the new tetrahedral carbon, attack on the other the opposite one. Reducing butan-2-one with borohydride produces butan-2-ol, $\mathrm{CH_3CH(OH)CH_2CH_3}$, as a [racemic mixture](../structure-of-organic-molecules/chirality-and-enantiomers.md), since attacks on the two faces are mirror images of each other and equally fast. If the molecule already contains a stereocentre, or if the reagent is chiral, the faces are no longer equivalent and one product can predominate.

## Common mistakes and limits

- **Attacking oxygen with the nucleophile.** The pair goes to carbon. Oxygen receives the π pair.
- **Leaving five bonds on carbon.** Each attack needs the second arrow, from the π bond to oxygen.
- **Expelling hydride or a carbon group.** From the tetrahedral intermediate of a simple aldehyde or ketone, $\mathrm{H^-}$ and $\mathrm{R^-}$ do not normally leave. If anything leaves, it is the nucleophile or, after protonation, water.
- **Adding acid to speed up every addition.** Acid activates the carbonyl but also protonates basic nucleophiles. Amines need a compromise in pH.
- **Forgetting the neighbouring hydrogens.** A strong base can remove a proton from the carbon next to C=O instead of adding. The two reactions compete, and bulky bases prefer the proton.
- **Calling the carbon a cation.** The second resonance form is a minor contributor, and the charge is partial.

## Connections

The page develops the second pattern of [nucleophiles, electrophiles and curved arrows](../reaction-mechanisms/nucleophiles-electrophiles-and-curved-arrows.md) and leads back to [alcohols](alcohols-and-phenols.md) by addition of hydride. *Acetals and imines* studies the reversible additions, where the OH group of the first adduct is lost as water. *Oxidation and reduction in organic chemistry* covers hydride reagents, *organomagnesium and organolithium compounds* the carbon nucleophiles, *carboxylic acids* and *nucleophilic acyl substitution* the compounds that do carry a leaving group, and *enols and enolates* the acidity next to the group.
