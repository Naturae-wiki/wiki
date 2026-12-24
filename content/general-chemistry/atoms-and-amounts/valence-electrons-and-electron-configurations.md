---
id: general-chemistry/atoms-and-amounts/valence-electrons-and-electron-configurations
title: "Valence electrons and electron configurations"
summary: "How to write the ground-state configuration of atoms and ions, tell core from valence electrons, and read both from the position in the periodic table."
prerequisites: [general-chemistry/atoms-and-amounts/atoms-elements-and-isotopes]
tags: [general-chemistry, electron-configuration, valence-electrons, periodic-table, aufbau-principle]
aliases: ["Configurazione elettronica", "Elettroni di valenza"]
references:
  - title: "Chemistry 2e, Electronic Structure of Atoms (Electron Configurations)"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68734/index.cnxml"
    license: "CC-BY-4.0"
    note: "Filling order, Hund's rule, core and valence electrons, the exceptions Cr, Cu and Nb, and the loss of ns before (n-1)d electrons in cations."
  - title: "Chemistry 2e, Development of Quantum Theory"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68733/index.cnxml"
    license: "CC-BY-4.0"
    note: "Allowed values of the quantum numbers, number of orbitals in each subshell, Pauli exclusion principle."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Lithium, sodium and potassium have 3, 11 and 19 electrons, yet they behave alike: each is a soft metal that easily gives up one electron. Neon has just one electron fewer than sodium and forms almost no bonds at all. The total number of electrons is therefore a poor guide to chemistry. What matters is how they are arranged: most sit deep inside the atom, held tightly by the nucleus, and only a few in the outer region meet other atoms.

An **electron configuration** is a compact record of this arrangement. It lets us separate the inner **core electrons** from the outer **valence electrons**, the ones that are lost, gained or shared when bonds form. The configuration need not be memorised element by element, because the shape of the periodic table already contains it.

## Shells, subshells and orbitals

An electron in an atom does not follow a planetary path. Quantum mechanics describes it by an **orbital**, a region-filling state with a definite shape and size. Orbitals are labelled by whole numbers:

- the **principal quantum number** $n = 1, 2, 3, \dots$ names the **shell**; a larger $n$ means an orbital that extends further out;
- the **angular momentum quantum number** $l = 0, 1, \dots, n-1$ names the **subshell** within the shell and sets the shape. The values $l = 0, 1, 2, 3$ are written s, p, d, f;
- a subshell contains $2l + 1$ orbitals, which differ in their orientation.

Electrons also have a **spin**, which can take two orientations, drawn as up and down arrows. The *Pauli exclusion principle* says that no two electrons in an atom may share all their quantum numbers, so an orbital holds at most two electrons, with opposite spins. A subshell therefore holds at most

$$
N_l = 2(2l+1)
$$

electrons: 2 for s, 6 for p, 10 for d, 14 for f. Adding the subshells of a shell gives its full capacity,

$$
N_n = \sum_{l=0}^{n-1} 2(2l+1) = 2\left[2\cdot\frac{n(n-1)}{2} + n\right] = 2n^2 ,
$$

that is 2, 8, 18, 32 for $n = 1$ to $4$.

In a configuration, each occupied subshell is written as $n$, then its letter, with the number of electrons as a superscript. Oxygen is $\mathrm{1s^2\,2s^2\,2p^4}$: two electrons in 1s, two in 2s, four in 2p. The superscripts must add up to the number of electrons, here 8.

## The order of filling

The **ground state** is the arrangement of lowest energy. To build it, imagine adding protons and electrons one at a time, each electron going to the available subshell that gives the lowest total energy (the *Aufbau principle*).

In a hydrogen atom the energy depends, to a very good approximation, on $n$ alone. With several electrons this changes, because electrons repel each other and the inner ones hide part of the nuclear charge from the outer ones. This hiding is called **shielding**. Within a shell, an s electron spends more time close to the nucleus than a p electron, and a p electron more than a d electron. The s electron *penetrates* the inner cloud, feels more of the nuclear charge, and lies lower in energy. So within one shell the order is s, p, d, f.

For large $n$ the effect of $l$ can outweigh that of $n$: in potassium the 4s subshell, which penetrates well, is occupied while 3d is still empty. A simple rule reproduces the resulting order. Subshells fill in order of increasing $n + l$, and for equal $n + l$ the lower $n$ comes first:

$$
\mathrm{1s,\ 2s,\ 2p,\ 3s,\ 3p,\ 4s,\ 3d,\ 4p,\ 5s,\ 4d,\ 5p,\ 6s,\ 4f,\ 5d,\ 6p,\ 7s,\ 5f,\ 6d,\ 7p}
$$

For example, 4s has $n + l = 4 + 0 = 4$ and 3d has $3 + 2 = 5$, so 4s comes first; 3d and 4p both have 5, and 3d wins with the lower $n$. This rule is a summary of experience, not a law of nature.

Within a subshell, **Hund's rule** applies: electrons occupy different orbitals with parallel spins as long as they can, and pair up only when every orbital of the subshell holds one. Nitrogen, $\mathrm{2p^3}$, has three unpaired electrons; oxygen, $\mathrm{2p^4}$, has two.

## Reading the configuration from the periodic table

![The periodic table as a map of the subshell being filled. The s block is two columns wide, the d block ten, the p block six and the f block, drawn below, fourteen: the capacities of the subshells. In a period of number n the blocks fill ns, (n − 2)f, (n − 1)d and np. The twenty symbols in italics, up to element 103, mark atoms whose ground state differs from the rule by one or two electrons.](../../../figures/general-chemistry/atoms-and-amounts/electron-configuration-blocks.svg)

The lengths of the periods, 2, 8, 8, 18, 18, 32 and 32, are sums of subshell capacities. Each period begins with a new ns subshell and, from the second on, ends when np is full. To write a configuration, start at the noble gas before the element, put its symbol in brackets for the core, and walk along the period counting cells. (Some tables place lanthanum and actinium, not lutetium and lawrencium, below yttrium; the count is unaffected.)

**Main-group elements** (s and p blocks) have as valence electrons those of the highest shell, ns and np. Their number is the group number for groups 1 and 2, and the group number minus 10 for groups 13 to 18. Helium, with two, is the exception. Filled d and f subshells below the outer shell count as core.

**Transition elements** use the ns and the $(n-1)\mathrm{d}$ electrons, so vanadium in group 5, $\mathrm{[Ar]\,3d^3\,4s^2}$, has five. Toward the end of the block the d electrons sink into the core, and zinc, $\mathrm{[Ar]\,3d^{10}\,4s^2}$, normally uses only its two 4s electrons.

This is why a group forms a chemical family. Lithium is $\mathrm{[He]\,2s^1}$, sodium $\mathrm{[Ne]\,3s^1}$ and potassium $\mathrm{[Ar]\,4s^1}$: the same outer pattern, one shell further out each time.

## Ions: which electrons leave first

A main-group **anion** adds electrons to the np subshell. A main-group **cation** loses np electrons first, then ns.

For a transition-metal cation there is a trap: **the ns electrons leave before the $(n-1)\mathrm{d}$ electrons**, although ns was filled first. The filling order compares neutral atoms with one more proton each time, while ionisation keeps the nucleus fixed. When electrons are removed or the nuclear charge grows, the compact 3d orbitals gain more stability than the extended 4s orbital, and drop below it. Compare two species with 19 electrons: the potassium atom ($Z = 19$) is $\mathrm{[Ar]\,4s^1}$, but the ion $\mathrm{Ti^{3+}}$ ($Z = 22$) is $\mathrm{[Ar]\,3d^1}$. For this reason many authors write 3d before 4s, as is done here.

For the common transition-metal cations of charge $q+$, with $q \ge 2$, all the outer s electrons are gone and the d count is

$$
\text{number of d electrons} = \text{group number} - q .
$$

## Worked examples

**Selenium, $Z = 34$.** The preceding noble gas is argon, with 18 electrons, so 16 remain. Period 4 fills 4s (2), then 3d (10), then 4p (4), and $2 + 10 + 4 = 16$. The atom is $\mathrm{[Ar]\,3d^{10}\,4s^2\,4p^4}$. It has $2 + 4 = 6$ valence electrons, as expected for group 16, and by Hund's rule two of the four 4p electrons are unpaired. Two more electrons complete 4p: $\mathrm{Se^{2-}}$ is $\mathrm{[Ar]\,3d^{10}\,4s^2\,4p^6}$, with the 36 electrons of krypton.

**Cobalt, $Z = 27$.** After argon there are 9 electrons: $\mathrm{[Ar]\,3d^7\,4s^2}$. Removing two gives $\mathrm{Co^{2+}}$, $\mathrm{[Ar]\,3d^7}$, not $\mathrm{[Ar]\,3d^5\,4s^2}$. Removing a third gives $\mathrm{Co^{3+}}$, $\mathrm{[Ar]\,3d^6}$. The formula agrees: cobalt is in group 9, and $9 - 2 = 7$, $9 - 3 = 6$.

**Tin, $Z = 50$.** The atom is $\mathrm{[Kr]\,4d^{10}\,5s^2\,5p^2}$, with four valence electrons. Losing the 5p pair gives $\mathrm{Sn^{2+}}$, $\mathrm{[Kr]\,4d^{10}\,5s^2}$; losing the 5s pair as well gives $\mathrm{Sn^{4+}}$, $\mathrm{[Kr]\,4d^{10}}$. Both ions are known in tin chemistry.

## A check against experiment

The division between core and valence is visible in the energies needed to strip electrons from an isolated atom one after another. For silicon, $\mathrm{[Ne]\,3s^2\,3p^2}$, they are $8.15$, $16.3$, $33.5$, $45.1$ and $166.8\unit{eV}$. The first four rise by a factor of about 2 or less at each step. The fifth is $3.7$ times the fourth, because it must come from the compact 2p subshell of the neon core. Four easy electrons, then a wall: silicon has four valence electrons, as its place in group 14 says.

## Common mistakes and limits

- **Trusting the $n + l$ rule everywhere.** Chromium is $\mathrm{[Ar]\,3d^5\,4s^1}$ and copper $\mathrm{[Ar]\,3d^{10}\,4s^1}$. The usual remark that half-filled and filled subshells are favoured helps to remember these two, but does not predict the others: niobium is $\mathrm{[Kr]\,4d^4\,5s^1}$. When ns and $(n-1)\mathrm{d}$ lie close in energy, small differences in electron repulsion decide.
- **Removing 3d electrons before 4s** when writing cations such as $\mathrm{Fe^{2+}}$, which is $\mathrm{[Ar]\,3d^6}$.
- **Counting the filled d subshell of a p-block element as valence.** Bromine has 7 valence electrons, not 17.
- **Reading a configuration as a picture of orbits.** It lists occupied states. Assigning each electron its own orbital is itself an approximation, since the electrons repel each other and move together.
- **Assuming isolated-atom configurations inside a compound.** They describe gaseous atoms in the ground state; in a molecule or a metal the valence electrons are rearranged.

## Connections

This page builds on [atoms, elements and isotopes](atoms-elements-and-isotopes.md), where the proton number fixes how many electrons a neutral atom has. The next page, *Periodic trends*, turns shielding and shell number into predictions for atomic size and ionisation energy. *Covalent bonding and Lewis structures* counts valence electrons to draw molecules, *Crystal field theory* starts from the number of d electrons of an ion, and photochemistry follows what happens when light lifts an electron out of its ground-state orbital. Why the quantum numbers take these values is explained in *Hydrogen atom* and *Central field approximation*, in quantum and atomic physics.
