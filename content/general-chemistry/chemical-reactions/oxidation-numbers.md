---
id: general-chemistry/chemical-reactions/oxidation-numbers
title: "Oxidation numbers"
summary: "A bookkeeping of electrons that assigns bonding electrons to the more electronegative atom, with its rules, its use in recognising redox reactions and its limits."
prerequisites: [general-chemistry/atoms-and-amounts/electronegativity, general-chemistry/atoms-and-amounts/chemical-formulas-and-nomenclature]
tags: [general-chemistry, oxidation-number, oxidation-state, redox, electronegativity]
aliases: [numero di ossidazione, stato di ossidazione]
references:
  - title: "Oxidation state"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Oxidation_state"
    license: "CC-BY-SA-4.0"
    note: "IUPAC definition by ionic approximation of heteronuclear bonds, equal sharing between atoms of one element, magnetite average +8/3, range −5 to +9, not a real charge."
  - title: "Chemistry 2e, Classifying Chemical Reactions"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68710/index.cnxml"
    license: "CC-BY-4.0"
    note: "Working rules with the usual values of H, O and halogens and their exceptions; redox reactions as changes of oxidation number."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
When sodium burns in chlorine, electrons plainly change hands: neutral atoms become $\mathrm{Na^+}$ and $\mathrm{Cl^-}$. When hydrogen burns in oxygen the product is water, a molecule with shared electrons and no ions in it. Yet the two reactions have much in common, and we would like one language for both. Oxidation numbers provide it by a deliberate simplification: they treat every bond between different elements as if it were completely ionic.

The **oxidation number** (or oxidation state) of an atom is the charge it would have if, in each bond to a different element, the more [electronegative](../atoms-and-amounts/electronegativity.md) atom kept all the bonding electrons. It is a count kept by an agreed rule, like the entries in an accountant's book. It is not a measured charge. What makes it useful is that the count is conserved, so its changes show where electrons have gone during a reaction.

## The definition as an electron count

Let an atom A contribute $V_\mathrm{A}$ valence electrons when neutral, and let $N_\mathrm{A}$ be the number of valence electrons assigned to it in the compound. Then

$$
\mathrm{ON(A)} = V_\mathrm{A} - N_\mathrm{A}
$$

which is a pure number, written with the sign first ($+3$, $-2$) to distinguish it from the charge of an ion ($3+$, $2-$). In names it appears as a Roman numeral: iron(III) oxide. The assignment follows three rules:

- both electrons of a pair shared by *different* elements go to the more electronegative one;
- a pair shared by two atoms of the *same* element is split, one electron each;
- electrons that are not shared (lone pairs) stay with their atom.

Take water. Oxygen ($\chi = 3.44$ on the Pauling scale) is more electronegative than hydrogen ($\chi = 2.20$), so it receives both pairs of the two O–H bonds and keeps its two lone pairs: $N_\mathrm{O} = 8$, $V_\mathrm{O} = 6$, and $\mathrm{ON(O)} = -2$. Each hydrogen is left with nothing: $\mathrm{ON(H)} = 1 - 0 = +1$.

**Why the sum equals the charge.** Add the definition over all atoms of a species:

$$
\sum_\mathrm{A}\mathrm{ON(A)} = \sum_\mathrm{A} V_\mathrm{A} - \sum_\mathrm{A} N_\mathrm{A}
$$

The first sum is the number of valence electrons of the separate neutral atoms. The second is the number of valence electrons actually present, because each one has been assigned to exactly one atom. The difference is the number of electrons missing, which is the charge $q$ of the species in units of $e$. So the oxidation numbers add up to $q$, and to zero in a neutral molecule, whatever the bonding. This sum rule does not depend on electronegativities at all.

## Working rules

Counting electrons needs a structure. For most formulas a short list of rules, applied in this order of priority, gives the same answer:

1. In an element in its free form ($\mathrm{Na}$, $\mathrm{O_2}$, $\mathrm{S_8}$) the oxidation number is $0$, since all bonds are between equal atoms.
2. In a monatomic ion it equals the charge.
3. Fluorine in compounds is $-1$: it has the highest electronegativity and lacks one electron to fill its shell.
4. Metals of group 1 are $+1$ and those of group 2 are $+2$ in nearly all their compounds; aluminium is usually $+3$.
5. Hydrogen is $+1$ when bonded to nonmetals and $-1$ in metal hydrides such as $\mathrm{NaH}$.
6. Oxygen is usually $-2$. It is $-1$ in peroxides, where an O–O bond is split evenly, and $+2$ in $\mathrm{OF_2}$, where fluorine takes the electrons.
7. Chlorine, bromine and iodine are $-1$ unless bonded to oxygen or to a more electronegative halogen.
8. The sum over the species equals its charge. This rule gives the remaining element.

When two rules clash, the earlier one wins. In hydrogen peroxide, $\mathrm{H_2O_2}$, hydrogen is $+1$ by rule 5, so the sum rule gives oxygen $-1$, overriding the usual $-2$.

## Worked examples

**Dichromate ion**, $\mathrm{Cr_2O_7^{2-}}$. With oxygen at $-2$ and $x$ for chromium,

$$
2x + 7(-2) = -2 \quad\Rightarrow\quad x = +6
$$

For chromate, $\mathrm{CrO_4^{2-}}$, $x + 4(-2) = -2$ gives $+6$ again. Turning yellow chromate into orange dichromate with acid is therefore not a redox reaction, in spite of the change of colour:

$$
\mathrm{2\,CrO_4^{2-} + 2\,H^+ \rightarrow Cr_2O_7^{2-} + H_2O}
$$

**Ethanol and ethanoic acid (acetic acid).** The rules applied to $\mathrm{C_2H_6O}$ give $2x + 6 - 2 = 0$, so $x = -2$. That is only the *average* over two carbon atoms with different neighbours. The electron count treats them one by one, as in the figure.

![Bonding electrons of ethanol and ethanoic acid assigned to the more electronegative atom of each bond; the pair between the two carbon atoms is split. Four valence electrons of neutral carbon minus the electrons assigned to it give the oxidation number. The methyl carbon stays at −3, while the carbon that carries oxygen rises from −1 to +3.](../../../figures/general-chemistry/chemical-reactions/oxidation-numbers-ethanol-ethanoic-acid.svg)

In ethanol the $\mathrm{CH_3}$ carbon takes three pairs from its C–H bonds and one electron of the C–C bond, $N = 7$, so it is at $4 - 7 = -3$. The other carbon takes two pairs from hydrogen, one electron from the C–C bond and nothing from the C–O bond, $N = 5$, so it is at $-1$. The average of $-3$ and $-1$ is $-2$, as the rules said. In ethanoic acid the first carbon is unchanged at $-3$ and the second has only its C–C electron, $N = 1$, hence $+3$. Converting ethanol to ethanoic acid thus raises one carbon atom by $4$ units: the molecule has given up four electrons, and the count shows which atom to blame.

## Recognising redox reactions

A reaction in which oxidation numbers change is an **oxidation-reduction** (redox) reaction. An atom whose number rises is **oxidised**; one whose number falls is **reduced**. Consider the reaction that makes iron from its ore:

$$
\mathrm{Fe_2O_3 + 3\,CO \rightarrow 2\,Fe + 3\,CO_2}
$$

Iron goes from $+3$ to $0$, a total change of $2\times(-3) = -6$. Carbon goes from $+2$ to $+4$, a total of $3\times(+2) = +6$. Oxygen stays at $-2$. The two changes cancel, and this is a check that works for any correctly balanced equation: atoms and charge are conserved, so the sum of all oxidation numbers is the same on both sides, and what some atoms gain others must lose.

One element can move both ways. In

$$
\mathrm{2\,H_2O_2 \rightarrow 2\,H_2O + O_2}
$$

two oxygen atoms go from $-1$ to $-2$ and two from $-1$ to $0$. Such a reaction is a **disproportionation**. By contrast, precipitations and proton transfers between simple species leave the numbers alone.

## What an oxidation number is not

The real charge on a bonded atom is usually much smaller than its oxidation number. In dichromate no chromium atom carries six positive elementary charges: the Cr–O bonds are strongly covalent and the oxygen atoms share their electrons back. Even the order may mislead, since an oxidation number changes in whole steps while real electron density moves little by little. Known values run from $-5$ to $+9$, well beyond the charges that bonded atoms usually carry.

The scheme has other limits:

- **Small differences of electronegativity.** Carbon ($2.55$) and hydrogen ($2.20$) are close, yet the whole pair goes to carbon. For pairs of elements nearer still, such as phosphorus ($2.19$) and hydrogen, the choice is little more than convention.
- **Averages.** Magnetite, $\mathrm{Fe_3O_4}$, gives $+\tfrac{8}{3}$ for iron. No iron atom has a fractional electron count by that rule: the solid contains iron(II) and iron(III) in the ratio $1:2$, and the mean is $(2+3+3)/3$. In the superoxide ion $\mathrm{O_2^-}$, on the other hand, the two atoms are equivalent and $-\tfrac12$ each is a fair description.
- **Bonds between metals and some ligands.** Where the bonding electrons are shared almost evenly, or the ligand itself can accept electrons, different reasonable assignments exist, and experiments are needed to choose the most useful one.

## Common mistakes

- **Forgetting the subscript.** In $\mathrm{Cr_2O_7^{2-}}$ the sum involves $2x$, not $x$. The value quoted is per atom.
- **Setting the sum of an ion to zero.** It equals the charge of the ion.
- **Using $-2$ for every oxygen.** Look for O–O and O–F bonds first; a strange result, such as sodium at $+2$ in $\mathrm{Na_2O_2}$, is the warning sign.
- **Confusing it with formal charge.** *Formal charge* divides every bonding pair equally, whatever the elements. In water it gives $0$ for all atoms. The two counts are opposite idealisations, one fully covalent and one fully ionic, and the true charge distribution usually lies between.

## Connections

The rule for assigning electrons rests on [electronegativity](../atoms-and-amounts/electronegativity.md), and Roman numerals in names come from [chemical formulas and nomenclature](../atoms-and-amounts/chemical-formulas-and-nomenclature.md). The next step is *oxidation-reduction reactions*, where the change of oxidation number tells how many electrons to write in each half-reaction. Later, oxidation numbers organise the chemistry of the *transition metals*, which show several values each, and of the main groups, and they let one follow the *oxidations and reductions of organic molecules* carbon by carbon, as in the ethanol example.
