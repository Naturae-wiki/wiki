---
id: atomic-molecular-optical-physics/many-electron-atoms/helium-atom
title: "Helium atom"
summary: "The simplest two-electron atom, treated with perturbation and variational methods and showing singlet and triplet states."
prerequisites: [atomic-molecular-optical-physics/one-electron-atoms/fine-structure]
tags: [helium, two-electron-atom, variational-method, perturbation-theory, exchange-energy, singlet-triplet]
aliases: [atomo di elio, elio, paraelio e ortoelio]
references:
  - title: "Helium atom"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Helium_atom"
    license: "CC-BY-SA-4.0"
    note: "Hamiltonian, parahelium as singlet and orthohelium as triplet, screening and effective charge near 1.69, measured ground-state and ionization energies."
  - title: "NIST Atomic Spectra Database, He I energy levels"
    author: "A. Kramida, Yu. Ralchenko, J. Reader and NIST ASD Team"
    url: "https://physics.nist.gov/PhysRefData/ASD/levels_form.html"
    license: "public-domain"
    note: "Energies of 1s2s and 1s2p singlet and triplet levels, the 2³P fine-structure components and the ionization limit of neutral helium."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Hydrogen has one electron, and its Schrödinger equation can be solved exactly. Helium has two, and that small step changes everything: the two electrons repel each other, so neither moves in a simple Coulomb field, and no closed-form solution exists. Helium is therefore the place where atomic physics first has to use approximation methods in earnest. It is also the first atom where the electrons are **identical particles**, and that has a striking consequence. Two helium atoms with the same electron configuration but different total spin have noticeably different energies, by up to almost an electronvolt, even though the Hamiltonian contains no spin at all. The picture to keep in mind is two electrons sharing one nucleus. Each partly hides the nuclear charge from the other, and the Pauli principle decides how close they are allowed to come.

## The Hamiltonian and its symmetry

Treat the nucleus, of charge $Ze$ with $Z=2$, as fixed (its finite mass changes the energies by about one part in $10^4$). With electron positions $\vec r_1$, $\vec r_2$, distances $r_i = |\vec r_i|$ and $r_{12} = |\vec r_1-\vec r_2|$,

$$
H = \sum_{i=1,2}\left(\frac{p_i^2}{2m} - \frac{Ze^2}{4\pi\varepsilon_0 r_i}\right) + \frac{e^2}{4\pi\varepsilon_0 r_{12}} .
$$

Here $m$ is the electron mass and $p_i$ the momentum of electron $i$. The energy unit is the hartree, $E_h = e^2/(4\pi\varepsilon_0 a_0) = 27.211\unit{eV}$, twice hydrogen's ionization energy, with $a_0$ the Bohr radius. The first sum describes two independent hydrogen-like electrons; the last term, the electron–electron repulsion, is what makes the problem hard.

$H$ is unchanged when the labels 1 and 2 are swapped, and it does not act on spin. Because electrons are identical fermions, the full state must change sign under the swap. A product of a spatial and a spin part can do this in two ways:

- a **symmetric** spatial function times the antisymmetric spin **singlet** ($S=0$);
- an **antisymmetric** spatial function times one of the three symmetric spin **triplet** states ($S=1$).

The spin part only selects which spatial symmetry is allowed, but that choice changes the energy, as shown below. Helium in singlet states is called **parahelium**, in triplet states **orthohelium**.

## Ground state: perturbation theory

Drop the repulsion first. Each electron then sits in a hydrogen-like orbital of charge $Z$, with energy $-Z^2E_h/(2n^2)$, and the ground state $1s^2$ has energy $-Z^2E_h = -108.8\unit{eV}$. Both electrons occupy the same symmetric orbital, so this state is necessarily a singlet. There is no $1s^2$ triplet.

To first order, the repulsion adds its average in this state. The density of one $1s$ electron is $|\psi_{1s}|^2 = (Z^3/\pi a_0^3)e^{-2Zr/a_0}$. By Gauss's law, the potential energy that a second electron at distance $r$ feels from this charge cloud is

$$
U(r) = \frac{e^2}{4\pi\varepsilon_0}\left[\frac1r - \left(\frac{Z}{a_0} + \frac1r\right)e^{-2Zr/a_0}\right].
$$

At large $r$ this is the potential of one point charge; near the nucleus it stays finite. Averaging $U$ over the second electron's identical cloud gives

$$
\left\langle \frac{e^2}{4\pi\varepsilon_0 r_{12}} \right\rangle = \frac58\,Z\,E_h = 34.0\unit{eV}\quad (Z=2),
$$

so $E^{(1)} = -108.8 + 34.0 = -74.8\unit{eV}$. The measured value is $-79.005\unit{eV}$: the zeroth-order guess was $38\,\%$ too deep, and the first-order correction overshoots by $4.2\unit{eV}$. The expansion parameter, the ratio of the repulsion to the zeroth-order energy, is $5/(8Z) = 0.31$, which is not small.

## Ground state: the variational method

The variational principle says that for any normalized trial state the average $\langle H\rangle$ lies at or above the true ground-state energy. It is the quantum form of the [calculus of variations](../../analysis/variational-and-asymptotic-methods/calculus-of-variations.md): pick a family of trial functions and minimize. The physical idea here is **screening**: each electron partly shields the nucleus from the other, so it should see a charge smaller than $Z$. Use the product of two $1s$ orbitals with an adjustable charge $\zeta$,

$$
\psi_\zeta(\vec r_1,\vec r_2) = \frac{\zeta^3}{\pi a_0^3}\,e^{-\zeta(r_1+r_2)/a_0}.
$$

Each piece of $\langle H\rangle$ follows from hydrogen-like results. The kinetic energy of one electron is $\zeta^2E_h/2$, and the attraction to the real nucleus is $-Z\zeta E_h$, because $\langle 1/r\rangle = \zeta/a_0$. The repulsion is $\tfrac58\zeta E_h$, the result above with $Z\to\zeta$. Summing over both electrons,

$$
E(\zeta) = E_h\left(\zeta^2 - 2Z\zeta + \tfrac58\zeta\right).
$$

Setting $\dd E/\dd\zeta = 0$ gives

$$
\zeta = Z - \frac{5}{16} = \frac{27}{16} = 1.6875,
\qquad E_\text{var} = -\left(Z-\tfrac{5}{16}\right)^2E_h = -2.848\,E_h = -77.49\unit{eV}.
$$

Each electron screens $5/16 \approx 0.31$ of a proton charge from the other. The error drops from $4.2$ to $1.5\unit{eV}$. Better trial functions that depend explicitly on $r_{12}$, introduced by Hylleraas in 1929, reach the measured energy to many digits.

![Left: the energy of the helium ground state without electron repulsion, with repulsion at first order, from the variational method with effective charge 27/16, and the measured value. Right: measured n = 2 levels of helium above the ground state. Each triplet lies below the singlet of the same configuration, and all four levels lie a few eV below the ionization limit at 24.59 eV.](../../../figures/atomic-molecular-optical-physics/many-electron-atoms/helium-energy-levels.svg)

## Excited states: singlets, triplets and exchange

Now promote one electron, giving a configuration $1s\,n\ell$ with orbitals $\phi_a = 1s$ and $\phi_b = n\ell$. The two allowed spatial functions are

$$
\Psi_\pm = \frac{1}{\sqrt2}\left[\phi_a(\vec r_1)\phi_b(\vec r_2) \pm \phi_b(\vec r_1)\phi_a(\vec r_2)\right],
$$

with $+$ for the singlet and $-$ for the triplet. The first-order energy is

$$
E_\pm = E_a + E_b + J \pm K,
$$

where $E_a$, $E_b$ are the hydrogen-like orbital energies,

$$
J = \int |\phi_a(\vec r_1)|^2\frac{e^2}{4\pi\varepsilon_0 r_{12}}|\phi_b(\vec r_2)|^2\,\dd^3r_1\dd^3r_2
$$

is the **direct** integral, the classical repulsion of two charge clouds, and

$$
K = \int \phi_a^*(\vec r_1)\phi_b^*(\vec r_2)\frac{e^2}{4\pi\varepsilon_0 r_{12}}\phi_b(\vec r_1)\phi_a(\vec r_2)\,\dd^3r_1\dd^3r_2
$$

is the **exchange** integral. The cross terms in $\langle\Psi_\pm|e^2/4\pi\varepsilon_0r_{12}|\Psi_\pm\rangle$ produce $K$ with the sign of the combination. $K$ has no classical meaning; it exists only because the electrons cannot be told apart. For helium it is positive, so **the triplet lies below the singlet** by $2K$. At this order, with the same orbitals in both states, the reason is visible in $\Psi_-$: it vanishes when $\vec r_1 = \vec r_2$, so electrons in a triplet keep further apart on average and repel less. In the real atom the orbitals readjust as well. For $1s2s$, accurate calculations give the triplet a slightly *larger* average repulsion ($0.27$ against $0.25\,E_h$), and it lies lower because its outer electron sits closer to the nucleus and is attracted more strongly. The energy difference is purely electrostatic. Spin enters only through the symmetry it forces on the spatial function. The same mechanism underlies Hund's first rule in heavier atoms, and ferromagnetism in solids.

## Worked example: the ground state and the $n=2$ levels

**Ionization energy.** Removing one electron leaves He$^+$, a hydrogen-like ion with energy $-Z^2E_h/2 = -54.42\unit{eV}$. The first ionization energy is then $E(\text{He}^+) - E(\text{He})$:

- first-order perturbation theory: $-54.42 + 74.83 = 20.41\unit{eV}$;
- variational method: $-54.42 + 77.49 = 23.07\unit{eV}$;
- measured: $24.587\unit{eV}$.

Even the variational result misses by $6\,\%$, because an error of $1.5\unit{eV}$ in the total is a large error in a difference of $25\unit{eV}$.

**Exchange splitting.** With hydrogen-like orbitals of charge $Z=2$, the integrals evaluate to

$$
1s2s:\ J = \tfrac{17}{81}ZE_h = 11.42\unit{eV},\quad K = \tfrac{16}{729}ZE_h = 1.19\unit{eV};
\qquad
1s2p:\ J = \tfrac{59}{243}ZE_h = 13.21\unit{eV},\quad K = \tfrac{112}{6561}ZE_h = 0.93\unit{eV}.
$$

The predicted singlet–triplet gaps $2K$ are $2.39\unit{eV}$ for $1s2s$ and $1.86\unit{eV}$ for $1s2p$. The measured levels, at $19.820$ ($2^3S$), $20.616$ ($2^1S$), $20.964$ ($2^3P$) and $21.218\unit{eV}$ ($2^1P$) above the ground state, give gaps of $0.80$ and $0.25\unit{eV}$. The ordering is right, and so is the larger gap for $1s2s$, but the sizes are too big by factors of 3 and 7. The orbitals are the cause. The outer electron sees the nucleus screened by the $1s$ electron, a net charge close to 1, so its real orbital is much larger than a $Z=2$ orbital and overlaps the $1s$ cloud less. Screening in this sense is a check in itself. An outer $n=2$ electron seeing charge 1 would be bound by $13.6/4 = 3.40\unit{eV}$ below the ionization limit, and the four measured levels lie $3.37$ to $4.77\unit{eV}$ below it.

## Checks

- **Upper bounds.** Both estimates lie above the measured energy, as they must. The first-order energy is itself a variational estimate, $\langle H\rangle$ in the trial state with $\zeta = Z$, so minimizing over $\zeta$ can only improve it.
- **Large $Z$.** For a helium-like ion of charge $Z$, the repulsion relative to the zeroth-order energy is $5/(8Z)$, and the variational energy $-(Z-5/16)^2E_h$ approaches the two-hydrogenic-electron value $-Z^2E_h$. Perturbation theory works better and better as $Z$ grows.
- **Virial theorem.** At the optimum, the kinetic energy $\zeta^2E_h$ equals $-E_\text{var}$, as it must for any Coulomb system in an exact or optimally scaled state.
- **A failure.** For $Z=1$, the hydride ion H$^-$, the same trial function gives $\zeta = 11/16$ and $E = -0.473\,E_h$, above the $-0.5\,E_h$ of a hydrogen atom plus a distant electron. It does not show binding, although H$^-$ is in fact bound. A simple trial function can miss qualitative facts.
- **Dimensions.** $E_h = e^2/(4\pi\varepsilon_0a_0)$ has units $\mathrm{C^2/(C^2\,J^{-1}\,m^{-1}\cdot m)} = \mathrm{J}$; $J$ and $K$ are integrals of an energy against two normalized densities, so they are energies too.

## Common mistakes

- **Thinking a spin–spin force splits singlet and triplet.** Magnetic interactions between the spins are thousands of times smaller. The splitting comes from Coulomb repulsion combined with antisymmetry.
- **Writing a $1s^2$ triplet.** An antisymmetric spatial function built from one orbital vanishes identically.
- **Trusting first-order theory because the repulsion "is a perturbation".** For neutral helium it is about a third of the zeroth-order energy (a sixth of the nuclear attraction).
- **Reading a good variational energy as a good wavefunction.** The energy error is second order in the wavefunction error, so other averages, such as $\langle r^2\rangle$, can be worse.
- **Calling ortho- and parahelium different substances.** They are different spin states of the same atom. Electric dipole transitions almost never change $S$, so their spectra form two nearly separate families, and the lowest triplet state $2^3S$ is metastable: it cannot decay to the singlet ground state by emitting one electric dipole photon.

## Connections

The page builds on the hydrogen atom, through its orbitals, built from [Laguerre polynomials](../../differential-equations/special-functions/laguerre-polynomials.md) and [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md). The $1/r_{12}$ integrals use the expansion of $1/r_{12}$ in [Legendre polynomials](../../differential-equations/special-functions/legendre-polynomials.md); only its first term survives for two $s$ orbitals, and the dipole term gives $K$ for $1s2p$. The [fine structure](../one-electron-atoms/fine-structure.md) of hydrogen has a helium counterpart. The measured $2^3P$ level is split into $J = 2, 1, 0$ components, separated by $2.29\unit{GHz}$ ($J=2$ to $1$) and $29.6\unit{GHz}$ ($J=1$ to $0$). In helium, spin–orbit and spin–spin interactions between two electrons both contribute, so the pattern is not the simple one of hydrogen.

Ahead, the *central field approximation* turns the screening idea into a general method. Each electron moves in the field of the nucleus plus the averaged charge of all the others, and the self-consistent version of this idea refines the $\zeta = 27/16$ guess for any atom. The singlet–triplet structure, and the rule that dipole transitions keep $S$ unchanged, carry over to *electric dipole transitions* and the selection rules of many-electron spectra.
