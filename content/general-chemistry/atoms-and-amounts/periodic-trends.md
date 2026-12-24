---
id: general-chemistry/atoms-and-amounts/periodic-trends
title: "Periodic trends"
summary: "How atomic and ionic radii, ionisation energies and electron affinities vary across periods and down groups, explained by effective nuclear charge and shell number."
prerequisites: [general-chemistry/atoms-and-amounts/valence-electrons-and-electron-configurations]
tags: [general-chemistry, periodic-table, atomic-radius, ionisation-energy, electron-affinity, effective-nuclear-charge]
aliases: ["Proprietà periodiche", "Andamenti periodici"]
references:
  - title: "Chemistry 2e, Periodic Variations in Element Properties"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68735/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definitions of covalent radius, ionisation energy and electron affinity, the trends and their exceptions, isoelectronic ions, radii of sulfide, chloride and potassium ions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Many properties of an atom that depend on its outer electrons rise and fall in a regular rhythm as the proton number grows. Atoms shrink along a period and jump in size at the start of the next one; the energy needed to remove an electron climbs to a peak at each noble gas and then collapses at the alkali metal that follows. Two quantities explain most of this rhythm: **how strongly the nucleus pulls on the outer electrons**, after the other electrons have hidden part of its charge, and **which shell those electrons occupy**. Along a period the first changes; down a group mainly the second does.

## Effective nuclear charge

An outer electron is attracted by the full nuclear charge $+Ze$ and repelled by all the other electrons. On average this repulsion acts as if part of the nuclear charge were screened. The electron behaves roughly as if it moved around a nucleus of smaller charge $Z_\text{eff}\,e$, where

$$
Z_\text{eff} = Z - S .
$$

Here $Z$ is the proton number, $S$ is the **screening constant**, and $Z_\text{eff}$ is the **effective nuclear charge**, a pure number.

Electrons in inner shells lie mostly between the nucleus and the outer electron and screen well. Electrons in the same shell are at a similar distance and screen badly. *Slater's rules* turn this into a rough recipe. For an s or p electron in shell $n \ge 2$, each other electron contributes to $S$

- $0.35$ if it is in the same shell $n$ (s or p);
- $0.85$ if it is in the shell $n - 1$;
- $1.00$ if it is further in.

**Along a period**, each step adds one proton and one electron in the same shell, so for s- and p-block neighbours $Z_\text{eff}$ grows by $1 - 0.35 = 0.65$. **Down a group**, the outer configuration repeats: sodium, potassium, rubidium and caesium all get $Z_\text{eff} = 2.20$ from these rules, but $n$ goes from 3 to 6.

To see the effect, borrow the results for a one-electron atom with nuclear charge $Z_\text{eff}\,e$. The typical radius of its orbital in shell $n$ and the energy needed to remove the electron are

$$
r \approx \frac{n^2}{Z_\text{eff}}\,a_0, \qquad I \approx \frac{Z_\text{eff}^2}{n^2}\,E_\text{H},
$$

with $a_0 = 52.9\unit{pm}$ the Bohr radius and $E_\text{H} = 13.6\unit{eV}$ the ionisation energy of hydrogen. These are scaling arguments, not accurate formulas, but their direction is clear: a larger $Z_\text{eff}$ gives a smaller atom that holds its electrons more tightly, and a larger $n$ does the opposite.

## Atomic and ionic radii

An electron cloud has no sharp edge, so a radius must be defined through distances between nuclei. The **covalent radius** is half the distance between two identical atoms joined by a single bond; the *metallic radius* is half the distance between neighbours in a metal. Values from different definitions should not be mixed in one comparison.

![Two graphs against proton number, from hydrogen to barium. Top: the first ionisation energy peaks at each noble gas and drops to a minimum at each alkali metal, with small dips at boron and oxygen and a large one at gallium. Bottom: the covalent radius jumps up at each alkali metal and falls along the period, slowly in the d block. Dashed lines mark the end of each period.](../../../figures/general-chemistry/atoms-and-amounts/ionisation-energy-and-radius-against-proton-number.svg)

Along the second period the covalent radius falls from $128\unit{pm}$ (lithium) to $57\unit{pm}$ (fluorine); down group 1 it grows from $128\unit{pm}$ to $244\unit{pm}$ (caesium). In the d block the added electrons enter the inner $(n-1)\mathrm{d}$ subshell, where they screen the outer ns electrons fairly well, so the size changes more slowly. The ten extra protons still leave their mark: gallium ($122\unit{pm}$) is about as small as aluminium ($121\unit{pm}$) above it. The filling of the 4f subshell has a similar effect, the *lanthanide contraction*, and zirconium and hafnium have the same tabulated radius, $175\unit{pm}$.

**Ions.** A cation is smaller than its atom: often a whole shell is gone, and the electrons that remain repel each other less. An anion is larger than its atom, because added electrons repel the others with no added proton to hold them. A clean test is an **isoelectronic series**, species with the same number of electrons. With 10 electrons each, the ionic radii (six neighbours) are

| Ion | $\mathrm{O^{2-}}$ | $\mathrm{F^-}$ | $\mathrm{Na^+}$ | $\mathrm{Mg^{2+}}$ | $\mathrm{Al^{3+}}$ |
|---|---|---|---|---|---|
| Protons | 8 | 9 | 11 | 12 | 13 |
| Radius (pm) | 140 | 133 | 102 | 72 | 53.5 |

The electron count is fixed, so the nuclear charge alone sets the order.

## Ionisation energies

The **first ionisation energy** $I_1$ is the minimum energy needed to remove one electron from an isolated gaseous atom in its ground state:

$$
\mathrm{X(g)} \rightarrow \mathrm{X^+(g)} + \mathrm{e^-} .
$$

The second, $I_2$, removes an electron from $\mathrm{X^+}$, and so on. All are positive. They are quoted in $\mathrm{eV}$ per atom or in $\mathrm{kJ/mol}$, with $1\unit{eV}$ per atom equal to $96.49\unit{kJ/mol}$.

The general trend is upward along a period and downward down a group. The dips have specific causes:

- **From group 2 to group 13** ($9.32\unit{eV}$ for beryllium, $8.30\unit{eV}$ for boron): the electron removed from boron is a 2p electron, which penetrates the core less and is bound less tightly than 2s.
- **From group 15 to group 16** ($14.53\unit{eV}$ for nitrogen, $13.62\unit{eV}$ for oxygen): the fourth p electron of oxygen must share an orbital, and the extra repulsion makes it easier to remove.

Successive ionisation energies of one atom always increase, since each electron leaves a more positive ion, and they jump when the core is reached. For magnesium they are $7.65$, $15.04$ and $80.14\unit{eV}$: two valence electrons, then a fivefold step into the neon core. This is why magnesium forms $\mathrm{Mg^{2+}}$ and not $\mathrm{Mg^{3+}}$ in its compounds.

## Electron affinities

The **electron affinity** $A$ is the energy released when a gaseous atom takes up an electron,

$$
\mathrm{X(g)} + \mathrm{e^-} \rightarrow \mathrm{X^-(g)}, \qquad A = E(\mathrm{X}) - E(\mathrm{X^-}).
$$

With this convention, used on this page, a positive $A$ means that the anion is bound. Many textbooks give instead the energy change of the reaction, which has the opposite sign.

Affinities tend to grow toward the halogens, but far less smoothly than ionisation energies: $0.62\unit{eV}$ for lithium, $1.26$ for carbon, $1.46$ for oxygen, $3.40$ for fluorine. Beryllium, nitrogen and the noble gases do not form a stable gaseous anion, since the new electron would have to open a higher subshell or pair up in a half-filled one. Chlorine ($3.61\unit{eV}$) exceeds fluorine: the 2p subshell of fluorine is so compact that the added electron is strongly repelled by those already there.

A second electron is always repelled by the anion formed first. Making an isolated $\mathrm{O^{2-}}$ from $\mathrm{O^-}$ costs energy; the ion exists in solids because its neighbours stabilise it.

## Worked example: sodium and chlorine

Take the ends of the third period. Sodium has $Z = 11$ and configuration $\mathrm{1s^2\,2s^2\,2p^6\,3s^1}$. Its outer electron has no partner in shell 3, eight electrons in shell 2 and two further in:

$$
Z_\text{eff}(\mathrm{Na}) = 11 - 8(0.85) - 2(1.00) = 2.20 .
$$

Chlorine, $Z = 17$, has six other electrons in shell 3:

$$
Z_\text{eff}(\mathrm{Cl}) = 17 - 6(0.35) - 8(0.85) - 2(1.00) = 6.10 .
$$

A chlorine valence electron feels almost three times the charge felt by that of sodium, in the same shell. Chlorine should be smaller and harder to ionise, and it is: $102$ against $166\unit{pm}$, and $12.97$ against $5.14\unit{eV}$.

## How far can the simple picture be pushed?

Reverse the energy formula and ask which $Z_\text{eff} = n\sqrt{I_1/E_\text{H}}$ reproduces the measured ionisation energy. For lithium, $2\sqrt{5.39/13.61} = 1.26$, close to Slater's $1.30$. For sodium the result is $1.84$ (Slater $2.20$) and for potassium $2.26$ (Slater $2.20$). The picture of one electron outside a screened core works fairly well for alkali atoms.

For fluorine it fails badly. With $Z_\text{eff} = 5.20$ and $n = 2$ the formula predicts $I \approx 92\unit{eV}$, while the measured value is $17.42\unit{eV}$. The reason is that when one of seven valence electrons leaves, the repulsion it exerted on the other six also disappears, and they become more tightly bound. This gain pays much of the cost, and a one-electron formula ignores it. Use $Z_\text{eff}$ to understand directions, not to compute energies.

## Common mistakes

- **"More electrons means a bigger atom."** Along a period it is generally the reverse.
- **Explaining trends by the wish for a full shell.** Atoms have no goals, and removing an electron from sodium still costs $5.14\unit{eV}$. The energy is repaid only when a bond or a crystal forms.
- **Treating trends as laws.** The dips above, the irregular affinities and the near equality of aluminium and gallium are real.
- **Comparing affinities from two sources** without checking the sign convention.
- **Using gas-phase values directly for reactions in water**, where the energy of hydration of the ions is just as important.

## Connections

The trends rest on the [electron configurations](valence-electrons-and-electron-configurations.md) of the atoms. *Electronegativity* combines ionisation energy and electron affinity into a single measure for bonded atoms. *Ionic bonding* balances the cost of making ions against their attraction, using the ionic radii given here, and *Metallic bonding* starts from the low ionisation energies on the left of the table.
