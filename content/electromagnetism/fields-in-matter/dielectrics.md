---
id: electromagnetism/fields-in-matter/dielectrics
title: Dielectrics
summary: Insulating materials that polarize linearly in a field, characterized by susceptibility and permittivity.
prerequisites:
- electromagnetism/fields-in-matter/electric-displacement
tags: [electromagnetism, fields-in-matter, dielectrics, permittivity, susceptibility, capacitors]
aliases: [dielettrici, materiali dielettrici, costante dielettrica]
references:
- title: Clausius–Mossotti relation
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Clausius%E2%80%93Mossotti_relation
  license: CC-BY-SA-4.0
  note: Checked the quantities it links, the unit of the polarizability, that it holds for gases at low density and fails for permanent dipoles, and the link with the refractive index.
- title: Relative permittivity
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Relative_permittivity
  license: CC-BY-SA-4.0
  note: Checked the values for air, plastics, glass and barium titanate, and those of water at 20 and 100 degrees Celsius and for visible light.
- title: Dielectric strength
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Dielectric_strength
  license: CC-BY-SA-4.0
  note: Checked the definition and the breakdown fields of air, polystyrene and mica.
- title: Electric displacement field
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Electric_displacement_field
  license: CC-BY-SA-4.0
  note: Checked the linear relations between P, D and E and the effect of filling a capacitor at fixed charge or at fixed voltage.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Slide a sheet of plastic between the plates of a charged, isolated capacitor and the voltage falls. Pull it out and the voltage comes back. The plastic has not taken any charge away. Its molecules have become small dipoles, lined up with the field, and the charge that appears on its two faces partly hides the charge on the plates.

An insulator used in this way is called a **dielectric**. The general description of polarized matter leaves one question open: given the field, how large is the polarization? For most insulators, in fields that are not too strong, the answer is the simplest possible one: twice the field gives twice the polarization. One number per material then does all the work. It says by what factor the material weakens a field, and it tells by how much the capacitor improves.

## The linear law

A dielectric is **linear and isotropic** if its [polarization](polarization.md) is proportional and parallel to the electric field at the same point:

$$
\vec P = \varepsilon_0\chi\,\vec E
$$

The number $\chi$, without units, is the **electric susceptibility**. In this law $\vec E$ is the *total* field inside the material, including the part made by the bound charges themselves, and not the field that was there before the material was put in.

Insert the law in the definition of the [electric displacement](electric-displacement.md):

$$
\vec D = \varepsilon_0\vec E + \vec P = \varepsilon_0(1 + \chi)\vec E = \varepsilon\vec E
$$

The constant $\varepsilon = \varepsilon_0\varepsilon_r$ is the **permittivity** of the material, in $\mathrm{F/m} = \mathrm{C/(V\,m)}$ like $\varepsilon_0$, and

$$
\varepsilon_r = 1 + \chi
$$

is its **relative permittivity**, also called the dielectric constant. In vacuum $\chi = 0$ and $\varepsilon_r = 1$. In a static field $\chi$ is positive for ordinary matter, so $\varepsilon_r > 1$: air has $1.0006$, PTFE $2.1$, polystyrene about $2.5$, Pyrex glass about $4.7$. Liquid water, whose molecules have a permanent dipole moment, reaches $80$ at $20\,^\circ\mathrm C$, and barium titanate more than a thousand.

## How a dielectric weakens the field

**Where the bound charge is.** In a homogeneous dielectric, $\chi$ is the same everywhere and $\vec P = \frac{\chi}{1 + \chi}\vec D$. Taking the divergence and using $\nabla\cdot\vec D = \rho_\text{f}$,

$$
\rho_\text{b} = -\nabla\cdot\vec P = -\frac{\chi}{1 + \chi}\,\rho_\text{f} = -\left(1 - \frac{1}{\varepsilon_r}\right)\rho_\text{f}
$$

Where there is no free charge inside the material there is no bound charge either: it all sits on the surfaces. Where there is free charge, bound charge of the opposite sign gathers round it and leaves a net charge $\rho_\text{f}/\varepsilon_r$.

**Dielectric filling all the space around the charges.** Then $\nabla\cdot\vec E = \rho_\text{f}/\varepsilon$ and $\nabla\times\vec E = 0$. These are the equations of the vacuum with $\varepsilon_0$ replaced by $\varepsilon$, so every field is that of the vacuum divided by $\varepsilon_r$. For a point charge $q$,

$$
\vec E = \frac{1}{4\pi\varepsilon_0\varepsilon_r}\,\frac{q}{r^2}\,\vers r
$$

This is one reason why salt dissolves in water: at distances of many molecules, the attraction between its ions is about 80 times weaker than in vacuum.

**In a capacitor.** Plates of area $A$ and distance $d$, with free charge density $\sigma_\text{f} = Q/A$, have $D = \sigma_\text{f}$ whatever uniform layers lie between them. With a dielectric filling the gap, $E = \sigma_\text{f}/\varepsilon$, the voltage is $V = Ed = Qd/(\varepsilon A)$ and the capacitance is

$$
C = \frac QV = \frac{\varepsilon_0\varepsilon_rA}{d} = \varepsilon_rC_0
$$

where $C_0$ is the value in vacuum.

## The shape matters: a dielectric sphere

Division by $\varepsilon_r$ is not a general rule. Put a dielectric sphere in a uniform applied field $\vec E_0$ and *suppose* that it becomes uniformly polarized. The bound charges of a uniformly polarized sphere make a field $-\vec P/3\varepsilon_0$ inside it, so the total is

$$
\vec E = \vec E_0 - \frac{\vec P}{3\varepsilon_0} = \vec E_0 - \frac\chi3\,\vec E
$$

Solving for $\vec E$ and using $\chi = \varepsilon_r - 1$,

$$
\vec E = \frac{\vec E_0}{1 + \chi/3} = \frac{3}{\varepsilon_r + 2}\,\vec E_0
$$

This field is uniform, so by the linear law $\vec P$ is uniform too: the assumption is consistent. Since the [solution is unique](../boundary-value-problems/uniqueness-theorems.md), it is the right one. A flat slab across the field has instead the bound-charge field $-\vec P/\varepsilon_0$, which leads to $E = E_0/\varepsilon_r$. A long needle along the field has its bound charge only at the far ends, and inside $E \approx E_0$.

![Left: lines of D near a sphere with relative permittivity 4 in a uniform field. The sphere draws the lines in; inside they are straight. There D is twice its value far away (in this plane the lines are only 1.4 times closer, because they also crowd together in the direction not drawn), while E is half the applied field. The signs mark the bound charge. Right: field inside a needle, a sphere and a slab, divided by the applied field. The same material weakens the field by different amounts depending on its shape](../../../figures/electromagnetism/fields-in-matter/dielectric-sphere-and-shapes.svg)

## From one molecule to the material

In an atom or molecule without a permanent dipole the field induces a moment $\vec p = \alpha\vec E_\text{loc}$, where $\alpha$ is the **polarizability** (in $\mathrm{C\,m^2/V}$) and $\vec E_\text{loc}$ the field acting on that molecule. With $N$ molecules per unit volume, $\vec P = N\alpha\vec E_\text{loc}$.

In a dilute gas the neighbours are far away, $\vec E_\text{loc} \approx \vec E$ and $\chi = N\alpha/\varepsilon_0$. In dense matter they aren't. The molecule feels the average field $\vec E$ *without* the contribution of its own immediate surroundings, treated as smooth matter. Cut out in thought a small sphere around it: that sphere of smooth matter contributes $-\vec P/3\varepsilon_0$, so removing it leaves $\vec E + \vec P/3\varepsilon_0$. The actual molecules in the sphere are then put back one by one. In a cubic crystal or a disordered fluid their fields at the centre add up to zero on average. Hence

$$
\vec E_\text{loc} = \vec E + \frac{\vec P}{3\varepsilon_0}
$$

Put this into $\vec P = N\alpha\vec E_\text{loc}$ with $\vec P = \varepsilon_0\chi\vec E$ and divide by $\varepsilon_0\vec E$:

$$
\chi = \frac{N\alpha}{\varepsilon_0}\left(1 + \frac\chi3\right)\quad\Rightarrow\quad \frac{N\alpha}{3\varepsilon_0} = \frac{\chi}{3 + \chi} = \frac{\varepsilon_r - 1}{\varepsilon_r + 2}
$$

This is the **Clausius-Mossotti relation**. It links something measured in the laboratory, $\varepsilon_r$, to a property of a single molecule. For $\chi \ll 1$ it returns the result for a gas.

**Numbers.** The model atom of the [polarization](polarization.md) page has $\alpha = 4\pi\varepsilon_0a^3$. With $a = 0.1\unit{nm}$ and the density of a gas, $N = 2.5\times10^{25}\unit{m^{-3}}$, $\chi = 4\pi Na^3 = 3.1\times10^{-4}$. Pack the same atoms as in a liquid, with $N = 2\times10^{28}\unit{m^{-3}}$: then $N\alpha/3\varepsilon_0 = 0.084$ and $\varepsilon_r = 1.27$, against $1.25$ if the local correction is ignored.

## Energy

Charging a capacitor to $Q$ takes the work $\int_0^Q(Q'/C)\,\dd Q' = Q^2/2C$. With $Q = DA$ and $C = \varepsilon A/d$ this is $\frac{D^2}{2\varepsilon}Ad$, so in a linear dielectric the energy per unit volume is

$$
u = \frac{D^2}{2\varepsilon} = \tfrac12\varepsilon E^2 = \tfrac12\vec D\cdot\vec E
$$

It includes the energy spent in stretching the molecules. At given $E$ it is $\varepsilon_r$ times the value in vacuum.

## Worked example: inserting a slab

Plates of $100\unit{cm^2}$ at $1.0\unit{mm}$ have $C_0 = 88.5\unit{pF}$. A slab with $\varepsilon_r = 5.0$ fills the gap, so $C = 443\unit{pF}$. Start each time from $100\unit V$, $Q_0 = 8.85\unit{nC}$ and energy $0.443\unit{\mu J}$.

**Battery disconnected.** $Q$ is fixed. The voltage falls to $20\unit V$ and the field from $1.0\times10^5$ to $2.0\times10^4\unit{V/m}$. The bound charge on each face is $(1 - 1/5)Q_0 = 7.08\unit{nC}$. The energy falls to $0.089\unit{\mu J}$. The missing $0.354\unit{\mu J}$ is work done by the field, which pulls the slab in.

**Battery connected.** $V$ is fixed, and so is the field. The charge grows to $44.3\unit{nC}$ and the energy to $2.21\unit{\mu J}$, a gain of $1.77\unit{\mu J}$. The battery has supplied $V\Delta Q = 3.54\unit{\mu J}$, twice as much; the other half is again work done on the slab. The slab is pulled in both times, although the stored energy goes down in one case and up in the other.

**Half filled.** If the slab is only $0.50\unit{mm}$ thick, $D$ is the same in both layers and the voltages add: $V = \frac{D}{\varepsilon_0}\left(\frac d2 + \frac{d}{2\varepsilon_r}\right)$. So $C = C_0/(0.5 + 0.1) = 1.67\,C_0$, far less than half the full gain. A thin air gap spoils a good dielectric.

## Checks and limiting cases

- **No material.** $\varepsilon_r = 1$ gives back every vacuum formula.
- **Very large $\varepsilon_r$.** Inside the slab and the sphere $E \to 0$, as in a *conductor*, and the bound charge hides the free charge completely.
- **Boundary between two dielectrics.** With no free charge, $\varepsilon_1E_{1n} = \varepsilon_2E_{2n}$ and $E_{1t} = E_{2t}$. Dividing, $\tan\theta_1/\tan\theta_2 = \varepsilon_1/\varepsilon_2$ for the angles from the normal: field lines bend away from the normal on entering the material with larger $\varepsilon$.

## Common mistakes and limits

- **Using the applied field in $\vec P = \varepsilon_0\chi\vec E$.** The field is the total one inside.
- **Dividing by $\varepsilon_r$ for every shape.** It is right for a filled capacitor and for an unlimited medium, when the free charge is kept fixed. It is wrong for a sphere, and for a capacitor held at constant voltage, where the field does not change at all.
- **Mixing up permittivity and strength.** $\varepsilon_r$ says how much a material polarizes. The **dielectric strength** says what field it stands before it breaks down and conducts: about $3\unit{MV/m}$ for air, $20\unit{MV/m}$ for polystyrene, $118\unit{MV/m}$ for mica.
- **Taking $\varepsilon_r$ as a constant of nature.** It depends on temperature (for water it falls to about $56$ at $100\,^\circ\mathrm C$) and above all on frequency. The dipoles of water cannot follow the very rapid oscillation of visible light, where $\varepsilon_r$ is only $1.77$, the square of the refractive index.
- **Applying Clausius-Mossotti to water.** The relation assumes induced dipoles. Permanent ones, strongly bound to their neighbours, need a different theory.

Some crystals polarize along a direction different from $\vec E$, and $\chi$ becomes a tensor. *Ferroelectrics* keep a polarization with no field at all. In strong fields, such as those of lasers, $\vec P$ also contains terms in $E^3$ and, in some crystals, in $E^2$.

## Connections

This page adds a law for the material to the general relations for [electric displacement](electric-displacement.md) and [polarization](polarization.md). The linear law $\vec D = \varepsilon\vec E$ is one of the constitutive relations in *Maxwell's equations in matter*. Letting $\varepsilon$ depend on frequency leads to the *refractive index* and to *dispersion*, and the tensor $\varepsilon$ of a crystal explains *birefringence*.
