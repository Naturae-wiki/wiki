---
id: inorganic-chemistry/solid-state-chemistry/lattice-energy-and-born-haber-cycle
title: "Lattice energy and the Born-Haber cycle"
summary: "The energy of an ionic crystal from the Madelung sum and short-range repulsion, compared with the value from a thermochemical cycle."
prerequisites: [general-chemistry/chemical-bonding/ionic-bonding, general-chemistry/thermochemistry/hess-law-and-enthalpies-of-formation]
tags: [solid-state-chemistry, lattice-energy, born-haber-cycle, madelung-constant, ionic-crystals]
aliases: ["energia reticolare", "ciclo di Born-Haber", "equazione di Born-Landé"]
references:
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition and two sign conventions of the lattice energy, steps of the Born-Haber cycle, Li-F distance. Its value for NaCl (769 kJ/mol) is not used."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of formation of the gaseous atoms and of NaCl, KCl, LiF, AgCl and CaO used in the cycles."
  - title: "Born–Landé equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Born%E2%80%93Land%C3%A9_equation"
    license: "CC-BY-SA-4.0"
    note: "Born exponents by ion configuration, n from compressibility, date 1918, calculated energies of NaCl and LiF. Formulas were derived here, not read there."
  - title: "Lattice energy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lattice_energy"
    license: "CC-BY-SA-4.0"
    note: "Lattice energy against lattice enthalpy; values for NaCl, CsCl and CaO."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
How much energy holds a crystal of salt together? Nobody can take a gram of sodium chloride, pull it apart into separate gaseous ions and read a calorimeter. The question can still be answered, and in two independent ways. The first is physics: treat the ions as charged balls and add up all the attractions and repulsions. The second is bookkeeping: go from the elements to the crystal by a long detour through the gaseous ions, in which every step except one has been measured, and let Hess's law supply the missing one.

Each way is useful alone. Together they do more: when the two answers agree, the picture of the solid as a stack of ions has passed a test, and when they disagree, something else is present in the bond.

## What the lattice energy is

The **lattice energy** $U$ is the energy needed to separate one mole of an ionic solid into its gaseous ions, infinitely far apart:

$$
\mathrm{NaCl(s) \rightarrow Na^+(g) + Cl^-(g)}
$$

It is given in $\mathrm{kJ/mol}$ of formula units. With this choice $U$ is positive. Many books define it for the reverse process and give the same number with a minus sign, so look for the definition before using a table.

The cycle below gives an enthalpy at $298\unit{K}$, while the electrostatic model gives the energy of ions at rest. The two differ by a few $\mathrm{kJ/mol}$, less than the errors of the model, and are compared directly here.

## The electrostatic part: the Madelung sum

The page on [ionic bonding](../../general-chemistry/chemical-bonding/ionic-bonding.md) shows how the Coulomb energies of one ion with all the others add up. For ions of charge $+z_+e$ and $-z_-e$ in equal numbers, with a distance $r$ between nearest neighbours, one mole of formula units has the energy

$$
E_\text{Coulomb}(r) = -\frac{A}{r}, \qquad A = \frac{N_\mathrm{A}M z_+z_-e^2}{4\pi\varepsilon_0} .
$$

Here $e$ is the elementary charge, $\varepsilon_0$ the vacuum permittivity and $N_\mathrm{A}$ the Avogadro constant. In practical units $N_\mathrm{A}e^2/(4\pi\varepsilon_0) = 1.389\times10^5\unit{kJ\,pm/mol}$. The **Madelung constant** $M$ is a pure number fixed by the geometry alone: $1.748$ for the structure of sodium chloride, $1.763$ for that of caesium chloride.

The sum needs care. In three dimensions its terms decrease slowly and alternate in sign, so the result can depend on the order in which they are added. Adding neutral groups of ions, or using a method that splits the sum into two fast-converging parts, gives a reliable value.

## The repulsive part and the Born-Landé equation

With attraction alone, the energy would fall without limit as $r\to0$. What stops the ions is the overlap of their electron clouds, which costs energy steeply at short distance. In 1918 Max Born and Alfred Landé described it by a power law,

$$
E(r) = -\frac{A}{r} + \frac{B}{r^n},
$$

with a constant $B$ and a **Born exponent** $n$, a number between about 5 and 12. We do not know $B$, but we know the distance $r_0$ at which the crystal actually sits, and there the energy is a minimum:

$$
\left.\frac{\dd E}{\dd r}\right|_{r_0} = \frac{A}{r_0^2} - \frac{nB}{r_0^{n+1}} = 0 \quad\Rightarrow\quad B = \frac{A\,r_0^{\,n-1}}{n} .
$$

Substituting $B$, the repulsion at equilibrium is $B/r_0^n = A/(n r_0)$, exactly $1/n$ of the attraction. The lattice energy is $U = -E(r_0)$:

$$
U = \frac{N_\mathrm{A}M z_+z_-e^2}{4\pi\varepsilon_0\,r_0}\left(1 - \frac1n\right) .
$$

This is the **Born-Landé equation**.

**Where $n$ comes from.** A larger $n$ means a harder repulsion and a crystal more difficult to compress. Let $K$ be the bulk modulus, the pressure increase divided by the fractional decrease in volume. In the sodium chloride structure an ion pair occupies a volume $2r^3$. Taking $K = V\,\dd^2E/\dd V^2$ at the minimum gives

$$
K = \frac{(n-1)\,M z_+z_-e^2}{4\pi\varepsilon_0\cdot 18\,r_0^4} .
$$

For sodium chloride $r_0 = 282\unit{pm}$ and $K\approx24\unit{GPa}$, so $n\approx 8$. When no compressibility is available, $n$ is estimated from the electron configuration of each ion (5 for that of helium, 7 neon, 9 argon, 10 krypton or $\mathrm{Ag^+}$, 12 xenon) and averaged. For $\mathrm{Na^+}$ and $\mathrm{Cl^-}$ this gives $(7+9)/2 = 8$ again.

An error in $n$ does little harm. Changing it from 8 to 9 changes $U$ by $1.6\%$.

![Left: energy of sodium chloride against the distance between neighbouring ions. The dashed attraction and the dotted repulsion add up to the solid curve, with a minimum of minus 753 kJ/mol at 282 pm. Right: Born-Haber cycle to scale. From the elements up through gaseous atoms to the ions at plus 376.0 kJ/mol, then down 787.2 to the solid, which lies 411.2 below the elements.](../../../figures/inorganic-chemistry/solid-state-chemistry/lattice-energy-curve-and-born-haber-cycle.svg)

## The Born-Haber cycle

The second route uses only measured enthalpies. Form solid sodium chloride from its elements in one step, or through the gaseous ions:

1. turn solid sodium into gaseous atoms, $\Delta H = +107.5\unit{kJ/mol}$;
2. split half a mole of $\mathrm{Cl_2}$ into atoms, $+121.3$;
3. remove one electron from each sodium atom, the ionisation energy $I = +495.8$;
4. attach it to a chlorine atom, which releases the electron affinity $A_\mathrm{e} = 348.6$, so that the step counts as $-348.6$;
5. bring the ions together into the crystal, $-U$.

By [Hess's law](../../general-chemistry/thermochemistry/hess-law-and-enthalpies-of-formation.md) the sum equals the enthalpy of formation, $-411.2\unit{kJ/mol}$. For a salt $\mathrm{MX}$ of singly charged ions,

$$
\Delta_\mathrm{f}H^\circ = \Delta_\mathrm{f}H^\circ(\mathrm{M,g}) + \Delta_\mathrm{f}H^\circ(\mathrm{X,g}) + I - A_\mathrm{e} - U,
$$

$$
U = 107.5 + 121.3 + 495.8 - 348.6 + 411.2 = 787.2\unit{kJ/mol} .
$$

The right panel shows that everything before the last step goes uphill in total, by $376.0\unit{kJ/mol}$. The crystal exists because the last step is so large.

## Comparing the two answers

For sodium chloride the Born-Landé equation gives

$$
U = \frac{1.389\times10^5\times1.748}{282}\left(1-\frac18\right) = 861\times0.875 = 753\unit{kJ/mol},
$$

$4\%$ below the value from the cycle. The same calculation for other salts, with $M=1.748$ in every case:

| Salt | $r_0$ (pm) | $n$ | $U$ model | $U$ cycle | model too low by |
|---|---|---|---|---|---|
| $\mathrm{LiF}$ | 201 | 6 | 1007 | 1047 | $4\%$ |
| $\mathrm{NaCl}$ | 282 | 8 | 753 | 787 | $4\%$ |
| $\mathrm{KCl}$ | 315 | 9 | 685 | 717 | $4\%$ |
| $\mathrm{AgCl}$ | 277.5 | 9.5 | 783 | 916 | $15\%$ |

Energies are in $\mathrm{kJ/mol}$. For the alkali halides the small gap has the sign expected, since the model leaves out the weak dispersion attraction between ions, and the power law is only an approximation.

Silver chloride stands out. It has the same structure as sodium chloride and nearly the same distance, yet its crystal is bound much more strongly than point charges allow. The extra $130\unit{kJ/mol}$ is a sign of covalent bonding: $\mathrm{Ag^+}$ has a filled 4d subshell that shields its nucleus poorly, and it attracts and distorts the chloride electron cloud. It is also one reason why silver chloride hardly dissolves in water while sodium chloride does.

## What the cycle is used for

**Quantities that cannot be measured.** An isolated $\mathrm{O^{2-}}$ ion in the gas phase loses an electron by itself, so the enthalpy of $\mathrm{O^-(g) + e^- \rightarrow O^{2-}(g)}$ has to be inferred. For calcium oxide take $r_0 = 240.5\unit{pm}$, $n = 8$ and $z_+z_- = 4$. The model gives $U = 3533\unit{kJ/mol}$. All the other steps, including $\Delta_\mathrm{f}H^\circ = -634.9\unit{kJ/mol}$, add up to $2657\unit{kJ/mol}$, and the missing term is $+877\unit{kJ/mol}$. A commonly tabulated lattice energy, $3414$, would give $+757$. A difference of $3.5\%$ in a large number has become $16\%$ in a smaller one, but the sign is beyond doubt: oxide ions exist in solids only because the lattice pays for them.

**Compounds that do not exist.** Why not $\mathrm{NaCl_2}$? Suppose it had a lattice energy of about $2500\unit{kJ/mol}$, similar to that of $\mathrm{MgCl_2}$. The second ionisation of sodium costs $4562\unit{kJ/mol}$, and

$$
\Delta_\mathrm{f}H^\circ \approx 107.5 + 495.8 + 4562 + 2(121.3) - 2(348.6) - 2500 \approx +2.2\times10^3\unit{kJ/mol} .
$$

No plausible change of the guess can remove such a deficit.

## Common mistakes and limits

- **Mixing sign conventions**, for the lattice energy and for the electron affinity. Write every step as an equation and give it the sign of its own $\Delta H$.
- **Forgetting the stoichiometry.** For $\mathrm{CaCl_2}$ two chlorine atoms are made and two electron affinities released, and both ionisation energies of calcium are needed.
- **Using the bond enthalpy of $\mathrm{Cl_2}$ for one atom.** It is half of it that enters per $\mathrm{Cl}$.
- **Taking good agreement as proof of complete charge transfer.** The energy is not very sensitive to the details of the electron distribution.
- **Reading stability from $U$ alone.** A large lattice energy means strongly bound relative to *gaseous ions*. Whether a compound is stable toward its elements depends on the whole cycle.
- **Applying the equation to molecular ions** such as nitrate without thought: they are not spheres, and $r_0$ is not well defined.

**Checks.** The units of $A/r_0$ are $\mathrm{(kJ\,pm/mol)/pm = kJ/mol}$. For $n\to\infty$ the ions become hard spheres, the repulsion stores no energy, and $U$ returns to the pure Madelung value $A/r_0$.

## Connections

The page completes the estimate begun in *ionic bonding* and uses the state-function argument of *Hess's law*. The Madelung constant depends on the arrangement of the ions, which is the subject of *ionic crystal structures*. Differences between lattice energies explain the trends in thermal stability of the *alkaline earth metal* carbonates, and, together with the energy of hydration, the solubility of salts.
