---
id: inorganic-chemistry/coordination-chemistry/ligand-field-theory
title: "Ligand field theory"
summary: "Molecular orbitals of octahedral complexes, sigma donors, pi donors and pi acceptors, and the origin of the spectrochemical series."
prerequisites: [inorganic-chemistry/coordination-chemistry/crystal-field-theory, general-chemistry/chemical-bonding/molecular-orbitals-of-diatomic-molecules]
tags: [inorganic-chemistry, coordination-compounds, ligand-field, molecular-orbitals, spectrochemical-series, back-donation]
aliases: ["Teoria del campo dei leganti", "Teoria del campo dei ligandi", "Retrodonazione pi greco"]
references:
  - title: "Ligand field theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ligand_field_theory"
    license: "CC-BY-SA-4.0"
    note: "Symmetry of the six sigma combinations, bonding and antibonding orbitals, effect of pi donors and acceptors on the splitting, spectrochemical series, role of Van Vleck, Griffith and Orgel."
  - title: "Chemistry 2e, Spectroscopic and Magnetic Properties of Coordination Compounds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68844/index.cnxml"
    license: "CC-BY-4.0"
    note: "Weak-field and strong-field ligands, limits of the electrostatic model."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Carbon monoxide is a neutral molecule, and fluoride is a small ion with a full negative charge. If ligands acted on the d electrons of a metal only as electric charges, as [crystal field theory](crystal-field-theory.md) assumes, fluoride should split the d orbitals strongly and carbon monoxide hardly at all. Experiment finds the opposite: $\mathrm{CO}$ stands at the top of the spectrochemical series, $\mathrm{F^-}$ in its lower half.

**Ligand field theory** keeps what works in the crystal field picture, the two levels $t_{2g}$ and $e_g$ and the splitting $\Delta_o$, but builds them from molecular orbitals. The ligands share electrons with the metal, and the splitting measures how strongly their orbitals mix with the d orbitals. The approach grew from the work of Van Vleck in the 1930s and was developed for complexes by Griffith and Orgel in the 1950s.

## The idea in words

When two orbitals of the same symmetry mix, the lower one goes down and the upper one goes up, as in [diatomic molecules](../../general-chemistry/chemical-bonding/molecular-orbitals-of-diatomic-molecules.md). In a typical complex the electron pairs of the ligands lie lower in energy than the metal d orbitals. Where a d orbital overlaps a ligand pair, the d level is therefore the one *pushed up*. The orbitals $d_{z^2}$ and $d_{x^2-y^2}$ point at the ligands, overlap well, and rise. The other three, which point between them, do not mix with those pairs and stay where they are.

So the upper level is high not because its electrons are repelled by charges, but because it is **antibonding**. This also shows where the bond comes from: the partners of the antibonding orbitals are bonding ones, filled by the electrons of the ligands.

## Six ligands, six sigma combinations

Let each ligand point one filled σ orbital at the metal, and call them $s_{\pm x}$, $s_{\pm y}$, $s_{\pm z}$ after their positions. Like the hydrogen orbitals in a small molecule, they must be combined so that each combination matches one kind of metal orbital. The labels are those of the octahedron ($a$ single, $e$ double, $t$ triple; $g$ even and $u$ odd under inversion).

| Combination | Label | Metal partner |
|---|---|---|
| all six with the same sign | $a_{1g}$ | $4s$ |
| $s_{+x}-s_{-x}$, and the same along $y$ and $z$ | $t_{1u}$ | $4p_x$, $4p_y$, $4p_z$ |
| $s_{+x}+s_{-x}-s_{+y}-s_{-y}$ | $e_g$ | $3d_{x^2-y^2}$ |
| $2(s_{+z}+s_{-z})-s_{+x}-s_{-x}-s_{+y}-s_{-y}$ | $e_g$ | $3d_{z^2}$ |

The count is $1+3+2=6$, as it must be. No combination has the shape of $d_{xy}$, $d_{xz}$ or $d_{yz}$: a σ orbital lying on an axis meets equal positive and negative parts of these d orbitals, and the overlap cancels. The $t_{2g}$ orbitals are **non-bonding** with respect to σ ligands.

Each of the six combinations mixes with its metal partner and gives one bonding and one antibonding orbital. The result, on the left of the figure, has fifteen orbitals: six bonding, three non-bonding ($t_{2g}$) and six antibonding. The lowest antibonding set is $e_g^*$.

![Left: schematic orbital diagram of an octahedral complex with sigma bonds only. Six bonding levels hold the twelve ligand electrons; the t2g level is unchanged, and above it lies the antibonding eg level, dashed like the other antibonding ones. The gap between these two is the splitting. Right: the same gap in a two-level model, in kJ/mol: 128 without pi bonding, 112 with a filled ligand pi orbital that pushes t2g up, 173 with an empty one that pushes it down.](../../../figures/inorganic-chemistry/coordination-chemistry/ligand-field-molecular-orbitals.svg)

**Filling the diagram.** The six ligands bring $12$ electrons, exactly enough for the six bonding orbitals. The $n$ d electrons of the metal ion then go into $t_{2g}$ and $e_g^*$. This is why crystal field theory works so well: it studies the middle of the diagram, where the d electrons are, and ignores the rest. High spin and low spin, pairing energy and the counting rules carry over without change.

## How large is the sigma splitting?

Suppose a d orbital, at energy $0$, mixes with a ligand combination at energy $-g$, with $g>0$, and let $V$ be the coupling between them (all in $\mathrm{eV}$). Neglecting overlap, the levels are

$$
E=-\frac g2\pm\sqrt{\frac{g^2}4+V^2},
$$

and for $V\ll g$ the upper one rises by about $V^2/g$. Let $V_\sigma$ be the coupling of a single ligand with a d orbital pointing straight at it, the $d_{z^2}$ of a ligand on the $z$ axis. What is $V$ for the whole octahedron?

The angular part of $d_{z^2}$ is proportional to $3\cos^2\theta-1$, where $\theta$ is the angle from the $z$ axis. Relative to its value on the axis it is $1$ at the two ligands on $z$ and $-\frac12$ at the four around the equator. The normalised combination of the table above has coefficients proportional to these same numbers, and the coupling is then the square root of the sum of the squares:

$$
V^2=V_\sigma^2\left[2\times1^2+4\times\left(\tfrac12\right)^2\right]=3V_\sigma^2 .
$$

For $d_{x^2-y^2}$ the value at each of the four equatorial ligands is $\frac{\sqrt3}2$ on the same scale, and zero on $z$. The sum is $4\times\frac34=3$ again. The two orbitals rise equally, as symmetry requires, and with $e_\sigma=V_\sigma^2/g$

$$
\Delta_o\approx3e_\sigma\qquad(\sigma\ \text{bonds only}).
$$

**Numbers.** Take $g=6.0\unit{eV}$ and $V_\sigma=1.8\unit{eV}$, chosen to give a realistic size. Then $V=1.8\sqrt3=3.12\unit{eV}$ and the exact formula gives

$$
\Delta_o=-3.0+\sqrt{9.0+9.72}=1.33\unit{eV}=128\unit{kJ/mol}.
$$

The approximate $V^2/g=1.62\unit{eV}$ is too large, because $V$ is not small compared with $g$. The same calculation says how the electron is shared: the ratio of the ligand to the metal coefficient in $e_g^*$ is $1.33/3.12=0.43$, so the orbital is $1/(1+0.43^2)=85\%$ d and $15\%$ ligand. This is why it is still reasonable to speak of "d electrons".

## Pi donors and pi acceptors

Many ligands have a second set of orbitals, perpendicular to the metal-ligand axis. These have the right shape to mix with $t_{2g}$. Each $t_{2g}$ orbital meets four ligands, in a plane, and so couples with strength $V=2V_\pi$, by the same sum of squares ($4\times1^2$). There are two cases.

**π donors.** The ligand π orbitals are *full* and lie below the d level, like the lone pairs of a halide ion. Mixing pushes $t_{2g}$ up; it becomes antibonding, $t_{2g}^*$. The $e_g^*$ level is not affected, so $\Delta_o$ *shrinks*. With filled orbitals $6.0\unit{eV}$ below and $V_\pi=0.5\unit{eV}$, $t_{2g}$ rises by $0.16\unit{eV}$, and the splitting falls from $128$ to $112\unit{kJ/mol}$.

**π acceptors.** The ligand has *empty* orbitals above the d level. In $\mathrm{CO}$ and $\mathrm{CN^-}$ they are the $\pi^*$ orbitals. Mixing now pushes $t_{2g}$ down, and $\Delta_o$ *grows*. With empty orbitals $5.0\unit{eV}$ above and $V_\pi=0.8\unit{eV}$, $t_{2g}$ falls by $0.47\unit{eV}$ and the splitting becomes $173\unit{kJ/mol}$.

The electrons in $t_{2g}$ are now shared with the ligand: the metal gives electron density back. This is **π back-donation**. It works together with the σ bond, in which the ligand gives and the metal receives, and each makes the other easier because charge does not accumulate on either side. It has a consequence that can be tested. The density enters an orbital that is antibonding between C and O, so the C–O bond should weaken and vibrate at lower frequency than in free $\mathrm{CO}$. In most neutral carbonyl complexes it does.

For weak mixing the two effects can be collected in one formula, with $e_\pi$ positive for donors and negative for acceptors:

$$
\Delta_o\approx3e_\sigma-4e_\pi .
$$

## The spectrochemical series explained

$$
\underbrace{\mathrm{I^-<Br^-<Cl^-<F^-}}_{\pi\ \text{donors}}<\underbrace{\mathrm{H_2O}}_{\text{weak donor}}<\underbrace{\mathrm{NH_3<en}}_{\sigma\ \text{only}}<\underbrace{\mathrm{NO_2^-<CN^-<CO}}_{\pi\ \text{acceptors}}
$$

The charge of the ligand does not decide its place. Halides come first because they are π donors, and also because the larger ones overlap poorly with the metal and give small $e_\sigma$. Ammonia has only the lone pair used in the σ bond. Water has a second lone pair and comes just before it. At the top are the ligands with low-lying $\pi^*$ orbitals.

**Two iron(II) complexes again.** $\mathrm{[Fe(H_2O)_6]^{2+}}$ is high spin, $t_{2g}^4e_g^{*2}$: two electrons sit in antibonding orbitals. $\mathrm{[Fe(CN)_6]^{4-}}$ is low spin, $t_{2g}^6$: all six are in orbitals that back-donation has made bonding, and none is antibonding. Going from the first to the second one expects shorter and stronger metal-ligand bonds. Crystal field theory gives part of this, since electrons in $e_g$ repel the ligands they point at, but it knows nothing of the bonding due to back-donation.

## Checks

- **Electron count.** In $\mathrm{[Cr(CO)_6]}$ chromium(0) has $6$ d electrons. With the $12$ of the ligands they make $18$, which fill the bonding and $t_{2g}$ orbitals and leave $e_g^*$ empty, with a large gap above. This is the root of the *eighteen-electron rule*.
- **No mixing.** If $V_\sigma=V_\pi=0$, all five d orbitals have the same energy, as in the free ion.
- **Distance.** Overlap decreases quickly with distance, so $\Delta_o$ falls when the bonds lengthen: the same trend as in the electrostatic model, with a different cause.
- **Direct evidence of sharing.** In the electron spin resonance of some complexes, the unpaired electron interacts with the magnetic nuclei of the *ligands*. It must spend part of its time there.

## Common mistakes and limits

- **Placing ligand electrons in $t_{2g}$.** The twelve σ electrons occupy the bonding orbitals. Only the metal d electrons go in the middle levels.
- **Confusing π donor with σ donor.** All ligands of the series donate σ electrons. The words "donor" and "acceptor" here refer to the π orbitals.
- **Expecting back-donation from every metal.** It needs electrons in $t_{2g}$ at sufficiently high energy. A $\mathrm{d^0}$ ion has none to give, and a high positive charge makes them hard to give.
- **Taking the diagram as a set of measured energies.** The order of the bonding levels varies from one complex to another, and with π ligands there are many more orbitals than those drawn.
- **Forgetting electron repulsion.** The levels are those of one electron. Spectra of ions with several d electrons need the interactions between them as well.

## Connections

The page gives a molecular basis to [crystal field theory](crystal-field-theory.md), using the mixing rules of [diatomic molecules](../../general-chemistry/chemical-bonding/molecular-orbitals-of-diatomic-molecules.md); *molecular symmetry in chemistry* shows how the combinations of the table are found in general. The *eighteen-electron rule* and *metal carbonyls* rest on back-donation, and *colour and electronic spectra of complexes* adds the transitions between ligand and metal orbitals, which only this picture can describe.
