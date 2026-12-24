---
id: condensed-matter-physics/magnetism/exchange-interaction
title: Exchange interaction
summary: Electrostatic energy difference between spin configurations arising from the Pauli principle, the origin of magnetic order.
prerequisites:
- condensed-matter-physics/magnetism/paramagnetism
tags: [magnetism, exchange-interaction, pauli-principle, superexchange, singlet-triplet]
aliases: [interazione di scambio, integrale di scambio, superscambio]
references:
  - title: Exchange interaction
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Exchange_interaction
    license: CC-BY-SA-4.0
    note: Checked the 1926 origin (Heisenberg, Dirac), the sign convention, the difference between J and the exchange integral, and the list of exchange mechanisms.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Iron stays magnetized up to $1043\unit K$. Something must hold its moments parallel against a thermal energy of about $0.09\unit{eV}$. The magnetic force between neighbouring moments is thousands of times too weak. The coupling that does the job is electrostatic: it is the Coulomb repulsion of the electrons, which through the Pauli principle comes to depend on their spins. Werner Heisenberg and Paul Dirac found this effect independently in 1926.

## The idea in words

The Coulomb energy of two electrons does not mention spin. It depends on how far apart they are. But electrons are identical fermions, and their joint state must change sign when they are exchanged. A state has an orbital part and a spin part. If the spin part is symmetric (parallel spins), the orbital part must be antisymmetric, and then it vanishes when the two electrons are at the same place. Electrons with parallel spins keep apart, and electrons with antiparallel spins do not. The figure shows the difference.

So the spin arrangement fixes the orbital arrangement, and the orbital arrangement fixes the energy. The result looks like a force between spins, although no magnetic force is involved. Which arrangement wins depends on a competition. Keeping apart saves repulsion and favours parallel spins. Spreading over two atoms saves kinetic energy, and the Pauli principle allows it only to antiparallel spins.

![Left: probability density of the separation of two electrons, one in each of the two lowest states of a box of length L; it vanishes at zero separation for the triplet (solid) and is largest there for the singlet (dashed). Right: singlet energy relative to the triplet for two sites with exchange integral K = 0.01 U; for small hopping t the triplet is lower, beyond t = 0.07 U the singlet is lower](../../../figures/condensed-matter-physics/magnetism/singlet-triplet-exchange.svg)

## Precise statement and sign convention

Let $\vec S_1$ and $\vec S_2$ be the spins of two electrons, in units of $\hbar$, so that they are pure numbers. Two spins $\frac12$ combine into a **singlet** with total spin $0$ (one state, energy $E_\text s$) or a **triplet** with total spin $1$ (three states, energy $E_\text t$). In this wiki's pages on magnetism the coupling is written

$$
H = -J\,\vec S_1\cdot\vec S_2,\qquad J = E_\text s-E_\text t
$$

with each pair counted **once** and no factor of $2$. The **exchange constant** $J$ is an energy, not to be confused with the angular momentum number of the previous page.

- $J>0$: the triplet is lower and spins prefer to be parallel. The coupling is **ferromagnetic**.
- $J<0$: the singlet is lower and spins prefer to be antiparallel. The coupling is **antiferromagnetic**.

Other conventions are common, and a quoted value means nothing without its Hamiltonian:

| Hamiltonian | Its constant in terms of our $J$ |
|---|---|
| $-J\,\vec S_1\cdot\vec S_2$ per pair (here) | $J$ |
| $-2J'\,\vec S_1\cdot\vec S_2$ per pair | $J' = J/2$ |
| $-\sum_{i\ne j}J''\,\vec S_i\cdot\vec S_j$, each pair counted twice | $J'' = J/2$ |
| $+\tilde J\,\vec S_1\cdot\vec S_2$ per pair | $\tilde J = -J$ |

## From the Pauli principle to spins

**Two orbitals.** Let $\varphi_a$ and $\varphi_b$ be orthonormal orbitals, each holding one electron. The allowed orbital states are

$$
\Psi_\pm(\vec r_1,\vec r_2) = \frac{1}{\sqrt2}\big[\varphi_a(\vec r_1)\varphi_b(\vec r_2)\pm\varphi_b(\vec r_1)\varphi_a(\vec r_2)\big]
$$

The upper sign, symmetric, goes with the antisymmetric singlet spin state. The lower sign goes with the triplet. Now average the repulsion $v = e^2/4\pi\varepsilon_0|\vec r_1-\vec r_2|$, where $e$ is the elementary charge and $\varepsilon_0$ the vacuum permittivity. The products of like terms give the direct Coulomb energy $U_{ab}$ and the cross terms give $\pm K$:

$$
U_{ab} = \iint|\varphi_a(\vec r_1)|^2|\varphi_b(\vec r_2)|^2\,v\,\dd^3r_1\dd^3r_2,\qquad
K = \iint\varphi_a^*(\vec r_1)\varphi_b^*(\vec r_2)\,v\,\varphi_b(\vec r_1)\varphi_a(\vec r_2)\,\dd^3r_1\dd^3r_2
$$

The one-electron energies are the same in both states because the orbitals are orthogonal. Hence $E_\text s = E_0+U_{ab}+K$ and $E_\text t = E_0+U_{ab}-K$, where $E_0$ is the sum of the one-electron energies, and

$$
J = E_\text s-E_\text t = 2K
$$

$K$ is the **exchange integral**. It is the electrostatic self-energy of the overlap charge distribution $e\varphi_a^*\varphi_b$, multiplied by two, and a self-energy is always positive. Two electrons in different orthogonal orbitals of the same atom therefore prefer parallel spins. This is the origin of Hund's first rule.

**The spin operator.** Let $\vec S = \vec S_1+\vec S_2$. Squaring gives $\vec S_1\cdot\vec S_2 = \frac12[S(S+1)-\frac34-\frac34]$, which is $+\frac14$ for the triplet and $-\frac34$ for the singlet. The two energies can thus be written with one operator,

$$
H = \frac{E_\text s+3E_\text t}{4}-(E_\text s-E_\text t)\,\vec S_1\cdot\vec S_2
$$

Inserting $\frac14$ returns $E_\text t$, and $-\frac34$ returns $E_\text s$. Within these four states nothing has been approximated: the spin Hamiltonian is a bookkeeping of the two Coulomb energies.

## Hopping favours antiparallel spins

Now put one electron on each of two atoms and let electrons hop between them with amplitude $t$. Placing both on one atom costs an extra repulsion $U$. Take the triplet as the zero of energy. Parallel spins cannot share the single orbital of an atom, so hopping is forbidden and the triplet stays at zero.

The singlet with one electron on each atom is $(a{\uparrow}b{\downarrow}-a{\downarrow}b{\uparrow})/\sqrt2$ and lies at $2K$. It couples to the state in which both electrons sit on $a$ or both on $b$, with equal weights $1/\sqrt2$. Four single hops connect the two states, each contributing $t\cdot\frac{1}{\sqrt2}\cdot\frac1{\sqrt2}$, so the matrix element has size $2t$. In this basis the singlet energies are the eigenvalues of

$$
\begin{pmatrix}2K&2t\\2t&U\end{pmatrix}
$$

For $K,t\ll U$ the lower one is $2K-(2t)^2/U$ by second-order perturbation theory. Therefore

$$
J\approx2K-\frac{4t^2}{U}
$$

The second term is **kinetic exchange**. Virtual hops lower the energy of antiparallel spins only. The determinant $2KU-4t^2$ vanishes when $J$ changes sign, at $t = \sqrt{KU/2}$, which is $0.071\,U$ in the figure.

## Mechanisms in solids

- **Direct exchange** acts between orbitals that overlap directly. It falls off quickly with distance.
- **Superexchange** is kinetic exchange through a non-magnetic ion, for example oxygen between two manganese ions. It is usually antiferromagnetic when the three ions lie on a line, and can be ferromagnetic when they form a right angle and the orbitals involved are orthogonal.
- **Double exchange** arises between ions of different valence: a mobile electron moves more easily if the ion spins are parallel.
- **RKKY exchange** (Ruderman, Kittel, Kasuya, Yosida) is carried by conduction electrons. A localized moment polarizes them, and a distant moment feels the polarization. Its sign oscillates with distance. It couples the $4f$ moments of rare-earth metals.

## Worked example

**Magnetic forces are too weak.** Two moments of one Bohr magneton $\mu_\text B$ at $r = 0.25\unit{nm}$ have a dipolar energy of order $\mu_0\mu_\text{B}^2/4\pi r^3 = 5.5\times10^{-25}\unit J = 3.4\unit{\mu eV}$. In temperature this is $0.04\unit K$. Even the larger moments of iron, $2.2\,\mu_\text{B}$, only bring it to $0.2\unit K$.

**Two sites.** Take $U = 5\unit{eV}$ and $K = 10\unit{meV}$, plausible sizes for a magnetic oxide. For $t = 0.1\unit{eV}$, $J = 20-8 = +12\unit{meV}$: ferromagnetic. For $t = 0.2\unit{eV}$, $J = 20-32 = -12\unit{meV}$: antiferromagnetic. In both cases $|J|/k_\text{B} = 139\unit K$, more than three thousand times the dipolar estimate. Doubling the hopping reversed the sign, which is why small changes of bond length or angle can change the magnetic order of a compound.

**Helium.** One electron in the $1s$ and one in the $2s$ state is the simplest case of $J = 2K$. With hydrogen-like orbitals for nuclear charge $2$ the integral is $K = \frac{32}{729}\times27.2\unit{eV} = 1.19\unit{eV}$, so the singlet should lie $2.4\unit{eV}$ above the triplet. The measured splitting is $0.80\unit{eV}$. The order is right. The size is three times too large, because the repulsion changes the orbitals themselves and first-order theory ignores this.

## Checks

**Dimensions.** $K$, $U$ and $t$ are energies and spins are pure numbers, so $J$ is an energy.

**No overlap.** If $\varphi_a$ and $\varphi_b$ never overlap, $K = 0$ and $t = 0$, and $J$ vanishes. Distant electrons do not care about each other's spin, although they are still identical.

**Large repulsion.** For $U\to\infty$ hopping is frozen and only $2K>0$ is left.

**Accuracy.** For $U = 5\unit{eV}$, $K = 10\unit{meV}$ and $t = 0.2\unit{eV}$ the lower eigenvalue of the matrix gives $J = -11.9\unit{meV}$, against $-12\unit{meV}$ from the approximate formula.

## Common mistakes

- **Calling exchange a magnetic force.** It is Coulomb repulsion plus antisymmetry. The moments of the electrons do not enter.
- **Identifying $J$ with the exchange integral.** $K$ is always positive, while $J$ can have either sign.
- **Thinking that the hydrogen molecule contradicts the theory.** Its ground state is a singlet because atomic orbitals on neighbouring atoms overlap strongly; the kinetic term wins.
- **Applying $-J\,\vec S_1\cdot\vec S_2$ without localized spins.** In iron, cobalt and nickel the magnetic electrons are mobile. Exchange is still the cause of the order, but a band description such as the *Stoner model* is the better starting point.
- **Expecting exchange to choose a direction in the crystal.** $\vec S_1\cdot\vec S_2$ does not change when all spins rotate together. Preferred axes come from spin–orbit coupling.

## Connections

The page adds to [paramagnetism](paramagnetism.md) the interaction it left out. Summing $-J\,\vec S_i\cdot\vec S_j$ over the pairs of a lattice gives the *Heisenberg model*, and the ordered states it produces are *ferromagnetism and antiferromagnetism*. The two-site problem with $t$ and $U$ is the smallest case of the *Hubbard model*. The exchange term for many electrons appears in the *Hartree-Fock approximation*.
