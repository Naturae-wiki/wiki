---
id: nuclear-physics/nuclear-properties/nuclear-mass
title: Nuclear mass
summary: Masses of nuclei and their measurement, with the atomic mass unit and the mass defect.
prerequisites: []
tags: [nuclear-physics, atomic-mass-unit, mass-defect, mass-excess, penning-trap]
aliases: [massa nucleare, difetto di massa]
references:
  - title: Dalton (unit)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Dalton_(unit)
    license: CC-BY-SA-4.0
    note: Checked the carbon-12 definition, 1 u in kg and in MeV/c^2 (CODATA 2022), the proton and neutron masses, and that the 2019 SI change left the unit's definition alone.
  - title: Nuclear binding energy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_binding_energy
    license: CC-BY-SA-4.0
    note: Checked the definition of mass defect, why tables list neutral-atom masses, and the iron-56 and nickel-62 masses and binding energies per nucleon.
  - title: Mass excess
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Mass_excess
    license: CC-BY-SA-4.0
    note: Checked the definition of mass excess and its sign, the neutron value, and the uranium-236 fission example with its mass excesses and energy release.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A nucleus is made of protons and neutrons, so it is natural to guess that its mass is the sum of theirs. It is not: every stable nucleus is lighter than the particles it is made of, by up to about one percent. The missing mass is the energy that holds the nucleus together, divided by $c^2$, and measuring it is how nuclear physics weighs its forces. This page sets out the unit in which nuclear masses are given, the difference between the mass of an atom and of its nucleus, the mass defect and the mass excess, and how masses are measured to better than a part in a billion. Later pages on *nuclear binding energy* and *nuclear reaction kinematics* use these quantities throughout.

## The idea in words

Weighing a single nucleus in kilograms gives numbers like $10^{-26}\unit{kg}$, which are awkward and, more importantly, less precise than the comparisons physicists can make between one nucleus and another. So masses are quoted relative to a standard atom, carbon-12, in the *atomic mass unit*. On that scale a proton and a neutron each weigh a little more than one unit, and a nucleus with $A$ nucleons weighs close to $A$ units, which is why $A$ is called the mass number.

The small differences from whole numbers carry the physics. If you assembled a helium nucleus from two free protons and two free neutrons, energy would be released, carried off by radiation, and the finished nucleus would weigh less than the parts by exactly that energy over $c^2$. That shortfall is the *mass defect*. A table of nuclear masses is therefore also a table of binding energies, and the difference in mass between the start and end of any nuclear reaction gives the energy it releases or needs.

## Precise statement

**Atomic mass unit.** The unified atomic mass unit, or dalton, is one twelfth of the mass of a neutral carbon-12 atom at rest in its ground state:

$$
1\unit{u} = \frac{m(^{12}\mathrm{C})}{12} = 1.66053906892\times10^{-27}\unit{kg},\qquad 1\unit{u}\,c^2 = 931.494\unit{MeV}.
$$

The proton, neutron and electron masses are $m_p = 1.007276\unit{u}$, $m_n = 1.008665\unit{u}$ and $m_e = 0.000549\unit{u}$ ($0.511\unit{MeV}/c^2$).

**Atomic and nuclear masses.** Tables give the mass $M(A, Z)$ of the neutral atom. The nucleus alone has

$$
m_\text{nuc}(A, Z) = M(A, Z) - Z m_e + \frac{B_e(Z)}{c^2}
$$

where $B_e$ is the total binding energy of the $Z$ electrons, tens of eV for light atoms.

**Mass defect and binding energy.** For a nucleus with $Z$ protons and $N = A - Z$ neutrons,

$$
\Delta m = Z m_p + N m_n - m_\text{nuc},\qquad B = \Delta m\,c^2,
$$

and with atomic masses, to the same accuracy, $\Delta m = Z M(^1\mathrm{H}) + N m_n - M(A, Z)$.

**Mass excess.** The mass excess is the difference between the atomic mass and $A$ units, usually given as an energy:

$$
\Delta(A, Z) = \left[M(A, Z) - A\unit{u}\right]c^2 .
$$

It is zero for carbon-12 by definition, $+8.071\unit{MeV}$ for the neutron and $+7.289\unit{MeV}$ for hydrogen-1.

## Where the relations come from

**Why mass is missing.** In relativity the rest energy of any system is $Mc^2$, and that includes the potential and kinetic energy of its parts. A bound nucleus has lower energy than its separated nucleons by the binding energy $B$, since $B$ is the work needed to pull it apart. So $M_\text{bound}c^2 = M_\text{parts}c^2 - B$, which is the definition of $\Delta m$ above. Nothing is lost: the energy left with the photons or particles emitted when the nucleus formed.

**Why atomic masses can be used directly.** Write the nuclear mass defect with nuclear masses, then replace each by an atomic mass: $m_\text{nuc}(A,Z) = M(A,Z) - Z m_e$ and $m_p = M(^1\mathrm{H}) - m_e$, ignoring electron binding energies. The $Z$ electron masses appear once with each sign and cancel:

$$
Z\left[M(^1\mathrm{H}) - m_e\right] + N m_n - \left[M(A,Z) - Z m_e\right] = Z M(^1\mathrm{H}) + N m_n - M(A,Z).
$$

What remains is the difference between the electron binding energy of $Z$ hydrogen atoms ($13.6\unit{eV}$ each) and that of the atom, at most a fraction of an MeV even for the heaviest elements, compared with binding energies of hundreds of MeV.

**Why the mass excess is convenient.** In a reaction the number of nucleons is conserved, so the $A\unit{u}$ terms are the same on both sides and cancel. The energy released, the *Q value*, is simply the sum of the mass excesses before minus the sum after. Mass excesses are small numbers, a few tens of MeV, and avoid subtracting large, nearly equal masses.

## How nuclear masses are measured

The most precise method traps a single ion in a strong uniform magnetic field, inside a *Penning trap*. An ion of charge $q$ and mass $m$ circles at the cyclotron frequency

$$
f_c = \frac{qB}{2\pi m}.
$$

Frequencies can be counted with extraordinary precision, and comparing the frequency of the ion of interest with that of a reference ion, such as carbon-12, in the same field gives the mass ratio without needing to know $B$. At $B = 1\unit{T}$ a proton circles at $15.2\unit{MHz}$ and a $^{12}\mathrm{C}^{6+}$ ion at $7.68\unit{MHz}$. Earlier and still widely used, a mass spectrometer bends a beam of ions in a magnetic field: ions with the same charge and speed follow circles of radius $r = mv/(qB)$, so heavier ions are separated from lighter ones. For short-lived nuclei far from stability, masses are also deduced from the measured energies of decays and reactions, using the mass excess bookkeeping above.

## Worked example: helium-4 and iron-56

**Helium-4.** The atomic mass is $4.002603\unit{u}$. Subtracting two electrons gives the nuclear mass $4.001506\unit{u}$. The free nucleons weigh $2(1.007276) + 2(1.008665) = 4.031883\unit{u}$, so

$$
\Delta m = 4.031883 - 4.001506 = 0.030377\unit{u},\qquad B = 0.030377\times931.494 = 28.30\unit{MeV},
$$

or $7.07\unit{MeV}$ per nucleon. The nucleus is $0.75\%$ lighter than its parts. Using atomic masses instead, $2(1.007825) + 2(1.008665) - 4.002603 = 0.030377\unit{u}$, the same to six decimals.

**Iron-56.** With $M = 55.934937\unit{u}$, $\Delta m = 26(1.007825) + 30(1.008665) - 55.934937 = 0.52846\unit{u}$, so $B = 492.3\unit{MeV}$ and $B/A = 8.79\unit{MeV}$, close to the largest of any nucleus.

![Mass per nucleon of eight neutral atoms, minus one atomic mass unit, against mass number. Carbon-12 sits at zero by definition. The free neutron and the hydrogen atom lie about eight thousandths of a unit higher; the gap to the bound atoms is the mass defect per nucleon, largest near iron and nickel](../../../figures/nuclear-physics/nuclear-properties/mass-per-nucleon.svg)

**Energy from mass excesses.** For the fission $^{236}\mathrm{U} \to {}^{92}\mathrm{Kr} + {}^{141}\mathrm{Ba} + 3n$ the mass excesses are $+0.045563$, $-0.073843$, $-0.085588$ and $3\times0.008665\unit{u}$. The released energy is $[0.045563 - (-0.073843 - 0.085588 + 0.025995)]\times931.494 = 0.179\times931.494 = 167\unit{MeV}$.

## Checks

- **Units.** $931.494\unit{MeV}$ follows from $1\unit{u}\times c^2 = 1.66054\times10^{-27}\times(2.99792\times10^{8})^2\unit{J} = 1.49242\times10^{-10}\unit{J}$, divided by $1.60218\times10^{-13}\unit{J/MeV}$.
- **Carbon-12.** Its mass excess is zero, and its mass defect, $6(1.007825) + 6(1.008665) - 12 = 0.09894\unit{u}$, gives $92.16\unit{MeV}$, or $7.68\unit{MeV}$ per nucleon, between helium and iron as the figure shows.
- **Limit of no binding.** If $B \to 0$ the nucleus weighs the same as its parts and $\Delta m = 0$; a negative $\Delta m$ would mean the nucleus could fall apart spontaneously, releasing energy.
- **Size of the electron correction.** For helium the two electrons weigh $0.0011\unit{u}$, about $1\,\mathrm{MeV}/c^2$, which matters; their binding, $79\unit{eV}$, does not.

## Common mistakes

- **Mixing atomic and nuclear masses.** Using the atomic mass of helium with the bare proton mass counts two electrons on one side and none on the other, an error of $1.02\unit{MeV}$. Use atomic masses with $M(^1\mathrm{H})$ throughout, or nuclear masses with $m_p$ throughout.
- **Taking the mass number for the mass.** $A$ is an integer count; the mass in u is close to it but not equal, and the difference is the whole point.
- **Confusing mass excess with mass defect.** The mass defect is measured from free nucleons and is always positive for a bound nucleus; the mass excess is measured from $A$ units and can have either sign.
- **Thinking mass is destroyed in nuclear reactions.** The total energy, rest energy included, is conserved; what changes is how much of it is rest mass of the products and how much is their kinetic energy or radiation.
- **Using the molar mass constant as exact.** Since 2019 the mole is fixed by the Avogadro number, so $1\unit{u}$ is only very nearly, not exactly, $1\unit{g/mol}$ divided by $N_A$.

## Connections

This page pairs with [nuclear size](nuclear-size.md) as the basic measured properties of nuclei. *Nuclear binding energy* takes the mass defect per nucleon across the whole chart of nuclides and explains its shape with the semi-empirical mass formula. *Nuclear reaction kinematics* uses mass excesses to compute Q values and thresholds. The energy-mass relation itself comes from *special relativity*, and the cyclotron frequency used to weigh ions comes from the magnetic force on a moving charge.
