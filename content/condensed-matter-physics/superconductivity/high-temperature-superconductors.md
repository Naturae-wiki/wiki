---
id: condensed-matter-physics/superconductivity/high-temperature-superconductors
title: High-temperature superconductors
summary: Cuprates and related materials with critical temperatures above conventional limits and unconventional pairing.
prerequisites:
  - condensed-matter-physics/superconductivity/bcs-theory
  - condensed-matter-physics/superconductivity/type-ii-superconductors
tags: [condensed-matter, superconductivity, cuprates, d-wave-pairing, strongly-correlated-electrons]
aliases: [superconduttori ad alta temperatura, superconduttori ad alta temperatura critica, cuprati]
references:
  - title: High-temperature superconductivity
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/High-temperature_superconductivity
    license: CC-BY-SA-4.0
    note: "Checked compounds, years and critical temperatures, the optimal doping 0.16, the evidence for d-wave pairing, and the iron-based and hydride families."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

For seventy-five years after the discovery of superconductivity in 1911, the record critical temperature crept up to only about $23\unit K$. In 1986 Georg Bednorz and Alex Müller found superconductivity near $35\unit K$ in an oxide of lanthanum, barium and copper. A few months later a related compound, $\mathrm{YBa_2Cu_3O_{7-\delta}}$ (YBCO), reached $93\unit K$, above the $77\unit K$ at which liquid nitrogen boils. These copper oxides, or **cuprates**, form pairs as ordinary superconductors do, but the pairs have a different shape. What binds them is still debated.

## The idea in words

In an ordinary superconductor the attraction comes from lattice vibrations, and the gap has the same sign all around the Fermi surface. In the cuprates the electrons repel each other so strongly that the parent compounds are insulators. A repulsion can still produce pairs, provided the pair wave function changes sign between regions that the repulsion connects. The two electrons of such a pair are never found at the same point. They avoid the worst of the repulsion and profit from what remains.

The price of a sign change is that the gap must pass through zero somewhere. There, excitations cost almost no energy. This leaves clear traces in the properties at low temperature.

## The materials

**Structure.** The cuprates of this page contain planes of composition $\mathrm{CuO_2}$, in which copper atoms form a nearly square lattice with an oxygen atom between each pair of neighbours. Other layers separate the planes and supply or remove electrons.

**Doping.** In the parent compound each copper ion has one unpaired electron, and the strong repulsion makes it a *Mott insulator* whose spins order antiferromagnetically. Chemical substitution or extra oxygen removes electrons. Let $p$ be the number of holes added per copper atom of a plane. Superconductivity appears in a limited range of $p$. A widely used empirical formula is

$$
T_c(p) = T_c^\text{max}\left[1-82.6\,(p-0.16)^2\right]
$$

which gives a dome between $p = 0.05$ and $p = 0.27$. Below the optimal value $0.16$ the material is called underdoped, above it overdoped. In the underdoped region part of the low-energy electronic states disappears already far above $T_c$. This **pseudogap** is not understood in full. The strongly overdoped side behaves more like an ordinary metal.

![Left: temperature against doping for a cuprate with a maximum critical temperature of 93 K; the dome follows the empirical parabola, while the antiferromagnetic region (AF, dashed) and the pseudogap line (dotted) are schematic. Middle: size and sign of the d-wave gap around the Fermi surface, with four zero directions. Right: density of states for d-wave (solid) and s-wave (dashed) superconductors](../../../figures/condensed-matter-physics/superconductivity/cuprate-d-wave.svg)

**Other families.**

| Material | $T_c$ | Conditions |
|---|---|---|
| $\mathrm{HgBa_2Ca_2Cu_3O_{8+\delta}}$ | $133\unit K$ | ambient pressure; $164\unit K$ at high pressure |
| fluorine-doped $\mathrm{LaFeAsO}$ (iron-based, 2008) | $26\unit K$ | ambient; up to $56\unit K$ in related compounds |
| $\mathrm{La_3Ni_2O_7}$ (nickelate, 2023) | $80\unit K$ | $14$ to $43.5\unit{GPa}$ |
| hydrogen sulfide (2015) | $203\unit K$ | about $150\unit{GPa}$ |

A preprint of March 2026 reports $151\unit K$ at ambient pressure in the mercury compound, after a high pressure is suddenly released. The last row is of a different nature. Hydrogen sulfide is believed to be a phonon superconductor, helped by the high vibration frequency of the light hydrogen atoms. A high $T_c$ alone does not prove an unusual mechanism.

## Precise statement: d-wave pairing

On the [BCS page](bcs-theory.md) the interaction was a constant. For a general matrix element $V_{\vec k\vec k'}/L^3$ the same derivation gives a gap $\Delta_{\vec k}$ that depends on $\vec k$. At $T = 0$

$$
\Delta_{\vec k} = -\frac1{L^3}\sum_{\vec k'}V_{\vec k\vec k'}\,\frac{\Delta_{\vec k'}}{2E_{\vec k'}},\qquad E_{\vec k} = \sqrt{\xi_{\vec k}^2+\Delta_{\vec k}^2}
$$

In the cuprates the gap has the symmetry called $d_{x^2-y^2}$. On a square lattice of spacing $a$ its simplest form is

$$
\Delta_{\vec k} = \frac{\Delta_0}2\left(\cos k_xa-\cos k_ya\right)
$$

It has maximum size $\Delta_0$ near $(\pi/a,0)$ and $(0,\pi/a)$, with opposite signs. It vanishes along the diagonals $k_x = \pm k_y$, at four points of the Fermi surface called **nodes**. For a circular Fermi surface one uses $\Delta(\varphi) = \Delta_0\cos2\varphi$, where $\varphi$ is the angle of $\vec k$.

## Why a repulsion can pair electrons

Keep only two regions of the Fermi surface: A, near $(\pm\pi/a,0)$, and B, near $(0,\pm\pi/a)$. Let the interaction be a repulsion $U_0>0$ within a region and $U_1>0$ between the two. With $S = L^{-3}\sum1/2E_{\vec k}$ taken over one region, the gap equation becomes

$$
\Delta_A = -S(U_0\Delta_A+U_1\Delta_B),\qquad \Delta_B = -S(U_0\Delta_B+U_1\Delta_A)
$$

Try $\Delta_A = \Delta_B$. This requires $1 = -S(U_0+U_1)$, which is impossible, because $S>0$. Now try $\Delta_B = -\Delta_A$:

$$
1 = S\,(U_1-U_0)
$$

This has a solution whenever $U_1>U_0$, since $S$ grows without limit, as a logarithm, when the gap tends to zero. A repulsion that is stronger between A and B than within each region therefore pairs electrons, with a gap of alternating sign.

In a cuprate the vector from A to B is $(\pi/a,\pi/a)$, up to a reciprocal lattice vector. It is also the wave vector of the antiferromagnetic order of the parent compound. When that order has melted, strong spin fluctuations remain, and they enhance the repulsion at this wave vector. This is a leading explanation of the pairing, though not an established one: with such strong repulsion the calculation is not under control.

## Consequences of the nodes

**Low-energy states.** For s-wave pairing there are no states below $\Delta$. For $\Delta_0\cos2\varphi$, average the BCS density of states over the circle. At energy $E\ll\Delta_0$ only directions near a node contribute. There the gap is $2\Delta_0|\delta|$, where $\delta$ is the angle from the node. With $N_0$ the normal density of states per spin and four nodes,

$$
\frac{N(E)}{N_0} = \frac4{2\pi}\int_{-E/2\Delta_0}^{E/2\Delta_0}\frac{E\,\dd\delta}{\sqrt{E^2-4\Delta_0^2\delta^2}} = \frac4{2\pi}\cdot\frac{\pi E}{2\Delta_0} = \frac E{\Delta_0}
$$

The density of states rises linearly from zero, as the right panel shows.

**Superfluid density.** Thermal excitations reduce the density $n_\text{s}$ of electrons that carry the supercurrent. The fraction lost is $2\int_0^\infty\frac{N(E)}{N_0}\left(-\frac{\partial f}{\partial E}\right)\dd E$, with $f$ the Fermi function. Inserting $E/\Delta_0$ and using $\int_0^\infty E\,(-\partial f/\partial E)\,\dd E = k_\text{B}T\ln2$, the loss is

$$
\frac{n_\text{s}(0)-n_\text{s}(T)}{n_\text{s}(0)} = 2\ln2\;\frac{k_\text{B}T}{\Delta_0}
$$

It is linear in $T$ instead of exponentially small. The penetration depth of clean YBCO crystals does vary linearly at low temperature.

**The sign itself.** The most direct proof uses interference. In a ring made of three YBCO grains with suitable orientations, the sign change forces the phase to turn by an extra $\pi$. The ring then holds spontaneously a flux of half a quantum, $h/4e$. Chang Tsuei, John Kirtley and coworkers observed it.

## Worked example: YBCO

Take $T_c = 93\unit K$, $\xi = 1.5\unit{nm}$ in the planes, and one copper atom per square of side $0.385\unit{nm}$.

- **Gap.** Repeating the weak-coupling calculation with $\cos2\varphi$ gives $\Delta_0 = 2.14\,k_\text{B}T_c$, in place of $1.76$. So $\Delta_0 = 17\unit{meV}$. Measured gaps are often larger, a sign that the coupling is not weak.
- **Loss at $10\unit K$.** $2\ln2\times10/(2.14\times93) = 7.0\%$. For an s-wave gap of $1.76\,k_\text{B}T_c$ it would be about $8\times10^{-7}$.
- **Upper critical field.** From the [type-II page](type-ii-superconductors.md), $B_{c2} = \Phi_0/2\pi\xi^2 = 146\unit T$ for a field perpendicular to the planes.
- **Pairs that overlap.** An area $\pi\xi^2$ contains $48$ copper atoms of one plane. With $p = 0.16$ that is about $8$ holes, or $4$ pairs. On the BCS page the corresponding number for aluminium was tens of millions.

With so few overlapping pairs and a high temperature, thermal fluctuations matter. In a wide range of field and temperature the vortex lattice melts, and resistance returns well below $B_{c2}$.

## Checks

**Dimensions.** $V_{\vec k\vec k'}/L^3$ is an energy, and so is $\Delta_{\vec k}$. $N/N_0$ and the loss of $n_\text{s}$ are pure numbers.

**Constant attraction.** For $V_{\vec k\vec k'} = -V_0$ the gap equation returns the BCS result.

**On-site repulsion.** The amplitude for the two electrons to share a site is proportional to $\sum_{\vec k}\Delta_{\vec k}/2E_{\vec k}$. For the $d_{x^2-y^2}$ form it is zero, because exchanging $k_x$ and $k_y$ reverses the sign.

## Common mistakes and limits

- **Saying that there are no Cooper pairs.** The flux quantum in cuprates is $h/2e$. The pairs exist, and it is their symmetry and origin that differ.
- **Taking $77\unit K$ as a strict definition.** The first cuprate and the iron-based compounds of the table lie below it and are still called high-temperature superconductors.
- **Assuming that all of them are d-wave.** In many iron-based materials the favoured state has no nodes imposed by symmetry, but changes sign between separate parts of the Fermi surface.
- **Treating BCS formulas as a theory of $T_c$.** The gap equation above explains the symmetry, not the value of $T_c$ nor the dome.
- **Equating a high $T_c$ with easy use.** Cuprates are brittle ceramics, and boundaries between misaligned grains strongly limit the current.

## Connections

The page extends the gap equation of [BCS theory](bcs-theory.md) and uses the lengths and fields of [type-II superconductors](type-ii-superconductors.md). The parent compounds are treated under *Mott insulators*, and the *Hubbard model* on a square lattice is the standard minimal model of the planes. Pairs with internal structure also occur in *superfluid helium-3*, where they are p-wave.
