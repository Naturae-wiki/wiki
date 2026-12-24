---
id: general-chemistry/equilibrium-acids-and-bases/acid-strength-and-molecular-structure
title: "Acid strength and molecular structure"
summary: "How bond strength, electronegativity, charge and delocalisation of the conjugate base set the strength of binary acids and oxoacids."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/weak-acids-and-bases, general-chemistry/chemical-bonding/formal-charge-and-resonance]
tags: [acids-and-bases, acid-strength, binary-acids, oxoacids, electronegativity, resonance]
aliases: ["forza degli acidi e struttura molecolare", "idracidi e ossiacidi", "regole di Pauling per gli ossiacidi"]
references:
  - title: "Chemistry 2e, Relative Strengths of Acids and Bases"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68805/index.cnxml"
    license: "CC-BY-4.0"
    note: "Orders of strength of binary acids along groups and periods, effect of oxidation number and electronegativity on oxoacids, levelling by water."
  - title: "Chemistry 2e, Ionization Constants of Weak Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68866/index.cnxml"
    license: "CC-BY-4.0"
    note: "All acid constants at 25 °C used in the text and in the figure."
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Bond energies of the hydrogen halides and of the C-H, N-H, O-H and F-H bonds."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Gibbs energies of formation of the gaseous hydrogen halides and of the aqueous halide ions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Hydrofluoric acid is a weak acid and hydroiodic acid a strong one, although fluorine is far more electronegative than iodine. Nitric acid is strong and nitrous acid weak, although they differ by a single oxygen atom. An acid constant is measured, not guessed, but its order of magnitude can often be read from the structure of the molecule. This page explains how.

## The idea in words

An acid $\mathrm{HA}$ is strong when the products of its ionisation, the hydrated proton and the conjugate base $\mathrm{A^-}$, lie low in energy compared with $\mathrm{HA}$. Two questions therefore matter.

1. **How hard is it to break the bond to hydrogen?**
2. **How comfortably does $\mathrm{A^-}$ carry the electron pair left behind?** An anion is stabilised when the charge sits on an electronegative atom, when it is spread over a large volume, and when it is shared among several atoms.

The proton is the same for every acid, so comparisons depend on A alone. The safest habit is to draw the conjugate base and look at it.

## Precise statement

The strength is expressed by the constant of the ionisation in water,

$$
\mathrm{HA(aq)+H_2O(l)\rightleftharpoons H_3O^+(aq)+A^-(aq)},\qquad K_\mathrm a=\frac{[\mathrm{H_3O^+}][\mathrm{A^-}]}{[\mathrm{HA}]},
$$

with concentrations divided by $1\unit{mol/L}$, as on the page on [weak acids and bases](weak-acids-and-bases.md), and $\mathrm pK_\mathrm a=-\log_{10}K_\mathrm a$. It is linked to the standard Gibbs energy of the reaction by

$$
\Delta G^\circ=-RT\ln K_\mathrm a=2.303\,RT\,\mathrm pK_\mathrm a ,
$$

where $R$ is the gas constant and $T$ the temperature. At $25\unit{^\circ C}$ one unit of $\mathrm pK_\mathrm a$ corresponds to only $5.7\unit{kJ/mol}$. Bond energies are hundreds of $\mathrm{kJ/mol}$, so a small difference between large terms decides the strength. Structural arguments therefore give trends within a family, not exact constants.

## Binary acids down a group: the bond decides

Break the ionisation of a gaseous hydrogen halide into steps:

1. $\mathrm{HX(g)\rightarrow H(g)+X(g)}$, which costs the bond energy $D$;
2. $\mathrm{H(g)\rightarrow H^+(g)+e^-}$, which costs the ionisation energy of hydrogen, $1312\unit{kJ/mol}$, for every acid;
3. $\mathrm{X(g)+e^-\rightarrow X^-(g)}$, which gives back the electron affinity $A_\mathrm e$.

The sum is $\Delta E=D+1312\unit{kJ/mol}-A_\mathrm e$.

| Acid | $D$ | $A_\mathrm e$ | $\Delta E$ ($\mathrm{kJ/mol}$) |
|---|---|---|---|
| $\mathrm{HF}$ | 569 | 328 | 1553 |
| $\mathrm{HCl}$ | 432 | 349 | 1395 |
| $\mathrm{HBr}$ | 370 | 325 | 1357 |
| $\mathrm{HI}$ | 295 | 295 | 1312 |

![Left: energy needed to break the bond, energy of the electron gained, and their total for the four hydrogen halides, relative to hydrogen iodide; the bond term sets the trend. Right: measured acid exponents of oxoacids fall by about four to seven units when the central atom carries one oxygen without hydrogen; the dashed line is the rule eight minus five n, and with two such oxygens the acids are strong.](../../../figures/general-chemistry/equilibrium-acids-and-bases/acid-strength-trends.svg)

From $\mathrm{HF}$ to $\mathrm{HI}$ the bond energy falls by $274\unit{kJ/mol}$ and the electron affinity by only $33\unit{kJ/mol}$. The bond wins: larger atoms overlap poorly with the small $1s$ orbital of hydrogen, and the acid becomes stronger down the group.

Water modifies the numbers. Small ions are hydrated more strongly, which favours $\mathrm{F^-}$ and narrows the gap. Tabulated Gibbs energies of formation give, for $\mathrm{HX(g)\rightarrow H^+(aq)+X^-(aq)}$, the values $-3$, $-36$, $-49$ and $-53\unit{kJ/mol}$ from $\mathrm{HF}$ to $\mathrm{HI}$. The order survives. The last three acids are all strong, and in water they appear equally strong, because water levels them.

Group 16 behaves in the same way: the first $\mathrm pK_\mathrm a$ is $7.05$ for $\mathrm{H_2S}$, $3.89$ for $\mathrm{H_2Se}$ and $2.64$ for $\mathrm{H_2Te}$, and water itself is a far weaker acid than all three.

## Binary acids along a period: the anion decides

From left to right the acidity grows in the order $\mathrm{CH_4<NH_3<H_2O<HF}$. Bond strength cannot be the reason. The average energies of the bonds $\mathrm{C{-}H}$, $\mathrm{N{-}H}$, $\mathrm{O{-}H}$ and $\mathrm{F{-}H}$ are $415$, $390$, $464$ and $569\unit{kJ/mol}$: the strongest bond belongs to the strongest acid. What changes is the anion. The atoms have similar sizes, but their electronegativity rises from $2.55$ for carbon to $3.98$ for fluorine. The lone pair left behind is held far better by fluorine in $\mathrm{F^-}$ than by carbon in $\mathrm{CH_3^-}$.

The two rules do not contradict each other. Down a group, size and bond strength change most; along a period, electronegativity does.

## Oxoacids: the group around the O–H bond

In an oxoacid the acidic hydrogen is bound to oxygen, in a unit $\mathrm{E{-}O{-}H}$. As the bond broken is always $\mathrm{O{-}H}$, differences come mostly from the stability of the anion.

**Electronegativity of E.** The more strongly E attracts electrons, the more it draws charge away from the negative oxygen. Hypochlorous acid, $\mathrm{HOCl}$, has $\mathrm pK_\mathrm a=7.54$ and hypobromous acid, $\mathrm{HOBr}$, $8.55$; chlorine is the more electronegative.

**Number of oxygen atoms without hydrogen.** This effect is larger. Compare the conjugate bases by means of [resonance](../chemical-bonding/formal-charge-and-resonance.md):

- in $\mathrm{ClO^-}$ a single oxygen carries the charge;
- in $\mathrm{NO_2^-}$ two equivalent structures share it between two oxygens;
- in $\mathrm{NO_3^-}$ three equivalent structures share it among three, and the nitrogen, with oxidation number $+5$ instead of $+3$, attracts electrons more strongly.

The corresponding acids have $\mathrm pK_\mathrm a=7.54$, $3.34$ and a negative value (nitric acid is strong). In the acid itself the hydrogen fixes one structure as the main one, so the spreading of charge benefits the anion most. The rule "a higher oxidation number of E means a stronger acid" expresses the same fact, because each added oxygen raises the oxidation number by two.

Linus Pauling's rule of thumb puts this in numbers. Write the acid as $\mathrm{EO}_n\mathrm{(OH)}_m$, where $n$ counts the oxygens without hydrogen. Then, roughly,

$$
\mathrm pK_\mathrm a\approx8-5n .
$$

**Charge.** A second proton must leave an ion that is already negative, and is held back by it. For phosphoric acid the successive values are $2.12$, $7.21$ and $12.38$, for arsenic acid $2.26$, $6.77$ and $11.52$: again steps of about five units.

## Worked examples

**Three acids of phosphorus and sulfur.** Phosphoric acid, $\mathrm{H_3PO_4}$, is $\mathrm{PO(OH)_3}$ with $n=1$; the rule gives $3$ and the measured value is $2.12$. Sulfurous acid, $\mathrm{SO(OH)_2}$, also has $n=1$, and the measured value is $1.80$. Phosphorous acid is written $\mathrm{H_3PO_3}$, which suggests $\mathrm{P(OH)_3}$ with $n=0$ and $\mathrm pK_\mathrm a\approx8$. The measured $K_\mathrm a=5\times10^{-2}$ gives instead $1.3$. The constant reveals the structure: one hydrogen is bound to phosphorus, the molecule is $\mathrm{HPO(OH)_2}$ with $n=1$, and only two of its three hydrogens are acidic.

**What the difference means in a solution.** Take $0.10\unit{mol/L}$ solutions of nitrous acid ($K_\mathrm a=4.6\times10^{-4}$) and hypochlorous acid ($2.9\times10^{-8}$). Let $x$ be the concentration of $\mathrm{H_3O^+}$ in $\mathrm{mol/L}$. Solving $x^2/(0.10-x)=K_\mathrm a$ gives $x=6.6\times10^{-3}$ and $5.4\times10^{-5}$. The first acid is $6.6\%$ ionised with a pH of $2.18$, the second $0.054\%$ with a pH of $4.27$.

**From chlorine to bromine.** The ratio of the constants of $\mathrm{HOCl}$ and $\mathrm{HOBr}$ is $2.9\times10^{-8}/2.8\times10^{-9}\approx10$. In energy this is $RT\ln10.4=5.8\unit{kJ/mol}$, less than the uncertainty of many tabulated average bond energies. It would be hopeless to compute it from them, but the trend is predicted correctly.

## Check of the rule

The right panel of the figure compares the rule with measured constants. For the plotted acids with $n=0$ the values lie between $7.5$ and $9.3$ (hypoiodous acid, $\mathrm{HOI}$, is further off, at about $10.5$), for $n=1$ between $1.3$ (phosphorous acid, not plotted) and $3.3$, and acids with $n=2$, such as nitric and sulfuric acid, are strong. The rule is usually good to about one or two units, a factor of ten to a hundred in $K_\mathrm a$.

Carbonic acid seems to fail: with $n=1$ it should have $\mathrm pK_\mathrm a\approx3$, and the tabulated value is $6.37$. The reason is that the table counts all dissolved carbon dioxide as acid, while only a small part of it is present as $\mathrm{CO(OH)_2}$. The constant of sulfurous acid is of the same kind: it counts dissolved $\mathrm{SO_2}$, the main species, so its agreement with the rule is partly fortuitous.

## Common mistakes and limits

- **Applying electronegativity down a group.** It would make $\mathrm{HF}$ the strongest hydrogen halide. There the bond energy matters more.
- **Counting hydrogens.** The number of hydrogen atoms in the formula says nothing about strength, and not all of them need be acidic.
- **Confusing strong with concentrated.** Strength is a property of the molecule in a given solvent; concentration is how much of it is present.
- **Ranking strong acids by their pH in water.** Water turns them all almost completely into $\mathrm{H_3O^+}$. Differences appear only in less basic solvents.
- **Explaining everything by the "weakening of the O–H bond".** The equilibrium depends on both sides of the reaction, and in oxoacids the stability of the anion usually tells more.
- **Forgetting the solvent.** Gas-phase and aqueous orders can differ, because hydration energies are large. The trends given here refer to water.

## Connections

The page explains the constants used in [weak acids and bases](weak-acids-and-bases.md) and rests on [formal charge and resonance](../chemical-bonding/formal-charge-and-resonance.md). The same reasoning about the conjugate base, extended to carbon chains and rings, governs the *acidity of organic compounds*: carboxylic acids are much stronger than alcohols because the charge of the anion is shared by two oxygens. In inorganic chemistry it explains the behaviour of the *hydrogen halides* and of the *oxoacids of nitrogen, sulfur and phosphorus*.
