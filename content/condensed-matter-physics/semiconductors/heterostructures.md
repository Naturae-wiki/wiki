---
id: condensed-matter-physics/semiconductors/heterostructures
title: Heterostructures
summary: Interfaces between different semiconductors with band offsets that confine carriers and enable engineered devices.
prerequisites:
  - condensed-matter-physics/semiconductors/pn-junction
tags: [condensed-matter, semiconductors, heterojunction, band-offset, epitaxy]
aliases: [eterostrutture, eterogiunzioni]
references:
  - title: Heterojunction
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Heterojunction
    license: CC-BY-SA-4.0
    note: "Checked the three alignment types, Anderson's rule and its limits, the 60:40 rule for GaAs/AlGaAs, growth methods and Kroemer's 1963 laser proposal."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In a [p-n junction](pn-junction.md) an electric field pushes electrons and holes in opposite directions, because their charges are opposite. If the crystal itself changes along the way, from one semiconductor to another, the band edges change too, and this can push electrons and holes in the *same* direction. A crystal made of layers of different semiconductors is a **heterostructure**, and each interface is a **heterojunction**. A junction inside one material, such as the p-n junction of the previous page, is called a homojunction. Heterostructures let us choose, layer by layer, where the carriers can go.

## The idea in words

Every semiconductor has its own gap. Where two of them meet, the edges of the conduction and valence bands must jump by certain amounts, the **band offsets**. For an electron near the bottom of the conduction band, a jump upwards is a wall and a jump downwards is a drop. A thin layer of a small-gap material between two layers with a larger gap can therefore be a trap for electrons, for holes or for both.

The jump occurs within a few atomic layers and exists without any doping. This distinguishes it from the band bending of a p-n junction, which extends over tens or hundreds of nanometres and is caused by charged impurities.

![Left: three alignments for a layer B between layers A. In type I electrons and holes both collect in B; in type II they collect in different layers; in type III the conduction edge of B lies below the valence edge of A. Right: bound states of electrons in 10 nm of GaAs between AlGaAs barriers, at 31, 122 and 250 meV, with their wave functions reaching into the barriers](../../../figures/condensed-matter-physics/semiconductors/band-alignments-and-well-levels.svg)

## Precise statement

Let materials A and B have gaps $E_g^A$ and $E_g^B$. At the interface define the offsets as differences between the band edges on its two sides, in electronvolts:

$$
\Delta E_c = E_c^A-E_c^B,\qquad \Delta E_v = E_v^B-E_v^A .
$$

Since $E_g = E_c-E_v$ in each material, they always satisfy

$$
\Delta E_c+\Delta E_v = E_g^A-E_g^B .
$$

Three arrangements are possible.

- **Type I, or straddling:** with A the material of larger gap, $\Delta E_c>0$ and $\Delta E_v>0$. The gap of B lies inside that of A. Electrons and holes both prefer B. GaAs between layers of $\mathrm{Al}_x\mathrm{Ga}_{1-x}\mathrm{As}$ is the standard example.
- **Type II, or staggered:** the offsets have opposite signs, but the gaps still overlap. Electrons prefer one material and holes the other. A single layer of $\mathrm{MoSe_2}$ on one of $\mathrm{WSe_2}$ behaves in this way.
- **Type III, or broken gap:** the conduction edge of one material lies below the valence edge of the other. In InAs/GaSb the valence band of GaSb reaches above the bottom of the conduction band of InAs.

**Where the offsets come from.** The oldest estimate, *Anderson's rule*, aligns the two materials through the energy of an electron at rest in the vacuum outside. It gives $\Delta E_c = \chi_B-\chi_A$, where the electron affinity $\chi$ is the energy released when an electron from the vacuum enters the conduction band. The rule ignores the rearrangement of charge in the bonds at the interface, and it is not reliable in detail. In practice offsets are measured or calculated for each pair.

## Conditions at the interface

**Electrostatics.** Band offsets add to the slow bending caused by charge. The electric potential $\varphi$ is continuous and, without a sheet of charge at the interface, so is $\varepsilon\,\dd\varphi/\dd x$, where $\varepsilon$ is the permittivity. The depletion calculation of the p-n junction can be repeated on each side with its own $\varepsilon$. In equilibrium the chemical potential is again uniform.

**Wave functions.** In a thin layer the electron must be treated as a wave. In a material where the band edge varies slowly, it obeys a Schrödinger equation with the effective mass $m(x)$ and the band edge as potential energy:

$$
-\frac{\hbar^2}2\frac{\dd}{\dd x}\left(\frac1{m(x)}\frac{\dd\psi}{\dd x}\right)+E_c(x)\,\psi = E\,\psi .
$$

Here $\psi$ is the **envelope function**, which varies slowly on the scale of the atoms. Integrate the equation over a short interval of length $\delta$ around the interface. The terms without derivatives contribute an amount proportional to $\delta$, which vanishes as $\delta\to0$. So the following two quantities are continuous:

$$
\psi\qquad\text{and}\qquad\frac1m\frac{\dd\psi}{\dd x} .
$$

The second condition also makes the probability current, $(\hbar/m)\,\mathrm{Im}(\psi^*\,\dd\psi/\dd x)$, the same on both sides. No electrons are lost at the interface.

**Bound states.** Let the B layer have thickness $L$, mass $m_B$ and $E_c = 0$. In the A layers the mass is $m_A$ and $E_c = \Delta E_c$. For $0<E<\Delta E_c$ define $K = \sqrt{2m_BE}/\hbar$ and $q = \sqrt{2m_A(\Delta E_c-E)}/\hbar$. Even solutions are $\cos Kx$ inside and $e^{-q|x|}$, times a constant, outside. Dividing the second condition by the first at $x = L/2$ gives

$$
\frac K{m_B}\tan\frac{KL}2 = \frac q{m_A},
$$

and odd solutions give $-\dfrac K{m_B}\cot\dfrac{KL}2 = \dfrac q{m_A}$. Only certain energies satisfy these equations.

## Worked example: GaAs and AlGaAs

Measurements at $4.2\unit K$ give, for aluminium fractions $x$ below $0.42$, $\Delta E_c = 0.87x\unit{eV}$ and $\Delta E_v = 0.57x\unit{eV}$, a ratio close to $60:40$. For $x = 0.3$ the offsets are $0.261\unit{eV}$ and $0.171\unit{eV}$. We use them at $300\unit K$ too, where they are somewhat uncertain.

**Trapping electrons.** At $300\unit K$ the step $\Delta E_c$ is $10.1\,k_\text{B}T$. At low density, the ratio of electron densities on the two sides of the step is about $e^{-10.1} = 4\times10^{-5}$ (ignoring the difference between the masses). A thick GaAs layer between two AlGaAs layers, a **double heterostructure**, thus keeps injected electrons and holes together, where they can recombine and emit light. Herbert Kroemer proposed lasers of this kind in 1963. The AlGaAs also has a larger gap, so it does not absorb the light.

**Levels in a thin layer.** Take $L = 10\unit{nm}$, $m_B = 0.067\,m_e$ and $m_A = 0.092\,m_e$. Solving the two equations numerically gives three levels, at $31$, $122$ and $250\unit{meV}$. In the lowest one, $3\%$ of the probability lies in the barriers. Perfectly hard walls would give $\pi^2\hbar^2/2m_BL^2 = 56\unit{meV}$ for that level: the finite step lowers it by almost half.

**A better bipolar transistor.** The page on *semiconductor devices* gives the current gain of a homojunction transistor as $\beta = D_BN_Ew_E/D_EN_Bw_B$. It comes from the ratio between electrons injected into the base and holes injected into the emitter. The hole current is proportional to $n_i^2$ *in the emitter*, and $n_i^2\propto e^{-E_g/k_\text{B}T}$. An emitter with a gap larger by $\Delta E_g$ thus suppresses the holes by $e^{-\Delta E_g/k_\text{B}T}$. If the interface is abrupt, the electrons must also pass a spike of height up to $\Delta E_c$, and the net gain in $\beta$ is about $e^{\Delta E_v/k_\text{B}T}$. For $\Delta E_v = 0.171\unit{eV}$ this factor is about $750$.

The designer can spend this factor on doping. With $N_E = 10^{23}\unit{m^{-3}}$ in the emitter, $N_B = 10^{25}\unit{m^{-3}}$ in the base, equal widths and $D_B/D_E = 6.7$, a homojunction would have the useless gain $0.07$. The heterojunction raises it to about $50$, and the heavily doped base has a low resistance, which helps at high frequency.

## Checks

**Dimensions.** $K/m$ and $q/m$ have the same units, and $KL$ is a pure number. The equation for the levels is consistent.

**Equal materials.** For $\Delta E_c = \Delta E_v = 0$ the exponential factors become $1$, and the homojunction results return.

**High barrier.** For $\Delta E_c\to\infty$, $q\to\infty$. Then $\tan(KL/2)\to\infty$, so $KL = \pi$ for the lowest level, which is the hard-wall formula.

**Thick layer.** For $L = 100\unit{nm}$ the lowest level is at $0.5\unit{meV}$, far below $k_\text{B}T = 26\unit{meV}$ at room temperature. Quantization is then invisible, and the layer acts as a simple trap.

## Making them

The two crystals must fit together. If their lattice constants differ, the thin layer is strained, and above a critical thickness the strain is released by dislocations, which act as traps. GaAs and AlAs are a fortunate pair: their lattice constants, near $0.565\unit{nm}$, differ by less than $0.2\%$. Layers are grown by molecular beam epitaxy or by chemical vapour deposition, with a thickness controlled almost to one atomic layer. Sheets held together by weak van der Waals forces, such as $\mathrm{MoSe_2}$ and $\mathrm{WSe_2}$, can instead be stacked with much less concern for the match.

## Common mistakes and limits

- **Confusing offset and band bending.** The offset is a property of the two materials and their interface. The bending depends on doping and voltage.
- **Assuming that the smaller gap always traps both carriers.** This is true only of type I.
- **Requiring $\dd\psi/\dd x$ to be continuous.** With different masses it is $\psi'/m$. Otherwise the current would not be conserved.
- **Splitting the gap difference equally.** The division is specific to each pair of materials.
- **Pushing the envelope function too far.** It assumes layers of many atoms and simple parabolic bands. It is doubtful for layers of a few atomic planes, and the valence band needs several coupled envelopes.

## Connections

Heterostructures extend the [p-n junction](pn-junction.md) to more than one material, and use the same [doping](doping.md) and electrostatics. *Quantum wells* studies the levels found here and their effect on light. If donors are placed only in the material with the larger gap, their electrons fall into the other one, away from the ions that would scatter them. They form a *two-dimensional electron gas*, in which the *integer quantum Hall effect* is studied.
