---
id: condensed-matter-physics/semiconductors/doping
title: Doping
summary: Introduction of donor or acceptor impurities that control carrier type and density in a semiconductor.
prerequisites:
  - condensed-matter-physics/electrons-in-solids/metals-insulators-and-semiconductors
tags: [condensed-matter, semiconductors, doping, impurities, charge-carriers]
aliases: [drogaggio, semiconduttori drogati]
references:
  - title: Doping (semiconductor)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Doping_(semiconductor)
    license: CC-BY-SA-4.0
    note: "Checked donor and acceptor elements, the boron level at 0.045 eV, silicon's atomic and intrinsic densities, usual doping range and compensation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Pure silicon at room temperature is a poor conductor: about one atom in $5\times10^{12}$ has lost an electron to the conduction band. Replace one silicon atom in five million by phosphorus, and the density of conduction electrons grows a million times. This deliberate addition of impurities is called **doping**. It decides how many mobile charges a semiconductor has and whether they are mainly electrons or holes. Almost every semiconductor device relies on it.

## The idea in words

A silicon atom has four valence electrons and shares them with four neighbours. A phosphorus atom has five. When it takes the place of a silicon atom, four of its electrons complete the bonds, and the fifth has no place in them. The phosphorus nucleus carries one more proton than silicon, so the extra electron is still attracted to it. The attraction is feeble, because the surrounding crystal screens it. At room temperature thermal agitation frees the electron, which wanders through the crystal and leaves a fixed positive ion behind. Phosphorus is a **donor**, and the crystal becomes **n-type** (negative carriers).

A boron atom has three valence electrons, so one bond lacks an electron. An electron from a neighbouring bond can fill it at a small cost in energy, and the missing bond moves on: it is a mobile hole. Boron becomes a fixed negative ion. It is an **acceptor**, and the crystal becomes **p-type** (positive carriers).

![Left: donor levels just below the conduction band release electrons and leave positive ions; acceptor levels just above the valence band capture electrons and leave holes. Right: electron density of silicon with 10²² donors per cubic metre against 1000 K divided by temperature. It is flat around 300 K, falls in the cold as electrons return to the donors, and joins the dashed intrinsic curve when hot](../../../figures/condensed-matter-physics/semiconductors/donor-levels-and-carrier-density.svg)

## Precise statement

Let $E_c$ and $E_v$ be the edges of the conduction and valence bands and $E_g = E_c-E_v$ the gap, in joules or electronvolts. A donor adds a localized level at an energy $E_d$ slightly below $E_c$. An acceptor adds one at $E_a$ slightly above $E_v$. The differences $E_c-E_d$ and $E_a-E_v$ are the **ionization energies**. An impurity is called *shallow* when its ionization energy is much smaller than the gap.

Let $N_d$ and $N_a$ be the numbers of donors and acceptors per unit volume, $n$ and $p$ the densities of conduction electrons and holes, all in $\mathrm{m^{-3}}$. Two equations determine $n$ and $p$ in thermal equilibrium when all impurities are ionized:

$$
np = n_i^2,\qquad n+N_a = p+N_d .
$$

The first is the **law of mass action**. The page on [metals, insulators and semiconductors](../electrons-in-solids/metals-insulators-and-semiconductors.md) derives $np = N_cN_v\,e^{-E_g/k_\text{B}T}$, where $N_c$ and $N_v$ are the effective densities of states of the two bands and $n_i$ is the intrinsic density. The chemical potential $\mu$ cancels in the product, so the law holds in doped crystals too, provided that $\mu$ stays several $k_\text{B}T$ away from both bands. The second equation says that the crystal is neutral.

The more abundant carriers are the **majority carriers**, the others the **minority carriers**.

## Why the levels are shallow

The extra electron of a donor feels an ion of charge $+e$ inside a crystal of relative permittivity $\varepsilon_r$. If it stays far from the ion, on average, two simplifications hold. The crystal acts as a uniform dielectric, so the potential energy is $-e^2/4\pi\varepsilon_0\varepsilon_rr$. The electron moves as a particle with the effective mass $m^*$ of the conduction band. This is the hydrogen atom with two replacements, $m_e\to m^*$ and $e^2\to e^2/\varepsilon_r$.

The binding energy of hydrogen is proportional to $m_ee^4$, and its Bohr radius to $1/m_ee^2$. Therefore

$$
E_c-E_d = 13.6\unit{eV}\;\frac{m^*/m_e}{\varepsilon_r^2},\qquad a_d = 0.0529\unit{nm}\;\frac{\varepsilon_r}{m^*/m_e} .
$$

For silicon $\varepsilon_r = 11.7$, and a suitable average mass is $0.26\,m_e$. The formulas give $26\unit{meV}$ and $2.4\unit{nm}$. A sphere of this radius contains about $2800$ atoms, which justifies treating the crystal as a continuum.

The measured value for phosphorus is $45.6\unit{meV}$; boron, as an acceptor, has about $45\unit{meV}$. The model gives the right order of magnitude but not the exact number. Close to the ion the screening is incomplete, and the wave function is a mixture of the six equivalent conduction minima of silicon. In gallium arsenide the electron is lighter, $m^* = 0.067\,m_e$ with $\varepsilon_r = 12.9$, its orbit larger, and the model gives $5.5\unit{meV}$.

## Carrier density and chemical potential

Write $N = N_d-N_a$ for the net doping. Substituting $p = n_i^2/n$ in the neutrality condition gives $n^2-Nn-n_i^2 = 0$, whose positive root is

$$
n = \frac N2+\sqrt{\frac{N^2}4+n_i^2} .
$$

For $N\gg n_i$ this becomes $n\approx N$ and $p\approx n_i^2/N$. For $-N\gg n_i$ the roles are exchanged: $p\approx|N|$. If both kinds of impurity are present, their *difference* counts. This is **compensation**: electrons from donors drop into the acceptor levels.

The chemical potential follows from $n = N_c\,e^{-(E_c-\mu)/k_\text{B}T}$:

$$
E_c-\mu = k_\text{B}T\ln\frac{N_c}n .
$$

Donors raise $\mu$ towards the conduction band, and acceptors lower it towards the valence band.

**Are all donors ionized?** A donor level can hold one electron with spin up or down, but not two, because the second would be repelled by the first. Its possible states are thus empty (weight $1$) or occupied in two ways (weight $2\,e^{(\mu-E_d)/k_\text{B}T}$). The ionized fraction is the probability of the first:

$$
\frac{N_d^+}{N_d} = \frac1{1+2\,e^{(\mu-E_d)/k_\text{B}T}} .
$$

## Worked example: phosphorus in silicon

Take $N_d = 1.0\times10^{22}\unit{m^{-3}}$, $N_a = 0$, at $300\unit K$, where $k_\text{B}T = 0.02585\unit{eV}$ and $n_i = 1.0\times10^{16}\unit{m^{-3}}$. Silicon has $5\times10^{28}$ atoms per cubic metre.

**Carriers.** $n = 1.0\times10^{22}\unit{m^{-3}}$ and $p = 10^{32}/10^{22} = 1.0\times10^{10}\unit{m^{-3}}$. Electrons have become a million times more numerous than in the pure crystal, and holes a million times rarer.

**Chemical potential.** With $m_n = 1.06\,m_e$, $N_c = 2.74\times10^{25}\unit{m^{-3}}$, so $E_c-\mu = 0.02585\ln(2740) = 0.205\unit{eV}$. The donor level is at $E_c-0.046\unit{eV}$, hence $\mu$ lies $0.159\unit{eV}$ below it. The ionized fraction is $1/(1+2e^{-6.15}) = 0.996$. Assuming complete ionization was justified.

**Compensation.** Add $4\times10^{21}\unit{m^{-3}}$ of boron. The electron density falls to $6\times10^{21}\unit{m^{-3}}$, although the crystal now contains more impurities.

**Temperature.** Solving the neutrality condition with the ionized fraction gives the curve in the figure. It has three regimes.

- **Freeze-out:** in the cold, electrons fall back on the donors. In this example half the donors are neutral at $87\unit K$.
- **Extrinsic:** the density stays close to $N_d$ over hundreds of kelvin. Devices are designed for this range.
- **Intrinsic:** when hot, excitation across the gap dominates. With the constant gap of $1.12\unit{eV}$ and the hole mass $0.59\,m_e$ used in the figure, $n_i$ reaches $N_d$ at about $740\unit K$. The real gap shrinks on heating, so the crossing comes earlier.

## Checks

**Dimensions.** Both terms under the square root are squared densities. The factor $m^*/m_e\varepsilon_r^2$ is a pure number.

**Limits.** For $N = 0$, $n = p = n_i$. In a vacuum with $m^* = m_e$ and $\varepsilon_r = 1$, the donor formulas return hydrogen.

**Heavy doping.** The model treats donors as isolated. When their orbits overlap, electrons can pass from one to the next even at absolute zero. For phosphorus in silicon this happens above a critical density of about $3.5\times10^{24}\unit{m^{-3}}$, where the typical spacing $N_d^{-1/3}$ is $6.6\unit{nm}$, less than three donor radii. Beyond it the crystal behaves as a metal, and the simple formulas above fail.

## Common mistakes and limits

- **Thinking that n-type silicon is negatively charged.** Every free electron is balanced by a positive ion. The bulk is neutral.
- **Treating ions as carriers.** They are fixed in the lattice at ordinary temperatures. They do scatter electrons, so doping lowers the mobility while it raises the density.
- **Adding $N_d$ and $N_a$.** Their difference sets the carrier density; their sum sets the number of scatterers.
- **Writing $n+p = 2n_i$.** The product, not the sum, is fixed at a given temperature, and only in equilibrium. Light or an applied voltage can change it.
- **Assuming any impurity will do.** Gold in silicon has levels deep in the gap. It hardly supplies carriers at room temperature, but helps electrons and holes to recombine.

## Connections

The page applies the counting of [metals, insulators and semiconductors](../electrons-in-solids/metals-insulators-and-semiconductors.md) to a crystal with impurities, which are one of the *crystal defects*. *Effective mass* explains why a light electron is weakly bound. The *Hall effect* measures the sign and density of the carriers. Joining a p-type and an n-type region gives the *p-n junction*, the basis of *semiconductor devices*. In *heterostructures* donors can be placed away from the electrons they supply, which reduces the scattering.
