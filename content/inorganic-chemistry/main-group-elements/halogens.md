---
id: inorganic-chemistry/main-group-elements/halogens
title: "Halogens"
summary: "The group 17 elements as oxidising agents, halide ions and hydrogen halides, oxoacids and disproportionation in water."
prerequisites: [general-chemistry/chemical-reactions/redox-reactions, general-chemistry/equilibrium-acids-and-bases/acid-strength-and-molecular-structure]
tags: [main-group-elements, halogens, oxidising-agents, disproportionation, hydrogen-halides]
aliases: [alogeni, elementi del gruppo 17, settimo gruppo principale]
references:
  - title: "Chemistry 2e, Occurrence, Preparation, and Properties of Halogens"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68839/index.cnxml"
    license: "CC-BY-4.0"
    note: "Occurrence, preparation by oxidation of halides, disproportionation of chlorine in water, triiodide, interhalogens."
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "Potentials of the halogens and of the chlorine oxoacids and oxoanions in acid and in base."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of formation of the atoms, aqueous halide ions and hydrogen halides."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Table salt is eaten every day; the chlorine it contains, set free as an element, is a poisonous gas. The difference is one electron. A halogen atom has the outer configuration $ns^2np^5$, one electron short of a closed shell, and nearly everything these elements do serves to fill that gap. They take an electron and become halide ions, or they share one in a covalent bond.

Group 17 contains fluorine and chlorine (gases), bromine (a liquid), iodine (a solid) and the radioactive astatine. The molecules are all $\mathrm{X_2}$, and the change of state reflects growing dispersion forces between larger, more polarisable molecules. Because the elements are so reactive, nature offers them mostly as halides, in sea water and salt deposits, or in minerals such as $\mathrm{CaF_2}$.

## The halogens as oxidising agents

The basic reaction is a [reduction](../../general-chemistry/chemical-reactions/redox-reactions.md),

$$
\mathrm{X_2 + 2\,e^- \rightarrow 2\,X^-(aq)}
$$

and its standard potential $E^\circ$ measures how strongly the element pulls. The potential is a voltage against the hydrogen electrode; a halogen with the higher value oxidises, under standard conditions, the halide of one with the lower value. A difference $\Delta E$ corresponds to $\Delta G^\circ = -zF\Delta E$, with $z$ the number of electrons and $F = 96\,485\unit{C/mol}$.

| | F | Cl | Br | I |
|---|---|---|---|---|
| $E^\circ(\mathrm{X_2/X^-})$ in V | 2.87 | 1.36 | 1.09 | 0.54 |
| Electron affinity ($\mathrm{kJ/mol}$) | 328 | 349 | 325 | 295 |
| $\Delta H^\circ_\mathrm f$ of $\mathrm{X(g)}$ ($\mathrm{kJ/mol}$) | 79 | 121 | 112 | 107 |
| Bond enthalpy of $\mathrm{HX}$ ($\mathrm{kJ/mol}$) | 571 | 432 | 366 | 298 |

Chlorine water added to a colourless bromide solution turns it orange, since bromine is set free:

$$
\mathrm{Cl_2 + 2\,Br^- \rightarrow 2\,Cl^- + Br_2},\qquad \Delta E = 1.358 - 1.087 = 0.271\unit{V}
$$

so $\Delta G^\circ = -2\times96\,485\times0.271 = -52\unit{kJ/mol}$, and $K = e^{-\Delta G^\circ/RT} \approx 1.4\times10^9$ at $25\unit{^\circ C}$. This is how bromine is obtained from brines. In the same way bromine displaces iodine; iodine displaces neither.

## Why fluorine is the strongest

The electron affinity cannot be the reason, because it is chlorine, not fluorine, that has the largest one. The whole path must be followed:

1. **Make the atom:** $\tfrac12\mathrm{X_2} \rightarrow \mathrm{X(g)}$. The cost is low for fluorine, whose bond is weak. For bromine and iodine it includes evaporating the element.
2. **Add the electron:** $\mathrm{X(g) + e^- \rightarrow X^-(g)}$. The gain is the electron affinity.
3. **Hydrate the ion:** $\mathrm{X^-(g) \rightarrow X^-(aq)}$. The gain grows as the ion gets smaller.

Hydration enthalpies of single ions depend on a convention, but *differences* between ions of equal charge do not. The left panel of the figure therefore takes iodine as the reference. For fluorine the three contributions are $-27$, $-33$ and $-217\unit{kJ/mol}$, in total $-277$. The first two help, but it is the strong attraction between water and the small fluoride ion that makes fluorine exceptional. In solids the large lattice energies of fluorides play the same part.

![Left: enthalpy of forming the aqueous halide ion, relative to iodine, split into three steps. For fluorine the hydration of the small ion, minus 217 kJ/mol, dominates the total of minus 277; for chlorine the total is minus 112, for bromine minus 66. Right: computed equilibrium pressure of chlorine over a bleach solution. It is negligible in base and reaches 1 bar near pH 2.3.](../../../figures/inorganic-chemistry/main-group-elements/halogen-reduction-energies-and-chlorine-release.svg)

Fluorine is strong enough to oxidise water, whose couple $\mathrm{O_2/H_2O}$ lies at $+1.23\unit{V}$ in acid:

$$
\mathrm{2\,F_2 + 2\,H_2O \rightarrow 4\,HF + O_2}
$$

(other products form too). No fluorine can therefore be obtained by electrolysis of an aqueous solution; a molten fluoride is used. Chlorine, at $+1.36\unit{V}$, could also oxidise water, but the reaction is so slow that chlorine water keeps for a while in the dark.

## Halides and hydrogen halides

With metals of low oxidation number the halogens form ionic halides, with nonmetals and with metals in high oxidation states covalent molecules. Fluorine, small and strongly oxidising, brings out the highest states: sulfur gives $\mathrm{SF_6}$ with fluorine, while with chlorine the usual products are $\mathrm{SCl_2}$ and similar chlorides. Halogens also combine with each other, in **interhalogens** such as $\mathrm{ICl}$ and $\mathrm{IF_7}$, and iodine dissolves in iodide solutions as the brown ion $\mathrm{I_3^-}$.

The hydrogen halides are gases or, for $\mathrm{HF}$, a very volatile liquid, kept together by hydrogen bonds. Two properties change in opposite ways down the group, for the same reason, the weakening of the H–X bond.

- **Stability falls.** $\Delta H^\circ_\mathrm f$ is $-273$, $-92$, $-36$ and $+26\unit{kJ/mol}$ from $\mathrm{HF}$ to $\mathrm{HI}$. When heated, hydrogen iodide splits partly into its elements.
- **Acidity rises.** $\mathrm{HF}$ is a weak acid in water ($K_\mathrm a = 6.4\times10^{-4}$), the other three are strong, as explained in [acid strength and molecular structure](../../general-chemistry/equilibrium-acids-and-bases/acid-strength-and-molecular-structure.md). Weak does not mean harmless: hydrofluoric acid attacks glass and is very dangerous to living tissue.

The reducing power of the halide ions also rises, from fluoride, which no common chemical oxidises, to iodide, which slowly turns brown in acidic solution exposed to air.

## Disproportionation: chlorine in water

In water chlorine reacts with itself. One atom goes down to $-1$, the other up to $+1$:

$$
\mathrm{Cl_2(g) + H_2O(l) \rightleftharpoons HClO(aq) + H^+(aq) + Cl^-(aq)}
$$

Such a reaction, in which one species is both oxidised and reduced, is a **disproportionation**. Its constant follows from two potentials, $+1.611\unit{V}$ for $\mathrm{HClO}$ to $\tfrac12\mathrm{Cl_2}$ and $+1.358\unit{V}$ for $\tfrac12\mathrm{Cl_2}$ to $\mathrm{Cl^-}$. One electron passes, so

$$
\Delta G^\circ = -F(1.358 - 1.611) = +24.4\unit{kJ/mol},\qquad K = \frac{[\mathrm{HClO}][\mathrm{H^+}][\mathrm{Cl^-}]}{p(\mathrm{Cl_2})/p^\circ} = 5.3\times10^{-5}
$$

Here $[\mathrm X]$ is the concentration divided by $1\unit{mol/L}$, and $p^\circ = 1\unit{bar}$. In acid the reaction is unfavourable and chlorine survives. The products include $\mathrm{H^+}$, and a base removes it, together with the proton of $\mathrm{HClO}$ ($K_\mathrm a = 2.9\times10^{-8}$). In base the reaction becomes

$$
\mathrm{Cl_2 + 2\,OH^- \rightarrow ClO^- + Cl^- + H_2O}
$$

with constant $K' = KK_\mathrm a/K_\mathrm w^2 = 5.3\times10^{-5}\times2.9\times10^{-8}/10^{-28} \approx 1.5\times10^{16}$. A change of pH has moved an equilibrium by twenty powers of ten. As a check, the potentials tabulated for basic solution lead to $7\times10^{15}$, the same within a factor of about two, which is only $0.02\unit{V}$.

The alkaline solution is household **bleach**. Hypochlorous acid, $\mathrm{HClO}$, the main form below pH $7.5$, is a faster disinfectant than hypochlorite.

## Worked example: why bleach must never meet an acid

Take a solution with $0.10\unit{mol/L}$ of chlorine(I), as $\mathrm{HClO}$ and $\mathrm{ClO^-}$ together, and $0.10\unit{mol/L}$ of chloride. At pH $13$ the fraction present as acid is $10^{-13}/(10^{-13}+2.9\times10^{-8}) = 3.4\times10^{-6}$, so $[\mathrm{HClO}] = 3.4\times10^{-7}$ and

$$
\frac{p(\mathrm{Cl_2})}{p^\circ} = \frac{(3.4\times10^{-7})(10^{-13})(0.10)}{5.3\times10^{-5}} = 6\times10^{-17}
$$

At pH $3$ almost all is $\mathrm{HClO}$:

$$
\frac{p(\mathrm{Cl_2})}{p^\circ} = \frac{(0.10)(10^{-3})(0.10)}{5.3\times10^{-5}} = 0.19
$$

The equilibrium pressure is that of a dangerous gas released in quantity. The right panel of the figure shows the whole curve. Its slope changes at pH $7.5$: above it, raising the pH removes both $\mathrm{H^+}$ and $\mathrm{HClO}$, below it only $\mathrm{H^+}$. For this reason cleaning products with hypochlorite must not be mixed with acidic ones.

## Oxoacids of chlorine

Chlorine forms four oxoacids, with one to four oxygen atoms.

| Acid | Oxidation number | Anion | Strength in water |
|---|---|---|---|
| hypochlorous, $\mathrm{HClO}$ | $+1$ | hypochlorite, $\mathrm{ClO^-}$ | $K_\mathrm a = 2.9\times10^{-8}$ |
| chlorous, $\mathrm{HClO_2}$ | $+3$ | chlorite, $\mathrm{ClO_2^-}$ | weak, about $10^{-2}$ |
| chloric, $\mathrm{HClO_3}$ | $+5$ | chlorate, $\mathrm{ClO_3^-}$ | strong |
| perchloric, $\mathrm{HClO_4}$ | $+7$ | perchlorate, $\mathrm{ClO_4^-}$ | very strong |

Acidity grows with the number of oxygen atoms, which share the charge of the anion. One might expect the oxidising power to grow with the oxidation number. It does not. In base the two-electron step $\mathrm{ClO^-/Cl^-}$ has $+0.89\unit{V}$ and $\mathrm{ClO_4^-/ClO_3^-}$ only $+0.36\unit{V}$; and perchlorate in cold dilute solution hardly reacts at all, because chlorine is shielded by four oxygen atoms. Hypochlorite is the one that acts at once.

Hypochlorite can also disproportionate further, $\mathrm{3\,ClO^- \rightarrow ClO_3^- + 2\,Cl^-}$. The potentials give $\Delta E = 0.89 - 0.495 = 0.395\unit{V}$ with four electrons, hence $\Delta G^\circ = -152\unit{kJ/mol}$. Bleach is thus unstable, and survives at room temperature because the reaction is slow. Hypobromite reacts faster and hypoiodite faster still, so that iodine in a base soon gives iodate.

## Common mistakes and limits

- **"Fluorine has the largest electron affinity."** Chlorine has. The hydration or lattice energy of fluoride decides.
- **Placing chlorine at $-1$ in every compound.** Bound to oxygen it is positive. Fluorine is the element that has no positive state in its compounds.
- **Confusing halogen and halide.** Bromine oxidises; bromide reduces.
- **Trusting $K$ in concentrated solutions.** The calculations use concentrations in place of activities, and are good to an order of magnitude.

## Connections

The page builds on [redox reactions](../../general-chemistry/chemical-reactions/redox-reactions.md) and [acid strength](../../general-chemistry/equilibrium-acids-and-bases/acid-strength-and-molecular-structure.md). The *chlor-alkali process* makes chlorine from brine and must keep it apart from the hydroxide for the reason computed here. *Latimer, Frost and Pourbaix diagrams* organise potentials like those of chlorine, and halogens attached to carbon open the chemistry of *nucleophilic substitution*. The *noble gases*, one column to the right, react with the strongest member, fluorine.
