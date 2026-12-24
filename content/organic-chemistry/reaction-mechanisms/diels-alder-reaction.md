---
id: organic-chemistry/reaction-mechanisms/diels-alder-reaction
title: "Diels-Alder reaction"
summary: "The cycloaddition of a diene and a dienophile to a six-membered ring, its stereospecificity, the endo rule and regiochemistry."
prerequisites: [organic-chemistry/reaction-mechanisms/conjugated-dienes, organic-chemistry/structure-of-organic-molecules/diastereomers-and-geometric-isomers]
tags: [organic-chemistry, diels-alder, cycloaddition, dienes, stereospecificity, regiochemistry]
aliases: ["Reazione di Diels-Alder", "Cicloaddizione [4+2]", "Regola endo"]
references:
  - title: "Diels-Alder reaction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Diels%E2%80%93Alder_reaction"
    license: "CC-BY-SA-4.0"
    note: "s-cis diene, stereospecific syn addition, normal and inverse demand, endo and ortho/para rules with exceptions, Lewis acids, retro reaction, 1928 and 1950 dates, rate in water."
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Average bond energies of C-C (345 kJ/mol) and C=C (611 kJ/mol)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Take a molecule with four π electrons in a row and another with two. Bring them face to face, and in a single event they join at both ends into a six-membered ring. Nothing is lost: every atom of the two reagents is in the product. No strong acid, base or metal is needed, and often heat alone is enough.

This is the **Diels-Alder reaction**, described by Otto Diels and Kurt Alder in 1928 and honoured with the Nobel Prize in 1950. It makes two carbon-carbon bonds at once and can fix up to four stereocentres in a predictable way. For these reasons it is one of the most valued methods for building rings.

## The reaction and its partners

The simplest case joins buta-1,3-diene and ethene to give cyclohexene:

$$
\mathrm{C_4H_6 + C_2H_4 \rightarrow C_6H_{10}}.
$$

The four-carbon partner is the **diene**; the two-carbon partner is the **dienophile** ("diene lover"), an alkene or an alkyne. The reaction is a **[4+2] cycloaddition**, where the numbers count the π electrons that take part.

Number the diene carbons 1 to 4 and those of the dienophile 5 and 6. New σ bonds form between C1 and C6 and between C4 and C5. The two double bonds of the diene disappear, and a new one appears *in the middle*, between C2 and C3. Three π bonds become one π bond and two σ bonds.

![Top: three curved arrows move round a ring of six carbons; the diene and the alkene pass through a cyclic transition state and give cyclohexene with two new sigma bonds. Middle: a cis dienophile gives the cis product, which is meso, and a trans dienophile the trans product, a racemic mixture. Bottom: the endo adduct of cyclopentadiene and maleic anhydride has its carbonyl groups below the new double bond; in the exo adduct they point away from it.](../../../figures/organic-chemistry/reaction-mechanisms/diels-alder-mechanism-and-stereochemistry.svg)

## One step, through a ring

The usual picture is **concerted**: both new bonds form in the same step, without an intermediate. The transition state is a ring of six atoms with partial bonds. The two partners lie in nearly parallel planes, and the $p$ orbitals at the ends of the diene point toward those of the dienophile. When the reagents are not symmetric, one of the two bonds is usually more advanced than the other: the reaction is then *asynchronous* but still a single step.

The curved arrows in the figure could equally run the other way round the ring. They account for the bonds, and here they do not mean that one partner attacks the other.

As a bimolecular step it follows the rate law

$$
v = k[\text{diene}][\text{dienophile}],
$$

with $k$ in $\mathrm{L\,mol^{-1}\,s^{-1}}$.

**The diene must be s-cis.** Only in this [conformation](conjugated-dienes.md) are C1 and C4 close enough to reach both ends of the dienophile. An open-chain diene must first rotate to its less stable form, which adds to the barrier. A diene held s-cis in a ring, such as cyclopentadiene, reacts fast. A diene held s-trans, with its double bonds in two different fused rings for example, does not react. A bulky group at C2 of butadiene pushes the molecule toward the s-cis form: the 2-*tert*-butyl derivative reacts 27 times faster than butadiene.

## Which partners react fast

As two orbitals overlap, electrons move from an occupied orbital of one partner to an empty orbital of the other. The strongest contribution comes from the pair closest in energy, usually the HOMO of the diene ($\psi_2$) and the LUMO of the dienophile (π*). The smaller the gap, the faster the reaction.

- Electron-withdrawing groups on the **dienophile** ($\mathrm{CHO}$, $\mathrm{CO_2R}$, $\mathrm{CN}$) lower its LUMO.
- Electron-releasing groups on the **diene** ($\mathrm{CH_3}$, $\mathrm{OCH_3}$) raise its HOMO.

Ethene and butadiene have neither, and react only at high temperature and pressure. Propenal is a much better dienophile than ethene. If the roles are exchanged, with a poor diene and a rich alkene, the other pair of orbitals takes over, and one speaks of *inverse electron demand*.

A Lewis acid such as $\mathrm{BF_3}$ or $\mathrm{AlCl_3}$ binds the carbonyl oxygen of the dienophile and speeds up the reaction, often strongly. The traditional reason is that it lowers the LUMO. Recent calculations suggest another one, a weaker repulsion between the filled orbitals of the two partners.

## Stereospecificity

Both ends bond in the same step and on the same face, so no bond has time to rotate. Two rules follow.

**Dienophile.** Groups that are *cis* in the alkene are *cis* in the ring; groups that are *trans* remain *trans*.

**Diene.** The groups that point "outward" from C1 and C4 end on the same side of the ring. (2E,4E)-Hexa-2,4-diene has both methyl groups outward, and with ethene it gives *cis*-3,6-dimethylcyclohexene. In the (2E,4Z) isomer one is outward and one inward, and the product is *trans*.

**Worked example.** Butadiene reacts with maleic acid, *cis* $\mathrm{HO_2C{-}CH{=}CH{-}CO_2H}$. The product is *cis*-cyclohex-4-ene-1,2-dicarboxylic acid. C1 and C2 are stereocentres with the same four groups, one R and one S: the compound is (1R,2S), [*meso*](../structure-of-organic-molecules/diastereomers-and-geometric-isomers.md) and achiral. With fumaric acid, the *trans* isomer, the product is *trans*. Attack on one face of the acid gives (1R,2R) and on the other (1S,2S), in equal amounts, a racemic mixture.

This is a test of the mechanism. If the first bond formed alone and left a radical or an ion that lived long enough to rotate, each acid would give some of both products.

## The endo rule

With a cyclic diene there is another choice. Cyclopentadiene and maleic anhydride can approach in two parallel arrangements. The product has a bridge of one $\mathrm{CH_2}$ group, and the anhydride ring lies

- **endo**, below the new double bond, away from the $\mathrm{CH_2}$ bridge, or
- **exo**, on the side of the $\mathrm{CH_2}$ bridge.

The endo adduct is the main product under mild conditions, although it is the more crowded one. This tendency, common when the dienophile has π groups such as C=O, is **the endo rule**. It concerns the relation between the two partners in the transition state, and is not a consequence of the stereospecificity described above.

The traditional explanation invokes a weak attraction, in the transition state, between the orbitals of the carbonyl groups and those at C2 and C3 of the diene. Other studies attribute the preference to a smaller strain, or to electrostatic forces. The rule is thus an empirical regularity, whose cause is still discussed and may differ from case to case.

It is also a rule of **kinetic control**. The exo adduct is often the more stable. If the reaction is reversible at the temperature used, as with furan and maleic anhydride, the mixture moves toward exo in time. Bulky groups can also reverse the preference.

## Regiochemistry

If both partners are unsymmetrical, two orientations are possible. Resonance predicts the preferred one.

Take 1-methoxybuta-1,3-diene and propenal. The lone pair of oxygen pushes electrons into the diene, and the excess negative charge falls on C2 and C4. In propenal the CHO group withdraws electrons, and the $\mathrm{CH_2}$ carbon is positive. The most advanced bond is that between the "negative" C4 and the "positive" $\mathrm{CH_2}$. The other pair, C1 and the carbon bearing CHO, closes the ring. Methoxy and CHO are on neighbouring carbons: 2-methoxycyclohex-3-ene-1-carbaldehyde.

With the donor on C2 of the diene, as in 2-methylbuta-1,3-diene (isoprene), C1 is the richest end and binds the $\mathrm{CH_2}$ of propenal. The main product is 4-methylcyclohex-3-ene-1-carbaldehyde, with the groups opposite each other.

By analogy with benzene these are called the "ortho" and "para" products, and the "meta" one is minor. The words are only a memory aid: the ring is not aromatic. The preference is often partial for weak groups such as methyl, and it increases with a Lewis acid.

## Energy balance and the reverse reaction

Average bond energies give the enthalpy. Lost: three C=C and one C–C. Gained: one C=C and five C–C.

$$
\Delta_rH \approx (3\times611+345)-(611+5\times345) = 2178-2336 = -158\unit{kJ/mol}.
$$

The entropy change is negative, since two molecules become one. A lower estimate of the loss is the entropy of translation, from the Sackur-Tetrode formula at $298\unit{K}$ and $1\unit{bar}$: $150$ for ethene, $159$ for butadiene and $164\unit{J\,mol^{-1}\,K^{-1}}$ for cyclohexene. The balance is $164-309 = -145\unit{J\,mol^{-1}\,K^{-1}}$. Rotation is lost as well, and new vibrations return a part. A value between $-150$ and $-200$ is reasonable. Then at $298\unit{K}$

$$
\Delta_rG = \Delta_rH-T\Delta_rS \approx -158+(45\ \text{to}\ 60) \approx -100\ \text{to}\ -113\unit{kJ/mol},
$$

and the equilibrium lies far on the side of the ring. The sign changes near $T = \Delta_rH/\Delta_rS$, between $800$ and $1050\unit{K}$.

Above that temperature the reaction runs backward: the **retro-Diels-Alder** reaction. If the diene or the dienophile is specially stable, for example an aromatic diene such as furan, the forward reaction releases less heat and the reversal occurs at much lower temperature. Cyclopentadiene reacts with itself, one molecule as diene and one as dienophile, and is obtained again by heating the dimer.

**Check of the limits.** With $\Delta_rS=0$ the reaction would never turn back at any temperature. It is the loss of freedom that makes the reverse reaction possible, and dilution, which increases that loss, also favours the separate molecules.

## Common mistakes and limits

- **Leaving the double bond in the old place.** In the product it joins C2 and C3 of the diene.
- **Using an s-trans diene** without asking whether it can rotate.
- **Confusing stereospecific with endo-selective.** The first follows from the single step and holds very generally. The second is a preference with exceptions.
- **Treating the rules on substituents as absolute.** They concern rates.
- **Extending the concerted picture to every case.** With very polar partners a stepwise route through a dipolar intermediate can compete, and the stereochemistry may then be partly lost.

## Connections

The page uses the s-cis form and the frontier orbitals of [conjugated dienes](conjugated-dienes.md) and the language of [diastereomers](../structure-of-organic-molecules/diastereomers-and-geometric-isomers.md). *Pericyclic reactions* explains by orbital symmetry why four plus two electrons react easily with heat and two plus two do not. *Retrosynthetic analysis* looks for a cyclohexene in a target molecule and cuts it into a diene and a dienophile, and *asymmetric synthesis* uses chiral Lewis acids to favour one enantiomer.
