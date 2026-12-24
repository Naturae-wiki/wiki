---
id: condensed-matter-physics/crystal-structure/bragg-and-laue-diffraction
title: Bragg and Laue diffraction
summary: Conditions for constructive scattering of waves from a crystal, equivalent in real-space (Bragg) and reciprocal-space (Laue) forms.
prerequisites:
  - condensed-matter-physics/crystal-structure/reciprocal-lattice
tags: [condensed-matter, crystallography, x-ray-diffraction, bragg-law, laue-condition]
aliases: [diffrazione di Bragg, legge di Bragg, condizioni di Laue]
references:
  - title: Bragg's law
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bragg%27s_law
    license: CC-BY-SA-4.0
    note: Checked the dates 1912 and 1913, the meaning of the glancing angle, the selection rules of cubic lattices, and the broadening of peaks in small crystals.
  - title: Laue equations
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Laue_equation
    license: CC-BY-SA-4.0
    note: Checked that the condition assumes elastic scattering, that the change of wave vector must be a reciprocal lattice vector, and the equivalence with Bragg's law.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The atoms in a crystal are a few tenths of a nanometre apart, more than a thousand times less than the wavelength of visible light. No light microscope can resolve them. X-rays have wavelengths of the right size, and when a narrow beam of X-rays of one wavelength meets a crystal, scattered beams come out, if at all, only in a few sharp directions. From these directions one can work out the lattice. This page explains which directions are allowed. The answer has two forms: Bragg's, which speaks of reflection from planes of atoms, and Laue's, which speaks of the reciprocal lattice. They are the same condition.

## The idea in words

Each atom scatters a small part of the wave in all directions. Far away, the wavelets from all atoms add. In most directions their phases are spread evenly and the sum is almost zero. In special directions the wavelets from all lattice points arrive in step, and the amplitudes add up to a strong beam.

**Bragg's picture.** Group the atoms into parallel planes. Each plane acts as a weak mirror, reflecting a tiny fraction of the wave. The reflections from successive planes are in step only if the extra path from one plane to the next is a whole number of wavelengths. An ordinary mirror reflects at every angle; a crystal, for a given wavelength, only at particular ones.

**Laue's picture.** Forget planes. Scattering changes the wave vector of the beam by some amount. All lattice points agree in phase if this change is a vector of the [reciprocal lattice](reciprocal-lattice.md).

## Precise statement

A plane wave with wavelength $\lambda$ and wave vector $\vec k$, $|\vec k| = 2\pi/\lambda$, falls on a crystal and leaves with wave vector $\vec k'$. The scattering is **elastic**: the wavelength does not change, so $|\vec k'| = |\vec k|$.

**Laue condition.** A diffracted beam can appear only if

$$
\vec k'-\vec k = \vec G ,
$$

where $\vec G$ is a nonzero vector of the reciprocal lattice.

**Bragg's law.** For a family of lattice planes with spacing $d$,

$$
n\lambda = 2d\sin\theta,\qquad n = 1,2,3,\dots
$$

Here $\theta$ is the **glancing angle**, measured between the beam and the *planes*, not their normal. The integer $n$ is the **order**. The beam is turned through the angle $2\theta$, which is what a detector measures.

![Left: two rays reflected by neighbouring planes; the thick part, 2d sin θ, is the extra path. Right: the same condition in reciprocal space. The circle has radius k and its centre is chosen so that k ends at the origin O. It passes through the lattice point G, so k′ = k + G has the same length. The dotted line is parallel to the reflecting planes](../../../figures/condensed-matter-physics/crystal-structure/bragg-planes-and-ewald-circle.svg)

## Derivation

**Bragg's law.** In the figure, the lower ray travels further than the upper one by the two thick segments. Each is the side of a right-angled triangle with hypotenuse $d$ and opposite angle $\theta$, so it has length $d\sin\theta$. Requiring that the total, $2d\sin\theta$, equal $n\lambda$ gives the law. The argument assumes that the planes reflect like mirrors. The next one does not.

**Laue condition.** Place one identical scatterer at each lattice point $\vec R$. The incoming wave arrives there with phase $\vec k\cdot\vec R$, relative to the origin. A wavelet leaving $\vec R$ in the direction of $\vec k'$ has a path to the distant detector shorter by the projection of $\vec R$ on that direction, which contributes the phase $-\vec k'\cdot\vec R$. The total amplitude is proportional to

$$
S(\vec q) = \sum_{\vec R}e^{-\mathrm i\vec q\cdot\vec R},\qquad \vec q = \vec k'-\vec k .
$$

If $\vec q$ is a reciprocal lattice vector, every term is $1$ and $S = N$, the number of lattice points. To see what happens otherwise, consider a crystal with $N_i$ cells along $\vec a_i$. The sum splits into three geometric series. With $x_i = \vec q\cdot\vec a_i$,

$$
|S|^2 = \prod_{i=1}^3\frac{\sin^2(N_ix_i/2)}{\sin^2(x_i/2)} .
$$

Each factor has the value $N_i^2$ when $x_i$ is a multiple of $2\pi$. It falls to zero when $x_i$ differs from that multiple by only $2\pi/N_i$, and stays small in between. For large $N_i$ the intensity is concentrated where

$$
\vec q\cdot\vec a_1 = 2\pi h,\quad \vec q\cdot\vec a_2 = 2\pi k,\quad \vec q\cdot\vec a_3 = 2\pi l
$$

with integers $h,k,l$. These are the three **Laue equations**, and they say that $\vec q$ is a vector $\vec G$.

**The two are equivalent.** Start from $\vec k' = \vec k+\vec G$ and square it. Because $|\vec k'| = |\vec k|$,

$$
2\,\vec k\cdot\vec G+G^2 = 0\quad\Rightarrow\quad \vec k\cdot\vers G = -\tfrac12G ,
$$

with $G = |\vec G|$ and $\vers G$ the unit vector along $\vec G$. Then $\vec k' = \vec k-2(\vec k\cdot\vers G)\vers G$. This is the law of reflection: the component along $\vec G$ changes sign and the others do not. The mirror is perpendicular to $\vec G$, which is the orientation of the lattice planes associated with $\vec G$. The angle between $\vec k$ and these planes satisfies $|\vec k\cdot\vers G| = |\vec k|\sin\theta$, so $|\vec k|\sin\theta = G/2$. The shortest reciprocal vector perpendicular to the planes has length $2\pi/d$, and any other is $n$ times as long. With $G = 2\pi n/d$ and $|\vec k| = 2\pi/\lambda$,

$$
\frac{2\pi}\lambda\sin\theta = \frac{\pi n}d\quad\Rightarrow\quad n\lambda = 2d\sin\theta .
$$

So the $n$-th order reflection from planes with spacing $d$ is the Laue reflection for $n$ times the shortest $\vec G$.

**Ewald construction.** Draw $\vec k$ so that it ends at the origin of the reciprocal lattice, and a sphere of radius $|\vec k|$ around its starting point. Every reciprocal lattice point on the sphere gives a diffracted beam. A sphere placed at random usually touches no point except the origin. A fixed crystal in a beam of one wavelength therefore often gives no diffracted beam at all. One must rotate the crystal, use a powder with grains in all orientations, or use a range of wavelengths.

## Worked example: copper powder

Copper is face-centred cubic with $a = 0.3615\unit{nm}$. A copper X-ray tube emits a strong line at $\lambda = 0.15406\unit{nm}$, a photon energy of $8.05\unit{keV}$. In terms of the cubic cell $\vec G = \tfrac{2\pi}a(h,k,l)$ with $h,k,l$ all even or all odd, so $d_{hkl} = a/\sqrt{h^2+k^2+l^2}$ and

$$
\sin^2\theta = \frac{\lambda^2}{4a^2}\,(h^2+k^2+l^2) = 0.04540\,(h^2+k^2+l^2).
$$

| $hkl$ | $h^2+k^2+l^2$ | $d$ (nm) | $2\theta$ |
|---|---|---|---|
| 111 | 3 | $0.2087$ | $43.3^\circ$ |
| 200 | 4 | $0.1808$ | $50.4^\circ$ |
| 220 | 8 | $0.1278$ | $74.1^\circ$ |
| 311 | 11 | $0.1090$ | $89.9^\circ$ |
| 222 | 12 | $0.1044$ | $95.1^\circ$ |

The 222 reflection is the second order of the 111 planes: $n = 2$ with $d = 0.2087\unit{nm}$ gives the same angle.

In practice one works backwards. The measured values of $\sin^2\theta$ are in the ratio $3:4:8:11:12$, which identifies the lattice as face-centred cubic. A body-centred lattice, where $h+k+l$ must be even, would give $2:4:6:8:10$. Then any single angle gives $a$: from $2\theta = 43.3^\circ$, $a = \sqrt3\,\lambda/(2\sin21.65^\circ) = 0.3616\unit{nm}$.

**Other waves.** Only the wavelength matters for the geometry. A wavelength of $0.154\unit{nm}$ belongs to neutrons of $34\unit{meV}$, a typical thermal energy, and to electrons of $63\unit{eV}$.

## Checks

**Dimensions.** $n\lambda$ and $2d\sin\theta$ are lengths; $\vec k$ and $\vec G$ are inverse lengths.

**Long wavelengths.** Since $\sin\theta\le1$, no diffraction occurs if $\lambda>2d$ for the largest spacing. For copper the limit is $2\times0.2087 = 0.417\unit{nm}$. Visible light, at $400$ to $700\unit{nm}$, cannot be diffracted by the lattice, and the crystal looks like a continuous medium to it.

**Finite crystals.** For $N$ planes the peak has an angular width at half maximum $\Delta(2\theta)\approx0.89\,\lambda/(Nd\cos\theta)$ in radians. For the 111 peak of copper this is $4^\circ$ for $N = 10$ and $0.04^\circ$ for $N = 1000$. With $N\to\infty$ the peaks become perfectly sharp, as the Laue condition says. The broadening is used to measure the size of small grains.

## Common mistakes

- **Measuring $\theta$ from the normal.** In optics the angle of incidence is measured from the normal to the surface; in Bragg's law it is measured from the planes.
- **Confusing $\theta$ with $2\theta$.** The detector sits at $2\theta$ from the direct beam.
- **Taking the planes for the surface of the crystal.** The reflecting planes can have any orientation inside it.
- **Expecting a beam for every solution.** The condition is necessary, not sufficient. Waves from different atoms in the same cell can cancel each other. This is the subject of the *Structure factor*.
- **Reading the atomic positions from the angles alone.** Angles give the lattice; the arrangement inside the cell is contained in the intensities.

The derivation assumes that each wave is scattered only once and that the incident wave is not weakened inside the crystal. This is good for X-rays in small or imperfect grains, but fails in large perfect crystals and for electrons, which interact with matter much more strongly. Thermal motion of the atoms weakens the peaks without broadening them.

## Connections

Diffraction of X-rays by a crystal was first observed in 1912, following an idea of Max von Laue. Lawrence Bragg presented his interpretation in November of that year. The first crystal structures followed in 1913, from him and from his work with his father, William Henry Bragg. The page rests on the [reciprocal lattice](reciprocal-lattice.md) and on the centring of [Bravais lattices](bravais-lattices.md), which decides which $hkl$ appear. The next page is the *Structure factor*. The condition $2\vec k\cdot\vec G+G^2 = 0$ returns in *Bloch's theorem* and the *Nearly free electron model*: an electron whose wave vector satisfies it is itself Bragg-reflected by the crystal, and an energy gap opens. If the wave also exchanges energy with the lattice, the scattering is inelastic and reveals the *phonons*.
