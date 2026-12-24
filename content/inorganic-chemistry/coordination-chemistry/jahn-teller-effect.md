---
id: inorganic-chemistry/coordination-chemistry/jahn-teller-effect
title: "Jahn-Teller effect"
summary: "Why complexes with degenerate electron configurations distort, with copper(II) as the main example."
prerequisites: [inorganic-chemistry/coordination-chemistry/crystal-field-theory]
tags: [inorganic-chemistry, coordination-compounds, jahn-teller-effect, copper, degeneracy, molecular-distortion]
aliases: ["Effetto Jahn-Teller", "Distorsione di Jahn-Teller", "Teorema di Jahn-Teller"]
references:
  - title: "Jahn–Teller effect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Jahn%E2%80%93Teller_effect"
    license: "CC-BY-SA-4.0"
    note: "Theorem of 1937 and its exception for linear molecules, strong and weak cases, prevalence of elongation in copper(II) and its causes, surface with a circular valley, dynamic effect."
  - title: "EXAFS Study on the Coordination Chemistry of the Solvated Copper(II) Ion in a Series of Oxygen Donor Solvents"
    author: "Ingmar Persson, Daniel Lundberg, Éva G. Bajnóczi, Konstantin Klementiev, Justus Just, Kajsa G. V. Sigfridsson Clauss"
    url: "https://doi.org/10.1021/acs.inorgchem.0c00403"
    license: "CC-BY-4.0"
    note: "Survey of 139 crystal structures of hexaaquacopper(II): mean Cu-O 1.981 and 2.332 angstrom, 105 regular elongated; distances in solution and the debate about them."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Six equal water molecules around a metal ion should sit at the corners of a regular octahedron, all at the same distance. Around nickel(II) and zinc(II) they do so, to a good approximation. Around copper(II), which stands between the two in the periodic table, they usually do not: four are close, at about $198\unit{pm}$, and two on opposite sides are much farther, at about $233\unit{pm}$. The ligands are identical, so the asymmetry must come from the metal.

It comes from an electron that has a choice. In a regular octahedron copper(II) has two orbitals of exactly equal energy and only three electrons to put in them. The **Jahn-Teller effect** is what follows: the complex changes shape so that the choice disappears, and gains energy by doing so.

## The idea in words

Think of a pencil balanced on its tip. The position is symmetric, but any small tilt lowers the energy, and the pencil falls to one side. A symmetric complex with a **degenerate** electronic state (several states of equal energy because the electrons can be placed in equivalent ways) is in a similar position. In one of the states the electrons push the ligands unequally. The ligands move, the energies of the states separate, and the electrons settle in the lower one.

The theorem was proved by Hermann Jahn and Edward Teller in 1937: *a non-linear molecule in an orbitally degenerate electronic state is not stable in its symmetric shape; there is always a distortion that removes the degeneracy and lowers the energy.* Linear molecules are the exception. Degeneracy due only to spin is a separate matter: with an odd number of electrons, a twofold degeneracy always remains, and no change of shape can remove it.

## Copper(II): what the distortion does to the levels

Copper(II) is $\mathrm{d^9}$. In an [octahedral field](crystal-field-theory.md) its configuration is $t_{2g}^6e_g^3$. The three $e_g$ electrons can be arranged in two ways, $(d_{z^2})^2(d_{x^2-y^2})^1$ or $(d_{z^2})^1(d_{x^2-y^2})^2$, with the same energy.

Now pull the two ligands on the $z$ axis outward and push the other four in slightly.

- $d_{z^2}$ points mostly at the ligands that move away. Its energy falls by $\delta/2$.
- $d_{x^2-y^2}$ points at the four that approach. Its energy rises by $\delta/2$.
- In the same way, $d_{xz}$ and $d_{yz}$ fall a little and $d_{xy}$ rises, but these orbitals point between the ligands and the splitting is much smaller. All three are full, and to first order the shifts cancel.

Here $\delta$ is the gap between the two $e_g$ levels. Two electrons go down and one goes up, so the electronic energy changes by

$$
2\left(-\frac\delta2\right)+1\left(+\frac\delta2\right)=-\frac\delta2 .
$$

The gain exists because the level is *unevenly* filled. With two electrons in each orbital ($\mathrm{d^{10}}$, zinc) or one in each (high-spin $\mathrm{d^8}$, nickel) the sum is zero.

![Left: d levels of an ion with nine electrons in a regular octahedron and after elongation along z; the upper level splits by delta, and two electrons go down while one goes up. Right: energy of the two electronic states against the distortion in the linear model, with the parameters used in the text for hexaaquacopper(II). The states cross at the regular octahedron. The solid curve has its minimum with a long axis, 35 kJ/mol below the crossing; from there the dashed state lies 138 kJ/mol higher.](../../../figures/inorganic-chemistry/coordination-chemistry/jahn-teller-splitting-and-energy.svg)

## Why there is always a gain: a model

Measure the distortion with a single coordinate $Q$, positive for elongation. If the axial ligands move outward by $2q$ and the four equatorial ones inward by $q$, define

$$
Q=\sqrt{2(2q)^2+4q^2}=\sqrt{12}\,q ,
$$

the length of the displacement vector of all six ligands. The mean distance does not change. Two contributions matter.

**The bonds act as springs.** They resist any departure from the regular shape with an elastic energy $\frac12KQ^2$, where $K$ is a force constant in $\mathrm{N/m}$. For small $Q$ this is of *second* order.

**The electrons gain.** The splitting $\delta$ grows in proportion to $Q$, a *first* order effect: elongation by a small amount lowers one level, compression by the same amount lowers the other. Call the energy of the two states $\mp AQ$, with $A>0$, a force. Then

$$
E_\mp(Q)=\tfrac12KQ^2\mp AQ .
$$

Near $Q=0$ a linear term always beats a quadratic one, however stiff the springs. This is the heart of the theorem. Setting $\dd E_-/\dd Q=KQ-A=0$ gives the minimum:

$$
Q_0=\frac AK,\qquad E_\text{JT}=E(0)-E_-(Q_0)=\frac{A^2}{2K} .
$$

At the minimum the electronic gain is $AQ_0=A^2/K$, twice $E_\text{JT}$: half of it is spent on deforming the bonds. The other state lies above by

$$
\delta=2AQ_0=\frac{2A^2}K=4E_\text{JT} .
$$

**Units.** $A^2/K$ has the units $\mathrm{N^2/(N/m)=N\,m=J}$, as it should.

If the level is not degenerate, symmetry forbids the linear term in $Q$: elongation along $z$ and its opposite cannot have opposite first-order effects on a state that treats all axes alike. Then $A=0$ and the octahedron is a true minimum with respect to this term.

## Worked example: hexaaquacopper(II)

In the crystal structures that contain $\mathrm{[Cu(H_2O)_6]^{2+}}$ with the regular elongated shape, the mean Cu–O distances are $198.1\unit{pm}$ (four) and $233.2\unit{pm}$ (two).

*Size of the distortion.* The mean of the six distances is $(4\times198.1+2\times233.2)/6=209.8\unit{pm}$. The axial ligands are $23.4\unit{pm}$ beyond it and the equatorial ones $11.7\unit{pm}$ inside, so $q=11.7\unit{pm}$ and $Q_0=\sqrt{12}\times11.7=40.5\unit{pm}$.

*Energy.* Take $K=70\unit{N/m}$, an assumed value of the size usual for metal-water bonds of a $+2$ ion. Then

$$
E_\text{JT}=\tfrac12KQ_0^2=\tfrac12\times70\times(4.05\times10^{-11})^2=5.7\times10^{-20}\unit{J},
$$

or about $35\unit{kJ/mol}$, and $\delta=4E_\text{JT}\approx138\unit{kJ/mol}$.

*Check.* A photon of this energy has a wavelength of about $860\unit{nm}$, at the border between red and infrared. Copper(II) in water absorbs there and in the red, which makes its solutions blue. The model is rough, and a band contains other transitions too, but the size is right. The [hydration enthalpies](crystal-field-theory.md) agree in direction: copper(II) is about $17\unit{kJ/mol}$ more stable in water than the average splitting of its neighbours would suggest.

## Which ions distort?

The strength depends on *which* level is unevenly filled. The $e_g$ orbitals point at the ligands, so their energy responds strongly to a movement. The $t_{2g}$ orbitals respond weakly.

| Effect | Uneven level | Octahedral configurations |
|---|---|---|
| strong | $e_g$ | high-spin $\mathrm{d^4}$, low-spin $\mathrm{d^7}$, $\mathrm{d^9}$ |
| weak | $t_{2g}$ | $\mathrm{d^1}$, $\mathrm{d^2}$, low-spin $\mathrm{d^4}$ and $\mathrm{d^5}$, high-spin $\mathrm{d^6}$ and $\mathrm{d^7}$ |
| none | — | $\mathrm{d^3}$, high-spin $\mathrm{d^5}$, low-spin $\mathrm{d^6}$, high-spin $\mathrm{d^8}$, $\mathrm{d^{10}}$ |

Common ions of the first row are copper(II) for $\mathrm{d^9}$, and chromium(II) and manganese(III) for high-spin $\mathrm{d^4}$. In the weak cases the distortion is often too small to be seen in a structure.

**Elongation or compression?** The theorem says that something must happen, not what. In the linear model the two choices are equally good, as the symmetric curves of the figure show. In copper(II) elongation is overwhelmingly preferred. Two causes are recognised: it costs less to stretch a bond than to compress it by the same amount, and the filled $d_{z^2}$ orbital can lower its energy further by mixing with $4s$.

## Three equivalent directions, and motion

Nothing distinguishes the $z$ axis from $x$ and $y$. A copper complex has three equivalent elongated shapes, separated by low barriers. The energy, drawn against the two coordinates needed to describe all these distortions, has the form of a hat with a circular valley around a central peak, and three slight hollows along the valley.

If the complex stays in one hollow, the effect is **static** and a diffraction experiment sees two distances. If it passes quickly from one to another, the effect is **dynamic**, and methods that take an average over time or over many complexes see six equal ligands. A few copper(II) structures that look like regular octahedra are suspected of being such averages.

In a liquid the picture is less certain. A study by X-ray absorption of copper(II) in water found the four near oxygens at about $196\unit{pm}$ and the two axial ones at *different* distances, near $215$ and $232\unit{pm}$. Other studies propose five neighbours. The four short bonds are agreed on; the rest is still discussed.

## Consequences in chemistry

- **Loose axial ligands.** Weakly held at a long distance, they are exchanged very rapidly. With ammonia in water copper(II) readily binds four molecules in a plane, and the fifth and sixth only with difficulty.
- **Extra stability.** Copper(II) complexes with ligands that suit a planar arrangement are often more stable than those of its neighbours nickel and zinc.
- **Spectra.** The band of titanium(III), $\mathrm{d^1}$, is lopsided. The ground state distorts little, but the excited state $t_{2g}^0e_g^1$ has an uneven $e_g$ level and is split.

## Common mistakes and limits

- **Counting only unpaired electrons.** High-spin $\mathrm{d^5}$ has five and does not distort. What counts is uneven occupation of a degenerate level.
- **Expecting every distorted complex to be a Jahn-Teller case.** Different ligands, crystal packing and rigid chelates also produce unequal bonds.
- **Forgetting that half the gain is lost.** The stabilisation is $\delta/4$, not $\delta/2$.
- **Trusting the linear model for large distortions.** Here the bonds change by more than $10\%$, and real springs are not harmonic so far from equilibrium.
- **Reading the theorem as a prediction of size.** It proves an instability. The distortion may be smaller than the zero-point vibration.

## Connections

The effect adds one step to [crystal field theory](crystal-field-theory.md): not only do ligands split the d levels, the d electrons also move the ligands. *Ligand field theory* explains why $e_g$ is so sensitive, since it is antibonding. *Colour and electronic spectra of complexes* shows the broad bands that result, and *stability constants and the chelate effect* contains the special place of copper(II) in the Irving-Williams series. A related instability turns square cyclobutadiene into a rectangle.
