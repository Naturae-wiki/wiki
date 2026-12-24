---
id: condensed-matter-physics/electrons-in-solids/metals-insulators-and-semiconductors
title: Metals, insulators and semiconductors
summary: Classification of solids by band filling and the size of the gap at the Fermi level.
prerequisites:
  - condensed-matter-physics/electrons-in-solids/fermi-surfaces
tags: [condensed-matter, energy-bands, band-gap, semiconductors, electrical-conductivity]
aliases: [metalli, isolanti e semiconduttori]
references:
  - title: Band gap
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Band_gap
    license: CC-BY-SA-4.0
    note: Checked the gaps of silicon, germanium, gallium arsenide and diamond, the conventional border near 4 eV, the shrinking of gaps on heating, and the absorption threshold.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Copper conducts electricity more than a billion billion times better than glass. Few physical properties differ so widely between ordinary solids. One might guess that insulators hold their electrons tightly and metals do not, but in a perfect crystal every electron, also in diamond, belongs to a [Bloch state](blochs-theorem.md) spread over the whole solid and moving with a definite velocity. The band theory of solids gives a better answer: what matters is whether the electrons have empty states within reach. This page turns that sentence into a classification, and shows how to predict from it the number of mobile electrons in a semiconductor.

## The idea in words

Imagine a car park with two floors. If the lower floor is full and the upper one is empty, no car on the lower floor can move. If a few cars are lifted to the upper floor, they can move freely, and the holes they leave behind also allow some movement below.

The floors are energy bands, and the cars are electrons, at most one for each quantum state. In a **metal** a band is partly filled, and an electric field can set the electrons at the [Fermi surface](fermi-surfaces.md) in motion at the cost of almost no energy. In an **insulator** the occupied bands are completely full and separated from the next band by a gap. A full band carries no current, however strongly its electrons move. A **semiconductor** is an insulator with a gap small enough for heat, light or impurities to lift a useful number of electrons across.

![Left: four ways of filling two bands. A partly filled band or two overlapping bands give states at the Fermi level; a gap at the Fermi level gives a semiconductor or an insulator. Right: estimated density of thermally excited electrons against 1000 K divided by the temperature. The slope of each line gives the gap. Even hot semiconductors have far fewer mobile electrons than copper](../../../figures/condensed-matter-physics/electrons-in-solids/band-filling-and-intrinsic-carriers.svg)

## Precise statement

Consider independent electrons in a perfect crystal at temperature $T = 0$. The highest completely filled band is the **valence band**, with its maximum at the energy $E_v$. The next one is the **conduction band**, with its minimum at $E_c$. If $E_c>E_v$, the **band gap** is $E_g = E_c-E_v$.

- **Metal:** the Fermi energy $E_F$ lies inside one or more bands. There is a Fermi surface, and the density of states at $E_F$ is not zero.
- **Semimetal:** a special case of a metal. The valence and conduction bands overlap slightly in energy, usually at different wave vectors, and there are small, equal numbers of electrons and empty states. Bismuth is an example.
- **Insulator or semiconductor:** $E_F$ lies in a gap, and there is no Fermi surface. The division between the two is a convention. Solids with $E_g$ below about $3$ to $4\unit{eV}$ are usually called semiconductors.

In a pure semiconductor in thermal equilibrium, the number of conduction electrons per unit volume equals the number of holes (empty states in the valence band). This **intrinsic carrier density** is

$$
n_i = 2\left(\frac{k_\text{B}T}{2\pi\hbar^2}\right)^{3/2}(m_nm_p)^{3/4}\;e^{-E_g/2k_\text{B}T}\qquad(k_\text{B}T\ll E_g) .
$$

Here $k_\text{B}$ is the Boltzmann constant. The masses $m_n$ and $m_p$ describe the curvature of the bands: near its edge the conduction band is $E_c+\hbar^2q^2/2m_n$ and the valence band $E_v-\hbar^2q^2/2m_p$, where $q$ is the distance in wave vector from the edge.

## Why a full band carries no current

The current of a band is $-e$ times the sum of the velocities of its electrons. With $\vec v = \tfrac1\hbar\nabla_{\vec k}E$, a full band gives, per unit volume,

$$
\vec\jmath = -\frac{2e}{(2\pi)^3\hbar}\int_\text{zone}\nabla_{\vec k}E\;\dd^3k = 0 .
$$

The integral vanishes because $E(\vec k)$ is periodic in reciprocal space. Integrated along one primitive reciprocal vector $\vec b_1$, the derivative of $E$ in that direction gives $E(\vec k+\vec b_1)-E(\vec k) = 0$, and the same holds for the other two.

A field does not change this. It shifts all wave vectors at the same rate, $\hbar\,\dd\vec k/\dd t = -e\vec{\mathcal E}$, where $\vec{\mathcal E}$ is the electric field. The states that leave the zone on one side are equivalent to those entering on the other, so a full band stays full. Only a field strong enough to lift electrons across the gap can produce a current.

## Counting electrons

A crystal with $N$ primitive cells has $N$ wave vectors in the Brillouin zone, and each band holds $2N$ electrons: *two per primitive cell*. This gives a simple rule.

- **Odd number of electrons per primitive cell:** at least one band is partly filled, and the crystal is a metal. Sodium and copper have one electron outside closed shells and one atom per cell.
- **Even number:** the electrons *can* fill whole bands exactly. Whether they do depends on the energies. If the lowest state of the next band lies below the highest state of the last one, electrons spill over and the crystal is a metal.

Magnesium has two outer electrons per atom, hence an even number per cell, but its bands overlap and it is a metal. Diamond and silicon have two atoms per cell with four valence electrons each. These eight electrons fill four bands, and a gap follows.

The [Fermi surfaces](fermi-surfaces.md) page gives a calculated example. On a square lattice with spacing $0.4\unit{nm}$ and two electrons per cell, a periodic potential of strength $U = 0.25\unit{eV}$ leaves the bands overlapping: a metal. Above $0.82\unit{eV}$ they separate, and the same number of electrons makes an insulator.

## Derivation of the intrinsic density

At temperature $T$ a state of energy $E$ is occupied with probability $1/(e^{(E-\mu)/k_\text{B}T}+1)$, where $\mu$ is the chemical potential. If $\mu$ lies in the gap, many $k_\text{B}T$ from both edges, the probability in the conduction band is approximately $e^{-(E-\mu)/k_\text{B}T}$.

A parabolic band has the density of states of the [free Fermi gas](free-fermi-gas.md), with $m_n$ in place of the electron mass and energies counted from $E_c$. The density of conduction electrons is therefore

$$
n = \int_{E_c}^\infty\frac1{2\pi^2}\left(\frac{2m_n}{\hbar^2}\right)^{3/2}\!\sqrt{E-E_c}\;e^{-(E-\mu)/k_\text{B}T}\,\dd E .
$$

With $E-E_c = k_\text{B}T\,x$ and $\int_0^\infty\sqrt x\,e^{-x}\,\dd x = \sqrt\pi/2$,

$$
n = N_c\,e^{-(E_c-\mu)/k_\text{B}T},\qquad N_c = 2\left(\frac{m_nk_\text{B}T}{2\pi\hbar^2}\right)^{3/2} .
$$

The probability that a valence state is empty is $e^{-(\mu-E)/k_\text{B}T}$, and the same integral gives the density of holes $p = N_v\,e^{-(\mu-E_v)/k_\text{B}T}$, with $m_p$ in $N_v$. In the product the chemical potential cancels:

$$
np = N_cN_v\,e^{-E_g/k_\text{B}T} .
$$

In a pure crystal each excited electron leaves one hole, so $n = p = n_i = \sqrt{np}$. This is the stated formula. The factor $2$ in the exponent appears because one excitation creates *two* carriers. Setting $n = p$ also gives

$$
\mu = \frac{E_c+E_v}2+\frac34k_\text{B}T\ln\frac{m_p}{m_n} ,
$$

so the chemical potential of a pure semiconductor lies near the middle of the gap.

## Worked example: from germanium to diamond

At $300\unit K$, $k_\text{B}T = 0.02585\unit{eV}$. To see the effect of the gap alone, set both masses equal to that of a free electron. The prefactor is then $2.51\times10^{25}\unit{m^{-3}}$.

| crystal | $E_g$ (eV) | $e^{-E_g/2k_\text{B}T}$ | $n_i$ (m⁻³) |
|---|---|---|---|
| germanium | $0.66$ | $2.9\times10^{-6}$ | $7\times10^{19}$ |
| silicon | $1.12$ | $3.9\times10^{-10}$ | $1\times10^{16}$ |
| gallium arsenide | $1.42$ | $1.2\times10^{-12}$ | $3\times10^{13}$ |
| diamond | $5.47$ | $1.1\times10^{-46}$ | $3\times10^{-21}$ |

Diamond's gap is five times that of silicon, and its density is lower by more than $36$ powers of ten. In silicon there is one conduction electron for every $5\times10^{12}$ atoms. In a pure diamond the size of the Earth, the formula would give about three. For comparison, copper has $8.5\times10^{28}\unit{m^{-3}}$ conduction electrons.

**Real masses.** For silicon, counting its six equivalent minima, $m_n = 1.06\,m_e$. With $m_p = 0.59\,m_e$ (both measured at low temperature) the result is $7\times10^{15}\unit{m^{-3}}$, close to the accepted value of about $1\times10^{16}\unit{m^{-3}}$. In gallium arsenide the conduction electrons are light, $0.067\,m_e$, and the holes have about $0.5\,m_e$, so $n_i$ is about thirteen times lower than in the table.

**Temperature.** Warming silicon from $300$ to $310\unit K$ multiplies $n_i$ by $2.1$. This assumes a constant gap; real gaps shrink slightly on heating.

**Light.** A photon can lift an electron only if its energy exceeds $E_g$, that is, if its wavelength is below $hc/E_g$. For silicon this is $1107\unit{nm}$: visible light is absorbed, and the crystal looks dark. For diamond it is $227\unit{nm}$, in the ultraviolet: visible light passes, and a pure diamond is transparent.

## Checks

**Dimensions.** $m k_\text{B}T/\hbar^2$ is an inverse area, so its power $3/2$ is an inverse volume, as a density must be.

**Low temperature.** For $T\to0$, $n_i\to0$: every pure semiconductor becomes an insulator. A metal keeps its carriers. Its resistance *falls* on cooling because there are fewer lattice vibrations to scatter the electrons, while the resistance of a pure semiconductor *rises* because the carriers disappear. This opposite trend is the practical test.

**Validity.** For silicon, $E_c-\mu\approx0.56\unit{eV} = 22\,k_\text{B}T$, so replacing the Fermi function by an exponential is an excellent approximation.

## Common mistakes and limits

- **Saying that electrons in an insulator are at rest or bound to atoms.** They move, but the contributions of $\vec k$ and $-\vec k$ cancel.
- **Writing $e^{-E_g/k_\text{B}T}$ for the carrier density.** That is the product $np$. The density has $2k_\text{B}T$.
- **Reading an even number of electrons as "insulator".** It is necessary for a gap, not sufficient.
- **Expecting real samples to have $n = n_i$.** In silicon a tiny fraction of impurities supplies many more carriers than heat does. This is the subject of *Doping*.
- **Forgetting the interaction between electrons.** Cobalt oxide, $\mathrm{CoO}$, has an odd number of electrons per formula unit and should be a metal by counting, yet it insulates, because the electrons repel each other. It is a *Mott insulator*, outside the theory of this page.
- **Assuming a periodic crystal is essential.** Glass is an insulator and transparent although it has no Brillouin zone. A gap needs only that no states exist in a range of energies.

## Connections

The classification rests on the bands of the *Nearly free electron model* and the *Tight-binding model*, and on the notion of [Fermi surface](fermi-surfaces.md). *Effective mass* explains the masses used here, and *Semiclassical electron dynamics* the motion of holes. *Doping* and the *p-n junction* build on the formula for $np$, which also holds in impure crystals. The *dielectric function* describes the absorption of light at the gap.
