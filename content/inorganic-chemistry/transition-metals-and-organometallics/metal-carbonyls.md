---
id: inorganic-chemistry/transition-metals-and-organometallics/metal-carbonyls
title: "Metal carbonyls"
summary: "Bonding of carbon monoxide to metals by sigma donation and pi back-donation, seen in the C-O stretching frequency, and polynuclear carbonyls."
prerequisites: [inorganic-chemistry/transition-metals-and-organometallics/eighteen-electron-rule]
tags: [inorganic-chemistry, organometallic-chemistry, back-donation, infrared-spectroscopy, metal-clusters]
aliases: ["Metallocarbonili", "Carbonili metallici", "Complessi carbonilici"]
references:
  - title: "How pi back-donation quantitatively controls the CO stretching response in classical and non-classical metal carbonyl complexes"
    author: "Giovanni Bistoni, Sergio Rampino, Nicola Scafuri, Gianluca Ciancaleoni, Daniele Zuccaccia, Leonardo Belpassi, Francesco Tarantelli"
    url: "https://doi.org/10.1039/c5sc02971f"
    license: "CC-BY-3.0"
    note: "CO wavenumbers of free CO, hexacarbonylchromium and non-classical cations (not the rounded tetrahedral series); computed donation and back-donation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Carbon monoxide is a poor base. It hardly binds a proton in water, and it has almost no dipole moment. Yet it forms strong bonds with metals such as chromium, iron and nickel, and it does so when the metal is a *neutral atom*, with no positive charge to attract a lone pair.

The explanation is that the electrons move in both directions. $\mathrm{CO}$ gives a pair to the metal, and the metal returns electron density to empty orbitals of $\mathrm{CO}$. A compound in which $\mathrm{CO}$ is bound to a metal is a **metal carbonyl**. These compounds are the best place to study such two-way bonds, because the C–O vibration reports how much has been returned.

## The two parts of the bond

The frontier orbitals of $\mathrm{CO}$ have the right shapes for both.

- **σ donation.** The highest occupied orbital is a lone pair, mostly on carbon and directed away from oxygen. It overlaps an empty metal orbital that points along the axis. This is why $\mathrm{CO}$ binds through carbon, although oxygen is the more electronegative atom.
- **π back-donation.** The lowest empty orbitals are the two $\pi^*$, perpendicular to each other and also larger on carbon. They overlap filled metal orbitals of π symmetry, the $t_{2g}$ set of [ligand field theory](../coordination-chemistry/ligand-field-theory.md) in an octahedral complex.

The two flows help each other. Donation puts charge on the metal and raises its d electrons in energy, so they are returned more easily; back-donation removes that charge and lets the metal accept more. This is called **synergic** bonding.

The effects on the two bonds are opposite. Back-donation is bonding between M and C, and antibonding between C and O. As it grows, the M–C bond becomes shorter and stronger and the C–O bond longer and weaker. In terms of resonance, the structure $\mathrm{M{-}C{\equiv}O}$ mixes with $\mathrm{M{=}C{=}O}$.

![Left: schematic orbitals of the two flows, the carbon lone pair entering an empty metal orbital and a filled metal d orbital entering the empty antibonding pi orbital of carbon monoxide. Right: wavenumbers of the infrared-active C–O stretch against charge. The tetrahedral series from neutral tetracarbonylnickel to the cobalt anion and the iron dianion falls from about 2060 to 1890 and 1790; the cations of iridium(III) and mercury(II), squares, lie above the dashed line of free carbon monoxide at 2143.](../../../figures/inorganic-chemistry/transition-metals-and-organometallics/back-donation-and-co-frequency.svg)

## Reading the C–O stretch

Treat $\mathrm{CO}$ as two masses joined by a spring of force constant $k$ (in $\mathrm{N/m}$). With the reduced mass $\mu=m_\mathrm Cm_\mathrm O/(m_\mathrm C+m_\mathrm O)$, the frequency is $\frac1{2\pi}\sqrt{k/\mu}$ and the wavenumber

$$
\tilde\nu=\frac1{2\pi c}\sqrt{\frac k\mu},\qquad k=4\pi^2c^2\tilde\nu^2\mu ,
$$

where $c$ is the speed of light. A weaker bond has a smaller $k$ and absorbs at a lower wavenumber. For $\mathrm{^{12}C^{16}O}$, $\mu=6.856\unit{u}=1.1385\times10^{-26}\unit{kg}$. Free $\mathrm{CO}$ absorbs at $2143\unit{cm^{-1}}$, which gives $k=1855\unit{N/m}$.

**A series with the same shape and the same count.** Tetracarbonylnickel, $\mathrm{[Co(CO)_4]^-}$ and $\mathrm{[Fe(CO)_4]^{2-}}$ are tetrahedral, and all have $18$ electrons. Only the nuclear charge of the metal changes. The four C–O bonds give one infrared-active stretch, in which they do not all move in phase. Its wavenumbers, rounded because they shift by some tens of $\mathrm{cm^{-1}}$ with solvent and counter-ion, are:

| Complex | $\tilde\nu$ ($\mathrm{cm^{-1}}$) | effective $k$ ($\mathrm{N/m}$) | $k/k_\text{free}$ |
|---|---|---|---|
| free $\mathrm{CO}$ | $2143$ | $1855$ | $1$ |
| $\mathrm{[Ni(CO)_4]}$ | $2060$ | $1714$ | $0.92$ |
| $\mathrm{[Co(CO)_4]^-}$ | $1890$ | $1443$ | $0.78$ |
| $\mathrm{[Fe(CO)_4]^{2-}}$ | $1790$ | $1294$ | $0.70$ |

From nickel to iron the nucleus loses two protons, the d electrons are held less tightly, and more density reaches the $\pi^*$ orbitals. In the dianion the C–O spring has lost about $30\%$ of its stiffness.

**The general trends.** The wavenumber falls when the complex becomes more negative, and when the other ligands are good donors that are poor π acceptors: they enrich the metal, and the remaining $\mathrm{CO}$ must take the density. Replacing one $\mathrm{CO}$ by a phosphine lowers $\tilde\nu$ for this reason, and the size of the shift is used to compare phosphines.

## One molecule, several bands

The table uses one vibration of each molecule. In $\mathrm{[Cr(CO)_6]}$ the six C–O bonds do not vibrate separately: through the metal they are coupled, and they combine like the six σ orbitals of an octahedron. The three resulting modes have wavenumbers $2119$ ($a_{1g}$, one mode), $2027$ ($e_g$, two) and $2000\unit{cm^{-1}}$ ($t_{1u}$, three).

Only $t_{1u}$ changes the dipole moment, so only it absorbs in the infrared; the other two are seen in the Raman spectrum. The **number of infrared bands** thus carries information about symmetry. An octahedral $\mathrm{[M(CO)_4L_2]}$ has four active C–O stretches if the two ligands $\mathrm L$ are *cis*, and one if they are *trans*.

To know the strength of a single bond one must average over the modes. If coupling is expressed by constants between pairs of bonds, the sum of the six squared wavenumbers depends only on the individual $k$, because the trace of a matrix is the sum of its eigenvalues:

$$
\tilde\nu_0^2=\frac{2119^2+2\times2027^2+3\times2000^2}6,\qquad \tilde\nu_0=2029\unit{cm^{-1}} .
$$

This gives $k=1663\unit{N/m}$, $10\%$ below free $\mathrm{CO}$. The symmetric mode alone, at $2119$, would have suggested $2\%$, and the infrared one, at $2000$, $13\%$. The table above is therefore safe for comparing complexes of the same shape, less so for measuring the back-donation of one of them.

## Carbonyls that go the other way

In $\mathrm{[Hg(CO)_2]^{2+}}$ and $\mathrm{[Ir(CO)_6]^{3+}}$ the C–O stretch lies *above* that of free $\mathrm{CO}$, at $2279$ and at $2254$ to $2298\unit{cm^{-1}}$. They are called non-classical carbonyls. The high positive charge holds the d electrons tightly and back-donation is small. The charge also acts on $\mathrm{CO}$ itself: it pulls the bonding π electrons, which are nearer to oxygen, towards carbon. They become more evenly shared and the bond becomes stronger.

A shift to higher wavenumber does not prove that back-donation is *absent*. Calculations on many carbonyls find some even in cations with a shortened C–O bond; what follows the bond length closely is the amount of back-donation, while σ donation varies little and shows no clear correlation.

## Bridges and clusters

A carbonyl can also bind to two metals ($\mu_2$) or to three ($\mu_3$). It is still a two-electron ligand for the whole molecule, but it receives back-donation from every metal it touches. In neutral compounds, terminal groups usually absorb at about $1900$ to $2120\unit{cm^{-1}}$, those bridging two metals at about $1750$ to $1850$, and those bridging three lower still. The ranges shift with charge, so an absorption at $1800\unit{cm^{-1}}$ in an anion does not demonstrate a bridge.

The [eighteen-electron rule](eighteen-electron-rule.md) organises the polynuclear carbonyls. With $M$ metals and $N_\text{tot}$ electrons there should be $(18M-N_\text{tot})/2$ metal-metal bonds.

| Compound | $N_\text{tot}$ | Predicted bonds | Structure |
|---|---|---|---|
| $\mathrm{[Mn_2(CO)_{10}]}$ | $34$ | $1$ | two $\mathrm{Mn(CO)_5}$ units, no bridges |
| $\mathrm{[Co_2(CO)_8]}$ | $34$ | $1$ | two bridging $\mathrm{CO}$ in the solid |
| $\mathrm{[Fe_2(CO)_9]}$ | $34$ | $1$ | three bridging $\mathrm{CO}$ |
| $\mathrm{[Fe_3(CO)_{12}]}$ | $48$ | $3$ | triangle, two bridging $\mathrm{CO}$ |
| $\mathrm{[Os_3(CO)_{12}]}$ | $48$ | $3$ | triangle, no bridges |
| $\mathrm{[Ir_4(CO)_{12}]}$ | $60$ | $6$ | tetrahedron, no bridges |

The count cannot tell whether bridges are present, because moving a $\mathrm{CO}$ from one metal to a bridge leaves the total unchanged. The two forms are often close in energy: in solution $\mathrm{[Co_2(CO)_8]}$ also exists as isomers without bridges. When bridges are present, the "predicted bond" is a bookkeeping device. In $\mathrm{[Fe_2(CO)_9]}$ calculations find little direct bonding between the iron atoms, which are held together by the bridges.

## A check with isotopes

If the band near $2000\unit{cm^{-1}}$ really is a C–O stretch, changing the mass of carbon must move it by a predictable amount. With $\mathrm{^{13}C}$ the reduced mass becomes $7.172\unit u$, and at constant $k$ the wavenumber is multiplied by $\sqrt{6.856/7.172}=0.978$. Free $\mathrm{CO}$ should go from $2143$ to $2095\unit{cm^{-1}}$. A carbonyl band shifts by nearly the same factor; an M–H stretch in the same region would hardly move.

## Common mistakes and limits

- **"CO is a strong ligand because it is a strong base."** It is a weak σ donor. Its place in the spectrochemical series comes largely from its $\pi^*$ orbitals.
- **Confusing the two bonds.** A lower C–O wavenumber means a weaker C–O bond and, in a series of similar complexes, a *stronger* M–C bond.
- **Expecting stable neutral carbonyls of every metal.** A $\mathrm d^0$ centre has no d electrons to return.
- **Treating $k$ as exact.** The spring model ignores anharmonicity and the coupling with M–C stretching; the values are effective constants, good for comparisons.
- **Overlooking the hazard.** The same affinity for iron makes $\mathrm{CO}$ poisonous, since it binds to haemoglobin; volatile carbonyls are very toxic.

## Connections

The page applies the [eighteen-electron rule](eighteen-electron-rule.md) and the π acceptors of [ligand field theory](../coordination-chemistry/ligand-field-theory.md). Dinitrogen, $\mathrm{NO^+}$, cyanide and alkenes bind by the same two-way scheme in different proportions. *Reactions of organometallic complexes* uses the loss of $\mathrm{CO}$ and its insertion into metal-carbon bonds, and *homogeneous catalysis by metal complexes* puts them into cycles; *infrared spectroscopy* explains the selection rules used here.
