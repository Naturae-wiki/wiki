---
id: quantum-field-theory/finite-temperature-and-statistical-qft/qft-in-condensed-matter
title: QFT in condensed matter
summary: Use of field-theoretic methods such as Green's functions and effective actions for many-body systems.
prerequisites: [quantum-field-theory/finite-temperature-and-statistical-qft/matsubara-formalism]
tags: [quantum-field-theory, condensed-matter, effective-action, hubbard-stratonovich, superconductivity]
aliases: [teoria dei campi in materia condensata, metodi di teoria dei campi per sistemi a molti corpi]
references:
  - title: Coherent-state path integrals in quantum thermodynamics
    author: Luca Salasnich, Cesare Vianello
    url: https://arxiv.org/abs/2511.11547
    license: CC-BY-4.0
    note: "Action of non-relativistic fermions, antiperiodic Grassmann fields, Hubbard-Stratonovich field for pairing, effective action and saddle point that reproduces BCS theory."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A piece of metal contains some $10^{23}$ electrons, and nobody wants the wave function of all of them. What one wants is a description of the few things that happen at low energy: an electron added near the Fermi level, a wave of density, a superconducting current. Quantum field theory, first developed for light and elementary particles, suits this situation well. It treats particles as excitations of a field above a ground state, it organizes interactions in diagrams, and it can exchange one set of variables for another that suits the phenomenon better.

The page has two parts. The first translates the dictionary of field theory to a many-electron system. The second shows the most characteristic step, in which electrons are integrated out and a new field, the **order parameter**, takes their place. The picture to keep in mind is a crowd seen from a hill: at that distance one follows the density and the flow, and the individual people enter only through a few coefficients.

Units with $\hbar = 1$ are used, and $k_\text{B}$ is kept.

## From particles to a field theory

Let $\psi_\sigma(\tau, \vec x)$ be the field that removes an electron of spin $\sigma = \uparrow, \downarrow$, mass $m$, at the imaginary time $\tau$. At temperature $T$ and chemical potential $\mu$ the partition function is, by the [Matsubara formalism](matsubara-formalism.md),

$$
Z = \int\mathcal D\bar\psi\,\mathcal D\psi\;e^{-S}, \qquad S = \int_0^\beta\dd\tau\int\dd^3x\,\sum_\sigma\bar\psi_\sigma\left(\partial_\tau - \frac{\nabla^2}{2m} - \mu\right)\psi_\sigma + S_\text{int} .
$$

The fields change sign after $\beta = 1/k_\text{B}T$. As integration variables they anticommute; such *Grassmann variables* have a page of their own, and here only one property is needed: an integral over fields that appear quadratically can be done exactly, and it gives the partition function of independent particles.

| Field theory of particles | Many-electron system |
|---|---|
| vacuum | filled Fermi sea, or thermal state |
| particle and antiparticle | electron above $\mu$ and hole below it |
| $\omega_{\vec p} = \sqrt{\lvert\vec p\rvert^2 + m^2}$ | $\xi_{\vec k} = k^2/2m - \mu$, or a band energy |
| Lorentz invariance | absent; time and space scale differently |
| unknown physics at short distance | the atoms, at a known distance |

The last line matters. In a crystal the integrals are cut off by the lattice spacing or by another physical scale, so infinities are not a question of principle.

**Green's function.** The correlation function $G(\tau) = -\langle T_\tau\,\psi(\tau)\bar\psi(0)\rangle$ of a free state of energy $\xi$ is $-e^{-\xi\tau}(1 - n_\text{F})$ for $0 < \tau < \beta$, with $n_\text{F} = 1/(e^{\beta\xi} + 1)$ the probability that the state is occupied. For a fermionic frequency $e^{i\omega_n\beta} = -1$, so

$$
G(i\omega_n) = \int_0^\beta\dd\tau\,e^{i\omega_n\tau}G(\tau) = -(1 - n_\text{F})\,\frac{-e^{-\beta\xi} - 1}{i\omega_n - \xi} = \frac{1}{i\omega_n - \xi} .
$$

Interactions add diagrams. Those that cannot be cut in two by cutting one electron line form the **self-energy** $\Sigma$. Chains of them make a geometric series, $G = G_0 + G_0\Sigma G_0 + \cdots$, with $G_0$ the free function, and

$$
G(i\omega_n, \vec k) = \frac{1}{i\omega_n - \xi_{\vec k} - \Sigma(i\omega_n, \vec k)} .
$$

After the continuation $i\omega_n \to E + i0^+$ the real part of $\Sigma$ shifts the energy of the electron and the imaginary part gives it a finite lifetime.

## Trading electrons for an order parameter

Take a weak attraction between electrons of opposite spin at the same point, $S_\text{int} = -V_0\int\dd\tau\,\dd^3x\,\bar BB$ with $B = \psi_\downarrow\psi_\uparrow$, $\bar B = \bar\psi_\uparrow\bar\psi_\downarrow$ and $V_0 > 0$. It acts only between electrons with $|\xi| < \omega_\text D$, a cutoff much smaller than the Fermi energy. This is the standard model of superconductivity in simple metals, where the attraction comes from lattice vibrations of frequency up to $\omega_\text D$.

**Step 1: introduce the new field.** The term with four fields prevents exact integration. For a complex number $\Delta$, completing the square gives

$$
\frac{|\Delta|^2}{V_0} - \bar\Delta B - \Delta\bar B = \frac{|\Delta - V_0B|^2}{V_0} - V_0\,\bar BB .
$$

Integrate $e^{-(\dots)}$ over $\Delta$ at each point. The shifted square gives a constant, hence

$$
e^{V_0\bar BB} \propto \int\dd^2\Delta\;e^{-|\Delta|^2/V_0 + \bar\Delta B + \Delta\bar B} .
$$

This is the **Hubbard–Stratonovich transformation**. It is exact. The electrons no longer interact with each other; they move in a fluctuating field $\Delta(\tau, \vec x)$, which creates and removes pairs.

**Step 2: integrate out the electrons.** They now appear quadratically. The result has the form $Z = \int\mathcal D\Delta\,e^{-S_\text{eff}[\Delta]}$, and $S_\text{eff}$ is the **effective action** of the field $\Delta$. For a constant $\Delta$ it can be computed in full. The pair of states $\vec k\uparrow$, $-\vec k\downarrow$ is independent of the others and has four configurations. With one electron the energy is $\xi$, in two ways. The empty and the doubly occupied configuration are mixed by $\Delta$ through the matrix

$$
\begin{pmatrix}0 & -\bar\Delta\\ -\Delta & 2\xi\end{pmatrix}, \qquad\text{with eigenvalues}\quad \xi \pm E, \quad E = \sqrt{\xi^2 + |\Delta|^2} .
$$

The partition function of the pair of states is $2e^{-\beta\xi} + 2e^{-\beta\xi}\cosh\beta E = 4e^{-\beta\xi}\cosh^2(\beta E/2)$. Let $N_0$ be the density of states per volume for one spin, taken constant. Then $S_\text{eff} = \beta\times\text{volume}\times f$, where, measured from its value at $\Delta = 0$,

$$
f(\Delta) = \frac{|\Delta|^2}{V_0} - 2k_\text{B}T\int_{-\omega_\text D}^{\omega_\text D}N_0\,\dd\xi\,\ln\frac{\cosh(\beta E/2)}{\cosh(\beta\xi/2)} .
$$

**Step 3: expand for small $\Delta$.** The product formula $\cosh(\beta E/2) = \prod_{n\ge0}(1 + E^2/\omega_n^2)$, with fermionic $\omega_n$, turns the logarithm into a frequency sum:

$$
f = \frac{|\Delta|^2}{V_0} - k_\text{B}T\sum_n\int N_0\,\dd\xi\,\ln\left(1 + \frac{|\Delta|^2}{\omega_n^2 + \xi^2}\right) = a\,|\Delta|^2 + \frac b2\,|\Delta|^4 + \cdots
$$

The first coefficient contains the fermionic sum of the prerequisite page, $k_\text{B}T\sum_n(\omega_n^2 + \xi^2)^{-1} = \tanh(\beta\xi/2)/2\xi$. For $\omega_\text D \gg k_\text{B}T$,

$$
a = \frac1{V_0} - N_0\int_0^{\omega_\text D}\frac{\tanh(\beta\xi/2)}{\xi}\,\dd\xi = \frac{1}{V_0} - N_0\ln\frac{1.134\,\omega_\text D}{k_\text{B}T} = N_0\ln\frac{T}{T_c} ,
$$

where $T_c$ is the temperature at which $a = 0$. For the second, $\int\dd\xi\,(\omega_n^2 + \xi^2)^{-2} = \pi/2|\omega_n|^3$ and $\sum_{n\ge0}(2n+1)^{-3} = \frac78\zeta(3)$, with $\zeta(3) = 1.202$, so

$$
b = N_0k_\text{B}T\sum_n\frac{\pi}{2|\omega_n|^3} = \frac{7\zeta(3)}{8\pi^2}\,\frac{N_0}{(k_\text{B}T)^2} .
$$

![Left: free energy density against the pairing field at three temperatures; at 1.3 times the critical temperature, dashed, and at the critical temperature, solid, the minimum is at zero; at half the critical temperature, dotted, it is at 1.69 in units of the critical temperature, marked by a dot. Right: position of the minimum against temperature, solid, and the result of the two-term expansion, dashed, which agrees only near the critical temperature](../../../figures/quantum-field-theory/finite-temperature-and-statistical-qft/pairing-effective-action.svg)

**Result.** Above $T_c$ both coefficients are positive and the minimum is $\Delta = 0$. Below $T_c$, $a$ is negative and the minimum moves to $|\Delta|^2 = -a/b$. Near $T_c$, where $\ln(T/T_c) \approx -(1 - T/T_c)$,

$$
|\Delta| = \sqrt{\frac{8\pi^2}{7\zeta(3)}}\;k_\text{B}T_c\sqrt{1 - \frac{T}{T_c}} = 3.06\,k_\text{B}T_c\sqrt{1 - \frac T{T_c}} .
$$

The energy of an excitation is now $E \ge |\Delta|$, which is an energy gap. The expansion is the free energy of *Ginzburg–Landau theory*, with coefficients computed from the electrons. Allowing $\Delta$ to vary slowly in space adds a term proportional to $|\nabla\Delta|^2$.

## Worked example: aluminium

Aluminium has $T_c = 1.20\unit K$ and $\omega_\text D/k_\text{B} = 428\unit K$.

- **Coupling.** From $a(T_c) = 0$, $N_0V_0 = 1/\ln(1.134 \times 428/1.20) = 0.167$.
- **Gap at $T = 1.10\unit K$.** Here $k_\text{B}T_c = 103.4\unit{\mu eV}$ and $1 - T/T_c = 0.0833$. The formula gives $3.06 \times 103.4 \times 0.2887 = 91.4\unit{\mu eV}$. Minimizing the full $f$ numerically gives $88.3\unit{\mu eV}$, so the expansion is $4\%$ too high.
- **Far below $T_c$** the expansion fails. At $T \to 0$ the dashed curve of the figure tends to $3.06\,k_\text{B}T_c$, and the true minimum to $1.76\,k_\text{B}T_c = 182\unit{\mu eV}$.

## Checks

- **Dimensions.** $N_0$ is in $\mathrm{J^{-1}\,m^{-3}}$ and $V_0$ in $\mathrm{J\,m^3}$. Then $a|\Delta|^2$ and $b|\Delta|^4$ are both energies per volume.
- **No attraction.** The condition $a = 0$ gives $k_\text{B}T_c = 1.134\,\omega_\text D\,e^{-1/N_0V_0}$, which goes to zero with $V_0$. It has no power series in $V_0$, so no finite order of perturbation theory in the attraction shows the transition.
- **Zero field.** For $\Delta = 0$ the pair of states gives $4e^{-\beta\xi}\cosh^2(\beta\xi/2) = (1 + e^{-\beta\xi})^2$, two independent fermion levels.

## Common mistakes and limits

- **Thinking that the transformation is an approximation.** The approximation comes later, when the integral over $\Delta$ is replaced by its value at the minimum of $f$. This is **mean-field theory**. It works well for ordinary superconductors because each pair overlaps with very many others. Near many other transitions, and in one or two dimensions, fluctuations of the field are essential.
- **Assuming that the new field is unique.** The same interaction can be rewritten with a field for density, for magnetization or for pairs. All are exact, but their mean-field approximations differ. The physics must suggest the choice.
- **Forgetting the phase.** $f$ depends only on $|\Delta|$. The minimum is a circle, and the phase of $\Delta$ can vary slowly at little cost. This freedom carries the supercurrent.
- **Taking coefficients for universal numbers.** $3.06$ holds for a weak attraction that is the same in all directions.
- **Expecting small couplings.** The Coulomb energy between electrons in a metal is comparable to their kinetic energy. The free-electron starting point is often good because of screening and of the Pauli principle, and in strongly correlated materials it can fail.

## Connections

The page applies the [Matsubara formalism](matsubara-formalism.md) to the [Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md) and explains facts listed in the [phenomenology of superconductivity](../../condensed-matter-physics/superconductivity/superconductivity-phenomenology.md). *BCS theory* reaches the same gap with a trial wave function. *Green's functions in many-body theory* develops the spectral side of the first part. Following how the coefficients of an effective action change with the scale is the task of the *renormalization group*. In particle physics the same change of variables, applied to quarks, leads to fields for mesons.
