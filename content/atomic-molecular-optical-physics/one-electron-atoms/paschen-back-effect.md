---
id: atomic-molecular-optical-physics/one-electron-atoms/paschen-back-effect
title: Paschen-Back effect
summary: Behavior of atomic levels in a magnetic field strong enough to decouple orbital and spin angular momenta.
prerequisites: [atomic-molecular-optical-physics/one-electron-atoms/zeeman-effect]
tags: [hydrogen-atom, paschen-back-effect, spin-orbit-coupling, magnetic-field, perturbation-theory]
aliases: [effetto Paschen-Back]
references:
  - title: Zeeman effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Zeeman_effect
    license: CC-BY-SA-4.0
    note: "Checked the naming, the strong-field condition, m_l and m_s as good quantum numbers, and the three groups of lines, each a cluster when fine structure is included."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In a weak magnetic field each fine-structure level of an atom splits into a small fan, with a spacing that depends on the level through its Landé factor. The resulting pattern of spectral lines is complicated. One might expect a stronger field to make it worse. The opposite happens: when the field is strong enough, the many components rearrange and merge into a simple group of three, the pattern that classical physics predicts for an electron without spin. This rearrangement is the **Paschen-Back effect**, named after Friedrich Paschen and Ernst Back.

## The idea in words

Two influences compete for the electron's angular momenta. The spin-orbit interaction ties the orbital angular momentum $\vec L$ to the spin $\vec S$. The external field $\vec B$ acts on the magnetic moment of each of them separately.

In a weak field the spin-orbit interaction wins. $\vec L$ and $\vec S$ precess quickly about their sum $\vec J$, and only $\vec J$ turns slowly about the field. This is the regime of the [Zeeman effect](zeeman-effect.md). In a strong field the order is reversed: $\vec L$ and $\vec S$ each precess about $\vec B$, the spin twice as fast, and the coupling between them is only a small correction. In general the total angular momentum no longer has a definite magnitude, while the components of $\vec L$ and $\vec S$ along the field do.

"Strong" has a precise meaning: the magnetic energy must be much larger than the fine-structure interval. The field needed therefore depends on the level, and not only on the atom.

## Precise statement

Let $\vec B$ point along $z$. Neglecting the nuclear spin, the part of the Hamiltonian that splits a level of given $n$ and $\ell$ is

$$
H=\frac{A}{\hbar^2}\,\vec L\cdot\vec S+\frac{\mu_BB}{\hbar}\,(L_z+2S_z),
$$

where $\mu_B$ is the Bohr magneton, with $\mu_B/h=14.00\unit{GHz/T}$, $h=2\pi\hbar$ is the Planck constant, and the spin $g$-factor is taken as $2$. The energy $A$ measures the spin-orbit coupling. Since $\vec L\cdot\vec S=\tfrac12(\vec J^{\,2}-\vec L^{\,2}-\vec S^{\,2})$, the two levels at $B=0$ are $\tfrac12A\ell$ for $j=\ell+\tfrac12$ and $-\tfrac12A(\ell+1)$ for $j=\ell-\tfrac12$, so the fine-structure interval is

$$
\Delta E_\text{fs}=A\left(\ell+\tfrac12\right).
$$

Energies here are measured from the mean energy of all the states of the level.

**Strong field.** If $\mu_BB\gg\Delta E_\text{fs}$, the energies are, to first order in $A$,

$$
E(m_\ell,m_s)=\mu_BB\,(m_\ell+2m_s)+A\,m_\ell m_s ,
$$

where $m_\ell=-\ell,\dots,\ell$ and $m_s=\pm\tfrac12$ give the components $m_\ell\hbar$ and $m_s\hbar$ of $\vec L$ and $\vec S$ along the field.

**Spectral lines.** Electric dipole transitions obey $\Delta m_s=0$ and $\Delta m_\ell=0,\pm1$. If $A$ is ignored, every line shifts by $0$ or $\pm\mu_BB$, a triplet.

## Derivation

**The strong-field levels.** The magnetic term commutes with $L_z$ and $S_z$. Its eigenstates are the uncoupled states $|m_\ell,m_s\rangle$, with energies $\mu_BB(m_\ell+2m_s)$. We treat the spin-orbit term as the perturbation. Write

$$
\vec L\cdot\vec S=L_zS_z+\tfrac12\left(L_+S_-+L_-S_+\right),
$$

where $L_\pm$ and $S_\pm$ raise or lower $m_\ell$ and $m_s$ by one unit. The first term is diagonal, with value $\hbar^2m_\ell m_s$, and gives the correction $A\,m_\ell m_s$. The other two change $m_s$, so they have no diagonal elements. They do not matter in first order even among degenerate states: they conserve $m_\ell+m_s$, while two states with equal $m_\ell+2m_s$ and different $m_s$ have different $m_\ell+m_s$.

**Why the spectrum is simple.** The electric dipole operator $-e\vec r$ acts on the position of the electron and not on its spin. Between states with definite $m_s$ it cannot change $m_s$. The spin energy $2\mu_BB\,m_s$ is then the same in the initial and in the final level and drops out of the difference. What remains is $\mu_BB\,\Delta m_\ell$, just as for a particle without spin.

**All fields, for a p level.** For $\ell=1$ the problem can be solved exactly. The component $m_j=m_\ell+m_s$ of $\vec J$ is conserved at every field. The states with $m_j=\pm\tfrac32$ are alone, and their energies $\tfrac12A\pm2\mu_BB$ are exact. For $m_j=\tfrac12$ two states mix, $|0,\tfrac12\rangle$ and $|1,-\tfrac12\rangle$. The ladder operators give the off-diagonal element $\tfrac12A\cdot\sqrt2\cdot1=A/\sqrt2$, and with $x=\mu_BB$ the matrix is

$$
\begin{pmatrix}x & A/\sqrt2\\ A/\sqrt2 & -A/2\end{pmatrix},\qquad
E=\tfrac12\left[x-\tfrac A2\pm\sqrt{\left(x+\tfrac A2\right)^2+2A^2}\,\right].
$$

Changing the sign of $x$ gives the energies for $m_j=-\tfrac12$.

![Left: exact energies of the six hydrogen 2p states from 0 to 3 T, solid, and the strong-field formula, dashed. Right: calculated components of the Lyman-alpha line at four fields, with height proportional to strength; ten lines at 0.3 T turn into a triplet with split outer members](../../../figures/atomic-molecular-optical-physics/one-electron-atoms/paschen-back-levels.svg)

## Worked example: Lyman alpha at 3 T

The Lyman-alpha line of hydrogen is the transition between $2p$ and $1s$. The $2p$ interval is $\Delta E_\text{fs}/h=10.95\unit{GHz}$, so $A/h=\tfrac23\times10.95=7.30\unit{GHz}$. The magnetic energy equals the interval at $10.95/14.00=0.78\unit T$. At $B=3\unit T$ it is $\mu_BB/h=41.99\unit{GHz}$, almost four times the interval.

| $m_\ell$ | $m_s$ | strong-field formula (GHz) | exact (GHz) |
|---|---|---|---|
| $1$ | $+\tfrac12$ | $87.63$ | $87.63$ |
| $0$ | $+\tfrac12$ | $41.99$ | $42.57$ |
| $-1$ | $+\tfrac12$ | $-3.65$ | $-2.97$ |
| $1$ | $-\tfrac12$ | $-3.65$ | $-4.23$ |
| $0$ | $-\tfrac12$ | $-41.99$ | $-42.67$ |
| $-1$ | $-\tfrac12$ | $-80.33$ | $-80.33$ |

The error of the formula, about $0.6\unit{GHz}$, is the second-order shift: the square of the off-diagonal element divided by the distance of the levels, $(5.16)^2/41.99=0.63\unit{GHz}$.

The $1s$ level has $m_\ell=0$ and energies $\pm41.99\unit{GHz}$. Subtracting them gives the lines. The two with $\Delta m_\ell=0$ lie at $+0.58$ and $-0.68\unit{GHz}$, close to zero. The lines with $m_\ell=1$ in the upper level lie at $45.64$ and $37.76\unit{GHz}$, and those with $m_\ell=-1$ at $-38.34$ and $-44.96\unit{GHz}$. To first order they are at $\pm\mu_BB\pm\tfrac12A$: each outer member of the triplet is a doublet whose separation is $A/h=7.3\unit{GHz}$, and this distance no longer grows with the field.

In the weak-field pattern Lyman alpha has ten components. Four of them need a change of $m_s$ in the strong-field limit, and they fade away, as the right side of the figure shows. At $3\unit T$ they retain less than $2\%$ of the strength of a full line.

## Checks

- **Weak-field limit.** For $x\ll A$ the square root is approximately $\tfrac32A+\tfrac13x$. The energies become $\tfrac12A+\tfrac23x$ and $-A+\tfrac13x$, which are $g_J\mu_BB\,m_j$ with $m_j=\tfrac12$ and the Landé factors $\tfrac43$ and $\tfrac23$ of the Zeeman page.
- **Strong-field limit.** For $x\gg A$ the square root is approximately $x+\tfrac12A+A^2/x$, and the energies tend to $x$ and $-\tfrac12A$, as the general formula requires.
- **Sum of the energies.** The six energies in either column of the table add to zero, apart from rounding. The sum of the eigenvalues is the trace of $H$, which vanishes at every field.
- **Dimensions.** $\mu_BB$ is $(\mathrm{J/T})\,\mathrm T=\mathrm J$, and $A$ is an energy by definition.

## Common mistakes and limits

- **Judging the field by its size in tesla.** For the $3p$ level of sodium the interval is $515\unit{GHz}$, and the two energies become equal only at $37\unit T$. A field of $3\unit T$ is strong for the hydrogen $2p$ level and weak for this one.
- **Using $j$ as a label in a strong field.** $\vec J^{\,2}$ does not commute with $L_z+2S_z$. The label that stays valid for every state at every field is $m_j$.
- **Believing that the spin has no energy in the field.** The spin splits both levels. It is the *line* that does not show it, because both levels shift equally.
- **Expecting to see the inner structure easily.** In hydrogen gas at $300\unit K$ the thermal motion of the atoms broadens Lyman alpha to about $30\unit{GHz}$. This hides the $7.3\unit{GHz}$ doublets, although the triplet at $\pm42\unit{GHz}$ can be recognized.
- **Extending the formula to any field.** A term proportional to $B^2r^2$, the diamagnetic energy, has been left out. For $2p$ at $3\unit T$ it is at most about $0.003\unit{GHz}$, but it grows as $B^2$ and roughly as $n^4$, and it dominates for highly excited atoms or in the enormous fields of some white dwarfs.

## Connections

The page completes the [Zeeman effect](zeeman-effect.md), which treats the limit of weak fields, and takes the interval of the $2p$ level from the [fine structure](fine-structure.md). The change from the coupled states $|j,m_j\rangle$ to the uncoupled $|m_\ell,m_s\rangle$ is made with the [Clebsch-Gordan coefficients](../../algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md). The same competition takes place between the electron and the nuclear spin in [hyperfine structure](hyperfine-structure.md). Its intervals are much smaller, so the decoupling comes sooner: for the ground state of hydrogen, with an interval of $1.42\unit{GHz}$, the splitting $2\mu_BB$ of the electron spin equals the interval near $0.05\unit T$. In atoms with several electrons, *LS coupling* is broken by a strong field in the same way, with total $\vec L$ and $\vec S$ in place of those of one electron.
