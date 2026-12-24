---
id: atomic-molecular-optical-physics/one-electron-atoms/zeeman-effect
title: "Zeeman effect"
summary: "Shift and splitting of atomic levels in a weak external magnetic field."
prerequisites: [atomic-molecular-optical-physics/one-electron-atoms/fine-structure]
tags: [hydrogen-atom, zeeman-effect, lande-g-factor, bohr-magneton, magnetic-moment, perturbation-theory]
references:
  - title: "Zeeman effect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Zeeman_effect"
    license: "CC-BY-SA-4.0"
    note: "History (Zeeman 1896, Lorentz, Nobel 1902), normal and anomalous effect, weak-field condition, splitting of hydrogen 2s and 2p, sunspot fields."
  - title: "Bohr magneton"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bohr_magneton"
    license: "CC-BY-SA-4.0"
    note: "CODATA value 9.2740100657e-24 J/T = 5.7883817982e-5 eV/T."
  - title: "Fraunhofer lines"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fraunhofer_lines"
    license: "CC-BY-SA-4.0"
    note: "Wavelengths of the sodium D1 (589.592 nm) and D2 (588.995 nm) lines."
aliases: [effetto Zeeman, effetto Zeeman anomalo]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Put an atom in a magnetic field and its spectral lines split into several closely spaced components. Pieter Zeeman saw the first sign of this in 1896, as a broadening of the sodium lines between the poles of an electromagnet, and Hendrik Lorentz explained it at once with his theory of electrons bound in atoms; the two shared the Nobel Prize in 1902. The reason is that a bound electron is a small magnet. Its orbital motion and its spin each carry a magnetic moment, and a moment in a field $\vec B$ has an energy that depends on its orientation. Each level of definite total angular momentum $j$ therefore fans out into $2j+1$ sublevels, one for each projection $m_j$ along the field. The picture to keep in mind is the [fine-structure](fine-structure.md) ladder of levels $n\ell_j$, with each rung opening into a small, evenly spaced fan whose spread grows in proportion to $B$. This page treats the **weak-field** case, in which the magnetic energy is small compared with the fine-structure splittings, so that $j$ stays a good quantum number.

## Statement

The electron's magnetic moment is

$$
\vec\mu = -\frac{\mu_B}{\hbar}\left(\vec L + g_s\vec S\right), \qquad
\mu_B = \frac{e\hbar}{2m} = 9.274\times10^{-24}\unit{J/T} = 5.788\times10^{-5}\unit{eV/T},
$$

where $\mu_B$ is the **Bohr magneton**, $m$ and $-e$ are the electron's mass and charge, $\vec L$ and $\vec S$ its orbital and spin angular momenta, and $g_s \approx 2$ the spin $g$-factor. The minus sign comes from the negative charge. With $\vec B$ along $z$, the extra energy is

$$
H_Z = -\vec\mu\cdot\vec B = \frac{\mu_B B}{\hbar}\left(L_z + 2S_z\right).
$$

**Weak-field Zeeman effect.** If $\mu_B B$ is small compared with the fine-structure interval of the level, the state $|n\,\ell\,j\,m_j\rangle$ shifts by

$$
\Delta E = g_J\,\mu_B B\,m_j, \qquad
g_J = 1 + \frac{j(j+1) - \ell(\ell+1) + s(s+1)}{2j(j+1)},
$$

with $s = \tfrac12$. The **Landé factor** $g_J$ is a pure number: $2$ for $s_{1/2}$, $2/3$ for $p_{1/2}$, $4/3$ for $p_{3/2}$, $4/5$ for $d_{3/2}$ and $6/5$ for $d_{5/2}$. A level splits into $2j+1$ equally spaced sublevels, $g_J\mu_B B$ apart, symmetric about the unperturbed energy. Dividing by Planck's constant, $\mu_B/h = 14.00\unit{GHz/T}$.

## Derivation

Treat $H_Z$ as a perturbation of the fine-structure levels. Each level $n\ell_j$ is $(2j+1)$-fold degenerate, so first-order perturbation theory needs the states in which $H_Z$ is diagonal within it. Here they are already at hand: $H_Z$ commutes with $J_z$, and states with different $m_j$ cannot mix, so the shifts are just the diagonal elements $\langle j\,m_j|H_Z|j\,m_j\rangle$.

Write $L_z + 2S_z = J_z + S_z$. The first piece gives $m_j\hbar$ at once. The second needs care, because $S_z$ alone does not commute with $\vec J^{\,2}$. The way through is the **projection theorem**, a consequence of the [Wigner–Eckart theorem](../../algebra/lie-groups-and-lie-algebras/wigner-eckart-theorem.md): within states of one $j$, every vector operator acts like its projection on $\vec J$,

$$
\langle j\,m_j|S_z|j\,m_j\rangle = \frac{\langle\vec S\cdot\vec J\rangle}{j(j+1)\hbar^2}\,m_j\hbar .
$$

Since $\vec L = \vec J - \vec S$, squaring gives $\vec S\cdot\vec J = \tfrac12\left(\vec J^{\,2} + \vec S^{\,2} - \vec L^{\,2}\right)$, with value $\tfrac{\hbar^2}{2}\left[j(j+1) + s(s+1) - \ell(\ell+1)\right]$. Putting the pieces together,

$$
\langle H_Z\rangle = \mu_B B\,m_j\left[1 + \frac{j(j+1) + s(s+1) - \ell(\ell+1)}{2j(j+1)}\right] = g_J\,\mu_B B\,m_j .
$$

The **vector model** pictures the same result. Spin–orbit coupling makes $\vec L$ and $\vec S$ [precess](../../mechanics/rigid-body/precession-and-nutation.md) quickly about their sum $\vec J$; a weak field makes $\vec J$ precess slowly about $\vec B$. Averaged over the fast motion, only the components of $\vec L$ and $\vec S$ along $\vec J$ survive. Because spin counts twice in the moment, $\vec\mu$ is not parallel to $\vec J$, and the factor $g_J$ measures what remains of it along $\vec J$: $1$ for pure orbit, $2$ for pure spin, and even less than $1$ for $p_{1/2}$, where spin and orbit point in opposite directions.

## Spectral lines

An electric dipole transition between an upper level $u$ and a lower level $l$ obeys $\Delta m_j = 0$ or $\pm1$. Its frequency shifts by

$$
h\,\Delta\nu = \mu_B B\left(g_u m_u - g_l m_l\right).
$$

The $\Delta m_j = 0$ components, called $\pi$, are linearly polarized along $\vec B$ when viewed across the field; the $\Delta m_j = \pm1$ components, called $\sigma$, are circularly polarized when viewed along it. If $g_u = g_l = 1$, as in transitions between levels with no net spin, the shifts take only the three values $0$ and $\pm\mu_B B$: this **normal Zeeman effect** is the triplet that Lorentz's classical theory predicts, the shift $\mu_B B/h = eB/4\pi m$ being the Larmor frequency of an orbiting electron. When the $g$-factors differ, as they do for any transition involving a spin-$\tfrac12$ electron in hydrogen or sodium, the pattern has more lines; this was called the **anomalous Zeeman effect** because it could not be explained before electron spin was known.

For $p_{1/2}\to s_{1/2}$, with $g_u = 2/3$ and $g_l = 2$, the four allowed components sit at $\pm\tfrac23$ and $\pm\tfrac43$ in units of $\mu_B B$. For $p_{3/2}\to s_{1/2}$, with $g_u = 4/3$, six components sit at $\pm\tfrac13$, $\pm1$ and $\pm\tfrac53$. The same patterns appear in Lyman alpha ($2p\to1s$) of hydrogen and in the sodium D lines ($3p\to3s$), since only $\ell$, $s$ and $j$ enter.

![Energies of the six hydrogen 2p states against magnetic field, from 0 to 1 tesla, relative to 2p₁/₂ at zero field. Solid curves are exact (fine structure plus Zeeman term); dashed lines are the weak-field result g_J m_j μ_B B. The labels give m_j. The two agree in the shaded weak-field region and part as the Zeeman energy approaches the 10.95 GHz fine-structure interval; for m_j = ±3/2 the line is exact at all fields.](../../../figures/atomic-molecular-optical-physics/one-electron-atoms/zeeman-2p-levels.svg)

## Worked example: hydrogen n = 2 at 0.1 T

In $B = 0.1\unit{T}$ the unit of splitting is $\mu_B B/h = 14.00 \times 0.1 = 1.400\unit{GHz}$, about one eighth of the $10.95\unit{GHz}$ fine-structure interval found on the [fine-structure](fine-structure.md) page, so the weak-field formula should hold.

- $2s_{1/2}$, $g_J = 2$: $m_j = \pm\tfrac12$ shift by $\pm1.400\unit{GHz}$.
- $2p_{1/2}$, $g_J = 2/3$: $m_j = \pm\tfrac12$ shift by $\pm0.467\unit{GHz}$.
- $2p_{3/2}$, $g_J = 4/3$: $m_j = \pm\tfrac12$ shift by $\pm0.933\unit{GHz}$, and $m_j = \pm\tfrac32$ by $\pm2.800\unit{GHz}$.

In energy, $1.400\unit{GHz}$ is $5.79\times10^{-6}\unit{eV}$, about a part in $600\,000$ of the $3.4\unit{eV}$ binding energy of $n = 2$.

The figure tests this against an exact calculation, diagonalizing spin–orbit coupling and $H_Z$ together within the six $2p$ states. At $0.1\unit{T}$ the stretched states $m_j = \pm\tfrac32$ agree exactly, and the $m_j = \pm\tfrac12$ states differ by about $0.04\unit{GHz}$, 4 to 9 percent of their shifts. That size is what second-order perturbation theory predicts: $H_Z$ couples $2p_{3/2}$ and $2p_{1/2}$ with the same $m_j = \pm\tfrac12$ through a matrix element $(\sqrt2/3)\,\mu_B B$, giving $(0.471\times1.400\unit{GHz})^2/10.95\unit{GHz} = 0.040\unit{GHz}$.

**Sodium.** The D lines are at $588.995\unit{nm}$ and $589.592\unit{nm}$ in air, a fine-structure interval of $515\unit{GHz}$, so a field of $1\unit{T}$, typical of Zeeman's electromagnet, is still weak. The D1 line ($3p_{1/2}\to3s_{1/2}$) splits into components at $\pm\tfrac23\times14.0 = \pm9.33\unit{GHz}$ and $\pm18.7\unit{GHz}$, that is $\pm0.011\unit{nm}$ and $\pm0.022\unit{nm}$ at $589.6\unit{nm}$: small enough that Zeeman's first observation showed only a broadening.

## Checks

- **Dimensions.** $\mu_B = e\hbar/2m$ has units $\mathrm{C\,J\,s/kg}$; since $1\unit{T} = 1\unit{kg/(C\,s)}$, $\mu_B B$ is in joules.
- **Limits of $g_J$.** With no spin ($s = 0$, $j = \ell$), $g_J = 1$; with no orbit ($\ell = 0$, $j = s$), $g_J = 2$.
- **Centre of gravity.** The shifts $g_J\mu_B B\,m_j$ sum to zero over $m_j$, so the mean energy of each level is unchanged to first order.
- **Validity.** The second-order shift is of order $(\mu_B B)^2/\Delta E_\text{fs}$; the linear law holds while this is small compared with $\mu_B B$, that is $\mu_B B \ll \Delta E_\text{fs}$: below about $0.8\unit{T}$ for hydrogen $n = 2$, about $37\unit{T}$ for sodium $3p$.

## Common mistakes and limits

- **Using $g = 1$ for every level.** That gives the normal triplet. Spin counts twice, and the factor $g_J$ is essential.
- **Using the uncoupled formula $\mu_B B(m_\ell + 2m_s)$ in a weak field.** It is the strong-field result, valid only when the field breaks the spin–orbit coupling.
- **Expecting a single line to split into $2j+1$ components.** Lines involve two levels; the number of components follows from the selection rules and both $g$-factors.
- **Forgetting the nucleus.** This page ignores nuclear spin. Hydrogen's ground-state hyperfine interval is $1.42\unit{GHz}$, the 21 cm line, and $n = 2$ intervals are smaller. In fields so weak that $\mu_B B$ is below these, the levels to split are the hyperfine levels, with their own $g$-factors.
- **Taking $g_s = 2$ as exact.** The measured value, about $2.0023$, differs slightly because of quantum electrodynamics.

## Connections

The page builds on the [fine structure](fine-structure.md) levels $n\ell_j$, the states the field splits, and uses angular momentum coupling through [Clebsch–Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md). The $2s_{1/2}$ and $2p_{1/2}$ sublevels shift differently, which matters for measurements of the [Lamb shift](lamb-shift.md), made in magnetic fields. When the field grows until $\mu_B B$ exceeds the fine-structure interval, the coupling of $\vec L$ and $\vec S$ breaks and the levels regroup by $m_\ell + 2m_s$, as the right side of the figure begins to show: that is the *Paschen–Back effect*. In a *magneto-optical trap* a field that grows away from the centre Zeeman-shifts the atoms' resonance by an amount that depends on position, and circularly polarized laser beams turn the shift into a restoring force. Astronomers read the same splitting in reverse: the Zeeman broadening of lines from sunspots revealed fields of $0.1\unit{T}$ and more.
