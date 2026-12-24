---
id: organic-chemistry/reaction-mechanisms/sn2-reaction
title: "SN2 reaction"
summary: "One-step nucleophilic substitution with inversion at carbon, its second-order rate law, and the effects of substrate, nucleophile, leaving group and solvent."
prerequisites: [organic-chemistry/reaction-mechanisms/nucleophiles-electrophiles-and-curved-arrows, organic-chemistry/structure-of-organic-molecules/chirality-and-enantiomers]
tags: [organic-chemistry, nucleophilic-substitution, sn2, walden-inversion, leaving-group, stereochemistry]
aliases: ["Sostituzione nucleofila bimolecolare", "Reazione SN2", "Inversione di Walden"]
references:
  - title: "Nucleophilic substitution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nucleophilic_substitution"
    license: "CC-BY-SA-4.0"
    note: "Hughes and Ingold 1935, second-order rate law, inversion, order of substrates, leaving groups I > Br > Cl >> F, polar aprotic solvents."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Hydroxide ions turn bromomethane into methanol: one group on carbon is exchanged for another. In principle the old group could leave first and the new one arrive later, or the two events could happen together. In the **SN2 reaction** they happen together. The nucleophile pushes in on one side of the carbon atom while the leaving group goes out on the other, and the three remaining groups turn inside out, like an umbrella in a gust of wind.

The name is a code: S for substitution, N for nucleophilic, 2 for bimolecular, because two particles take part in the only step. It goes back to the work of Edward Hughes and Christopher Ingold in the 1930s, who showed that measuring rates and following the shape of molecules can reveal the order in which bonds break and form.

## The mechanism in one step

Let Nu be a [nucleophile](nucleophiles-electrophiles-and-curved-arrows.md) and X a **leaving group**, a group that departs with the bonding pair. For an anionic nucleophile

$$
\mathrm{Nu^- + R{-}X \rightarrow Nu{-}R + X^-} .
$$

Two curved arrows describe it: from the lone pair of Nu to carbon, and from the C–X bond to X. Carbon already has an octet, so the second arrow is compulsory.

The nucleophile approaches along the extension of the C–X bond, on the side opposite to X (**backside attack**). The reason lies in the orbitals. To make room for the new pair, electron density must enter the empty σ* orbital of the C–X bond, whose large outer lobe on carbon points away from X. Filling σ* forms the new bond and weakens the old one at the same moment.

At the transition state carbon has five neighbours. Nu and X lie on a line through it, both with partial bonds, and the other three groups are close to a plane, about $120^\circ$ apart. If Nu starts as an anion and X leaves as one, the negative charge is shared between them. This arrangement is a maximum of the energy, not an intermediate, and carbon never has five full bonds.

![Top: iodide attacks (R)-2-bromobutane from the side opposite to bromine; in the transition state iodine, carbon and bromine lie on one line, and the product is (S)-2-iodobutane plus bromide. Bottom: enantiomeric excess of an iodoalkane against the fraction f of molecules that have exchanged iodide. Attack from the same side would give no loss, from a random side a straight line, from the opposite side the curve (1 minus f) squared, which is 0.25 at f = 0.5.](../../../figures/organic-chemistry/reaction-mechanisms/sn2-inversion-and-exchange-test.svg)

## Rate law

One step with one particle of each reactant gives

$$
v = k\,[\mathrm{RX}]\,[\mathrm{Nu}] ,
$$

with $v$ in $\mathrm{mol\,L^{-1}\,s^{-1}}$, concentrations in $\mathrm{mol/L}$ and $k$ in $\mathrm{L\,mol^{-1}\,s^{-1}}$. The reaction is first order in each reactant and second order overall.

**Worked example.** Three initial rates are measured for a bromoalkane and a nucleophile (illustrative data).

| Run | $[\mathrm{RBr}]$ | $[\mathrm{Nu}]$ | initial $v$ |
|---|---|---|---|
| 1 | 0.010 | 0.010 | $2.0\times10^{-7}$ |
| 2 | 0.020 | 0.010 | $4.0\times10^{-7}$ |
| 3 | 0.010 | 0.030 | $6.0\times10^{-7}$ |

Doubling RBr doubles the rate, and tripling Nu triples it. Both orders are 1, so

$$
k = \frac{2.0\times10^{-7}}{0.010\times0.010} = 2.0\times10^{-3}\unit{L\,mol^{-1}\,s^{-1}} .
$$

With equal initial concentrations $c_0$ the two stay equal, $\dd c/\dd t = -kc^2$, and integration gives $1/c = 1/c_0+kt$. The first half-life is $1/(kc_0) = 1/(2.0\times10^{-3}\times0.010) = 5.0\times10^{4}\unit{s}$, about $14$ hours. At ten times the concentration it would be ten times shorter: an SN2 reaction is helped by concentrated solutions.

Second-order kinetics is consistent with the mechanism but does not prove it. If the solvent is the nucleophile, its concentration hardly changes and the reaction looks first-order although the step is bimolecular. Stereochemistry supplies independent evidence.

## Inversion of configuration

Because attack comes from the back, the product has the mirror-image arrangement of what a direct replacement of X would give. This is **Walden inversion**. If the starting compound is a single enantiomer, the product is a single enantiomer too: the reaction is *stereospecific*.

**Example.** (R)-2-bromobutane reacts with iodide to give (S)-2-iodobutane. Iodine takes the first priority that bromine had, the other three groups keep theirs, and the reversed geometry reverses the [descriptor](../structure-of-organic-molecules/chirality-and-enantiomers.md).

**Inversion does not always change R into S.** Take (R)-2-bromo-1-methoxypropane with cyanide. In the bromide the order is Br, $\mathrm{CH_2OCH_3}$, $\mathrm{CH_3}$, H. In the product cyanide replaces bromine, but its carbon carries (N, N, N), and $\mathrm{CH_2OCH_3}$, with (O, H, H), ranks higher, since oxygen beats nitrogen at the first point of difference. The first two priorities are exchanged. The geometry is inverted and the priorities are swapped once, so the product is again R. Always work out the drawing first and the label last.

**A quantitative test.** Let an optically active iodoalkane exchange its iodine with a large excess of labelled iodide. Reactant and product are the same compound apart from the label, and each event happens with first-order constant $k' = k[\mathrm{I^-}]$. Suppose every event inverts. If $x_R$ and $x_S$ are the mole fractions of the two forms and $D = x_R-x_S$,

$$
\frac{\dd x_R}{\dd t} = -k'x_R+k'x_S,\quad
\frac{\dd x_S}{\dd t} = k'x_R-k'x_S
\;\Rightarrow\; \frac{\dd D}{\dd t} = -2k'D ,
$$

so $D = D_0e^{-2k't}$. The fraction of molecules that have not yet exchanged is $1-f = e^{-k't}$. Starting from a pure enantiomer, $D_0=1$ and

$$
D = (1-f)^2 .
$$

Optical activity is lost *twice as fast*, in terms of rate constants, as the label comes in. The reason is simple: each inverted molecule cancels the rotation of one that has not reacted. If instead every attack came from a random side, half of the events would invert, and $D$ would be $1-f$. At $f=0.5$ the two hypotheses predict $0.25$ and $0.50$. Experiments of this kind with 2-iodooctane and radioactive iodide, in the 1930s, found the factor of two.

## What makes it fast or slow

**Substrate.** The nucleophile must reach the back of the carbon, and the three groups must be pressed into a plane. Bulky groups obstruct both. The order is

$$
\text{methyl} > \text{primary} > \text{secondary} \gg \text{tertiary},
$$

and for simple tertiary halides the path is so slow that others prevail. Branching on the *next* carbon also hinders: 1-bromo-2,2-dimethylpropane is primary, but its *tert*-butyl group covers the approach. Allylic and benzylic halides, in contrast, react quickly, because the π system overlaps with the orbital on the reacting carbon in the transition state. On $sp^2$ carbon, as in vinyl and aryl halides, ordinary SN2 does not normally occur.

**Leaving group.** It must be stable with the extra pair, so good leaving groups are the conjugate bases of strong acids. For the halides the order is $\mathrm{I^-}>\mathrm{Br^-}>\mathrm{Cl^-}\gg\mathrm{F^-}$. Hydroxide is a poor leaving group. Alcohols become reactive in acid, where water leaves instead, or after conversion into a sulfonate ester.

**Nucleophile.** It enters the rate law, so both its concentration and its strength matter. Anions beat their conjugate acids. Bulk slows a nucleophile: *tert*-butoxide is a strong base but a slow nucleophile toward carbon.

**Solvent.** Water and alcohols surround an anion with hydrogen bonds, which must be partly broken before it can attack. **Polar aprotic** solvents, such as acetone or dimethyl sulfoxide, dissolve the salt but hold mainly the cation, leaving the anion more reactive. The gain is greatest for small anions with concentrated charge.

**What do such effects mean in energy?** Since $k\propto e^{-\Delta^\ddagger G^\circ/RT}$, each factor of 10 in rate at $298\unit{K}$ corresponds to $RT\ln10 = 5.7\unit{kJ/mol}$ of barrier. A solvent that raises the rate a thousandfold changes the barrier by only $17\unit{kJ/mol}$, less than the energy of a typical hydrogen bond in water.

## Check: exchange must be symmetrical

Consider $\mathrm{{}^*I^- + CH_3I \rightarrow {}^*ICH_3 + I^-}$, where the star marks a label. Apart from tiny mass effects, reactants and products have the same energy, so $K=1$ and forward and reverse constants are equal. The path read backwards must be the same path. A transition state with both iodines at the same distance from carbon and the three hydrogens in a plane satisfies this. For unequal partners the symmetry is lost, and the plane is reached a little earlier or later.

## Common mistakes and limits

- **Attacking from the front.** The arrow should reach carbon from the side opposite to X.
- **Talking of inversion where there is no stereocentre.** Bromomethane inverts as well, but nothing in the product shows it.
- **Drawing the five-coordinate state as an intermediate.** For ordinary carbon in solution it is a maximum.
- **Judging the nucleophile by its $\mathrm pK_\mathrm a$ alone.** Basicity concerns protons and equilibrium; see the [discussion of nucleophilicity](nucleophiles-electrophiles-and-curved-arrows.md).
- **Forgetting that a nucleophile is also a base.** With hydrogens on the neighbouring carbon, a strong base may remove one and give an alkene. Primary halides with small nucleophiles give mostly substitution; secondary halides with strong bases often do not.
- **Treating SN2 as the only substitution.** It is one end of a range. With tertiary substrates and weak nucleophiles, ionisation comes first.

## Connections

The page turns pattern 1 of [nucleophiles, electrophiles and curved arrows](nucleophiles-electrophiles-and-curved-arrows.md) into a complete mechanism, and uses [chirality](../structure-of-organic-molecules/chirality-and-enantiomers.md) as a probe. The *SN1 reaction* describes the stepwise alternative, and *elimination reactions* the competing removal of a proton. *Amines* act as nucleophiles in the same way, and *ethers and epoxides* are made and opened by SN2 steps.
