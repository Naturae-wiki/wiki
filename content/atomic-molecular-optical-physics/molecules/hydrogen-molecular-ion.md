---
id: atomic-molecular-optical-physics/molecules/hydrogen-molecular-ion
title: Hydrogen molecular ion
summary: The one-electron molecule H2+, the simplest system showing chemical bonding.
prerequisites: [atomic-molecular-optical-physics/molecules/born-oppenheimer-approximation]
tags: [molecules, chemical-bond, molecular-orbitals, variational-method]
aliases: [ione molecolare idrogeno, molecola di idrogeno ionizzata]
references:
  - title: Dihydrogen cation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Dihydrogen_cation
    license: CC-BY-SA-4.0
    note: Checked Burrau's 1927 solution, the bond length of 2.00 bohr, the ground-state energy, the state labels, the large-distance splitting and the role in molecular clouds.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Take a hydrogen atom and bring up a second, bare proton. The two protons repel each other, and there is only one electron. Will the three particles stay together? They do: they form the hydrogen molecular ion, $\mathrm{H_2^+}$, bound by about $2.65\unit{eV}$. It is the simplest molecule there is. Because it has a single electron, no electron-electron repulsion obscures the picture, and its electronic problem can be solved exactly once the protons are held fixed. It therefore shows in its purest form what a chemical bond is. The ion is also found in nature: cosmic rays produce it from $\mathrm{H_2}$ in interstellar clouds, where it reacts with another $\mathrm{H_2}$ to form $\mathrm{H_3^+}$.

## The idea in words

When the protons are far apart, the electron can be bound to proton A or to proton B, with the same energy. Quantum mechanics also allows superpositions of the two situations, and symmetry between the protons demands them: the electron is shared equally. There are two ways to combine the waves. If they add in phase, they interfere constructively between the protons, and the electron spreads over both. If they are combined with opposite signs, they cancel on the plane half-way between the protons.

The first combination has lower energy than a separate atom and proton, and holds the molecule together: it is the **bonding** orbital. The second has higher energy and pushes the protons apart: it is the **antibonding** orbital. The figure shows both energies as functions of the distance between the protons.

![Left: energy of the bonding and antibonding states against the proton distance, relative to a hydrogen atom and a distant proton; solid lines are exact, dashed lines the LCAO approximation, dots mark the minima. Right: LCAO electron density along the axis at the exact bond length; large dots mark the protons](../../../figures/atomic-molecular-optical-physics/molecules/h2-plus-energy-curves.svg)

## Precise statement

In the [Born-Oppenheimer approximation](born-oppenheimer-approximation.md) the protons are fixed at a distance $R$, and the electron obeys the Schrödinger equation with the Hamiltonian

$$
H = -\frac{\hbar^2}{2m_e}\nabla^2 - \frac{e^2}{4\pi\varepsilon_0r_A} - \frac{e^2}{4\pi\varepsilon_0r_B} + \frac{e^2}{4\pi\varepsilon_0R},
$$

where $m_e$ is the electron mass, $e$ the elementary charge, $\varepsilon_0$ the vacuum permittivity, and $r_A$, $r_B$ the distances of the electron from the two protons. The last term, the repulsion of the protons, is a constant for the electron. The natural units are the Bohr radius $a_0=0.052918\unit{nm}$ and the hartree, $E_\text h=e^2/4\pi\varepsilon_0a_0=27.211\unit{eV}$. In them the ground state of hydrogen has energy $E_{1s}=-\tfrac12E_\text h=-13.606\unit{eV}$.

The states are classified by symmetry. The component of angular momentum along the axis is conserved, and states in which it is zero are called $\sigma$. The exchange of $\vec r$ with $-\vec r$, measured from the midpoint, leaves $H$ unchanged, so each orbital is either even, labelled $g$ (German *gerade*), or odd, labelled $u$ (*ungerade*). The bonding state is $\sigma_g$ and the antibonding state $\sigma_u$.

The equation separates in the **prolate spheroidal coordinates** $\lambda=(r_A+r_B)/R$, $\nu=(r_A-r_B)/R$ and the angle $\varphi$ around the axis, for which $1\le\lambda<\infty$ and $-1\le\nu\le1$. Øyvind Burrau solved it in this way in 1927. The solutions have no simple closed form, so we first derive an approximation that does.

## Derivation: linear combination of atomic orbitals

**Trial function.** Let $\phi_A=e^{-r_A/a_0}/\sqrt{\pi a_0^3}$ be the hydrogen ground state centred on proton A, and $\phi_B$ the same centred on B. As a trial function take the *linear combination of atomic orbitals* (LCAO) allowed by symmetry:

$$
\psi_\pm = \frac{\phi_A\pm\phi_B}{\sqrt{2(1\pm S)}},\qquad S=\int\phi_A\phi_B\,\dd^3r .
$$

The **overlap** $S$ enters the normalization because $\int(\phi_A\pm\phi_B)^2\dd^3r=1+1\pm2S$. By the variational principle, the mean energy of any normalized trial function lies above the lowest exact energy of the same symmetry.

**Mean energy.** Since $\phi_A$ solves the hydrogen problem around A, $H\phi_A=\big(E_{1s}-\frac{e^2}{4\pi\varepsilon_0r_B}+\frac{e^2}{4\pi\varepsilon_0R}\big)\phi_A$. Multiplying by $\phi_A$ or $\phi_B$ and integrating produces two new integrals:

$$
J=\int\frac{e^2}{4\pi\varepsilon_0r_B}\,\phi_A^2\,\dd^3r,\qquad K=\int\frac{e^2}{4\pi\varepsilon_0r_B}\,\phi_A\phi_B\,\dd^3r .
$$

$J$ is the classical attraction of the electron cloud around A to the proton B. $K$, the **resonance integral**, contains the product of the two orbitals and has no classical counterpart. The mean energy is

$$
E_\pm(R) = E_{1s}+\frac{e^2}{4\pi\varepsilon_0R}-\frac{J\pm K}{1\pm S}.
$$

**The integrals.** Write $\rho=R/a_0$. The volume element is $\dd^3r=\frac{R^3}{8}(\lambda^2-\nu^2)\,\dd\lambda\,\dd\nu\,\dd\varphi$, and $\phi_A\phi_B=e^{-\rho\lambda}/\pi a_0^3$ depends on $\lambda$ alone. Integrating over $\varphi$ and $\nu$,

$$
S=\frac{\rho^3}{4}\int_1^\infty e^{-\rho\lambda}\Big(2\lambda^2-\frac23\Big)\dd\lambda = e^{-\rho}\Big(1+\rho+\frac{\rho^2}{3}\Big).
$$

In $K$ the factor $1/r_B=2/[R(\lambda-\nu)]$ cancels one factor of $\lambda^2-\nu^2$ and leaves $\lambda+\nu$, whose integral over $\nu$ is $2\lambda$:

$$
K=E_\text h\,\rho^2\int_1^\infty\lambda\,e^{-\rho\lambda}\,\dd\lambda = E_\text h\,e^{-\rho}(1+\rho).
$$

For $J$, use the fact that a spherical shell of charge acts at an outside point as if concentrated at its centre, and gives a constant potential inside. Splitting the cloud at radius $R$ gives

$$
J = E_\text h\Big[\frac1\rho\int_0^\rho4x^2e^{-2x}\dd x+\int_\rho^\infty4x\,e^{-2x}\dd x\Big] = \frac{E_\text h}{\rho}\Big[1-(1+\rho)e^{-2\rho}\Big].
$$

## Worked example: energy and length of the bond

At $R=2.5\,a_0=0.132\unit{nm}$ the formulas give $S=0.4583$, $J=0.3906\,E_\text h$ and $K=0.2873\,E_\text h$, while the proton repulsion is $0.4000\,E_\text h$. Then

$$
E_+-E_{1s} = \Big(0.4000-\frac{0.3906+0.2873}{1.4583}\Big)E_\text h = -0.0648\,E_\text h=-1.76\unit{eV},
$$

$$
E_--E_{1s} = \Big(0.4000-\frac{0.3906-0.2873}{0.5417}\Big)E_\text h = +0.2094\,E_\text h=+5.70\unit{eV}.
$$

The bonding state is lower than a separated atom and proton. Scanning over $R$ shows that this point is, to three figures, the minimum of $E_+$. Without $K$ and $S$ the bonding energy would vanish: $0.4000-0.3906$ is positive. The bond comes from the superposition and not from classical attraction.

How good is the approximation? The table compares it with a numerical solution in spheroidal coordinates, computed for this page. The middle row lets the size of the atomic orbitals vary, $\phi\propto e^{-\zeta r/a_0}$, which gives the best energy for $\zeta=1.24$.

| Method | Bond length | Well depth $D_e$ |
|---|---|---|
| LCAO | $0.132\unit{nm}$ | $1.76\unit{eV}$ |
| LCAO with adjusted size | $0.106\unit{nm}$ | $2.35\unit{eV}$ |
| Exact (fixed protons) | $0.1057\unit{nm}$ | $2.793\unit{eV}$ |

As the variational principle requires, both trial energies lie above the exact one. The protons also vibrate. The curvature of the exact curve gives a vibrational quantum of about $0.29\unit{eV}$, and subtracting half of it leaves $D_0\approx2.65\unit{eV}$ for the energy needed to break the ion. The precise ground-state energy, $-0.597139\,E_\text h$ including the motion of the protons, leads to the same $2.65\unit{eV}$ when compared with a hydrogen atom.

## Checks

**Large distance.** As $R\to\infty$, $S$ and $K$ vanish as $e^{-\rho}$ and $J\to E_\text h/\rho$ cancels the repulsion, so both states tend to $E_{1s}$. The exact splitting tends to $4\rho\,e^{-\rho-1}E_\text h$. LCAO gives $\tfrac43\rho\,e^{-\rho}E_\text h$, with the right exponential but a coefficient about $10\%$ too small.

**Zero distance.** Without the proton repulsion, $R\to0$ should give the ion $\mathrm{He^+}$, with energy $-2E_\text h=-54.4\unit{eV}$. LCAO gives $S=1$, $J=K=E_\text h$ and hence $-1.5E_\text h=-40.8\unit{eV}$. Hydrogen orbitals are too large around a nucleus of charge $2e$, which explains why letting them shrink improves the result.

## Common mistakes

- **Explaining the bond only by charge between the protons.** In LCAO at the exact bond length, the density at the midpoint is $26\%$ higher than the average of two separate atoms, and this helps. But much of the improvement comes when the orbitals also contract towards the protons. For the exact solution at equilibrium, the virial theorem says that the potential energy falls by $2D_e$ while the kinetic energy *rises* by $D_e$.
- **Treating bonding and antibonding shifts as equal.** The factors $1\pm S$ make the antibonding state rise by more than the bonding state falls: $5.70$ against $1.76\unit{eV}$ above.
- **Imagining an electron that hops between protons in the ground state.** The ground state is stationary. Oscillation between A and B occurs only for a superposition of $\sigma_g$ and $\sigma_u$.
- **Confusing $\mathrm{H_2^+}$ with $\mathrm{H_2}$.** The neutral molecule has two electrons in the bonding orbital, is shorter ($0.074\unit{nm}$) and is more strongly bound.
- **Taking LCAO as accurate.** It misses more than a third of the binding energy. Its value is qualitative.

## Connections

The page carries out step 1 of the [Born-Oppenheimer approximation](born-oppenheimer-approximation.md) for a real case and uses its distinction between $D_e$ and $D_0$. The *hydrogen molecule* adds a second electron, and with it the electron-electron repulsion and the Pauli principle. *LCAO and chemical bonding* extends the bonding and antibonding combinations to other atoms, and the *tight-binding model* extends them to a whole crystal, where the two levels become a band of energies.
