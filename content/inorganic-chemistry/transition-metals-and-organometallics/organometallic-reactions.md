---
id: inorganic-chemistry/transition-metals-and-organometallics/organometallic-reactions
title: "Reactions of organometallic complexes"
summary: "Oxidative addition, reductive elimination, migratory insertion and beta-hydride elimination, the steps of most catalytic cycles."
prerequisites: [inorganic-chemistry/transition-metals-and-organometallics/eighteen-electron-rule]
tags: [organometallic-chemistry, oxidative-addition, reductive-elimination, migratory-insertion, beta-hydride-elimination]
aliases: [reazioni organometalliche, addizione ossidativa, eliminazione riduttiva]
references:
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Bond energies of H-H, C-Cl, C-Br and C-I. The source does not cover the organometallic steps."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Standard molar entropy of hydrogen gas at 298.15 K, used in the estimate for the addition of hydrogen."
  - title: "ProPhos: A Ligand for Promoting Nickel-Catalyzed Suzuki-Miyaura Coupling Inspired by Mechanistic Insights into Transmetalation"
    author: "Jin Yang, Michelle C. Neary, Tianning Diao"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC10921396/"
    license: "CC-BY-4.0"
    note: "Example of oxidative addition of aryl halides to nickel(0) giving isolated aryl nickel(II) halides, followed by reductive elimination."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A transition metal in a complex can do things that a carbon atom cannot do easily. It can break a bond such as $\mathrm{H-H}$ and keep both halves, hold two fragments side by side until they join, and let go of the product. The many reactions of organometallic complexes are built from a few elementary types. Knowing them, one can read a catalytic cycle as a sentence made of familiar words.

Two numbers describe each step: the oxidation state of the metal and its valence electron count, found as in the [eighteen-electron rule](eighteen-electron-rule.md). They work as bookkeeping. They tell whether a step is plausible, not how fast it is.

## The preliminary step: making room

A complex with 18 electrons and no empty coordination site usually cannot bind another molecule. It must first lose a ligand:

$$
\mathrm{ML}_n \rightleftharpoons \mathrm{ML}_{n-1} + \mathrm{L}
$$

If $\mathrm{L}$ is a two-electron donor such as $\mathrm{CO}$ or a phosphine $\mathrm{PR_3}$, the count falls by 2 and the oxidation state does not change. Many reactions described below therefore start from complexes with 16 electrons or fewer, and an excess of free ligand often slows them down.

![Three pairs of opposite elementary steps. Top: a bond X–Y opens on the metal and gives two ligands, X and Y. Middle: a group R moves from the metal to the carbon of a neighbouring carbonyl and leaves a vacant site, drawn as a square. Bottom: a hydrogen on the beta carbon of an alkyl moves to the metal, and an alkene remains bound. The changes on the right are for the step read from left to right.](../../../figures/inorganic-chemistry/transition-metals-and-organometallics/elementary-organometallic-steps.svg)

## Oxidative addition

In **oxidative addition** a molecule $\mathrm{X-Y}$ adds to the metal and its bond is broken:

$$
\mathrm{L}_n\mathrm{M} + \mathrm{X-Y} \rightarrow \mathrm{L}_n\mathrm{M(X)(Y)}
$$

By convention $\mathrm{X}$ and $\mathrm{Y}$ are counted as anions in the product, so two electrons are assigned away from the metal. When both bind to the same metal atom, its oxidation state rises by 2, its d-electron count falls by 2, its coordination number rises by 2 and its valence count rises by 2. Three conditions follow. The metal needs two d electrons to give, a higher oxidation state that it can reach, and vacant sites. Electron-rich metals with $\mathrm{d^8}$ or $\mathrm{d^{10}}$ configurations meet them well.

**Example: Vaska's complex.** In $\mathrm{[IrCl(CO)(PPh_3)_2]}$ iridium is in state $+1$, so it is $\mathrm{d^8}$. The four ligands give two electrons each in the ionic count, for a total of $8 + 4\times2 = 16$. It adds hydrogen:

$$
\mathrm{[IrCl(CO)(PPh_3)_2] + H_2 \rightleftharpoons [Ir(H)_2Cl(CO)(PPh_3)_2]}
$$

The product is iridium(III), $\mathrm{d^6}$, with six ligands: $6 + 6\times2 = 18$ electrons.

There is more than one mechanism.

- **Concerted.** A nonpolar molecule such as $\mathrm{H_2}$ approaches side-on. Its filled $\sigma$ orbital gives electrons to an empty orbital of the metal, while a filled d orbital gives electrons to the empty $\sigma^*$ orbital. The second flow weakens and finally breaks the bond. The two new ligands arrive cis to each other.
- **Nucleophilic substitution.** With a polar molecule such as $\mathrm{CH_3I}$ the metal can act as the nucleophile: it attacks the carbon from the side opposite to iodine, then the iodide binds. The two groups may end up cis or trans.
- **Radical paths.** One-electron steps occur with some alkyl halides, and the configuration at carbon is then usually lost.

For aryl halides the usual order of reactivity, $\mathrm{Ar-I > Ar-Br > Ar-Cl}$, follows the average carbon-halogen bond energies: about $240$, $275$ and $330\unit{kJ/mol}$.

## Reductive elimination

**Reductive elimination** is the reverse. Two ligands join and leave as one molecule, and every number changes in the opposite direction: oxidation state $-2$, valence count $-2$. In the concerted form the two groups must be **cis**, because the new bond forms while the old ones break. It is often the step that releases the product.

Which direction wins? Compare the bonds. For the addition of hydrogen, let $D_\mathrm{MH}$ be the mean energy of the two new metal-hydrogen bonds. With $D_\mathrm{HH} = 436\unit{kJ/mol}$,

$$
\Delta_rH^\circ \approx D_\mathrm{HH} - 2D_\mathrm{MH}
$$

One molecule of gas disappears, so the entropy falls. As a rough estimate take the whole standard entropy of $\mathrm{H_2}$, $\Delta_rS^\circ \approx -130.7\unit{J\,mol^{-1}\,K^{-1}}$. At $298.15\unit{K}$ the term $-T\Delta_rS^\circ$ is $+39.0\unit{kJ/mol}$. The addition has $\Delta_rG^\circ<0$ if

$$
D_\mathrm{MH} > \frac{436+39.0}{2}\unit{kJ/mol} \approx 237\unit{kJ/mol}
$$

Take $D_\mathrm{MH} = 248\unit{kJ/mol}$ as an illustration. Then $\Delta_rH^\circ = -60\unit{kJ/mol}$ and $\Delta_rG^\circ = -21.0\unit{kJ/mol}$, so $K = e^{-\Delta_rG^\circ/RT} \approx 4.8\times10^3$. If both quantities stay constant with temperature, $\Delta_rG^\circ$ vanishes at $60\,000/130.7 = 459\unit{K}$. Above that, elimination is favoured at standard pressure. This is the general pattern when a gas is taken up: a low temperature and a high pressure favour addition, and heating favours elimination.

## Migratory insertion

In **migratory insertion** an anionic ligand, such as an alkyl or a hydride, and a neutral unsaturated ligand, such as $\mathrm{CO}$ or an alkene, combine within the coordination sphere. They must be cis. The two ligands become one, so the count falls by 2 and a site becomes vacant. The oxidation state does not change.

With carbon monoxide, an alkyl gives an acyl. The classic case is

$$
\mathrm{[Mn(CH_3)(CO)_5] + CO \rightarrow [Mn(COCH_3)(CO)_5]}
$$

Follow the electrons. The starting complex has manganese(I), $\mathrm{d^6}$, and six ligands: 18 electrons. The methyl group moves onto a neighbouring carbonyl, giving $\mathrm{[Mn(COCH_3)(CO)_4]}$ with 16. A new $\mathrm{CO}$ then fills the vacant site and restores 18. The carbonyl of the acyl group is thus one that was already on the metal, not the one that came from outside. This can be tested by labelling the added gas with $\mathrm{^{13}C}$: the label is found among the terminal carbonyls. When the migrating carbon is a stereocentre, its configuration is normally retained, since the new bond forms on the side where the metal was.

With an alkene, a hydride gives an alkyl. Metal and hydrogen add to the same face of the double bond (**syn** addition), through a flat four-centre arrangement.

## Beta-hydride elimination

Read backwards, the insertion of an alkene into a metal-hydrogen bond is **beta-hydride elimination**:

$$
\mathrm{L}_n\mathrm{M-CH_2-CH_2R} \rightarrow \mathrm{L}_n\mathrm{M(H)(CH_2{=}CHR)}
$$

The $\alpha$ carbon is the one bound to the metal, the $\beta$ carbon the next one. The step needs three things:

1. a hydrogen atom on the $\beta$ carbon;
2. a vacant site cis to the alkyl group, since one ligand becomes two and the count rises by 2;
3. the possibility of bringing $\mathrm{M}$, $\mathrm{C}_\alpha$, $\mathrm{C}_\beta$ and $\mathrm{H}$ close to one plane.

This is why many metal alkyls decompose easily although their metal-carbon bonds are not especially weak: a path with a low barrier is open. Remove one condition and the alkyl lives longer. The groups $\mathrm{-CH_3}$, $\mathrm{-CH_2C(CH_3)_3}$ and $\mathrm{-CH_2C_6H_5}$ have no hydrogen on an $\mathrm{sp^3}$ $\beta$ carbon, and chelating ligands that keep the sites occupied also help.

## A check: the balance of a cycle

A catalyst returns to its initial state. So the changes of oxidation state in one turn must add up to zero, and so must the changes of electron count. Consider the hydrogenation of an alkene by a 14-electron metal(I) species:

| Step | Oxidation state | Valence electrons |
|---|---|---|
| oxidative addition of $\mathrm{H_2}$ | $+1 \rightarrow +3$ | $14 \rightarrow 16$ |
| binding of the alkene | $+3$ | $16 \rightarrow 18$ |
| migratory insertion | $+3$ | $18 \rightarrow 16$ |
| reductive elimination of the alkane | $+3 \rightarrow +1$ | $16 \rightarrow 14$ |

Both columns close. If a proposed cycle does not close, a step is missing.

## Common mistakes and limits

- **Taking the oxidation state for a real charge.** Hydrogen on iridium is counted as $\mathrm{H^-}$, but the bond is largely covalent. The "oxidation" is a result of the convention.
- **Applying oxidative addition to a $\mathrm{d^0}$ metal.** There are no d electrons to give. Such metals can still exchange $\sigma$ bonds in one concerted step, *sigma-bond metathesis*, with no change of oxidation state.
- **Forgetting the cis condition** for insertion and for concerted elimination. A trans complex must first rearrange.
- **Deciding rates from electron counts.** Bulky ligands, for example, speed up many eliminations by relieving crowding, and the count says nothing about it.

## Connections

The electron count comes from the [eighteen-electron rule](eighteen-electron-rule.md), and the d configurations from [ligand field theory](../coordination-chemistry/ligand-field-theory.md). *Homogeneous catalysis by metal complexes* joins these steps into cycles, and *cross-coupling reactions* use oxidative addition and reductive elimination to form carbon-carbon bonds. The bonding of the carbonyl ligand itself is the subject of *metal carbonyls*.
