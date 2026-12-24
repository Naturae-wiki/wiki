---
id: atomic-molecular-optical-physics/radiation-matter-interaction/selection-rules
title: Selection rules
summary: Conditions on quantum numbers that determine which radiative transitions are allowed.
prerequisites: [atomic-molecular-optical-physics/radiation-matter-interaction/electric-dipole-transitions]
tags: [selection-rules, electric-dipole, parity, angular-momentum, forbidden-transitions]
aliases: [regole di selezione]
references:
  - title: Selection rule
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Selection_rule
    license: CC-BY-SA-4.0
    note: Checked the parity of electric and magnetic multipoles, the absence of zero-angular-momentum photons, the meaning of forbidden, and intercombination lines.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A hydrogen atom in the $3d$ level has enough energy to drop to $2p$, to $2s$ or to $1s$. In practice it goes to $2p$, and the other two lines are missing at the strength one would expect. The energy is available, but the matrix element that drives the transition is zero. A **selection rule** is a condition on the quantum numbers of two states that must hold for a given kind of transition between them to have a nonzero amplitude. Selection rules explain why spectra contain far fewer lines than there are pairs of levels.

## The idea in words

The rate of a transition contains an integral over the electron's position: final wave function, times the operator that represents the light, times initial wave function. If the integrand has a symmetry that makes positive and negative parts cancel exactly, the integral is zero whatever the details of the atom. So most selection rules follow from symmetry alone, without knowing the radial functions.

There is an equivalent picture with photons. A single photon carries away at least one unit of angular momentum. It also has a definite parity if it is emitted as a definite multipole. Total angular momentum and parity of atom plus photon are conserved, so the atom must change in a way that matches the photon.

## Precise statement

For [electric dipole transitions](electric-dipole-transitions.md) (E1) the operator is $\vec d=-e\,\vec r$, and the rate is proportional to $|\langle b|\vec d|a\rangle|^2$, where $a$ and $b$ are the two states. For one electron with quantum numbers $\ell$, $m$ (orbital), $m_s$ (spin) and $j$, $m_j$ (total), the matrix element vanishes unless

$$
\Delta\ell=\pm1,\qquad \Delta m=0,\pm1,\qquad \Delta m_s=0,
$$

or, for [fine-structure](../one-electron-atoms/fine-structure.md) states $n\ell_j$,

$$
\Delta\ell=\pm1,\qquad \Delta j=0,\pm1,\qquad \Delta m_j=0,\pm1 .
$$

The principal quantum number $n$ is unrestricted. For an atom with several electrons, total angular momentum $J$ and projection $M_J$, the general conditions for the three strongest kinds of radiation are

| | E1 | M1 | E2 |
|---|---|---|---|
| parity | changes | same | same |
| $\Delta J$ | $0,\pm1$ | $0,\pm1$ | $0,\pm1,\pm2$ |
| but not | $0\to0$ | $0\to0$ | $0\to0$, $\tfrac12\to\tfrac12$, $0\leftrightarrow1$ |
| $\Delta M_J$ | $0,\pm1$ | $0,\pm1$ | $0,\pm1,\pm2$ |

M1 is magnetic dipole and E2 electric quadrupole radiation. One more exclusion holds for E1 and M1: if $\Delta J=0$, the component $M_J=0\to M_J=0$ vanishes.

## Derivation

**Parity.** Inversion replaces $\vec r$ by $-\vec r$. A one-electron state with orbital number $\ell$ is multiplied by $(-1)^\ell$. The integrand $\psi_b^*\,\vec r\,\psi_a$ is then multiplied by $(-1)^{\ell_b+1+\ell_a}$. If this factor is $-1$, contributions from $\vec r$ and $-\vec r$ cancel. A nonzero integral needs $\ell_a+\ell_b$ odd.

**The rule for $m$.** Let $L_z$ be the orbital angular momentum operator along $z$. It commutes with $z$, so $0=\langle b|L_zz-zL_z|a\rangle=\hbar(m_b-m_a)\langle b|z|a\rangle$. Either $m_b=m_a$ or the matrix element of $z$ is zero. For the combinations $r_\pm=x\pm iy$ the commutator is $[L_z,r_\pm]=\pm\hbar\,r_\pm$, which gives $(m_b-m_a\mp1)\langle b|r_\pm|a\rangle=0$. So $r_\pm$ connects only states with $m_b=m_a\pm1$. Since $x$ and $y$ are combinations of $r_+$ and $r_-$, these are the only possibilities.

**The rule for $\ell$.** The components $z$ and $r_\pm$ are $r$ times [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md) of order one. Multiplying $Y_1^q$ by $Y_{\ell_a}^{m_a}$ combines angular momenta $1$ and $\ell_a$, so the product contains only orders $\ell_a-1$, $\ell_a$ and $\ell_a+1$. Orthogonality of the harmonics removes every other $\ell_b$. Parity removes $\ell_b=\ell_a$, which leaves $\Delta\ell=\pm1$.

**Spin and $j$.** The operator $\vec r$ does not act on spin, so the spin projection cannot change. For states of definite $j$, use the [Wigner–Eckart theorem](../../algebra/lie-groups-and-lie-algebras/wigner-eckart-theorem.md): a vector operator connects $j_a$ to $j_b$ only if $|j_a-1|\le j_b\le j_a+1$. This gives $\Delta j=0,\pm1$ and excludes $0\to0$, because $1$ and $0$ cannot combine to $0$. The theorem also covers the excluded component: the Clebsch–Gordan coefficient $\langle j\,0;1\,0|j\,0\rangle$ is zero.

**Other multipoles.** The M1 operator is a combination of orbital and spin angular momentum. It is a vector, like $\vec r$, but does not change sign under inversion. The E2 operator is built from products of two coordinates such as $xy$. It is even, and combines angular momentum $2$ with $J_a$. The table follows from the same two arguments.

## Polarization

The three values of $\Delta m$ correspond to three polarizations relative to the chosen axis $z$. Light polarized along $z$ drives $\Delta m=0$, called a $\pi$ transition. Light circularly polarized in the $xy$ plane drives $\Delta m=+1$ or $\Delta m=-1$ in absorption, called $\sigma^+$ and $\sigma^-$. A beam travelling along $z$ has its electric field in the $xy$ plane, so it cannot drive $\pi$ transitions. In a magnetic field the three groups have different frequencies, which is what the [Zeeman effect](../one-electron-atoms/zeeman-effect.md) shows.

## Worked example: how many lines are in Hα?

The red Hα line of hydrogen is the transition $n=3\to n=2$ at a vacuum wavelength of $656.47\unit{nm}$. With fine structure, the upper level contains $3s_{1/2}$, $3p_{1/2}$, $3p_{3/2}$, $3d_{3/2}$ and $3d_{5/2}$, the lower level $2s_{1/2}$, $2p_{1/2}$ and $2p_{3/2}$. That makes $5\times3=15$ pairs.

The rule $\Delta\ell=\pm1$ removes seven: $3s\to2s$ (one), $3p\to2p$ (four) and $3d\to2s$ (two). The rule $\Delta j=0,\pm1$ removes one more, $3d_{5/2}\to2p_{1/2}$, for which $\Delta j=-2$. **Seven** components remain, drawn on the left of the figure.

Their positions follow from the first-order fine-structure formula, and span $14.2\unit{GHz}$, or $0.020\unit{nm}$. The three $3d\to2p$ components show how angular momentum also fixes relative strengths. For equally populated sublevels their intensities, $3d_{5/2}\to2p_{3/2}$, $3d_{3/2}\to2p_{3/2}$ and $3d_{3/2}\to2p_{1/2}$, are in the ratio $9:1:5$. The first and the last lie $9.9\unit{GHz}$ apart and dominate, so at moderate resolution Hα looks like a doublet.

![Left: the seven allowed components of the Hα line, drawn as arrows from the five n = 3 fine-structure levels to the three n = 2 levels; solid from 3d, dashed from 3p, dotted from 3s. Right: calculated position and intensity of each component for equally populated upper sublevels; components at the same frequency are stacked. The two tallest are 9.9 GHz apart](../../../figures/atomic-molecular-optical-physics/radiation-matter-interaction/h-alpha-components.svg)

In the figure two pairs of components fall at the same frequency, since the formula depends on $n$ and $j$ alone. The [Lamb shift](../one-electron-atoms/lamb-shift.md), about $1\unit{GHz}$, separates $2s_{1/2}$ from $2p_{1/2}$ and splits these pairs slightly.

## Exact and approximate rules

The rules for $J$, $M_J$ and parity rest on symmetries of an isolated atom. They hold for each multipole to very high accuracy, apart from the small effects of the nuclear spin, discussed below, and of the weak interaction.

Other rules hold only as well as the description of the states. If the electrons couple to a total orbital momentum $L$ and a total spin $S$, E1 transitions obey $\Delta S=0$ and $\Delta L=0,\pm1$ (not $0\to0$). Spin–orbit coupling mixes states of different $S$, more strongly in heavy atoms. Lines with $\Delta S\ne0$, called **intercombination** lines, then appear with a small E1 amplitude.

A static electric field breaks inversion symmetry. In the [Stark effect](../one-electron-atoms/stark-effect.md) the $2s$ state of hydrogen acquires some $2p$ character, and can then decay to $1s$ by E1 emission.

## Checks

**An integral.** For $1s\to2s$ the angular part of $\langle2s|z|1s\rangle$ is $\int\cos\theta\,\dd\Omega=2\pi\int_{-1}^{1}u\,\dd u=0$. For $1s\to2p$, $m=0$, it is $\frac{\sqrt3}{4\pi}\int\cos^2\theta\,\dd\Omega=\frac{1}{\sqrt3}$, not zero.

**Counting angular momentum.** From $J=0$ to $J=0$ the atom has no angular momentum before or after, so it cannot emit one photon of any multipole. Two photons together can carry zero, and such decays are possible.

## Common mistakes

- **Reading "forbidden" as "never observed".** It usually means E1-forbidden. The [21 cm line](../one-electron-atoms/hyperfine-structure.md) of hydrogen is an M1 transition between states of equal parity, extremely slow and yet widely observed.
- **Expecting a rule for $\Delta n$.** None follows from symmetry. The radial integral makes some jumps weak, not zero by rule.
- **Taking $\Delta j=0$ to mean that nothing changes.** In $2p_{1/2}\to1s_{1/2}$ the value of $j$ stays the same while $\ell$ changes.
- **Applying $\Delta\ell=\pm1$ to the total $L$.** For several electrons $\Delta L=0$ is allowed, provided the parity of the whole configuration changes.
- **Ignoring the nucleus.** With nuclear spin, the exactly conserved number is $F$, the total including the nucleus. The rules for $J$ then hold only approximately.

## Connections

The page completes the short list given with [electric dipole transitions](electric-dipole-transitions.md) and uses the theory of [tensor operators](../../quantum-mechanics/angular-momentum/tensor-operators.md). A level whose E1 decays are all forbidden is *metastable*. Its long lifetime means a very narrow line, as the page on *spectral linewidths* explains, and *atomic clocks* exploit this. For molecules the same reasoning, applied to rotation and vibration, gives the rules used in *rotational spectra* and *vibrational spectra*.
