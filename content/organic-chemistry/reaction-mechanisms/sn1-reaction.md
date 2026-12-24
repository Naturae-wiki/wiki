---
id: organic-chemistry/reaction-mechanisms/sn1-reaction
title: "SN1 reaction"
summary: "Nucleophilic substitution through a carbocation, its first-order rate law, loss of configuration, and rearrangements."
prerequisites: [organic-chemistry/reaction-mechanisms/sn2-reaction, organic-chemistry/reaction-mechanisms/carbocations-carbanions-and-radicals]
tags: [organic-chemistry, nucleophilic-substitution, sn1, carbocation, racemisation, solvolysis]
aliases: ["Sostituzione nucleofila unimolecolare", "Reazione SN1", "Solvolisi"]
references:
  - title: "SN1 reaction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/SN1_reaction"
    license: "CC-BY-SA-4.0"
    note: "Steps of the hydrolysis of tert-butyl bromide, steady state, common ion effect, partial inversion by shielding, side reactions, Y = 1.65 for 50% ethanol and m = 1 for tert-butyl chloride."
  - title: "Nucleophilic substitution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nucleophilic_substitution"
    license: "CC-BY-SA-4.0"
    note: "Comparison of SN1 and SN2: substrates, solvents, stereochemistry, rearrangements; 1-phenylethyl chloride with methoxide as a borderline case."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
2-Bromo-2-methylpropane (*tert*-butyl bromide) should be a hopeless substrate for substitution. Three methyl groups cover the back of the carbon that carries bromine, and an [SN2 attack](sn2-reaction.md) cannot reach it. Yet in water it reacts faster than bromomethane does, and adding a little hydroxide, a far better nucleophile than water, leaves its rate of disappearance nearly unchanged.

The solution is that the nucleophile does not take part in the step that sets the pace. The C–Br bond breaks first, on its own, and leaves a [carbocation](carbocations-carbanions-and-radicals.md). Whatever nucleophile is at hand then captures the cation. This is the **SN1 reaction**: substitution, nucleophilic, *unimolecular*. The 1 counts the particles in the slow step, not the number of steps.

## The mechanism, step by step

For the hydrolysis of *tert*-butyl bromide:

**1. Ionisation (slow).** The bonding pair leaves with bromine:

$$
\mathrm{(CH_3)_3C{-}Br \rightleftharpoons (CH_3)_3C^+ + Br^-}.
$$

**2. Capture (fast).** A lone pair of water fills the empty $p$ orbital:

$$
\mathrm{(CH_3)_3C^+ + H_2O \rightarrow (CH_3)_3C{-}OH_2^+}.
$$

**3. Proton transfer (fast).** A second water molecule removes a proton:

$$
\mathrm{(CH_3)_3C{-}OH_2^+ + H_2O \rightleftharpoons (CH_3)_3C{-}OH + H_3O^+}.
$$

The sum is $\mathrm{(CH_3)_3CBr + 2H_2O \rightarrow (CH_3)_3COH + H_3O^+ + Br^-}$, balanced in atoms and in charge. When the solvent itself is the nucleophile, as here, the reaction is called a **solvolysis**.

## The rate law

Let $k_1$ be the constant of ionisation ($\mathrm{s^{-1}}$), $k_{-1}$ that of the return of $\mathrm X^-$ to the cation, and $k_2$ that of the capture by a nucleophile (both in $\mathrm{L\,mol^{-1}\,s^{-1}}$). The cation is formed slowly and consumed quickly, so its concentration stays tiny and nearly constant. Setting its rate of change to zero (the *steady-state approximation*):

$$
k_1[\mathrm{RX}] = k_{-1}[\mathrm{R^+}][\mathrm{X^-}]+k_2[\mathrm{R^+}][\mathrm{Nu}]
\;\Rightarrow\;
[\mathrm{R^+}] = \frac{k_1[\mathrm{RX}]}{k_{-1}[\mathrm{X^-}]+k_2[\mathrm{Nu}]} .
$$

The product forms at the rate $v = k_2[\mathrm{R^+}][\mathrm{Nu}]$, that is

$$
v = \frac{k_1k_2[\mathrm{RX}][\mathrm{Nu}]}{k_{-1}[\mathrm{X^-}]+k_2[\mathrm{Nu}]}
= \frac{k_1[\mathrm{RX}]}{1+\dfrac{k_{-1}[\mathrm{X^-}]}{k_2[\mathrm{Nu}]}} .
$$

*Dimensions:* the fraction in the denominator is a pure number, and $k_1[\mathrm{RX}]$ is in $\mathrm{mol\,L^{-1}\,s^{-1}}$.

**Usual limit.** At the start there is little $\mathrm X^-$, and capture wins: $k_2[\mathrm{Nu}]\gg k_{-1}[\mathrm{X^-}]$. Then

$$
v = k_1[\mathrm{RX}] ,
$$

first order in the substrate and zero order in the nucleophile. Every ionisation leads to product.

**Opposite limit.** With much $\mathrm X^-$ and little nucleophile, most cations return. The rate falls and depends on $[\mathrm{Nu}]/[\mathrm{X^-}]$. A reaction slowed by adding its own leaving group shows a **common-ion effect**. Observing it is good evidence for a free cation; not observing it proves little.

**Worked example.** Take $k_1 = 1.0\times10^{-3}\unit{s^{-1}}$ and $k_{-1}/k_2 = 2$ (illustrative values). Without $\mathrm X^-$ the half-life is $\ln2/k_1 = 690\unit{s}$, whether $[\mathrm{Nu}]$ is $0.1$ or $1\unit{mol/L}$. Now add $0.20\unit{mol/L}$ of $\mathrm X^-$ with $[\mathrm{Nu}] = 1.0\unit{mol/L}$. The rate is multiplied by $1/(1+2\times0.20/1.0) = 0.71$. This is the dashed curve in the figure.

![Top: (R)-3-chloro-3-methylhexane loses chloride to give a flat cation; water attacks either face, giving the S alcohol by inversion and the R alcohol by retention. Middle: the secondary cation from 2-bromo-3-methylbutane becomes tertiary when a hydrogen moves over with its pair, and the product is 2-methylbutan-2-ol. Bottom: rate divided by k1 times the substrate concentration against nucleophile concentration; it is constant for SN1 without added leaving group, rises toward 1 when leaving group is present, and is a straight line through the origin for SN2.](../../../figures/organic-chemistry/reaction-mechanisms/sn1-stereochemistry-rearrangement-and-rate.svg)

## What happens to the configuration

The cation is flat, and the nucleophile can reach the empty orbital from either side. A flat cation without other stereocentres is achiral, so in an achiral medium the two attacks are equally likely, and a pure enantiomer should give a racemic product. In the figure (R)-3-chloro-3-methylhexane gives (S)- and (R)-3-methylhexan-3-ol.

Real reactions often give a small excess of *inversion*. The leaving group does not vanish at once: for a short time it remains beside the cation as an **ion pair** and shields the face it has left. A nucleophile that arrives early finds the opposite face more open. The longer the cation lives, the more nearly racemic the product.

**With numbers.** Suppose that 60% of the product is inverted and 40% retained. The enantiomeric excess is $0.60-0.40 = 0.20$ in favour of inversion. One can also say that 80% of the product is racemic and 20% is purely inverted. The two descriptions are the same.

Compare the extremes: a pure SN2 path gives 100% inversion, a completely free cation 50%.

## Rearrangements

The carbocation can change its skeleton before it is captured. 2-Bromo-3-methylbutane ionises to a secondary cation. A hydrogen on the next carbon moves over with its bonding pair, and the cation becomes tertiary (middle row of the figure). The main substitution product is 2-methylbutan-2-ol, in which OH sits on a carbon that never held bromine. The alcohol expected from direct replacement, 3-methylbutan-2-ol, is minor.

Alkyl groups can shift in the same way. The rule for predicting them: look at the carbons *next* to the positive one, and ask if moving one H or alkyl group would give a more stable cation. A rearranged product strongly suggests a cation; its absence does not exclude one, since some cations have nothing better to become.

## What makes SN1 fast

**Substrate.** Ionisation is strongly endothermic, so by the Hammond postulate its transition state resembles the cation. What stabilises the cation speeds the reaction:

$$
\text{tertiary} > \text{secondary} \gg \text{primary},\ \text{methyl}.
$$

This is the reverse of the SN2 order. Benzylic and allylic substrates, and those with an oxygen on the reacting carbon, also ionise readily. In tertiary halides there is a second contribution: three groups crowded at about $109^\circ$ gain space when they open to $120^\circ$.

**Leaving group.** It departs in the slow step, so a better one means a faster reaction, in the same order as for SN2: $\mathrm{I^->Br^->Cl^-\gg F^-}$.

**Nucleophile.** It has almost no influence on the rate, but it decides the product. If two nucleophiles compete, they share the cation in proportion to $k_2[\mathrm{Nu}]$ of each.

**Solvent.** Two ions are created from a neutral molecule, and a polar solvent that forms hydrogen bonds stabilises both, in particular the leaving anion. Solvents are compared by the *Winstein–Grunwald equation*,

$$
\log_{10}\frac{k}{k_0} = mY ,
$$

where $k_0$ is the constant in 80% ethanol–20% water, $Y$ measures the ionising power of the solvent and $m$ the sensitivity of the substrate, with $m=1$ for *tert*-butyl chloride. For 50% aqueous ethanol $Y = 1.65$. *Tert*-butyl chloride therefore ionises $10^{1.65} = 45$ times faster than in 80% ethanol, although only the proportion of water has changed. At $298\unit{K}$ this corresponds to a barrier lower by $RT\ln45 = 9.4\unit{kJ/mol}$.

## SN1 or SN2?

| | SN2 | SN1 |
|---|---|---|
| Steps | one | two or more |
| Rate | $k[\mathrm{RX}][\mathrm{Nu}]$ | $k_1[\mathrm{RX}]$ |
| Best substrates | methyl, primary | tertiary, benzylic, allylic |
| Nucleophile | strong, concentrated | weak is enough |
| Solvent | polar aprotic | water, alcohols |
| Stereochemistry | inversion | largely racemic |
| Rearrangement | no | possible |

Secondary substrates may go either way, and changing the nucleophile or the solvent can move them. Benzylic ones such as 1-phenylethyl chloride show both second-order and first-order contributions in the same flask. Between a free cation and a concerted attack there is a continuous range of ion pairs and loosely assisted ionisations.

## Common mistakes and limits

- **Reading "1" as "one step".** SN1 has several steps; SN2 has one.
- **Taking first-order kinetics as proof.** In a solvolysis the nucleophile is the solvent, and even an SN2 reaction looks first-order.
- **Expecting perfect racemisation always.** Ion pairs give some inversion, and other stereocentres in the molecule make the two faces unequal.
- **Using a strong base to speed up SN1.** With hydroxide or alkoxide a tertiary halide mostly loses HX and becomes an alkene.
- **Forgetting elimination altogether.** Even with weak bases the cation may lose a proton, and warming increases the share of alkene.
- **Invoking primary alkyl cations.** Without a stabilising group a primary halide does not ionise at a useful rate.

## Connections

The page completes the picture begun with the [SN2 reaction](sn2-reaction.md) and applies the stability of [carbocations and the Hammond postulate](carbocations-carbanions-and-radicals.md). In *elimination reactions* the same cation loses a proton (E1). The return of cations from alkenes, the reverse of that loss, is the start of *electrophilic addition to alkenes*. Alcohols, once protonated, follow the same routes in *alcohols and phenols*.
