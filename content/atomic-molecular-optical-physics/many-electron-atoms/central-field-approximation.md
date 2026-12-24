---
id: atomic-molecular-optical-physics/many-electron-atoms/central-field-approximation
title: Central field approximation
summary: Treatment of each electron as moving in an average spherical potential from the nucleus and other electrons.
prerequisites: [atomic-molecular-optical-physics/many-electron-atoms/helium-atom]
tags: [many-electron-atoms, central-field, screening, quantum-defect, electron-configuration]
aliases: [approssimazione di campo centrale, modello a campo centrale]
references:
  - title: "NIST Atomic Spectra Database, Na I energy levels"
    author: "A. Kramida, Yu. Ralchenko, J. Reader and NIST ASD Team"
    url: "https://physics.nist.gov/PhysRefData/ASD/levels_form.html"
    license: "public-domain"
    note: "Energies of 3s, 3p, 4s, 3d and 4p and the ionization energy of sodium, read from the copies of the NIST tables shipped with the Python packages ARC and mendeleev."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The Schrödinger equation of an atom with $N$ electrons depends on $3N$ coordinates that are tied together by the repulsion between every pair of electrons. For sodium, with $N = 11$, that is a function of 33 variables. The central field approximation replaces this problem by $N$ separate problems in three dimensions. Each electron is taken to move on its own, in a spherically symmetric potential made by the nucleus and by the averaged charge of the other electrons. The language of shells, orbitals and electron configurations comes from this step.

## The idea in words

In [helium](helium-atom.md) each electron hides part of the nuclear charge from the other. The variational method described this **screening** by one number, an effective charge $27/16$. With more electrons a single number is too crude, because the amount of screening depends on where the electron is.

Picture the outer electron of sodium. Far from the atom it sees the nucleus of charge $11$ surrounded by ten other electrons, so it feels a net charge of $1$, as in hydrogen. If it dives close to the nucleus, the other electrons are mostly farther out than it is. A spherical shell of charge exerts no force on a charge inside it, so the electron feels nearly the full charge $11$. The effective charge therefore grows from $1$ to $11$ as the electron moves inwards.

## Precise statement

Place a nucleus of charge $Ze$ at the origin. With $r_i$ the distance of electron $i$ from it, $r_{ij}$ the distance between two electrons and $m$ the electron mass, the Hamiltonian without magnetic terms is

$$
H = \sum_{i=1}^{N}\left(\frac{p_i^2}{2m}-\frac{Ze^2}{4\pi\varepsilon_0r_i}\right)+\sum_{i<j}\frac{e^2}{4\pi\varepsilon_0r_{ij}} .
$$

Add and subtract a potential energy $V(r)$ that depends on the distance alone. Then $H = H_0+H_1$ with

$$
H_0 = \sum_i\left[\frac{p_i^2}{2m}+V(r_i)\right],\qquad
H_1 = \sum_{i<j}\frac{e^2}{4\pi\varepsilon_0r_{ij}}-\sum_i\left[\frac{Ze^2}{4\pi\varepsilon_0r_i}+V(r_i)\right].
$$

Nothing has been approximated yet. The **central field approximation** consists of choosing $V$ so that $H_1$ is small in its effects, solving $H_0$ exactly, and treating $H_1$ as a perturbation. $H_0$ alone is a sum of one-electron Hamiltonians. We write

$$
V(r) = -\frac{Z_\text{eff}(r)\,e^2}{4\pi\varepsilon_0r},
$$

which defines the dimensionless **effective charge** $Z_\text{eff}(r)$.

## Where the potential comes from

**The averaged repulsion.** Suppose the other $N-1$ electrons occupy known orbitals. Average their charge over all directions, and let $D(r)\,\dd r$ be the mean number of them between $r$ and $r+\dd r$, so that $\int_0^\infty D\,\dd r = N-1$. A thin spherical shell of radius $r'$ acts on an outside point as if its charge were at the centre, and gives a constant potential inside. Adding all the shells,

$$
V(r) = \frac{e^2}{4\pi\varepsilon_0}\left[-\frac Zr+\frac1r\int_0^rD(r')\,\dd r'+\int_r^\infty\frac{D(r')}{r'}\,\dd r'\right].
$$

The first integral counts the electrons closer to the nucleus than $r$. The second is the constant contribution of the shells outside.

**The limits.** For $r\to\infty$ the first integral tends to $N-1$ and the second term vanishes faster than $1/r$. For $r\to0$ both electron terms stay finite while $1/r$ diverges. Hence

$$
Z_\text{eff}(r)\to Z\quad(r\to0),\qquad Z_\text{eff}(r)\to Z-(N-1)\quad(r\to\infty).
$$

**Self-consistency.** $D$ is computed from the orbitals, and the orbitals are computed from $V$. Hartree's procedure starts from a guess, computes the orbitals, forms the new averaged charge, and repeats until nothing changes. In this scheme each shell has its own slightly different potential, because an electron does not repel itself.

## Solving one electron

Since $V$ depends only on $r$, the orbital angular momentum is conserved, and each orbital splits into a radial function and a [spherical harmonic](../../differential-equations/special-functions/spherical-harmonics.md), $\varphi = r^{-1}P_{n\ell}(r)\,Y_{\ell m_\ell}$. The radial equation is

$$
-\frac{\hbar^2}{2m}\frac{\dd^2P}{\dd r^2}+\left[V(r)+\frac{\hbar^2\ell(\ell+1)}{2mr^2}\right]P = \varepsilon_{n\ell}P,\qquad P(0) = 0,\quad\int_0^\infty P^2\,\dd r = 1 .
$$

Here $\varepsilon_{n\ell}$ is the **orbital energy**. The number $n$ is defined so that $P_{n\ell}$ has $n-\ell-1$ zeros between $0$ and infinity, as in hydrogen. In hydrogen the energy depends on $n$ alone. That is a special property of the $1/r$ potential, and here $\varepsilon_{n\ell}$ depends on $\ell$ too.

The energy does not depend on $m_\ell$ or on the spin, so a **subshell** $n\ell$ has $2(2\ell+1)$ states. The Pauli principle allows at most one electron in each. Listing how many electrons are in each subshell gives the **electron configuration**, such as $1s^2\,2s^2\,2p^6\,3s$ for sodium. The energy of $H_0$ is the sum of the occupied $\varepsilon_{n\ell}$, and the state is an antisymmetrized product of the orbitals.

A full subshell is exactly spherical, because $\sum_{m_\ell}|Y_{\ell m_\ell}|^2 = (2\ell+1)/4\pi$. For a closed-shell core the angular average of the charge is therefore no approximation at all.

## Worked example: sodium

Solving Hartree's scheme numerically for the ten core electrons, and then placing the eleventh in the field of the frozen core, gives $Z_\text{eff} = 8.19$ at $r = 0.1\,a_0$, $3.53$ at $0.5\,a_0$, $1.55$ at $a_0$ and $1.02$ at $2\,a_0$, where $a_0 = 0.0529\unit{nm}$ is the Bohr radius. The core is small, and beyond $2\,a_0$ the outer electron sees almost a unit charge.

![Left, top: effective charge seen by the outer electron of sodium, falling from 11 at the nucleus to 1 outside the core. Left, bottom: radial densities of 3s (solid), 3p (dashed) and 3d (dotted). Right: computed (dashed red) and measured (solid blue) levels against those of hydrogen (dotted lines).](../../../figures/atomic-molecular-optical-physics/many-electron-atoms/sodium-central-field.svg)

| Level | Probability inside $2a_0$ | Computed energy | Measured energy | Hydrogen, same $n$ |
|---|---|---|---|---|
| $3s$ | $3.7\,\%$ | $-4.46\unit{eV}$ | $-5.14\unit{eV}$ | $-1.51\unit{eV}$ |
| $3p$ | $2.6\,\%$ | $-2.66\unit{eV}$ | $-3.04\unit{eV}$ | $-1.51\unit{eV}$ |
| $3d$ | $0.05\,\%$ | $-1.51\unit{eV}$ | $-1.52\unit{eV}$ | $-1.51\unit{eV}$ |
| $4s$ | $1.0\,\%$ | $-1.79\unit{eV}$ | $-1.95\unit{eV}$ | $-0.85\unit{eV}$ |

Energies are counted from the ionization limit. The term $\hbar^2\ell(\ell+1)/2mr^2$ keeps the $3d$ electron out of the core, and its energy is that of hydrogen. The $3s$ and $3p$ electrons **penetrate** the core. The time spent there is short, but the attraction there is strong, and the levels drop far below the hydrogen value. The effect is large enough to put $4s$ below $3d$.

**Quantum defect.** Measured levels are often written as $\varepsilon_{n\ell} = -13.606\unit{eV}/(n-\delta)^2$. For $3s$, $n-\delta = \sqrt{13.606/5.139} = 1.627$, so $\delta = 1.37$. The same calculation gives $0.88$ for $3p$ and $0.01$ for $3d$. For $4s$ it gives $1.36$, nearly the $3s$ value, because inside the core the shape of the orbital hardly depends on $n$.

**The yellow line.** The measured gap between $3p$ and $3s$ is $2.104\unit{eV}$, a wavelength of $589\unit{nm}$. The model gives $1.80\unit{eV}$. The computed $3s$ level is $0.68\unit{eV}$ too high. Including exchange with the core, as in the *Hartree-Fock method*, brings it to $-4.96\unit{eV}$. Most of what is left reflects the response of the core to the position of the outer electron, which an average field leaves out.

## Checks

- **Dimensions.** $D$ is a number per length. Both integrals in $V$ then have units of inverse length, and $e^2/4\pi\varepsilon_0$ times an inverse length is an energy.
- **One electron.** For $N = 1$, $D = 0$, $Z_\text{eff} = Z$ and $H_1 = 0$. The hydrogen-like solution is exact.
- **Helium.** If the other electron is in a hydrogen-like $1s$ orbital, the formula for $V$ reproduces the function $U(r)$ of the helium page plus the nuclear attraction.
- **High nuclear charge.** For fixed $N$ and $Z\to\infty$ the attraction dominates and the levels approach those of a bare nucleus, with a weak dependence on $\ell$.

## Common mistakes and limits

- **Taking $H_1$ to be zero.** It is the part of the repulsion that the average misses. $H_0$ gives one energy to a whole configuration. In carbon, $1s^2\,2s^2\,2p^2$ contains $\binom62 = 15$ states, and $H_1$ splits them by up to $2.7\unit{eV}$.
- **Using one effective charge for the whole atom.** $Z_\text{eff}$ depends on $r$. Tables that give one number per subshell contain an average for that orbital.
- **Assigning the same level order to every atom and ion.** The order of close subshells such as $4s$ and $3d$ depends on $Z$ and on the occupation.
- **Adding orbital energies to get the energy of the real atom.** With a self-consistent $V$ the sum counts the repulsion between each pair twice.
- **Forgetting that open shells are not round.** There the spherical average is a further approximation.

## Connections

The page extends the screening idea of the [helium atom](helium-atom.md) and uses the angular functions of hydrogen. The *Hartree-Fock method* derives the best field from the variational principle and adds exchange. *LS coupling* and *jj coupling* describe how $H_1$ and the spin-orbit energy, which has the form met in [fine structure](../one-electron-atoms/fine-structure.md) with this $V(r)$, split a configuration. The filling of subshells leads to the *periodic table*, and transitions between inner shells, where $Z_\text{eff}$ is close to $Z$, to *X-ray spectra and Moseley's law*.
