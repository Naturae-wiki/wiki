---
id: condensed-matter-physics/electrons-in-solids/fermi-surfaces
title: Fermi surfaces
summary: The surface in reciprocal space separating occupied from empty states at zero temperature, which controls metallic properties.
prerequisites:
  - condensed-matter-physics/electrons-in-solids/nearly-free-electron-model
tags: [condensed-matter, fermi-surface, metals, brillouin-zone, electrons-and-holes]
aliases: [superficie di Fermi, superfici di Fermi]
references:
  - title: Fermi surface
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fermi_surface
    license: CC-BY-SA-4.0
    note: Checked the definition, surfaces extending beyond the first zone, electron and hole pockets, and the measurement methods (quantum oscillations, photoemission, positron annihilation).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In the [free Fermi gas](free-fermi-gas.md) the occupied states at zero temperature fill a sphere of wave vectors. In a crystal the energies are bands $E_n(\vec k)$, and the region they fill need not be a sphere. Its boundary is the Fermi surface. A metal contains an enormous number of electrons, but those deep inside this surface cannot respond to a small disturbance, because all states near them are taken. Electrical conduction, the electronic heat capacity and the response to a magnetic field are decided at the surface. To know its shape is to know much of what makes one metal differ from another.

## The idea in words

Imagine pouring electrons into the bands, two for each allowed wave vector, always into the lowest free state. When all the electrons are used, stop and mark the energy reached. The states of exactly that energy form a surface in the space of wave vectors, with occupied states on one side and empty states on the other.

If the filling stops inside a gap, no state has that energy and there is no Fermi surface: the crystal is an insulator. If it stops inside one or more bands there is a surface, and the crystal is a metal. The surface may be a slightly deformed sphere, as in sodium. When it meets a boundary of the Brillouin zone it is distorted, and it may break up into separate sheets, some enclosing electrons and others enclosing empty states.

![Square lattice with two electrons per cell. Left: for free electrons the filled circle crosses the boundary of the first Brillouin zone. Middle: with a weak potential the first band has a pocket of empty states around the corner M, hatched. Right: the second band has pockets of electrons around the midpoints X of the edges. The two kinds of pocket have equal total area](../../../figures/condensed-matter-physics/electrons-in-solids/square-lattice-fermi-surface.svg)

## Precise statement

Let $E_F$ be the **Fermi energy**, the highest occupied energy at $T=0$. The **Fermi surface** is the set of wave vectors with

$$
E_n(\vec k)=E_F
$$

for some band $n$. Each band that crosses $E_F$ contributes its own **sheet**. Since $\vec k$ and $\vec k+\vec G$, with $\vec G$ a reciprocal lattice vector, label the same state, the surface repeats periodically in reciprocal space. We can draw it in the first Brillouin zone (reduced scheme), continue it from zone to zone (repeated scheme), or place successive bands in successive zones (extended scheme).

Three properties hold in general for electrons in a periodic potential.

**1. The enclosed volume is fixed by the electron density.** Let $\Omega$ be the volume of occupied states in $\vec k$-space, in $\mathrm{m^{-3}}$, summed over all bands, and $n_\text{e}$ the number of electrons per unit volume in those bands. Then

$$
n_\text{e}=\frac{2\,\Omega}{(2\pi)^3} .
$$

**2. The electron velocity is perpendicular to the surface.** On the surface $\vec v=\frac1\hbar\nabla_{\vec k}E_n$.

**3. The density of states at $E_F$ is an integral over the surface.** Per unit volume and unit energy, both spin directions included,

$$
g(E_F)=\frac1{4\pi^3\hbar}\oint\frac{\dd S}{|\vec v|} ,
$$

where $\dd S$ is an element of area in $\vec k$-space, in $\mathrm{m^{-2}}$.

## Derivation

**Volume.** In a crystal of volume $V$ the allowed wave vectors have density $V/(2\pi)^3$, as for the free gas. Each holds two electrons. Multiplying by $\Omega$ and dividing by $V$ gives the first property. A full band has $\Omega$ equal to the zone volume $(2\pi)^3/v_c$, with $v_c$ the volume of the primitive cell, and so holds two electrons per cell.

**Direction of the velocity.** The gradient of a function is perpendicular to its surfaces of constant value. Since $E_n$ is constant on the Fermi surface, $\nabla_{\vec k}E_n$ is normal to it, and it points towards higher energy, out of the occupied region.

**Density of states.** The surfaces of energy $E_F$ and $E_F+\dd E$ are separated by a distance $\dd k_\perp$ with $\dd E=|\nabla_{\vec k}E|\,\dd k_\perp=\hbar|\vec v|\,\dd k_\perp$. The volume between them is $\oint\dd S\,\dd k_\perp=\dd E\oint\dd S/(\hbar|\vec v|)$. Multiplying by $2/(2\pi)^3=1/4\pi^3$ gives the third property.

**At a zone boundary.** The [nearly free electron model](nearly-free-electron-model.md) shows that a weak potential opens a gap at a Bragg plane, and that there the slope of the energy perpendicular to the plane is zero. The velocity then lies in the plane. Since the Fermi surface is perpendicular to the velocity, it meets the plane at a right angle. Free-electron spheres are thus cut at the planes and their edges are rounded off, as in the figure.

## Why the surface controls the properties of metals

At temperature $T$ only states within a few $k_BT$ of $E_F$ are partly occupied. At room temperature $k_BT=0.026\unit{eV}$, against several electronvolts for $E_F$. So the electronic heat capacity is proportional to $g(E_F)$, whatever the shape of the bands below.

Conduction works in the same way. An electric field $\vec{\mathcal E}$ shifts every wave vector at the rate $\hbar\,\dd\vec k/\dd t=-e\vec{\mathcal E}$. If collisions limit the shift to a time $\tau$, the whole occupied region is displaced by $-e\vec{\mathcal E}\tau/\hbar$. Inside nothing changes, because one occupied state replaces another. Only thin layers on opposite sides of the surface gain or lose electrons. For a field along $x$ the layer has thickness $-(e\tau\mathcal E/\hbar)\,v_x/|\vec v|$ measured along the outward normal. Each state in it carries a current $-ev_x$, so the conductivity, the ratio of current density to field, is

$$
\sigma=\frac{e^2\tau}{4\pi^3\hbar}\oint\frac{v_x^2}{|\vec v|}\,\dd S .
$$

A band that is completely full has no Fermi surface and carries no current.

## Electron and hole pockets

A sheet that encloses occupied states is an **electron pocket**. A sheet that encloses empty states is a **hole pocket**. In a magnetic field the electrons on the two kinds of sheet go round in opposite senses, because the velocity points outwards from an electron pocket and into a hole pocket. A nearly full band can be described by its few empty states, which behave as positive charges. This is why the *Hall effect* has the "wrong" sign in some metals.

## Worked examples

**Square lattice, two electrons per cell.** Let the lattice spacing be $a=0.4\unit{nm}$. In two dimensions each cell of area $a^2$ holds $2\pi k_F^2/(2\pi)^2\times a^2$ electrons. Setting this equal to $2$ gives $k_F=\sqrt{4\pi}/a=1.13\,\pi/a$. The circle has the same area as the zone, but a different shape. It crosses the edges and misses the corners: $9.1\%$ of the first zone is empty, and the same area is filled in the second band.

Add the potential energy $-2U[\cos(2\pi x/a)+\cos(2\pi y/a)]$ of the previous page. A plane-wave calculation with $U=0.25\unit{eV}$ gives $E_F=2.99\unit{eV}$ and pockets of $7.6\%$ of the zone. They shrink to $4.6\%$ for $0.5\unit{eV}$ and $1.1\%$ for $0.75\unit{eV}$. Above $0.82\unit{eV}$ the bands no longer overlap, the pockets have gone, and the crystal is an insulator. The balance of electrons and holes holds at every step.

**Copper.** Copper is face-centred cubic with $a=0.3615\unit{nm}$ and one conduction electron per atom. The free-electron radius is $k_F=13.6\unit{nm^{-1}}$. The nearest zone faces, perpendicular to the body diagonals of the cube, are at $\sqrt3\,\pi/a=15.05\unit{nm^{-1}}$, so the sphere reaches $90\%$ of the way. A free sphere would not touch them. In real copper the bands near these faces are lowered so much that the surface does reach them, and eight **necks** join it to its copies in the neighbouring zones.

This is seen in a magnetic field $B$. The magnetization of a pure crystal oscillates as a function of $1/B$, with a frequency $F$, in tesla, given by Onsager's relation

$$
F=\frac{\hbar}{2\pi e}\,A_\text{ext} ,
$$

where $A_\text{ext}$ is an extremal cross-section of the Fermi surface perpendicular to the field. The free sphere gives $F=\hbar k_F^2/2e=6.1\times10^4\unit T$. With the field along a body diagonal, copper shows two frequencies, of about $5.8\times10^4$ and $2.2\times10^3\unit T$. The first is the wide belly. The second is a neck, with radius $\sqrt{2eF/\hbar}=2.6\unit{nm^{-1}}$, about a fifth of $k_F$.

**Size of the shift.** From copper's conductivity, $6.0\times10^7\unit{S/m}$, the free-electron formula gives $\tau=2.5\times10^{-14}\unit s$. A field of $1\unit{V/m}$ displaces the Fermi surface by $e\tau\mathcal E/\hbar=38\unit{m^{-1}}$, only $3\times10^{-9}$ of $k_F$.

## Checks

**Free electrons.** For a sphere $|\vec v|=\hbar k_F/m_e$ and the area is $4\pi k_F^2$. Then $g(E_F)=m_ek_F/(\pi^2\hbar^2)=3n_\text{e}/2E_F$, the free-gas result. The average of $v_x^2$ over the sphere is $v^2/3$, so $\sigma=e^2\tau k_F^3/(3\pi^2m_e)=n_\text{e}e^2\tau/m_e$, the Drude formula.

**Dimensions.** $\hbar A_\text{ext}/e$ has units $\mathrm{J\,s\,m^{-2}/C}=\mathrm{V\,s/m^2}=\mathrm T$.

## Common mistakes and limits

- **Imagining a surface in the crystal.** The Fermi surface is in the space of wave vectors.
- **Expecting an even number of electrons per cell to give an insulator.** The example shows that overlapping bands can leave two sets of pockets.
- **Treating holes as missing charge in real space.** They are empty states of definite wave vector.
- **Believing that the surface blurs away at room temperature.** Its thermal width is about $k_BT/E_F$, a per cent or less in ordinary metals.
- **Forgetting interactions.** The argument uses independent electrons. In many metals a sharp surface with the same volume survives when they interact, as discussed in *Fermi liquid theory*.

## Connections

The surface follows from filling the bands of the [nearly free electron model](nearly-free-electron-model.md) or of the *Tight-binding model*. *Metals, insulators and semiconductors* classifies crystals by whether it exists. *Semiclassical electron dynamics* and the *de Haas-van Alphen effect* show how electrons move on it and how it is measured. Angle-resolved photoemission maps it more directly, by recording the energy and direction of emitted electrons.
