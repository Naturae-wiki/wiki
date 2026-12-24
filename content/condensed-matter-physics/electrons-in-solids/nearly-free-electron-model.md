---
id: condensed-matter-physics/electrons-in-solids/nearly-free-electron-model
title: Nearly free electron model
summary: Weak periodic potential opens gaps at Brillouin zone boundaries, producing the band structure of simple metals.
prerequisites:
  - condensed-matter-physics/electrons-in-solids/blochs-theorem
tags: [condensed-matter, energy-bands, band-gap, brillouin-zone, perturbation-theory]
aliases: [modello degli elettroni quasi liberi, elettrone quasi libero]
references:
  - title: Nearly free electron model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nearly_free_electron_model
    license: CC-BY-SA-4.0
    note: Checked that first-order shifts arise only for (nearly) degenerate waves at Bragg planes, that these open the gap, and the two reasons why the effective potential is weak.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[Bloch's theorem](blochs-theorem.md) tells us the form of the electron states in a crystal but not their energies. In sodium, aluminium and other simple metals the energies are surprisingly close to those of electrons in an empty box. The nearly free electron model takes this as its starting point: it begins with free electrons and adds the periodic potential as a small disturbance. The disturbance does almost nothing to most electrons. For a few special wave vectors, however weak it is, it changes the picture completely and opens an energy gap.

## The idea in words

An electron wave passing through a row of ions is slightly reflected by each one. The reflections usually arrive with different phases and cancel, so the wave goes on. There is one exception: when the path between successive planes of ions, there and back, is a whole number of wavelengths, all reflections add up. This is Bragg's condition, familiar from X-ray diffraction. The wave is turned back, turned forward again, and ends as a standing wave.

Two standing waves can be formed from the same pair of travelling waves. One has its maxima of density on the ions, where the potential energy of the electron is low. The other has them between the ions, where it is high. The two states have the same kinetic energy but different potential energies. The difference is the gap.

![Left: energy against wave number near G/2, from the two-wave formula. The free parabola, dashed, splits into a lower and an upper band, solid, separated by a gap 2|V_G|, here 0.4 times the free energy at G/2. Right: densities of the two standing waves at k = G/2; the lower state gathers electrons on the ions, the upper one, dashed, between them](../../../figures/condensed-matter-physics/electrons-in-solids/gap-at-the-zone-boundary.svg)

## Precise statement

The potential energy has the periodicity of the lattice, so $V(\vec r) = \sum_{\vec G}V_{\vec G}\,e^{\mathrm i\vec G\cdot\vec r}$, where $\vec G$ runs over the [reciprocal lattice](../crystal-structure/reciprocal-lattice.md) and the coefficients $V_{\vec G}$ are energies. Because $V$ is real, $V_{-\vec G} = V_{\vec G}^*$. We measure energies from the average potential, so $V_{\vec 0} = 0$. Let

$$
\varepsilon_{\vec k} = \frac{\hbar^2k^2}{2m_e}
$$

be the energy of a free electron of mass $m_e$ and wave vector $\vec k$. The model assumes that $|V_{\vec G}|$ is small compared with the energies of the conduction electrons. Then:

- **Away from the condition below**, the energy is $\varepsilon_{\vec k}$ plus a correction of second order in $V$.
- **Near a wave vector where $\varepsilon_{\vec k} = \varepsilon_{\vec k-\vec G}$**, the two bands are

$$
E_\pm(\vec k) = \frac{\varepsilon_{\vec k}+\varepsilon_{\vec k-\vec G}}2\pm\sqrt{\left(\frac{\varepsilon_{\vec k}-\varepsilon_{\vec k-\vec G}}2\right)^2+|V_{\vec G}|^2} .
$$

- **Exactly at the condition**, they are separated by the gap $E_+-E_- = 2|V_{\vec G}|$.

The condition $\varepsilon_{\vec k} = \varepsilon_{\vec k-\vec G}$ means $|\vec k| = |\vec k-\vec G|$: the point $\vec k$ is as far from $\vec G$ as from the origin. It lies on the plane that bisects $\vec G$ at right angles, called a **Bragg plane**. The boundary of the first Brillouin zone is made of such planes.

## Derivation

Start from the plane-wave form of the Schrödinger equation found on the Bloch page. For $\psi = \sum_{\vec G}c_{\vec G}\,e^{\mathrm i(\vec k+\vec G)\cdot\vec r}$ and energy $E$,

$$
(\varepsilon_{\vec k+\vec G}-E)\,c_{\vec G}+\sum_{\vec G'}V_{\vec G-\vec G'}\,c_{\vec G'} = 0 .
$$

**Ordinary wave vectors.** Suppose the state is almost the plane wave $\vec k$, so $c_{\vec 0}\approx1$, $E\approx\varepsilon_{\vec k}$ and the other coefficients are small. The equation for the wave $\vec k-\vec G$ then gives, to first order,

$$
c_{-\vec G} = \frac{V_{-\vec G}}{\varepsilon_{\vec k}-\varepsilon_{\vec k-\vec G}} .
$$

Inserting this in the equation for $c_{\vec 0}$, and using $V_{\vec G}V_{-\vec G} = |V_{\vec G}|^2$,

$$
E\approx\varepsilon_{\vec k}+\sum_{\vec G\ne\vec 0}\frac{|V_{\vec G}|^2}{\varepsilon_{\vec k}-\varepsilon_{\vec k-\vec G}} .
$$

The correction is of second order. Waves of higher energy push the level down, and waves of lower energy push it up. The result is meaningless when a denominator is comparable with $|V_{\vec G}|$ or smaller: the coefficient $c_{-\vec G}$ is then no longer small.

**Near a Bragg plane.** In that case the waves $\vec k$ and $\vec k-\vec G$ must be treated on an equal footing. All others remain small and are dropped. Two equations are left:

$$
(\varepsilon_{\vec k}-E)\,c_{\vec 0}+V_{\vec G}\,c_{-\vec G} = 0,\qquad
V_{\vec G}^*\,c_{\vec 0}+(\varepsilon_{\vec k-\vec G}-E)\,c_{-\vec G} = 0 .
$$

They have a nonzero solution if $(\varepsilon_{\vec k}-E)(\varepsilon_{\vec k-\vec G}-E) = |V_{\vec G}|^2$. Solving this quadratic equation gives $E_\pm$.

**The states on the plane.** With $\varepsilon_{\vec k} = \varepsilon_{\vec k-\vec G}$ and $V_{\vec G}$ real and negative, as for ions that attract electrons and sit at the lattice points, the lower solution has $c_{-\vec G} = c_{\vec 0}$ and the upper one $c_{-\vec G} = -c_{\vec 0}$. The densities are

$$
|\psi_-|^2\propto\cos^2\frac{\vec G\cdot\vec r}2,\qquad|\psi_+|^2\propto\sin^2\frac{\vec G\cdot\vec r}2 ,
$$

the two patterns of the figure.

**Curvature at the gap.** Write $\vec k = \vec G/2+\vec q$ with $\vec q$ parallel to $\vec G$, and let $E_\text{B} = \hbar^2(G/2)^2/2m_e$ be the free energy at the plane. Then $\varepsilon_{\vec k}-\varepsilon_{\vec k-\vec G} = \hbar^2Gq/m_e$. Expanding the square root for small $q$,

$$
E_\pm\approx E_\text{B}\pm|V_{\vec G}|+\frac{\hbar^2q^2}{2m_e}\left(1\pm\frac{2E_\text{B}}{|V_{\vec G}|}\right) .
$$

The term linear in $q$ has disappeared. The bands meet the plane with zero slope, so the velocity $\tfrac1\hbar\,\partial E/\partial q$ across the plane vanishes, as it must for a standing wave. Smaller gaps give more sharply curved bands.

## Worked example: sodium

Sodium is body-centred cubic with cube edge $a = 0.429\unit{nm}$ and one conduction electron per atom. Its electron density is $n = 2/a^3 = 2.53\times10^{28}\unit{m^{-3}}$. The [Fermi wave vector](free-fermi-gas.md) is $k_F = (3\pi^2n)^{1/3} = 9.09\unit{nm^{-1}}$ and the Fermi energy $3.15\unit{eV}$.

**Distance to the zone boundary.** The shortest reciprocal lattice vectors have length $G = 2\pi\sqrt2/a = 20.71\unit{nm^{-1}}$. The nearest Bragg planes are at $G/2 = 10.36\unit{nm^{-1}}$, where $E_\text{B} = 4.09\unit{eV}$. The Fermi sphere reaches only $87.7\%$ of the way, so no occupied state lies on a Bragg plane.

**Effect of the potential.** Take $|V_{\vec G}| = 0.25\unit{eV}$ as an illustrative size. On the plane the levels are $3.84$ and $4.34\unit{eV}$, a gap of $0.5\unit{eV}$. For the electron at the Fermi sphere closest to the plane, $\varepsilon_{\vec k} = 3.145$ and $\varepsilon_{\vec k-\vec G} = 5.151\unit{eV}$. The formula gives $E_- = 3.114\unit{eV}$: a shift of only $-0.031\unit{eV}$, or $1\%$. The second-order expression gives the same number to within $2\%$. The state is still $98.5\%$ the original plane wave.

This is why sodium behaves so much like a free Fermi gas. The gaps exist, but above the filled states. Aluminium, face-centred cubic with three electrons per atom, is different: the radius of its free Fermi sphere is $1.30$ times the distance to the Bragg planes along the body diagonals of the cube and $1.13$ times that to the planes along the cube axes. The sphere crosses these planes, and the gaps cut the Fermi surface into pieces.

## A gap at a plane is not yet a band gap

In one dimension every gap at $k = \pm G/2$ forbids an interval of energies. In two or three dimensions it may not. Take a square lattice with $a = 0.4\unit{nm}$ and $V = -2U[\cos(2\pi x/a)+\cos(2\pi y/a)]$, so that $|V_{\vec G}| = U$ for the four shortest $\vec G$. The free energy at the middle of a zone edge is $E_X = 2.35\unit{eV}$; at the corner of the zone it is twice as large.

With $U = 0.25\unit{eV}$ the second band begins at $2.58\unit{eV}$, at the middle of an edge, while the first band ends at $4.19\unit{eV}$, at a corner. The bands overlap, and no energy between them is forbidden. Two electrons per cell would fill parts of both, and the crystal would be a metal. The two bands separate only for $U>0.82\unit{eV}$. The estimate $E_X+U = 2(E_X-U)$, or $U = E_X/3 = 0.78\unit{eV}$, explains the size of this value.

## Why the potential can be treated as weak

The bare attraction of an ion is strong, so the assumption needs a reason. There are two. First, the conduction electrons are kept out of the ion cores by the Pauli principle, since the inner states are already occupied; the attraction near the nucleus is largely compensated by the kinetic energy that this exclusion costs. Secondly, the other electrons screen the charge of each ion. What remains is a weak effective potential, called a **pseudopotential**. The $V_{\vec G}$ of the model are its Fourier coefficients.

## Checks

**Dimensions.** $V_{\vec G}$ is an energy, like $\varepsilon_{\vec k}$, and the factor $2E_\text{B}/|V_{\vec G}|$ is a number.

**Zero potential.** For $V_{\vec G}\to0$ the square root becomes $\tfrac12|\varepsilon_{\vec k}-\varepsilon_{\vec k-\vec G}|$ and $E_\pm$ are the two free energies.

**Far from the plane.** If $|\varepsilon_{\vec k}-\varepsilon_{\vec k-\vec G}|\gg|V_{\vec G}|$, expanding the root gives $\varepsilon_{\vec k}+|V_{\vec G}|^2/(\varepsilon_{\vec k}-\varepsilon_{\vec k-\vec G})$, the second-order result.

**Exact comparison.** In one dimension with $a = 0.4\unit{nm}$, a cosine potential with $U = 0.25\unit{eV}$ has a computed first gap of $0.49991\unit{eV}$, against $2U = 0.5\unit{eV}$.

## Common mistakes and limits

- **Thinking that the gap is of second order.** The shift of ordinary states is proportional to $|V_{\vec G}|^2$, but the gap is proportional to $|V_{\vec G}|$.
- **Saying that Bragg reflection stops the electron.** The state on the plane is a standing wave; no scattering event takes place in time.
- **Expecting a gap at every Bragg plane.** If the atoms of the cell scatter in antiphase, $V_{\vec G} = 0$ and that gap is absent to first order. This is the same cancellation as in the *structure factor*.
- **Using two waves at edges and corners of the zone**, where three or more free waves have equal energy. All of them must be kept.
- **Applying the model to narrow bands.** The $d$ electrons of transition metals stay close to their atoms, and the *Tight-binding model* is the better start.

## Connections

The model is the weak-potential limit of [Bloch's theorem](blochs-theorem.md); the opposite limit is the *Tight-binding model*, and both lead to bands and gaps. The page on *periodic potentials* shows the same physics exactly in one dimension. *Fermi surfaces* uses the bending of the bands near Bragg planes, *Effective mass* the curvature found here, and *Metals, insulators and semiconductors* the overlap of bands.
