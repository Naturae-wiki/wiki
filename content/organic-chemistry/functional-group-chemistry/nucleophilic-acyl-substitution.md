---
id: organic-chemistry/functional-group-chemistry/nucleophilic-acyl-substitution
title: "Nucleophilic acyl substitution"
summary: "Interconversion of acyl chlorides, anhydrides, esters and amides, their order of reactivity, and ester formation and hydrolysis."
prerequisites: [organic-chemistry/functional-group-chemistry/carboxylic-acids]
tags: [organic-chemistry, acyl-substitution, esters, amides, tetrahedral-intermediate, hydrolysis]
aliases: ["Sostituzione nucleofila acilica", "Esterificazione di Fischer", "Saponificazione"]
references:
  - title: "Chemistry 2e, Aldehydes, Ketones, Carboxylic Acids, and Esters"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68848/index.cnxml"
    license: "CC-BY-4.0"
    note: "Structure of acids and esters, ester formation from an acid and an alcohol. The mechanisms and the order of reactivity are not in this source."
  - title: "Chemistry 2e, Equilibrium Calculations"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68801/index.cnxml"
    license: "CC-BY-4.0"
    note: "Equilibrium constant 4 for ethanoic acid, ethanol, ethyl ethanoate and water in dioxane."
  - title: "Chemistry 2e, Amines and Amides"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68849/index.cnxml"
    license: "CC-BY-4.0"
    note: "Structure of amides, their formation with loss of water, and the peptide bond."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An aldehyde and an ester both have a $\mathrm{C{=}O}$ group, and a nucleophile attacks both at the same place. What happens next is different. The aldehyde keeps the nucleophile, while the ester expels one of its own groups and recovers the $\mathrm{C{=}O}$ bond. The overall result is a substitution at the carbonyl carbon:

$$
\mathrm{RCO{-}Z + Nu^- \rightarrow RCO{-}Nu + Z^-}
$$

The unit $\mathrm{RCO}$ is the **acyl group**, and the compounds $\mathrm{RCOZ}$ are the derivatives of the [carboxylic acids](carboxylic-acids.md): acyl chlorides ($\mathrm{Z=Cl}$), anhydrides ($\mathrm{Z=OCOR}$), esters ($\mathrm{Z=OR'}$) and amides ($\mathrm{Z=NH_2}$, $\mathrm{NHR'}$ or $\mathrm{NR'_2}$). All give the parent acid, or its anion, when they react with water.

## Addition, then elimination

The reaction is not a direct displacement like SN2. It normally takes two steps.

1. **Addition.** The nucleophile gives its pair to the carbonyl carbon, and the π pair moves to oxygen. The flat $sp^2$ carbon becomes tetrahedral. This *tetrahedral intermediate* carries O⁻, R, Nu and Z.
2. **Elimination.** A lone pair on O⁻ forms the π bond again, and Z leaves with the pair of the C–Z bond.

![Two steps of acyl substitution. First, the pair of the nucleophile goes to the carbonyl carbon while the pi pair moves to oxygen, giving a tetrahedral intermediate with a negative oxygen. Second, an oxygen lone pair forms the double bond again and the group Z leaves with its bonding pair. The intermediate can also go back by expelling the nucleophile. Below, the derivatives in order of falling reactivity: acyl chloride, anhydride, ester, amide.](../../../figures/organic-chemistry/functional-group-chemistry/acyl-substitution-mechanism-and-reactivity.svg)

The intermediate has a choice: it can expel Z and go on, or expel Nu and return. As a rule the better leaving group goes. This is why an aldehyde does not usually follow this route: its Z would be $\mathrm{H^-}$, an extremely poor leaving group.

A steady-state treatment shows both steps at work. Let $T$ be the intermediate, $k_1$ and $k_{-1}$ the constants of attack and return, $k_2$ that of the loss of Z. Setting the rate of formation of $T$ equal to its rate of loss,

$$
k_1[\mathrm{RCOZ}][\mathrm{Nu^-}] = (k_{-1}+k_2)[T],
$$

$$
v = k_2[T] = \frac{k_1k_2}{k_{-1}+k_2}[\mathrm{RCOZ}][\mathrm{Nu^-}].
$$

The law is second order whichever step is slow, so the order alone does not prove the mechanism. If $k_2\gg k_{-1}$, the observed constant is $k_1$ and the attack decides. If $k_2\ll k_{-1}$, it is $k_1k_2/k_{-1}$ and the leaving group matters directly. With $k_1$ in $\mathrm{L\,mol^{-1}\,s^{-1}}$ and the others in $\mathrm{s^{-1}}$, $v$ is in $\mathrm{mol\,L^{-1}\,s^{-1}}$, as it must be.

## The order of reactivity

$$
\text{acyl chloride} > \text{anhydride} > \text{ester} > \text{amide}
$$

Two properties of Z push in the same direction.

**Donation into the carbonyl group.** A lone pair on Z can be shared with $\mathrm{C{=}O}$:

$$
\mathrm{R{-}CO{-}Z \;\longleftrightarrow\; R{-}C(O^-){=}Z^+}
$$

This stabilises the starting compound and makes its carbon less electrophilic, and the stabilisation is lost when the nucleophile adds. Nitrogen, less electronegative than oxygen, donates best. Chlorine donates little, because its $3p$ orbital overlaps poorly with the $2p$ orbital of carbon, and it withdraws electrons through the σ bond. In an anhydride one oxygen is shared by two acyl groups, so each receives less than in an ester.

**Ability to leave.** The weaker the base $\mathrm Z^-$, the better it leaves. The acids HZ, in water, have $\mathrm pK_\mathrm a$ values of about $-7$ for HCl, $5$ for a carboxylic acid, $16$ for an alcohol and $35$ or more for ammonia (the first and the last are rough estimates).

A practical rule follows. A derivative is readily converted into those to its right in the series, and not directly into those to its left. An acyl chloride gives anhydrides, esters and amides; an ester gives an amide with an amine; an amide does not give an ester simply by adding an alcohol. To move back up, one passes through the acid and uses a reagent, such as thionyl chloride, whose by-products make the change favourable.

When ammonia or an amine reacts with an acyl chloride, HCl is formed and protonates the amine. A second equivalent of amine, or another base, is therefore needed.

## Esterification: an equilibrium

A carboxylic acid and an alcohol react slowly on their own. A strong acid catalyses the reaction, called **Fischer esterification**. The steps are all reversible:

1. the carbonyl oxygen is protonated, and the carbon becomes more electrophilic;
2. the alcohol adds, and loses a proton: the neutral tetrahedral intermediate has two OH groups and one OR';
3. one OH is protonated and leaves as water;
4. the remaining cation loses a proton to give the ester and regenerate the acid catalyst.

In the usual case the oxygen of the alcohol stays in the ester, and the water contains an oxygen of the acid. Labelling the alcohol with $\mathrm{^{18}O}$ would put the label in the ester.

**Worked example.** For

$$
\mathrm{CH_3COOH + C_2H_5OH \rightleftharpoons CH_3COOC_2H_5 + H_2O}
$$

in dioxane $K = 4.0$. Two concentrations stand above and two below, so $K$ can be written with amounts. Start with $1\unit{mol}$ of acid and $r$ moles of ethanol; $x$ moles of ester form:

$$
\frac{x^2}{(1-x)(r-x)} = 4 \quad\Rightarrow\quad 3x^2-4(1+r)x+4r=0 .
$$

The root between 0 and 1 is $x=0.903$ for $r=3$ and $x=0.974$ for $r=10$. *Check* for $r=3$: $0.903^2/(0.097\times2.097) = 4.0$. Excess alcohol raises the yield, and so does removing water. The Gibbs energy is small, $-RT\ln 4 = -3.4\unit{kJ/mol}$ at $298\unit{K}$, as expected when bonds of the same kinds are broken and formed. Acid changes the time needed, not $K$.

## Hydrolysis in acid and in base

**In acid**, hydrolysis is the reverse of the scheme above, step by step. An excess of water pushes it towards the acid and the alcohol, but it remains an equilibrium.

**In base**, hydroxide attacks the ester, and the intermediate expels alkoxide. The acid formed is at once deprotonated:

$$
\mathrm{RCOOR' + OH^- \rightarrow RCOO^- + R'OH}
$$

This is **saponification**, named after the making of soap from fats, which are esters. The last proton transfer is what drives it to completion. With $\mathrm pK_\mathrm a\approx 4.7$ for the acid and $16$ for the alcohol, it has a constant of about $10^{11}$, or $-65\unit{kJ/mol}$. The carboxylate, with a full negative charge, no longer attracts nucleophiles. Hydroxide is consumed, so it is a reagent here and not a catalyst.

**Transesterification** exchanges OR' for another alkoxy group, with acid or alkoxide as catalyst. The two sides are alike and $K$ is near one, so an excess of the new alcohol decides.

**Amides** resist longer. Their C–N bond has partial double-bond character, the group around it is flat, and $\mathrm{NH_2^-}$ is a very poor leaving group. Hydrolysis needs strong acid or base and prolonged heating. In acid the ammonia is captured as $\mathrm{NH_4^+}$, in base the acid as carboxylate, so in both cases the last step helps. The slowness is essential to life, because proteins are chains of amide bonds: they last in water, and enzymes cut them when required.

## Common mistakes and limits

- **Drawing an SN2 attack on the acyl carbon.** Pass through the tetrahedral intermediate.
- **Protonated and strongly basic species in one mechanism.** In acid no free $\mathrm{HO^-}$ or $\mathrm{RO^-}$ should appear, and in base no $\mathrm{ROH_2^+}$.
- **Mixing an amine with a carboxylic acid and expecting an amide at once.** Proton transfer comes first and gives a salt. Strong heating or an activating reagent is needed.
- **Reading reactivity as thermodynamics only.** The order describes mainly rates. The position of equilibrium is a separate question, although here both usually point the same way.
- **Exceptions to the mechanism.** Esters of tertiary alcohols can react in acid by breaking the alkyl–oxygen bond, through a carbocation. Some very reactive acyl chlorides ionise first, and for very good leaving groups the two steps can merge.

## Connections

The first step is that of the [addition to aldehydes and ketones](carbonyl-group-and-nucleophilic-addition.md); the leaving group makes the difference. The derivatives come from the [carboxylic acids](carboxylic-acids.md). The same steps, with an enolate as the nucleophile, give the *Claisen condensation*; with bifunctional molecules they build polyesters and polyamides in *step-growth polymerisation*; and they underlie many *protecting groups*.
