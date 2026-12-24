---
id: atomic-molecular-optical-physics/many-electron-atoms/periodic-table
title: Periodic table
summary: Organization of elements by electron configuration, explaining periodic trends in chemical and physical properties.
prerequisites: [atomic-molecular-optical-physics/many-electron-atoms/hunds-rules]
tags: [periodic-table, electron-configuration, aufbau-principle, ionization-energy, periodic-trends]
aliases: [tavola periodica, sistema periodico degli elementi]
references:
  - title: "NIST Atomic Spectra Database, ground states, ionization energies and levels"
    author: "A. Kramida, Yu. Ralchenko, J. Reader and NIST ASD Team"
    url: "https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html"
    license: "public-domain"
    note: "Ground configurations and ionization energies, and the levels of K, Ca⁺, Sc²⁺, Ti, Cr and Cu, read from the copies shipped with the Python packages mendeleev and PyNeb."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Lithium, sodium and potassium are soft metals that react with water and tarnish in air. Helium, neon and argon hardly react at all. Between one member of such a family and the next, the atomic number $Z$ increases by $8$, then $8$, then $18$. The periodic table arranges the elements by increasing $Z$ and starts a new row whenever the pattern repeats. Quantum mechanics explains the repetition: the properties seen from outside depend mostly on the outermost electrons, and similar outer configurations come back at regular intervals.

## The idea in words

Build the atoms one after another. Increase the nuclear charge by one, add one electron, and let it take the lowest state that is still free. This is the **building-up** (or *Aufbau*) principle. The Pauli principle limits each subshell to a fixed number of electrons, so the subshells fill in turn.

While a shell is filling, each new electron is a poor screen for its neighbours, because they are at about the same distance from the nucleus. The attraction felt by the outer electrons grows, the atom shrinks, and its electrons are held more firmly. When the shell is complete, the next electron has to start a new one farther out. It sees a nucleus almost completely hidden by the others, and is weakly bound. This rise and sudden fall is the period.

## Precise statement

In the [central field approximation](central-field-approximation.md) each electron occupies an orbital $n\ell$, and a subshell holds $2(2\ell+1)$ electrons: $2$ for $s$, $6$ for $p$, $10$ for $d$, $14$ for $f$. For neutral atoms the order of filling is summarized by the **$n+\ell$ rule** (Madelung rule):

- subshells fill in order of increasing $n+\ell$;
- for equal $n+\ell$, the one with smaller $n$ comes first.

The sequence is

$$
1s;\ 2s,2p;\ 3s,3p;\ 4s,3d,4p;\ 5s,4d,5p;\ 6s,4f,5d,6p;\ 7s,5f,6d,7p .
$$

The semicolons mark the **periods**, the rows of the table. Each begins with an $s$ subshell. A **group** is a column: atoms with similar outer configurations, such as $ns$ for the alkali metals and $ns^2\,np^5$ for the halogens. The $s$, $p$, $d$ and $f$ **blocks** are named after the subshell being filled.

The rule is empirical. It describes the order in which subshells are occupied as $Z$ grows. It is not a list of orbital energies valid for every atom.

## The length of the periods

Period $P$ consists of $Ps$ and of everything that follows until $(P+1)s$. The subshell $Ps$ has $n+\ell = P$, and is the last with this sum. The next ones have $n+\ell = P+1$, and the last of these is $(P+1)s$, which opens the next period. So period $P$ contains $Ps$ and all the subshells with $n = P+1-\ell$ and $\ell\ge1$.

An orbital needs $\ell\le n-1$. With $n = P+1-\ell$ this means $\ell\le P/2$. The largest $\ell$ is therefore the integer part of $P/2$, written $\lfloor P/2\rfloor$. The number of elements is

$$
N_P = \sum_{\ell=0}^{\lfloor P/2\rfloor}2(2\ell+1) = 2\left(\lfloor P/2\rfloor+1\right)^2 .
$$

The last step uses the fact that the first $q$ odd numbers add up to $q^2$. For $P = 1,\dots,7$ this gives

$$
N_P = 2,\ 8,\ 8,\ 18,\ 18,\ 32,\ 32 .
$$

The running totals $2, 10, 18, 36, 54, 86, 118$ are the atomic numbers of helium, neon, argon, krypton, xenon, radon and oganesson.

## Why 4s fills before 3d

Compare three systems with $19$ electrons, that is, an argon core plus one. The measured energies say which orbital the last electron prefers.

| System | Net charge seen from outside | Ground configuration | Energy of $3d$ minus energy of $4s$ |
|---|---|---|---|
| K | $1$ | $4s$ | $+2.67\unit{eV}$ |
| Ca$^+$ | $2$ | $4s$ | $+1.69\unit{eV}$ |
| Sc$^{2+}$ | $3$ | $3d$ | $-3.17\unit{eV}$ |

In potassium the $4s$ electron penetrates the core and gains energy there, while $\ell=2$ keeps $3d$ outside. As the net charge grows, the levels tend towards those of hydrogen, where $n=3$ is below $n=4$. The $3d$ orbital also contracts into the region of the core.

In neutral scandium and its neighbours the two subshells compete, and the repulsion between electrons in the compact $3d$ orbitals helps to keep two electrons in $4s$. When these atoms are ionized the charge increases, and the $4s$ electrons go first. The ground configuration of Ti is $3d^2\,4s^2$, that of Ti$^+$ is $3d^2\,4s$ and that of Ti$^{2+}$ is $3d^2$.

When two configurations are close, small effects decide. Chromium has $3d^5\,4s$ instead of $3d^4\,4s^2$. Its six open-subshell electrons all have parallel spins, $S=3$. The lowest level of $3d^4\,4s^2$ is $0.96\unit{eV}$ higher. Copper has $3d^{10}\,4s$, and $3d^9\,4s^2$ starts $1.39\unit{eV}$ higher. In the tabulated ground configurations up to $Z=103$, $20$ elements depart from the $n+\ell$ rule. All of them are in the $d$ and $f$ blocks.

## Worked example: ionization energies

The **first ionization energy** $I$ is the energy needed to remove one electron from the neutral atom in its ground level.

![First ionization energy in electronvolts against atomic number from 1 to 88. It peaks at the noble gases (blue circles), from 24.6 for helium to 10.7 for radon, and falls to a minimum at the alkali metals (red squares), 5.4 for lithium and 3.9 for caesium. Smaller dips occur at boron and at oxygen.](../../../figures/atomic-molecular-optical-physics/many-electron-atoms/ionization-energies.svg)

**Across a period.** Define an effective charge $Z^*$ by writing $I$ as for hydrogen, $I = 13.606\unit{eV}\,(Z^*/n)^2$. Lithium has $I = 5.392\unit{eV}$ and $n = 2$, so $Z^* = 2\sqrt{5.392/13.606} = 1.26$. Neon has $I = 21.565\unit{eV}$ and $Z^* = 2.52$. The nuclear charge grew by $7$, the effective charge by $1.26$. Electrons of one shell screen each other imperfectly, but far from negligibly.

**The dip at oxygen.** From boron to neon the ionization energies are $8.30$, $11.26$, $14.53$, $13.62$, $17.42$ and $21.56\unit{eV}$. The fall from nitrogen to oxygen follows from the term energies. For the ground term of $p^k$, with $k = 1,\dots,6$, the first-order repulsion is $\tfrac12k(k-1)F_0-c_kF_2$ with $c_k = 0,5,15,15,20,30$. Here $F_0$ and $F_2>0$ are the integrals of the [LS coupling](ls-coupling.md) page. For $k\le3$ each of the $k(k-1)/2$ parallel pairs contributes $F_0-5F_2$ on average. Removing one electron changes the last term by

$$
(c_k-c_{k-1})F_2 = 0,\ 5F_2,\ 10F_2,\ 0,\ 5F_2,\ 10F_2 .
$$

This part of the ionization energy grows over the first three elements, drops to zero when the fourth electron has to pair, and grows again. Added to a steady increase from the nuclear charge, it reproduces the pattern. A least-squares fit of the six values with a straight line plus this term gives $F_2 = 0.30\unit{eV}$ and a fall of $0.92\unit{eV}$, the measured size. In the next period the effect is weaker: $10.49\unit{eV}$ for phosphorus and $10.36\unit{eV}$ for sulfur.

**The dip at boron.** Beryllium has $9.32\unit{eV}$ and boron $8.30\unit{eV}$. The fifth electron must use $2p$, which penetrates less than $2s$ and lies higher.

**Down a group.** From lithium to caesium $I$ falls from $5.39$ to $3.89\unit{eV}$. The outer orbital has larger $n$ and is bigger.

## Other trends

- **Size.** The atom shrinks along a period and grows down a group. Single-bond covalent radii go from $133\unit{pm}$ for lithium to $64\unit{pm}$ for fluorine, and from $133\unit{pm}$ for lithium to $232\unit{pm}$ for caesium.
- **Lanthanide contraction.** The $14$ electrons added in $4f$ do not fully screen the $14$ added protons. Hafnium, after the lanthanides, has nearly the radius of zirconium one row above, $152$ against $154\unit{pm}$.
- **Electron affinity.** The energy released when a neutral atom captures an electron is large for the halogens, which lack one electron to complete $np^6$: $3.40$, $3.61$, $3.36$ and $3.06\unit{eV}$ from fluorine to iodine.
- **Chemistry.** Atoms with small $I$ easily form positive ions, and atoms with large electron affinity form negative ones. Sodium and chlorine give Na$^+$ and Cl$^-$, both with noble-gas configurations.

## Checks

- **Counting.** The capacities of $4s$, $3d$ and $4p$ add up to $2+10+6 = 18$, as $N_4$ requires.
- **Hydrogen.** With $n=1$ and $Z^*=1$, $I = 13.606\unit{eV}$. The tabulated $13.598\unit{eV}$ is lower mainly because the nucleus has a finite mass.
- **No repulsion.** If electrons ignored each other, every orbital of shell $n$ would have the hydrogen energy with full charge $Z$. Shells would hold $2n^2$ electrons, and the noble gases would sit at $2, 10, 28, 60$. The real sequence is a sign of screening and penetration.

## Common mistakes and limits

- **Reading the $n+\ell$ rule as a law.** It has the exceptions listed above, and it applies to neutral atoms. Positive ions of the $d$ block lose $s$ electrons first.
- **Saying that a half-full subshell is stable in itself.** The gain comes from the exchange energy of parallel spins, and it decides the configuration in cases where other energies nearly balance. Tungsten keeps $5d^4\,6s^2$, unlike chromium and molybdenum.
- **Taking $Z^*$ as a real charge.** It is a way to restate $I$. When one electron leaves, the others rearrange.
- **Expecting regular trends in the $d$ and $f$ blocks.** From scandium to copper $I$ stays between $6.5$ and $8.0\unit{eV}$, because the electrons are added to an inner subshell.

## Connections

The page combines the orbitals of the [central field approximation](central-field-approximation.md) with the ground terms of [Hund's rules](hunds-rules.md). *X-ray spectra and Moseley's law* probe the inner shells, whose energies grow smoothly with $Z$ without periods, and gave a direct way to measure $Z$. *LCAO and chemical bonding* follows the outer electrons into molecules.
