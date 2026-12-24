---
id: condensed-matter-physics/crystal-structure/structure-factor
title: Structure factor
summary: The amplitude of scattering from the atoms of a unit cell, setting which Bragg peaks are allowed and their intensities.
prerequisites:
  - condensed-matter-physics/crystal-structure/bragg-and-laue-diffraction
tags: [condensed-matter, crystallography, structure-factor, x-ray-diffraction, form-factor]
aliases: [fattore di struttura, fattore di struttura geometrico]
references:
  - title: Structure factor
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Structure_factor
    license: CC-BY-SA-4.0
    note: Checked the absences of face-centred cubic and diamond crystals, the unit of one electron for amplitudes, the thermal reduction of peaks, and the other meaning of the term for liquids.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [Laue condition](bragg-and-laue-diffraction.md) says in which directions a crystal may send a diffracted beam. It does not say how strong the beam is, or whether it is there at all. Two crystals with the same lattice, such as sodium chloride and copper, both face-centred cubic, have peaks at the same kind of positions but with very different intensities. The difference comes from what is inside the unit cell. The structure factor is the number that carries this information. It is what turns a set of spots on a detector into the positions of the atoms.

## The idea in words

A crystal is a lattice with the same group of atoms placed at every lattice point. In a direction allowed by the Laue condition, all the *cells* scatter in phase. The *atoms inside one cell* need not. A wave scattered by the second atom of a cell travels a slightly different path from the wave scattered by the first, and arrives earlier or later. We must add the waves from the atoms of one cell, with their phases, and the result then multiplies the sum over cells.

Picture each atom's contribution as an arrow. Its length says how strongly the atom scatters and its direction gives the phase. The structure factor is the arrow obtained by joining them head to tail. If the arrows line up, the peak is strong. If they close into a loop, the peak is missing, although the Laue condition is satisfied.

## Precise statement

A wave with wave vector $\vec k$ is scattered elastically into $\vec k'$. The scattering vector is $\vec q = \vec k'-\vec k$, in $\mathrm{m^{-1}}$. Let the cell contain atoms $j = 1,\dots,r$ at positions $\vec r_j$ measured from the lattice point. The **structure factor** is

$$
F(\vec q) = \sum_{j=1}^{r}f_j(\vec q)\,e^{-\mathrm i\vec q\cdot\vec r_j} .
$$

The **atomic form factor** $f_j$ describes one atom. For X-rays it is the Fourier transform of the electron density $\rho_j$ of the atom, in electrons per unit volume:

$$
f_j(\vec q) = \int\rho_j(\vec r)\,e^{-\mathrm i\vec q\cdot\vec r}\,\dd^3r .
$$

Both $f$ and $F$ are pure numbers. They tell how many times stronger the scattered amplitude is than that of a single free electron.

At a Bragg peak $\vec q$ is a vector $\vec G$ of the [reciprocal lattice](reciprocal-lattice.md). Take a conventional cell with edges $\vec a_1,\vec a_2,\vec a_3$, reciprocal vectors $\vec b_i$ with $\vec a_i\cdot\vec b_j = 2\pi\delta_{ij}$, and write $\vec G = h\vec b_1+k\vec b_2+l\vec b_3$ and $\vec r_j = x_j\vec a_1+y_j\vec a_2+z_j\vec a_3$. Then

$$
F_{hkl} = \sum_jf_j\,e^{-2\pi\mathrm i(hx_j+ky_j+lz_j)} .
$$

Here $h,k,l$ are integers and $x_j,y_j,z_j$ are fractions of the cell edges. The intensity of the peak is proportional to $|F_{hkl}|^2$. Many books use the opposite sign in the exponent. This replaces $F$ by its complex conjugate if the $f_j$ are real, and does not change the intensity.

## Derivation

For X-rays, every small volume of the crystal scatters in proportion to the number of electrons in it. A volume at $\vec r$ contributes the phase factor $e^{-\mathrm i\vec q\cdot\vec r}$ found on the page on [Bragg and Laue diffraction](bragg-and-laue-diffraction.md). If each wave is scattered only once, the total amplitude, in units of the scattering of one electron, is

$$
A(\vec q) = \int\rho(\vec r)\,e^{-\mathrm i\vec q\cdot\vec r}\,\dd^3r .
$$

Now treat the density as a sum of atomic densities. The atom $j$ of the cell at the lattice point $\vec R$ is centred at $\vec R+\vec r_j$, so $\rho(\vec r) = \sum_{\vec R}\sum_j\rho_j(\vec r-\vec R-\vec r_j)$. In each term use the new variable $\vec s = \vec r-\vec R-\vec r_j$:

$$
A(\vec q) = \sum_{\vec R}\sum_je^{-\mathrm i\vec q\cdot(\vec R+\vec r_j)}\int\rho_j(\vec s)\,e^{-\mathrm i\vec q\cdot\vec s}\,\dd^3s
= \underbrace{\sum_{\vec R}e^{-\mathrm i\vec q\cdot\vec R}}_{S(\vec q)}\;\underbrace{\sum_jf_j(\vec q)\,e^{-\mathrm i\vec q\cdot\vec r_j}}_{F(\vec q)} .
$$

The amplitude is a product. The lattice sum $S$ is the one studied on the previous page. It is sharply peaked at $\vec q = \vec G$, where it equals the number of cells $N$. The factor $F$ varies slowly with $\vec q$. So the lattice fixes *where* the peaks are, and the contents of the cell fix *how strong* they are, with intensity $N^2|F|^2$ at the maximum.

**The form factor.** At $\vec q = 0$ the integral counts the electrons, so $f(0) = Z$ for a neutral atom of atomic number $Z$. When $|\vec q|$ grows, waves from different parts of the atom get out of phase and $f$ falls. The scale is the inverse of the atom's size. For a hydrogen atom, with density $e^{-2r/a_0}/\pi a_0^3$ and Bohr radius $a_0 = 0.0529\unit{nm}$, the integral gives $f = [1+(qa_0/2)^2]^{-2}$, which is down to $1/4$ at $q = 2/a_0 = 38\unit{nm^{-1}}$.

## Which peaks are missing

**Body-centred cubic**, one atom at each point. The cubic cell has atoms at $(0,0,0)$ and $(\tfrac12,\tfrac12,\tfrac12)$. Then

$$
F_{hkl} = f\left[1+(-1)^{h+k+l}\right],
$$

which is $2f$ if $h+k+l$ is even and $0$ if it is odd.

**Face-centred cubic**, with atoms at $(0,0,0)$, $(0,\tfrac12,\tfrac12)$, $(\tfrac12,0,\tfrac12)$ and $(\tfrac12,\tfrac12,0)$:

$$
F_{hkl} = f\left[1+(-1)^{k+l}+(-1)^{h+l}+(-1)^{h+k}\right].
$$

If $h,k,l$ are all even or all odd, every term is $+1$ and $F = 4f$. If they are mixed, two of the three signs are negative and $F = 0$.

These absences come from our choice of a cubic cell larger than the primitive one. The missing $hkl$ are not vectors of the true reciprocal lattice at all.

**Diamond** has the face-centred lattice and a second atom displaced by $(\tfrac14,\tfrac14,\tfrac14)$. The factor for face centring is multiplied by the factor of the pair:

$$
F_{hkl} = 4f\left[1+e^{-\mathrm i\pi(h+k+l)/2}\right]\qquad(h,k,l\text{ all even or all odd}).
$$

For odd indices $|F|^2 = 32f^2$. For even indices $F = 8f$ if $h+k+l$ is a multiple of $4$, and $F = 0$ otherwise. So silicon and diamond have no 200 peak and, to a very good approximation, no 222 peak. This absence is real information about the basis: 200 *is* a reciprocal lattice vector, but the two atoms scatter in opposition. A weak 222 peak is in fact observed, because the electrons in the bonds make the atoms not quite spherical.

## Worked example: NaCl and KCl

Sodium chloride has the face-centred lattice with $\mathrm{Na^+}$ at $(0,0,0)$ and $\mathrm{Cl^-}$ displaced by $(\tfrac12,0,0)$. For unmixed indices $h$, $k$ and $l$ have the same parity, so

$$
F_{hkl} = 4\left[f_\text{Na}+(-1)^hf_\text{Cl}\right].
$$

Even peaks measure the sum of the two form factors, odd peaks their difference. With the cube edge $a = 0.564\unit{nm}$ we have $q = 2\pi\sqrt{h^2+k^2+l^2}/a$. Tabulated form factors give:

| $hkl$ | $q$ (nm⁻¹) | $f_\text{Na}$ | $f_\text{Cl}$ | $\lvert F\rvert$ |
|---|---|---|---|---|
| 111 | $19.3$ | $8.98$ | $13.61$ | $18.5$ |
| 200 | $22.3$ | $8.68$ | $12.74$ | $85.7$ |
| 220 | $31.5$ | $7.64$ | $10.57$ | $72.8$ |

For equal numbers of equivalent planes, the 200 peak would be $(85.7/18.5)^2\approx21$ times as strong as the 111 peak. In a powder there are $m = 8$ planes of type 111 and $m = 6$ of type 200, and a geometrical factor $(1+\cos^22\theta)/(\sin^2\theta\cos\theta)$ takes account of polarization and of the way the grains are oriented. For $\lambda = 0.15406\unit{nm}$ the two angles are $2\theta = 27.4^\circ$ and $31.7^\circ$. The product of all factors makes the 111 peak $8.5\%$ of the 200 peak.

Potassium chloride has the same structure, with $a = 0.629\unit{nm}$. But $\mathrm{K^+}$ and $\mathrm{Cl^-}$ both have $18$ electrons, and their form factors are close. The odd peaks almost vanish: 111 falls to $0.5\%$ of 200. What remains, with all indices even, is the pattern of a simple cubic lattice with edge $a/2$. To X-rays, the two ions are nearly the same atom.

![Left: calculated form factors of three ions against q. They start from the number of electrons, 10 or 18, and fall. Right: calculated powder patterns. In NaCl the peaks with odd indices, thick and red, are weak but visible; in KCl they almost disappear because the form factors of the two ions nearly cancel](../../../figures/condensed-matter-physics/crystal-structure/form-factors-and-powder-patterns.svg)

## Checks

**Dimensions.** $\vec q\cdot\vec r_j$ is a number, and $\rho\,\dd^3r$ is a number of electrons, so $f$ and $F$ are dimensionless.

**Forward direction.** For $\vec q\to0$ all phases are $1$ and $F(0) = \sum_jf_j(0)$, the number of electrons in the cell. For the cubic cell of NaCl it is $4\times(10+18) = 112$. No peak can exceed this.

**Moving the origin.** Shifting all positions by $\vec d$ multiplies $F$ by $e^{-\mathrm i\vec q\cdot\vec d}$, which has modulus $1$. The intensity does not depend on where we start the cell, as it must not.

**Changing the cell.** Describe copper by its primitive cell with one atom. Then $F = f$ for every $\vec G$ and there are no absences. The cubic cell gives $4f$ for a cell four times as large, so $N$ is four times smaller. The product $NF$, which is what is measured, is the same.

## Common mistakes and limits

- **Adding intensities instead of amplitudes.** The sum over atoms comes first, then the square. Otherwise no peak could ever be missing.
- **Believing that the intensities give the structure directly.** They give $|F_{hkl}|$. The phase of $F$ is lost, and with it a direct Fourier inversion to $\rho(\vec r)$. This is the **phase problem** of crystallography. If the $f_j$ are real, $F(-\vec q) = F(\vec q)^*$, so $hkl$ and $\bar h\bar k\bar l$ also have equal intensities whether or not the crystal has a centre of symmetry.
- **Using $Z$ in place of $f$.** At the angles of the example the form factors are already well below $Z$.
- **Using X-ray form factors for neutrons.** Neutrons are scattered mainly by nuclei, and $f_j$ is replaced by a constant scattering length that differs irregularly between isotopes. Neutrons distinguish elements that X-rays confuse.
- **Forgetting thermal motion.** Vibrations blur the atoms and multiply each $f_j$ by a factor $e^{-\langle(\vec q\cdot\vec u_j)^2\rangle/2}$, where $\vec u_j$ is the displacement of the atom. Peaks at large $q$ weaken but do not broaden.
- **Confusing two meanings of the term.** For liquids, "structure factor" usually means the intensity per atom, $\langle|\sum_je^{-\mathrm i\vec q\cdot\vec r_j}|^2\rangle/N$, not an amplitude.

The theory assumes single scattering. It also assumes X-ray energies far from the absorption edges of the atoms; near an edge the $f_j$ become complex.

## Connections

The page completes the description of [diffraction](bragg-and-laue-diffraction.md): the [Bravais lattice](bravais-lattices.md) with its [reciprocal lattice](reciprocal-lattice.md) gives directions, and the basis of the [crystal](crystal-lattices.md) gives intensities. The same sum appears for electrons. In the *Nearly free electron model* the Fourier coefficient $V_{\vec G}$ of the crystal potential contains a factor of this kind, so a vanishing structure factor also removes an energy gap to first order. The thermal factor links diffraction to the amplitude of the *phonons*.
