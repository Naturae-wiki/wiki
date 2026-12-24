---
id: optics/fibers-and-photonics/photonic-crystals
title: Photonic crystals
summary: Periodic dielectric structures with photonic band gaps that control the propagation of light.
prerequisites:
- optics/fibers-and-photonics/dielectric-waveguides
- optics/wave-optics/diffraction-gratings
tags: [optics, photonics, photonic-crystals, band-gap, bloch-waves, bragg-mirror]
aliases: [cristalli fotonici, banda proibita fotonica, strutture a bande fotoniche]
references:
  - title: Photonic crystal
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Photonic_crystal
    license: CC-BY-SA-4.0
    note: Checked the history (Rayleigh 1887, Yablonovitch and John 1987, three-dimensional gap at microwaves 1991), opals and beetle scales, holey fibres and Russell.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Glass and titanium dioxide are both transparent. Stack a couple of dozen thin layers of them alternately, with the right thickness, and the result is a mirror better than silver for one range of colours. No layer absorbs or blocks the light. Each boundary reflects only a few per cent. But the boundaries are evenly spaced, and for certain wavelengths all the small reflections add in step, as the waves from the slits of a [grating](../wave-optics/diffraction-gratings.md) do. The wave that would go on into the stack is used up in making the reflected one.

A **photonic crystal** is a structure whose refractive index repeats periodically, in one, two or three directions, with a period comparable to the wavelength. The central idea is the **photonic band gap**: a range of frequencies for which no wave can travel inside. Light of such a frequency that arrives from outside is reflected. If the gap covers all directions, light produced at a flaw in the pattern cannot leave the flaw. The periodic structure is then a cage or a pipe for light, made of transparent materials.

## Waves in a periodic medium

Let the index depend on $z$ only, with **period** $a$ (in metres): $n(z+a) = n(z)$. We assume linear, lossless, non-magnetic materials and neglect the dependence of $n$ on frequency. A wave of angular frequency $\omega$ travelling along $z$, with field $E(z)e^{-i\omega t}$ parallel to the layers, obeys

$$
\frac{\dd^2E}{\dd z^2}+\frac{\omega^2}{c^2}\,n^2(z)\,E = 0 .
$$

In a uniform medium the solutions are $e^{ikz}$: moving by a distance $a$ multiplies the field by $e^{ika}$. In the periodic medium we look for solutions that keep this property for the one distance that matters, the period:

$$
E(z+a) = e^{iKa}E(z) .
$$

Such a solution is a **Bloch wave**, and $K$, in $\mathrm{m^{-1}}$, is its **Bloch wavenumber**. (Any solution is a combination of two of them, except at isolated frequencies.) If $K$ is real the wave crosses the crystal without weakening, although it is partially reflected at every boundary. If $K$ has an imaginary part, the wave decays or grows from period to period. An infinite crystal then has no wave at that frequency: we are in a gap.

$K$ and $K+2\pi/a$ give the same factor $e^{iKa}$, so it is enough to consider $-\pi/a<K\le\pi/a$.

## The dispersion relation of a stack

Let each period consist of a layer of index $n_1$ and thickness $d_1$ and one of index $n_2$ and thickness $d_2$, with $a = d_1+d_2$. Write $k_j = n_j\omega/c$ and $\varphi_j = k_jd_j$. Inside a layer, $E$ is a combination of $\cos k_jz$ and $\sin k_jz$. If $E$ and $E' = \dd E/\dd z$ are known at one side, at the other they are

$$
\begin{pmatrix}E\\E'\end{pmatrix}_\text{out} = M_j\begin{pmatrix}E\\E'\end{pmatrix}_\text{in}, \qquad M_j = \begin{pmatrix}\cos\varphi_j&\frac1{k_j}\sin\varphi_j\\-k_j\sin\varphi_j&\cos\varphi_j\end{pmatrix} .
$$

At a boundary both $E$ and $E'$ are continuous, because $E'$ is proportional to the magnetic field. So a whole period is described by the product $M = M_2M_1$. The Bloch condition says that $e^{iKa}$ is an [eigenvalue](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) of $M$. Each $M_j$ has determinant $\cos^2\varphi_j+\sin^2\varphi_j = 1$, so $\det M = 1$: the product of the two eigenvalues is 1, and they are $e^{iKa}$ and $e^{-iKa}$. Their sum is the trace. Multiplying out the diagonal elements,

$$
\cos Ka = \tfrac12\operatorname{tr}M = \cos\varphi_1\cos\varphi_2-\frac12\left(\frac{n_1}{n_2}+\frac{n_2}{n_1}\right)\sin\varphi_1\sin\varphi_2 .
$$

This is the **band structure**: it gives $K$ for every $\omega$. When the right side lies between $-1$ and $1$, $K$ is real, and the frequency belongs to a **band**. When its modulus exceeds 1, $K$ is complex, and there is a gap. If $n_1 = n_2$ the bracket is 2, the right side is $\cos(\varphi_1+\varphi_2)$, and there is never a gap.

## The quarter-wave stack

Choose layers of equal optical thickness, $n_1d_1 = n_2d_2 = \lambda_0/4$. At the vacuum wavelength $\lambda_0$, with frequency $\omega_0 = 2\pi c/\lambda_0$, each is a quarter wave thick, and in general $\varphi_1 = \varphi_2 = \varphi = \frac\pi2\,\omega/\omega_0$. Set $s = \frac12(n_1/n_2+n_2/n_1)\ge1$. Then

$$
\cos Ka = \cos^2\varphi-s\sin^2\varphi .
$$

At $\omega_0$ this is $-s$, below $-1$ as soon as the indices differ. The edges of the gap are where it equals $-1$. Writing $\cos^2\varphi = 1-\sin^2\varphi$, this requires $\sin^2\varphi = 2/(1+s)$. Since $1+s = (n_1+n_2)^2/(2n_1n_2)$,

$$
\sin^2\varphi = \frac{4n_1n_2}{(n_1+n_2)^2}, \qquad |\cos\varphi| = \frac{|n_1-n_2|}{n_1+n_2} .
$$

So the edges are at $\varphi = \frac\pi2\pm\arcsin\frac{|n_1-n_2|}{n_1+n_2}$, and the full width of the gap is

$$
\frac{\Delta\omega}{\omega_0} = \frac4\pi\arcsin\frac{|n_1-n_2|}{n_1+n_2} .
$$

The fraction is the amplitude reflected by a single boundary at normal incidence. A larger contrast makes a wider gap.

**Inside the gap,** at $\omega_0$, the two eigenvalues are $-n_1/n_2$ and $-n_2/n_1$. With $n_H$ the higher index and $n_L$ the lower, the field that decays into the crystal is multiplied by $n_L/n_H$ in each period, and the intensity by $(n_L/n_H)^2$. A finite stack reflects almost everything after a few of these factors.

![Left: bands of a quarter-wave stack with indices 2.30 and 1.45 (solid). The gap around the design frequency is shaded; dashed, a uniform medium in which low-frequency waves have the same speed. At twice the design frequency each layer is half a wave thick and no gap opens. Centre: computed transmission in air of 19 such layers, nearly zero across the gap. Right: the same with the tenth layer twice as thick. A narrow peak of perfect transmission appears in the middle of the gap.](../../../figures/optics/fibers-and-photonics/photonic-band-gap.svg)

## Why the gap opens

At the edge of the first band $K = \pi/a$: the field changes sign from one period to the next. A wave going right and its reflection going left then combine into a standing wave, which has the period of the crystal in its intensity. It can stand in two ways. In one, the maxima of $E^2$ lie in the layers of high index, in the other, in those of low index. The electric energy is concentrated in different materials, so the two waves, though equal in $K$, differ in frequency. The one concentrated in the high index has the lower frequency, as in a uniform medium a higher index lowers the frequency at given wavenumber. Between the two frequencies there is no wave. In the figure the bands meet the edge horizontally: there the group velocity $\dd\omega/\dd K$ is zero, as it must be for a standing wave.

## Worked example: a mirror for orange light

Take $n_H = 2.30$ (roughly titanium dioxide), $n_L = 1.45$ (silica) and $\lambda_0 = 600\unit{nm}$.

**Thicknesses.** $d_H = 600/(4\times2.30) = 65\unit{nm}$ and $d_L = 600/(4\times1.45) = 103\unit{nm}$. The period is $a = 169\unit{nm}$.

**The gap.** The index fraction is $0.85/3.75 = 0.227$, so $\Delta\omega/\omega_0 = 0.291$. The edges are at $0.854\,\omega_0$ and $1.146\,\omega_0$, that is, at $702\unit{nm}$ and $524\unit{nm}$. The mirror reflects from green to red.

**How many layers?** The intensity falls by $(1.45/2.30)^2 = 0.40$ per period. Multiplying the matrices of a finite stack in air that begins and ends with a high-index layer gives a reflectance of $98.1\%$ with 9 layers, $99.98\%$ with 19 and $99.9999\%$ with 31. This assumes no absorption and smooth layers.

**A defect.** Now make the tenth of the 19 layers, one of silica, twice as thick. At $\omega_0$ the transmission rises from $0.02\%$ to $100\%$, in a peak of relative width $1/307$. The light is stored in the thick layer, between two mirrors of 9 layers each. Two more layers on each side make the peak about $2.5$ times narrower.

## Two and three dimensions

In a stack, the gap depends on the direction. A wave that arrives at an angle meets the layers with a smaller phase $\varphi_j$, and the gap moves to higher frequency. For the mirror above it extends from $467$ to $661\unit{nm}$ at $45^\circ$ in air, for the field parallel to the layers. This is why such mirrors change colour when tilted. For any frequency, waves of *some* direction travel inside.

To stop light in all directions the index must be periodic in all of them: rods or holes in a regular array for light confined to a plane, a three-dimensional lattice for all of space. The waves are again Bloch waves, with a vector $\vec K$, and the bands are computed numerically. A gap common to all directions and polarizations is called **complete**. In three dimensions it needs a favourable lattice and a large contrast of index, whereas along the axis of a stack any contrast opens a gap. Eli Yablonovitch and Sajeev John opened the modern subject with two papers in 1987; the first three-dimensional gap was shown in 1991, with microwaves. Lord Rayleigh had studied the one-dimensional case a century before, in 1887. In nature opals, and the scales of some beetles, owe their colours to periodic structures with gaps that are not complete.

**Defects at work.** A missing hole in a two-dimensional crystal is a resonator of the size of about a wavelength. A missing *row* is a waveguide. Unlike the [guides based on total reflection](dielectric-waveguides.md), it does not need a core of higher index. Fibers with a pattern of air holes were developed by Philip Russell and others in the 1990s, and some of them use this principle to guide light in a hollow core. And an atom whose emission frequency falls in a complete gap cannot emit into the crystal, because there is no wave to carry the photon.

## Checks and limiting cases

- **Scaling.** Only $n_j\omega d_j/c$ appears. If all lengths are doubled, all frequencies are halved. That is why a design can be tested with centimetres and microwaves, and then made for light, as far as the materials have the same indices.
- **Weak contrast.** The width of the gap tends to $\frac2\pi\,|\Delta n|/n$, with $\Delta n = n_1-n_2$ and $n$ the mean index, and vanishes for equal indices.
- **Long waves.** For $\omega\to0$, expanding both sides to second order gives $K = n_\text{eff}\,\omega/c$ with $n_\text{eff}^2 = (n_1^2d_1+n_2^2d_2)/a$. The light no longer sees the layers, but only the average of $n^2$; here $n_\text{eff} = 1.83$.

## Common mistakes and limits

- **Thinking that the gap absorbs.** The materials are transparent, and the light is sent back.
- **Expecting a perfect mirror from a few layers.** The gap is a property of the infinite crystal. A finite one transmits a little, exponentially less with each period.
- **Setting the period equal to the wavelength.** The first gap at normal incidence occurs when the period is about *half* a wavelength in the medium, so that the round trip through one period is a whole wavelength.
- **Confusing a grating with a photonic crystal.** A thin grating sends light into several directions outside. A photonic crystal decides which waves exist inside.
- **Ignoring the third dimension.** In a perforated slab, light is held in the plane by the pattern, but above and below only by total internal reflection, and part of it can leak out.

## Connections

The page combines the interference of many beams of [diffraction gratings](../wave-optics/diffraction-gratings.md) with the guided modes of [dielectric waveguides](dielectric-waveguides.md). A defect between two stacks is a *Fabry-Perot interferometer*. The mathematics is that of electrons in a crystal: *Bloch's theorem* has the same form there, and the gaps between electron bands are what distinguishes insulators from metals. Coupled to an atom, a defect resonator is a system for *cavity quantum electrodynamics*.
