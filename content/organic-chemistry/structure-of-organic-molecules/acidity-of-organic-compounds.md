---
id: organic-chemistry/structure-of-organic-molecules/acidity-of-organic-compounds
title: "Acidity of organic compounds"
summary: "The acidity scale from alkanes to carboxylic acids, explained by the stability of the conjugate base, and how to predict proton transfers."
prerequisites: [organic-chemistry/structure-of-organic-molecules/electronic-effects-in-organic-molecules, general-chemistry/equilibrium-acids-and-bases/acid-strength-and-molecular-structure]
tags: [organic-chemistry, acidity, conjugate-base, carbanions, proton-transfer]
aliases: ["Acidità dei composti organici", "Acidi al carbonio", "Scala di acidità dei composti organici"]
references:
  - title: "Carbanion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbanion"
    license: "CC-BY-SA-4.0"
    note: "All acid exponents in dimethyl sulfoxide used in the text and figure; stabilisation of carbanions by induction, resonance, aromaticity and s character."
  - title: "Chemistry 2e, Ionization Constants of Weak Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68866/index.cnxml"
    license: "CC-BY-4.0"
    note: "Acid constants in water at 25 °C of ethanoic and carbonic acids."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Almost every organic molecule contains hydrogen, and in principle each hydrogen can leave as a proton. Whether it does so in practice covers an enormous range: between the hydrogens of methane and that of ethanoic acid the equilibrium constant changes by more than forty powers of ten. Knowing the order of magnitude is worth the effort, because a large part of organic chemistry begins with a base removing a proton. The questions are always the same. Which hydrogen goes first? Is this base strong enough to take it?

## The idea: look at the anion

For a neutral acid $\mathrm{HA}$, losing a proton leaves an electron pair and a negative charge on A. If the charge finds a comfortable place, the acid is strong. If it stays on one small, weakly electronegative atom, the acid is extremely weak. The method is therefore:

1. remove the proton on paper and draw the conjugate base $\mathrm{A^-}$;
2. see which atom holds the pair, and in what orbital;
3. see whether resonance or inductive effects spread or attract the charge;
4. compare with the anion of the competing acid.

The strength is measured, as on the page on [acid strength](../../general-chemistry/equilibrium-acids-and-bases/acid-strength-and-molecular-structure.md), by $\mathrm pK_\mathrm a = -\log_{10}K_\mathrm a$. A lower value means a stronger acid, and one unit corresponds to $2.303\,RT = 5.71\unit{kJ/mol}$ at $298\unit{K}$.

## Which scale: water or DMSO

In water, acids much stronger than $\mathrm{H_3O^+}$ or much weaker than $\mathrm{H_2O}$ cannot be compared directly. A base strong enough to deprotonate toluene would take protons from the water instead. For very weak acids chemists use other solvents, above all dimethyl sulfoxide, $\mathrm{(CH_3)_2SO}$ (DMSO), which is itself a very weak acid with $\mathrm pK_\mathrm a = 35.1$. The largest values, above about 35, come from indirect methods and are uncertain by some units.

The solvent matters a great deal. Ethanoic acid has $\mathrm pK_\mathrm a = 4.74$ in water and $12.6$ in DMSO. Water forms strong hydrogen bonds with the small ethanoate ion. DMSO has no hydrogen to offer, and solvates anions poorly. The difference of $7.9$ units is worth about $45\unit{kJ/mol}$. **Values from two solvents must never be mixed in the same comparison.**

## Four factors that stabilise the anion

![Measured acid exponents in DMSO in four columns. First column: from methane to ammonia to ethanol the value falls as the charge moves to a more electronegative atom. Second: from cyclohexane to benzene to phenylacetylene it falls as the s character of the carbon orbital grows. Third: from toluene to acetone, nitromethane and acetylacetone it falls as resonance places the charge on more, or better, atoms. Fourth: cyclopentadiene lies far below propene because its anion is aromatic, and ethanoic acid is low because two oxygens share the charge.](../../../figures/organic-chemistry/structure-of-organic-molecules/acidity-ladder-in-dmso.svg)

All values in this section refer to DMSO.

**1. The atom that carries the charge.** For atoms of the same period, electronegativity decides: methane about $56$, ammonia about $41$, ethanol $29.8$. This is why O–H hydrogens usually go before N–H, and N–H before C–H, when the rest is similar. Down a group the larger atom wins instead: a thiol RSH is a stronger acid than the alcohol ROH.

**2. The orbital that holds the pair.** An $s$ orbital keeps its electrons closer to the nucleus than a $p$ orbital of the same shell. The more $s$ character in the hybrid orbital of the lone pair, the lower its energy. The fraction is $1/4$ in $sp^3$, $1/3$ in $sp^2$ and $1/2$ in $sp$, and the acidity follows: cyclohexane about $60$, benzene about $49$, phenylacetylene ($\mathrm{C_6H_5C{\equiv}CH}$, at the alkyne end) $28.8$. A terminal alkyne is as acidic as an alcohol in this solvent, although its hydrogen is on carbon.

**3. Resonance.** Compare methane (about $56$) with acetone ($26.5$). Removing a proton next to the carbonyl group gives an anion with two forms,

$$
\mathrm{{}^-CH_2{-}CO{-}CH_3 \;\longleftrightarrow\; CH_2{=}C(O^-){-}CH_3},
$$

and the second, with the charge on oxygen, contributes most. This ion is called an **enolate**. In toluene ($43$) the charge can only spread over carbon atoms of the ring, and the gain is smaller. Two oxygens of a nitro group do better than one: nitromethane has $17.2$. Two carbonyl groups on the same carbon add their effects: acetylacetone, $13.3$.

A particular case of resonance is an anion that becomes aromatic. Cyclopentadiene ($18.0$) is some $26$ units more acidic than propene (about $44$). Both give a delocalised anion, but that of cyclopentadiene is a ring with six π electrons.

**4. Inductive effects.** Electron-withdrawing groups near the charge attract part of it, as described on the page on [electronic effects](electronic-effects-in-organic-molecules.md). Six fluorine atoms take acetylacetone from $13.3$ to $2.3$.

In the anion of phenylacetylene the pair points along the axis of the triple bond, at right angles to the $p$ orbitals of its π systems, so it is not conjugated with the ring. Hybridisation, not resonance, is the main factor there. Always check in which orbital the pair is.

## Alcohols, phenols and carboxylic acids

These three families all lose a proton from oxygen, and they differ only in what the oxygen is attached to. In water their exponents are roughly $16$ for ethanol, $10$ for phenol and $4.74$ for ethanoic acid.

- In **ethoxide**, $\mathrm{CH_3CH_2O^-}$, the charge is confined to a single oxygen. There is no π system to share it with.
- In **phenoxide**, $\mathrm{C_6H_5O^-}$, a lone pair of oxygen is conjugated with the ring, and part of the charge reaches the *ortho* and *para* carbons. Carbon is not a good place for negative charge, so the gain is moderate.
- In **ethanoate**, $\mathrm{CH_3COO^-}$, two *equivalent* forms put half the charge on each oxygen. The $\mathrm{C{=}O}$ group also withdraws electrons inductively.

It is tempting to credit resonance with the whole difference between ethanol and ethanoic acid. Calculations and experiments attribute a substantial part to the electrostatic influence of the carbonyl group, already present in the neutral acid; the exact share is debated. The prediction does not depend on that division.

## Predicting proton transfers

Consider the transfer from an acid HA to a base $\mathrm{B^-}$, both in the same solvent:

$$
\mathrm{HA + B^- \rightleftharpoons A^- + HB},\qquad
K = \frac{[\mathrm{A^-}][\mathrm{HB}]}{[\mathrm{HA}][\mathrm{B^-}]} .
$$

Multiply numerator and denominator by the activity of the solvated proton, written $[\mathrm{H^+}]$. The expression separates into

$$
K = \frac{[\mathrm{H^+}][\mathrm{A^-}]}{[\mathrm{HA}]}\cdot\frac{[\mathrm{HB}]}{[\mathrm{H^+}][\mathrm{B^-}]} = \frac{K_\mathrm a(\mathrm{HA})}{K_\mathrm a(\mathrm{HB})} = 10^{\,\mathrm pK_\mathrm a(\mathrm{HB})-\mathrm pK_\mathrm a(\mathrm{HA})} .
$$

So **the equilibrium favours the side of the weaker acid and the weaker base**. A difference of two or three units is enough to make a transfer nearly complete.

**Example 1: acetone and ethoxide in DMSO.** $K = 10^{29.8-26.5} = 10^{3.3} \approx 2.0\times10^3$. With equal initial amounts, let $x$ be the fraction of acetone converted. Then $x^2/(1-x)^2 = K$, so $x/(1-x) = \sqrt K = 44.7$ and $x = 0.978$. Almost all the acetone becomes enolate. In water or ethanol, where hydrogen bonds stabilise the ethoxide ion strongly, the order of the two acids is reversed and only a little enolate forms. The solvent can decide the result.

**Example 2: a terminal alkyne and amide ion.** Phenylacetylene ($28.8$) reacts with $\mathrm{NH_2^-}$, the conjugate base of ammonia (about $41$). On the DMSO scale $K\approx10^{12}$: complete. Ethoxide, with $K = 10^{29.8-28.8} = 10$, would give only a partial conversion.

**Example 3: a carboxylic acid and hydrogencarbonate in water.** With $K_\mathrm a = 1.8\times10^{-5}$ for ethanoic acid and $4.3\times10^{-7}$ for carbonic acid,

$$
K = \frac{1.8\times10^{-5}}{4.3\times10^{-7}} = 42 .
$$

The transfer is favoured, and the escape of carbon dioxide drives it further. For phenol, with an exponent near $10$, $K\approx10^{6.4-10}\approx 2\times10^{-4}$: practically no reaction. This difference lets a chemist separate the two: hydrogencarbonate solution extracts the carboxylic acid, as its ionic salt, from an organic solvent, and leaves the phenol behind.

## Checks

Take two identical acids: the exponent difference is zero and $K=1$, as symmetry requires. Exchanging the roles of HA and HB changes the sign of the difference and turns $K$ into $1/K$, as it must for the reverse reaction. The scale also gives the correct order of magnitude for a practical limit. Water cannot be the solvent for the amide ion, which would immediately remove a proton from it.

## Common mistakes and limits

- **Looking up the wrong exponent for a base.** To judge a base, look up the exponent of its *conjugate acid*. For $\mathrm{NH_2^-}$ this is $\mathrm{NH_3}$; for $\mathrm{NH_3}$ it is $\mathrm{NH_4^+}$.
- **Choosing the hydrogen by its number or position in the formula.** Ethanoic acid has four hydrogens. The one on oxygen goes first, because only its loss gives an anion with the charge shared by two oxygens.
- **Counting resonance forms.** Their quality matters more than their number: one form with the charge on oxygen is worth more than three with the charge on carbon.
- **Mixing equilibrium and rate.** The exponent tells how far a proton transfer goes. Transfers between oxygen and nitrogen atoms are usually very fast; those from carbon are often much slower.
- **Taking the large exponents as precise.** A value near $50$ or $60$ is an estimate that ranks an acid and is not a direct measurement.
- **Ignoring geometry.** Resonance with a neighbouring π bond works only if the C–H bond that breaks can align with the $p$ orbitals.

## Connections

The page extends [acid strength and molecular structure](../../general-chemistry/equilibrium-acids-and-bases/acid-strength-and-molecular-structure.md) to carbon compounds with the help of [inductive and resonance effects](electronic-effects-in-organic-molecules.md). *Aromaticity* explains the case of cyclopentadiene. *Alcohols and phenols*, *carboxylic acids* and *amines* discuss their families in detail, *enols and enolates* uses the acidity of hydrogens next to a carbonyl group, and *linear free-energy relationships* puts the influence of substituents into an equation.
