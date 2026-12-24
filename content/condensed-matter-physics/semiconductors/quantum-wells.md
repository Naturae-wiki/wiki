---
id: condensed-matter-physics/semiconductors/quantum-wells
title: Quantum wells
summary: Thin semiconductor layers confining carriers in one direction, producing discrete subbands and enhanced optical properties.
prerequisites:
  - condensed-matter-physics/semiconductors/heterostructures
tags: [condensed-matter, semiconductors, quantum-well, subbands, density-of-states]
aliases: [buche quantiche, pozzi quantici]
references:
  - title: Quantum well
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_well
    license: CC-BY-SA-4.0
    note: Checked the scaling of the levels with width and mass, the steps in the density of states, heavy and light holes, typical depths, and the uses in lasers and infrared detectors.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A layer of gallium arsenide ten nanometres thick, buried in a crystal with a larger gap, holds electrons and holes like a trough. Along the layer they move freely. Across it they have no room: the thickness is comparable to their wavelength, and only certain standing waves fit. Such a layer is a **quantum well**. By choosing its thickness we choose the energies of the carriers, and with them the colour of the light that the layer emits.

## The idea in words

The page on [heterostructures](heterostructures.md) shows that a thin layer between two barriers has discrete levels. That calculation followed the motion in one direction, perpendicular to the layer. The electron also moves in the plane of the layer, where nothing confines it, and this motion can have any energy.

The total energy is the sum of the two. Each discrete level therefore becomes the bottom of a whole band of states, called a **subband**. An electron in the lowest subband has a fixed shape across the layer and can move only along it. When all the electrons are in that subband, the system behaves as if it had two dimensions.

## Precise statement

Let the layer be perpendicular to $z$ (the previous page called this direction $x$), with thickness $L$. An electron in the conduction band, with effective mass $m$, has the envelope function and energy

$$
\psi(\vec r) = \frac1{\sqrt S}\,e^{\mathrm i\vec k\cdot\vec\rho}\,\phi_n(z),\qquad E_n(\vec k) = E_n+\frac{\hbar^2k^2}{2m},\qquad n = 1,2,3,\dots
$$

where $\vec\rho = (x,y)$ is the position in the plane, $\vec k$ the wave vector in the plane, in $\mathrm{m^{-1}}$, and $S$ the area of the layer. The functions $\phi_n$ and the energies $E_n$, measured from the band edge of the well material, are those of the one-dimensional problem.

The **density of states** per unit area and energy, with both spin directions counted, is a staircase:

$$
g(E) = \frac{m}{\pi\hbar^2}\times(\text{number of levels }E_n\text{ below }E) .
$$

Its unit is $\mathrm{J^{-1}\,m^{-2}}$. In GaAs, with $m = 0.067\,m_e$, each step is $2.8\times10^{14}$ states per square metre and per meV.

![Left: energy against wave number in the plane for the three subbands of a 10 nm GaAs well, starting at 31, 122 and 250 meV. Right: density of states of the well on the same energy axis; it grows by one step at each level, while in bulk GaAs of the same thickness, dotted, it grows as the square root of the energy](../../../figures/condensed-matter-physics/semiconductors/subbands-and-density-of-states.svg)

## Derivation

**Separation.** The envelope function obeys a Schrödinger equation whose potential energy $E_c(z)$ depends on $z$ alone. Take the same mass everywhere for the moment:

$$
-\frac{\hbar^2}{2m}\left(\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}\right)\psi+E_c(z)\,\psi = E\,\psi .
$$

Insert $\psi = e^{\mathrm i\vec k\cdot\vec\rho}\phi(z)$. The derivatives in the plane give $\hbar^2k^2/2m$, and what is left is

$$
-\frac{\hbar^2}{2m}\,\phi''+E_c(z)\,\phi = \left(E-\frac{\hbar^2k^2}{2m}\right)\phi .
$$

This is the one-dimensional problem, so the bracket must equal one of its energies $E_n$. If the barriers have a different mass, the separation is only approximate. The mass in the plane becomes an average weighted with the probability in each material. For the lowest level of the example below it changes from $0.067$ to $0.0676\,m_e$, a negligible amount.

**Counting states.** In a square of side $\sqrt S$ with periodic conditions, the allowed $\vec k$ form a grid with one point in every area $(2\pi)^2/S$. Within a circle of radius $k$, with two spin states, there are $2\cdot\pi k^2S/(2\pi)^2 = k^2S/2\pi$ states. With $k^2 = 2m(E-E_n)/\hbar^2$, the number per unit area is $m(E-E_n)/\pi\hbar^2$. Its derivative with respect to energy is $m/\pi\hbar^2$, independent of $E$. Each subband contributes this constant above its own bottom.

## Worked example: colour chosen by thickness

Take GaAs between barriers of $\mathrm{Al_{0.3}Ga_{0.7}As}$, with offsets of $261\unit{meV}$ for electrons and $171\unit{meV}$ for holes. The holes have their own well in the valence band. For motion along $z$, GaAs has heavy holes, with mass about $0.38\,m_e$, and light holes, with mass about $0.09\,m_e$. In the bulk the two kinds have the same energy at $\vec k = 0$. In the well the lighter ones are raised more, and the lowest state for an electron-hole pair uses a heavy hole.

The smallest energy needed to create a pair, neglecting the attraction between the two, is

$$
E_\text{pair} = E_g+E_1^\text{(e)}+E_1^\text{(h)} ,
$$

with $E_g = 1.519\unit{eV}$ at low temperature. Solving the matching conditions of the previous page gives:

| $L$ (nm) | $E_1^\text{(e)}$ (meV) | $E_1^\text{(h)}$ (meV) | $E_\text{pair}$ (eV) | wavelength (nm) |
|---|---|---|---|---|
| $20$ | $10$ | $2$ | $1.531$ | $810$ |
| $10$ | $31$ | $7$ | $1.557$ | $796$ |
| $5$ | $77$ | $23$ | $1.619$ | $766$ |

In bulk GaAs the wavelength would be $816\unit{nm}$. The same material emits at a shorter wavelength the thinner it is made. Light holes in the $10\unit{nm}$ well start at $24\unit{meV}$, about $16\unit{meV}$ above the heavy ones.

The energies also show how precise the growth must be. If the thickness changes from $10$ to $10.28\unit{nm}$, by one layer of Ga and As atoms, $E_\text{pair}$ falls by $1.6\unit{meV}$. Steps of this height at the interfaces broaden the line.

## What light does in a quantum well

**Between the bands.** Light creates an electron and a hole at the same place. The strength of a transition from hole level $n'$ to electron level $n$ contains the overlap of the two envelopes, $\left|\int\phi_n^\text{(e)}\phi_{n'}^\text{(h)}\,\dd z\right|^2$. For very high barriers the envelopes are the same sine functions for both particles, and the overlap is $1$ for $n = n'$ and $0$ otherwise. In the real $10\unit{nm}$ well it is $0.98$ for $n = n' = 1$. It vanishes by symmetry between even and odd functions, and is about $0.01$ for $n = 1$, $n' = 3$. The absorption thus follows the staircase, with a step for each allowed pair of levels.

The staircase has a practical advantage. In the bulk the density of states vanishes at the band edge. In a well it starts at its full value, so injected carriers gather in a narrow range of energy where many states are available for emission. Many diode lasers use this.

**Excitons.** The attraction between electron and hole adds a sharp line below each step. In bulk GaAs the binding energy is $4.2\unit{meV}$. If the motion were confined exactly to a plane, the hydrogen problem in two dimensions would give four times as much. Real wells lie between: measurements on wells $10\unit{nm}$ thick give between $9$ and $10\unit{meV}$. The bound pair is squeezed, and the two particles stay closer together. The line of our example therefore lies near $1.548\unit{eV}$, or $801\unit{nm}$.

**Within one band.** An electron can also jump from the first to the second conduction subband. Here the energy is $122-31 = 91\unit{meV}$, a wavelength of about $14\unit{\mu m}$, in the infrared. In this simple model the electric field of the light must have a component along $z$, because only the $z$ part of the wave function changes. The size of the transition is set by the matrix element $\left|\int\phi_2\,z\,\phi_1\,\dd z\right| = 2.5\unit{nm}$, which is large on the atomic scale. Infrared detectors are built on this principle.

## Checks

**Dimensions.** $m/\hbar^2$ has units $\mathrm{kg/(J^2\,s^2)} = \mathrm{J^{-1}\,m^{-2}}$, since $\mathrm{J} = \mathrm{kg\,m^2/s^2}$.

**Thick layer.** Bulk GaAs has $g_\text{3D} = mK/\pi^2\hbar^2$ states per unit volume and energy, with $K = \sqrt{2mE}/\hbar$. A thickness $L$ of it has $g_\text{3D}L = (m/\pi\hbar^2)(KL/\pi)$ per unit area. With hard walls the levels are at $KL = n\pi$. The bulk curve then passes through the top corner of each step, and as $L$ grows the steps merge into it.

**Shallow well.** A symmetric well always has at least one bound level, however thin it is. For $L\to0$ the wave function spreads into the barriers, and $E_1$ approaches the barrier edge.

## Common mistakes and limits

- **Saying that the energy of the electron is quantized.** Only the motion along $z$ is. At any energy above $E_1$ there are states.
- **Expecting two-dimensional behaviour at any temperature.** The second subband must be empty. In the example, $E_2-E_1 = 91\unit{meV}$ is $3.5\,k_\text{B}T$ at $300\unit K$, and at low density it holds about $3\%$ of the population of the first. In a $50\unit{nm}$ well many subbands would be occupied.
- **Using the hard-wall formula $\pi^2\hbar^2n^2/2mL^2$ for numbers.** For $L = 5\unit{nm}$ it gives $224\unit{meV}$ instead of $77$.
- **Treating valence subbands as simple parabolas.** Heavy and light holes mix when $\vec k\ne0$, and the hole masses in the plane differ from those along $z$.
- **Forgetting an applied field.** An electric field along $z$ tilts the well. It lowers the transition energy and separates electron and hole.

If several wells are separated by barriers so thin that the wave functions of neighbours overlap, each level broadens into a band along $z$. The structure is then a *superlattice*, proposed by Leo Esaki and Raphael Tsu in 1970.

## Connections

Quantum wells use the band offsets and matching conditions of [heterostructures](heterostructures.md), whose bands come from the [Bloch theorem](../electrons-in-solids/blochs-theorem.md). Filling the lowest subband with electrons gives the *two-dimensional electron gas*. Confining the motion in the plane as well leads to *quantum dots*. The bound pairs are described on the page on *excitons*.
