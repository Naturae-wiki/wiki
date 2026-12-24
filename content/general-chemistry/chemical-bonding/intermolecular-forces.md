---
id: general-chemistry/chemical-bonding/intermolecular-forces
title: "Intermolecular forces"
summary: "Dipole-dipole, induction and dispersion interactions between molecules, their dependence on distance, and their effect on boiling points."
prerequisites: [general-chemistry/chemical-bonding/molecular-polarity]
tags: [intermolecular-forces, van-der-waals, dispersion, dipole-moment, polarisability, boiling-point]
aliases: ["forze intermolecolari", "forze di van der Waals", "forze di London"]
references:
  - title: "Chemistry 2e, Intermolecular Forces"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68761/index.cnxml"
    license: "CC-BY-4.0"
    note: "Types of force, energy to vaporise HCl against its bond energy, boiling points of the halogens, of HCl and of the pentane isomers, trend in the hydrogen halides."
  - title: "Chemistry 2e, Valence Bond Theory"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m71840/index.cnxml"
    license: "CC-BY-4.0"
    note: "Value of the debye and dipole moments of HCl and HI."
  - title: "London dispersion force"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/London_dispersion_force"
    license: "CC-BY-SA-4.0"
    note: "Quantities entering the London formula, retardation at large distance, dispersion share of the interaction for HI, HCl, ammonia and water pairs."
  - title: "Intermolecular force"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Intermolecular_force"
    license: "CC-BY-SA-4.0"
    note: "Inverse third power for fixed dipoles and inverse sixth power after averaging over rotation; repulsion at short distance."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Argon atoms form no chemical bonds with one another, and yet argon becomes a liquid at $87\unit{K}$. Something must hold the atoms together. The attractions that act between whole molecules, without a chemical bond being made, are called **intermolecular forces**. They decide whether a substance is a gas, a liquid or a solid at a given temperature, how volatile it is and what it dissolves in.

They are much weaker than covalent bonds. Turning one mole of liquid hydrogen chloride into gas takes about $17\unit{kJ}$, while breaking the $\mathrm{H{-}Cl}$ bonds in one mole takes about $430\unit{kJ}$. This is why boiling separates molecules but leaves each of them whole.

## The idea in words

All these forces are electrical. A neutral molecule still contains positive and negative charge, and if the two are not centred at the same point it has a [dipole moment](molecular-polarity.md). Two dipoles attract when the positive end of one is near the negative end of the other. The dipoles can arise in three ways.

- **Dipole-dipole**: both molecules have a permanent dipole. In a gas or liquid they tumble, but spend slightly more time in the attractive orientations than in the repulsive ones.
- **Induction**: a molecule with a permanent dipole distorts the electron cloud of its neighbour, and is attracted by the dipole it has induced.
- **Dispersion** (or London force): neither molecule needs a permanent dipole. The electrons fluctuate, and the fluctuations of two neighbours become correlated so that, on average, their momentary dipoles attract. This force acts between every pair of atoms or molecules.

The three together are commonly called **van der Waals forces**. When two molecules are pushed so close that their electron clouds overlap, a strong repulsion takes over, and the balance fixes the distance between neighbours in a liquid or a solid.

## Precise statement

Let two molecules be a distance $r$ apart, in metres, with $r$ large compared with their size. Let $\mu_1$ and $\mu_2$ be their permanent dipole moments, in $\mathrm{C\,m}$, often quoted in debye ($1\unit{D}=3.336\times10^{-30}\unit{C\,m}$). The response to a field is measured by the **polarisability** $\alpha$, the ratio of induced dipole to field. It is convenient to use the **polarisability volume** $\alpha'=\alpha/(4\pi\varepsilon_0)$, in $\mathrm{m^3}$, where $\varepsilon_0$ is the electric constant. It is of the order of a molecular volume. Let $k$ be the Boltzmann constant and $T$ the temperature. The mean interaction energies are

$$
E_\text{dip}\approx-\frac{2}{3kT}\left(\frac{\mu_1\mu_2}{4\pi\varepsilon_0r^3}\right)^2,\qquad
E_\text{ind}=-\frac{\mu_1^2\alpha_2'+\mu_2^2\alpha_1'}{4\pi\varepsilon_0r^6},\qquad
E_\text{disp}\approx-\frac32\,\frac{I_1I_2}{I_1+I_2}\,\frac{\alpha_1'\alpha_2'}{r^6}.
$$

Here $I_1$ and $I_2$ are the first ionisation energies. The first formula holds for freely tumbling molecules when $kT$ is larger than the dipole energy. The third is **London's formula**, an estimate and not an exact law. All three energies are negative and vary as $r^{-6}$: doubling the distance divides them by $64$.

## Where the inverse sixth power comes from

**Dipole-dipole.** Two dipoles held in fixed directions have the energy

$$
E=U\,f,\qquad U=\frac{\mu_1\mu_2}{4\pi\varepsilon_0r^3},\qquad f=\sin\theta_1\sin\theta_2\cos\varphi-2\cos\theta_1\cos\theta_2,
$$

where $\theta_1$ and $\theta_2$ are the angles between the dipoles and the line joining them, and $\varphi$ is the angle between them around that line. The best arrangement, head to tail, has $f=-2$. If all orientations were equally likely the average of $f$ would be zero. But an orientation has a probability proportional to $e^{-E/kT}\approx1-Uf/kT$, so

$$
\langle E\rangle\approx\left\langle Uf\left(1-\frac{Uf}{kT}\right)\right\rangle_0=-\frac{U^2}{kT}\langle f^2\rangle_0=-\frac{2U^2}{3kT}.
$$

The subscript 0 marks the average over equally likely orientations. For it, $\langle\sin^2\theta\rangle_0=2/3$, $\langle\cos^2\theta\rangle_0=1/3$ and $\langle\cos^2\varphi\rangle_0=1/2$; the cross term averages to zero, so $\langle f^2\rangle_0=\tfrac23\cdot\tfrac23\cdot\tfrac12+4\cdot\tfrac13\cdot\tfrac13=\tfrac23$. The energy goes as $U^2$, hence as $r^{-6}$, and it fades as $T$ rises, because the tumbling becomes more random.

**Induction.** At distance $r$ and angle $\theta$ the field of dipole $\mu_1$ satisfies $F^2=\mu_1^2(1+3\cos^2\theta)/(4\pi\varepsilon_0r^3)^2$. Inducing a dipole lowers the energy by $\tfrac12\alpha_2F^2$. The average of $1+3\cos^2\theta$ is $2$, which gives $-\mu_1^2\alpha_2'/(4\pi\varepsilon_0r^6)$. The second molecule contributes in the same way. An induced dipole follows the inducing one, so tumbling does not weaken this term.

**Dispersion.** Model each atom as an electron bound by a spring, with angular frequency $\omega_0$. Far apart, the two oscillators have zero-point energy $\tfrac12\hbar\omega_0$ each along every direction, where $\hbar$ is the reduced Planck constant. The dipole interaction couples them. Moving in phase or in opposition, along one direction, they have frequencies $\omega_\pm=\omega_0\sqrt{1\pm x}$, where $x=2\alpha'/r^3$ along the joining line and $x=\alpha'/r^3$ along each of the two perpendicular directions. For small $x$, $\sqrt{1+x}+\sqrt{1-x}\approx2-x^2/4$, so each direction changes the energy by $-\tfrac18\hbar\omega_0x^2$. Adding the three gives

$$
E_\text{disp}=-\frac{\hbar\omega_0}{8}\,(4+1+1)\,\frac{\alpha'^2}{r^6}=-\frac34\,\hbar\omega_0\,\frac{\alpha'^2}{r^6}.
$$

Replacing $\hbar\omega_0$ by the ionisation energy $I$ gives London's formula for two equal atoms.

## Worked examples

**Two HCl molecules.** Take $\mu=1.08\unit{D}=3.60\times10^{-30}\unit{C\,m}$ and $r=400\unit{pm}$. Then $U=1.82\times10^{-21}\unit{J}$, or $1.10\unit{kJ/mol}$. Fixed head to tail, the pair has the energy $-2U=-2.20\unit{kJ/mol}$. At $298\unit{K}$, $kT$ corresponds to $2.48\unit{kJ/mol}$, and tumbling molecules have only $-\tfrac23(1.10)^2/2.48=-0.32\unit{kJ/mol}$. At $800\unit{pm}$ the fixed pair keeps one eighth of its energy, the tumbling pair one part in $64$.

![Left: energy of two hydrogen chloride molecules against distance. Dipoles fixed head to tail attract far more than molecules that tumble at 298 K; for the tumbling pair the dashed inverse-sixth-power formula lies close to the exact average beyond about 350 pm. Right: measured boiling points of the noble gases, which rise with the polarisability volume.](../../../figures/general-chemistry/chemical-bonding/dipole-averaging-and-noble-gas-boiling-points.svg)

**Two argon atoms.** Here only dispersion acts. With $\alpha'=1.64\times10^{-30}\unit{m^3}$, $I=15.76\unit{eV}$ and $r=376\unit{pm}$ (twice the van der Waals radius of argon),

$$
E_\text{disp}=-\frac34\times15.76\unit{eV}\times\frac{(1.64\times10^{-30}\unit{m^3})^2}{(3.76\times10^{-10}\unit{m})^6}\approx-0.0113\unit{eV},
$$

or $-1.09\unit{kJ/mol}$. An argon atom without any dipole thus attracts its like more strongly than tumbling HCl dipoles do at a similar distance.

## Check against measured values

In a dense liquid an atom has up to about twelve neighbours, which makes six pairs per atom. In the common Lennard-Jones model, where a repulsion varying as $r^{-12}$ is added, the energy at the equilibrium distance is half of the attractive part. The estimate for argon is therefore $6\times1.09/2\approx3.3\unit{kJ/mol}$. The measured enthalpy of vaporisation is $6.5\unit{kJ/mol}$. London's formula gives the right order of magnitude but falls short by a factor of about two, as one may expect from a single-oscillator model.

The dimensions agree too: $\alpha'^2/r^6$ is a pure number, so $E_\text{disp}$ has the unit of $I$, and $\mu^2/(4\pi\varepsilon_0r^3)$ is an energy.

## Effect on boiling points

A liquid boils when its vapour pressure reaches the external pressure. The stronger the attractions, the higher the temperature this takes. Three factors matter most.

1. **Polarisability.** Larger atoms and molecules have more electrons, and the outer ones are held less tightly, so dispersion grows. From $\mathrm{F_2}$ to $\mathrm{I_2}$ the boiling point climbs through $85$, $239$, $332$ and $457\unit{K}$, although none of the molecules has a dipole.
2. **Shape.** Long molecules touch over a larger area than compact ones. Pentane boils at $36\unit{^\circ C}$ and its more spherical isomer 2,2-dimethylpropane at $9.5\unit{^\circ C}$.
3. **Permanent dipoles.** Between molecules of similar size and shape, the polar one usually boils higher.

These factors compete. From $\mathrm{HCl}$ to $\mathrm{HI}$ the dipole moment falls from $1.08$ to $0.44\unit{D}$, but the boiling point *rises*, because dispersion increases by more than the dipole term decreases. In estimates of the interaction between two molecules, dispersion accounts for about $86\%$ for $\mathrm{HCl}$ and $99\%$ for $\mathrm{HI}$, but only about $24\%$ for water.

## Common mistakes and limits

- **"Boiling breaks the bonds."** It overcomes intermolecular forces; the covalent bonds of ordinary small molecules survive.
- **"Dispersion is the weakest force."** For one pair of small atoms it is weak, but it acts between all molecules, adds up over many contacts, and dominates in most polar liquids too.
- **Blaming the mass.** Heavier molecules boil higher mainly because they have more, and more polarisable, electrons. The mass itself is not the cause of the attraction.
- **Using $r^{-3}$ for a gas.** That law belongs to dipoles with fixed directions, as in a crystal. Free rotation turns it into $r^{-6}$.
- **Going too close or too far.** The formulas fail when electron clouds overlap. At very large separations, dispersion weakens faster than $r^{-6}$, because the electric influence takes time to travel between the molecules.
- **Adding pairs blindly.** In a liquid each molecule responds to many neighbours at once, so energies of pairs are only approximately additive.

## Connections

This page builds on [molecular polarity](molecular-polarity.md). When hydrogen is bound to a strongly electronegative atom, the attraction becomes stronger and directional: that is *hydrogen bonding*, which explains why water does not follow the trends above. Ions usually attract polar molecules still more strongly, which matters for salts in water. The same forces appear in the *van der Waals equation* for real gases, in *adsorption* on surfaces, in chromatography and in the folding of proteins.
