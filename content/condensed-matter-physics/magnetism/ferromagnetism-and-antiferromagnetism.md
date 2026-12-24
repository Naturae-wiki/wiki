---
id: condensed-matter-physics/magnetism/ferromagnetism-and-antiferromagnetism
title: Ferromagnetism and antiferromagnetism
summary: Ordered magnetic states with parallel or antiparallel neighboring moments, with a transition at the Curie or Neel temperature.
prerequisites:
- condensed-matter-physics/magnetism/heisenberg-and-ising-models
tags: [magnetism, ferromagnetism, antiferromagnetism, curie-weiss-law, neel-temperature]
aliases: [ferromagnetismo, antiferromagnetismo, legge di Curie-Weiss]
references:
  - title: Ferromagnetism
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ferromagnetism
    license: CC-BY-SA-4.0
    note: Source of the Curie temperatures of iron, cobalt, nickel, gadolinium and europium oxide.
  - title: Antiferromagnetism
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Antiferromagnetism
    license: CC-BY-SA-4.0
    note: Checked the susceptibility maximum at the Néel temperature, the neutron diffraction evidence on manganese oxide and frustration on a triangle.
  - title: Curie–Weiss law
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Curie%E2%80%93Weiss_law
    license: CC-BY-SA-4.0
    note: Checked the mean-field origin of the law, its failure near the Curie point and the difference between the Weiss and Curie temperatures.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Below $1043\unit K$ the moments of iron line up by themselves. In manganese oxide, below about $116\unit K$, they line up too, but half of them point one way and half the opposite way, so that a compass notices nothing. Both are ordered magnets, produced by the same exchange coupling with opposite signs. This page describes the two states, calculates the temperature at which they appear, and shows how a measurement above that temperature tells them apart.

## The idea in words

Exchange makes each spin act on its neighbours like a field. When enough neighbours point the same way, their field keeps the spin aligned, and the spin in turn helps to keep them aligned. Heat disturbs this mutual support. Above a definite temperature it collapses.

If the coupling favours parallel neighbours, the crystal acquires a **spontaneous magnetization**, without any applied field. This is a **ferromagnet** and the temperature at which the magnetization vanishes is the **Curie temperature** $T_\text c$. If it favours antiparallel neighbours, the crystal divides into two interpenetrating **sublattices** with opposite magnetizations. This is an **antiferromagnet**, its order vanishes at the **Néel temperature** $T_\text N$, and its total magnetization is zero. If the two sublattices carry unequal moments, a net magnetization is left over, and the material is a **ferrimagnet**.

## Precise statement

Take the Heisenberg model with $n$ spins per unit volume, spin quantum number $S$ and $z$ nearest neighbours. As on the [previous page](heisenberg-and-ising-models.md), the energy of a pair is $-J\,\vec S_i\cdot\vec S_j$, each pair is counted once, there is no factor $2$, and $J>0$ is ferromagnetic. Let $B$ be a small applied field, $g\approx2$ the $g$-factor, $\mu_\text{B}$ the Bohr magneton and $\mu_0$ the vacuum permeability. The results below hold in **mean-field theory**, which replaces the neighbours of each spin by their average.

Ordering temperatures:

$$
k_\text{B}T_\text c = \frac{zJS(S+1)}3\quad(J>0),\qquad k_\text{B}T_\text N = \frac{z|J|S(S+1)}3\quad(J<0)
$$

Above them the susceptibility follows the **Curie–Weiss law**

$$
\chi = \frac{C}{T-\theta},\qquad C = \frac{\mu_0ng^2\mu_\text{B}^2S(S+1)}{3k_\text{B}}
$$

with the Curie constant $C$ of independent spins and the **Weiss temperature** $\theta = +T_\text c$ for the ferromagnet and $\theta = -T_\text N$ for this simple antiferromagnet.

## Deriving the ferromagnet

The part of the energy that contains spin $i$ is $-\vec S_i\cdot\big(J\sum_j\vec S_j+g\mu_\text{B}\vec B\big)$, with the sum over its $z$ neighbours. Replace each neighbour by the mean value $\langle S^z\rangle$. The spin then behaves as in a paramagnet with field $B+B_\text{ex}$, where the **exchange field** is

$$
B_\text{ex} = \frac{zJ\langle S^z\rangle}{g\mu_\text{B}}
$$

**Above $T_\text c$.** For small fields, the [paramagnetism](paramagnetism.md) page gives $\langle S^z\rangle = S(S+1)\,g\mu_\text{B}(B+B_\text{ex})/3k_\text{B}T$. Inserting $B_\text{ex}$ and using the definition of $T_\text c$,

$$
\langle S^z\rangle = \frac{S(S+1)g\mu_\text{B}B}{3k_\text{B}T}+\frac{T_\text c}T\langle S^z\rangle
\quad\Rightarrow\quad
\langle S^z\rangle = \frac{S(S+1)g\mu_\text{B}B}{3k_\text{B}(T-T_\text c)}
$$

Since $M = ng\mu_\text{B}\langle S^z\rangle$ and $\chi = \mu_0M/B$, this is the Curie–Weiss law. It diverges at $T_\text c$: an infinitesimal field is enough to magnetize the crystal.

**Below $T_\text c$.** The fields are no longer small and the full magnetization curve is needed. For a spin $S$ it is the Brillouin function,

$$
B_S(x) = \frac{2S+1}{2S}\coth\frac{(2S+1)x}{2S}-\frac1{2S}\coth\frac x{2S}
$$

where $x$ is the largest moment times the field, over $k_\text{B}T$. With $B = 0$ and the reduced magnetization $m = \langle S^z\rangle/S$, we have $x = zJS^2m/k_\text{B}T$, so

$$
m = B_S\!\left(\frac{3S}{S+1}\,\frac{T_\text c}T\,m\right)
$$

A solution $m\ne0$ exists for $T<T_\text c$. The left panel of the figure shows it. The curve depends on $S$ but not on $J$, which only sets the temperature scale.

![Left: mean-field order parameter against temperature for spin 1/2 (solid) and 7/2 (dashed), the magnetization of a ferromagnet or of one sublattice of an antiferromagnet. Right: inverse susceptibility; straight lines cut the temperature axis at zero for a paramagnet (dotted), at +1 for a ferromagnet (solid) and at -1 for an antiferromagnet (dashed), which below its Néel temperature splits into a perpendicular (dashed) and a parallel (dash-dotted, drawn for spin 5/2) branch](../../../figures/condensed-matter-physics/magnetism/ordering-and-inverse-susceptibility.svg)

## Deriving the antiferromagnet

Call the sublattices A and B, with mean spins $\langle S_\text A\rangle$ and $\langle S_\text B\rangle$ along $z$. Let each spin have $z_1$ neighbours on the other sublattice with coupling $J_1$, and $z_2$ on its own with coupling $J_2$. Write $a = S(S+1)/3k_\text{B}$. For small fields,

$$
\langle S_\text A\rangle = \frac aT\big[g\mu_\text{B}B+z_2J_2\langle S_\text A\rangle+z_1J_1\langle S_\text B\rangle\big]
$$

and the same with A and B exchanged. **Adding** the two equations gives a Curie–Weiss law for the total magnetization. **Subtracting** them, the field drops out, and a non-zero difference is possible only at one temperature:

$$
\theta = a(z_2J_2+z_1J_1),\qquad T_\text N = a(z_2J_2-z_1J_1)
$$

With $J_2 = 0$ and $J_1<0$ these are the results stated above. At $T_\text N$ the uniform susceptibility does not diverge; it is $C/2T_\text N$.

**Below $T_\text N$** the response depends on direction. Take $J_2 = 0$ and let $\sigma$ be the mean spin length.

- *Field perpendicular to the spins.* Both sublattices tilt towards it by a small angle $\phi$. Per pair of spins the energy is $-2g\mu_\text{B}B\sigma\sin\phi-z_1|J_1|\sigma^2\cos2\phi$. For small $\phi$ it is lowest at $\phi = g\mu_\text{B}B/2z_1|J_1|\sigma$. The moment per spin, $g\mu_\text{B}\sigma\phi$, no longer contains $\sigma$, so $\chi_\perp = C/2T_\text N$ at all $T<T_\text N$.
- *Field along the spins.* As $T\to0$ all spins are saturated and a weak field cannot lengthen or tilt them: $\chi_\parallel\to0$.

A powder averages over directions, $\frac13\chi_\parallel+\frac23\chi_\perp$, and falls to two thirds of its maximum at $T = 0$. A maximum at the transition is the typical sign of an antiferromagnet. The direct proof is neutron diffraction: neutrons have a magnetic moment and see a magnetic cell larger than the chemical one, as Clifford Shull and coworkers found in manganese oxide around 1950.

## Worked example

**Gadolinium.** The $4f$ shell has $S = \frac72$ and $L = 0$, the metal has $z = 12$ neighbours, and $T_\text c = 292\unit K$. Hence

$$
\frac J{k_\text{B}} = \frac{3T_\text c}{zS(S+1)} = \frac{876\unit K}{12\times15.75} = 4.6\unit K
$$

or $0.40\unit{meV}$. At low temperature the exchange field is $B_\text{ex} = zJS/g\mu_\text{B} = 145\unit T$. The true magnetic field of the aligned moments, of order $\mu_0M$, is only about $2.5\unit T$. At half the Curie temperature the self-consistency equation gives $m = 0.87$, and at $0.9\,T_\text c$ it gives $0.44$. (In the metal the exchange is carried by conduction electrons and reaches beyond nearest neighbours, so this $J$ is an effective average.)

**Manganese oxide.** The $\mathrm{Mn^{2+}}$ ions have $S = \frac52$ and form a face-centred cubic lattice. Measurements give $T_\text N = 116\unit K$ and $\theta\approx-610\unit K$. The simple formula $\theta = -T_\text N$ fails by a factor of five. In the ordered state each ion has $12$ nearest neighbours, six parallel and six antiparallel, and $6$ second neighbours at twice the Mn–O distance, all antiparallel. Let their couplings be $J_1$ and $J_2$. The nearest neighbours cancel in $T_\text N$ but not in $\theta$:

$$
T_\text N = -6aJ_2,\qquad\theta = a(12J_1+6J_2)
$$

Here $ak_\text{B} = 2.917$, so $J_2/k_\text{B} = -6.6\unit K$ and $J_1/k_\text{B} = -14\unit K$. Both are antiferromagnetic, but the lattice cannot satisfy all the $J_1$ bonds. A large ratio $|\theta|/T_\text N$ is the signature of such **frustration**. These mean-field values are reliable only in sign and order of magnitude.

Some Curie temperatures: cobalt $1388\unit K$, iron $1043\unit K$, nickel $627\unit K$, europium oxide $69\unit K$.

## When the electrons are mobile

In iron, cobalt and nickel the magnetic electrons form bands. Let the exchange lower the energy of an electron relative to the opposite spin by $I(n_+-n_-)$, where $n_\pm$ are the spin densities and $I$ is a constant in $\mathrm{J\,m^3}$. The Pauli argument with the total splitting $2\mu_\text{B}B+I(n_+-n_-)$ and the density of states $g(E_F)$ for both spins gives

$$
n_+-n_- = \tfrac12g(E_F)\big[2\mu_\text{B}B+I(n_+-n_-)\big]\quad\Rightarrow\quad\chi = \frac{\chi_\text P}{1-\frac12Ig(E_F)}
$$

The paramagnetic state is unstable when $\frac12Ig(E_F)>1$, the **Stoner criterion**. A narrow band with a high density of states favours it. The moment per atom is then not a whole number of $\mu_\text{B}$; in iron it is $2.2\,\mu_\text{B}$.

## Checks and limits

**Dimensions.** $zJS(S+1)$ is an energy, and $zJS/g\mu_\text{B}$ is in $\mathrm{J/(J/T)} = \mathrm T$.

**No coupling.** For $J\to0$, $\theta\to0$ and Curie's law returns.

**Comparison with Ising.** For $S = \frac12$, $k_\text{B}T_\text c = zJ/4$. With $J_\text I = J/4$ this is the familiar mean-field result $zJ_\text I$ for spins $\pm1$.

**Where mean field fails.** It ignores correlations between neighbours. It predicts order in one and two dimensions, where the Heisenberg model has none at $T>0$. It overestimates $T_\text c$ in three. Near $T_\text c$ it gives $m\propto(T_\text c-T)^{1/2}$, while the three-dimensional Heisenberg model has an exponent of about $0.37$. At low temperature it misses the *spin waves*, which reduce $m$ much faster than the mean-field curve.

## Common mistakes

- **Expecting every piece of iron to be a magnet.** Below $T_\text c$ it is magnetized locally, but *magnetic domains* pointing in different directions can cancel.
- **Taking $B_\text{ex}$ for a magnetic field.** It acts only on spins and stands for an electrostatic energy.
- **Reading $\theta$ as the transition temperature.** For antiferromagnets it is usually negative, and it can even be positive if a ferromagnetic $J_2$ outweighs $J_1$. Even for ferromagnets it usually lies slightly above $T_\text c$.
- **Thinking that an antiferromagnet has no order.** Its order parameter is the difference between the sublattice magnetizations.

## Connections

The page solves the [Heisenberg and Ising models](heisenberg-and-ising-models.md) in the simplest approximation, with the coupling explained in [exchange interaction](exchange-interaction.md). The general method is the subject of *mean-field theory*. *Spin waves* and *magnetic domains* add what is missing at low temperature and at large scale.
