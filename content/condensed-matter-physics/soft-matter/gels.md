---
id: condensed-matter-physics/soft-matter/gels
title: Gels
summary: Cross-linked polymer networks swollen by solvent, showing elasticity and volume phase transitions.
prerequisites:
  - condensed-matter-physics/soft-matter/polymers
tags: [condensed-matter-physics, soft-matter, gels, rubber-elasticity, swelling, volume-phase-transition]
aliases: [gel, reticoli polimerici, teoria di Flory-Rehner]
references:
  - title: Flory–Rehner equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Flory%E2%80%93Rehner_equation
    license: CC-BY-SA-4.0
    note: "Checked the authors, the 1943 date, and the contributions to swelling: entropy of mixing, heat of mixing and the loss of chain conformations."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Dissolve a little gelatine in hot water and let it cool. The result is more than nine tenths water, yet it keeps its shape and springs back when pushed. A solution of the same molecules, not joined together, would flow. A gel is a network of [polymers](polymers.md) that spans the whole sample and is filled with liquid. The network makes it a solid, although a very soft one, and the liquid makes it able to change its volume by a large factor.

## The idea in words

Take long flexible chains in a solvent and join them at some points. The joints are called **cross-links**, and a piece of chain between two of them is a **strand**. If the cross-links are chemical bonds, the network is one giant molecule. In gelatine they are small regions where chains twist around each other, and heating melts them. This page treats permanent cross-links.

Two tendencies compete. The strands and the solvent gain entropy by mixing, as sugar and water do, so solvent is drawn in. But the strands cannot drift apart. When the network expands they must stretch, and each one pulls back like the entropic spring of the polymers page. The gel swells until the two balance.

The balance can be delicate. If the solvent becomes poorer, the gel shrinks. If the network also carries electric charges, it can shrink suddenly, losing most of its volume at a sharp transition.

## Precise statement

Let the network be prepared at volume $V_0$ with a fraction $\phi_0$ of that volume occupied by polymer, and with $\nu_0$ strands per unit volume. At a later volume $V$ the polymer fraction is $\phi = \phi_0V_0/V$. The solvent molecules have volume $v_\text{s}$. The dimensionless number $\chi$ measures the energy cost of contacts between polymer and solvent, in units of $k_\text{B}T$: a larger $\chi$ means a poorer solvent.

The **shear modulus**, in pascals, is the ratio of shear stress to shear strain. For the network it is

$$
G = \nu_0k_\text{B}T\left(\frac\phi{\phi_0}\right)^{1/3}
$$

The **equilibrium volume** in contact with pure solvent, for an uncharged network, is given by

$$
-\frac{k_\text{B}T}{v_\text{s}}\left[\ln(1-\phi)+\phi+\chi\phi^2\right] = \nu_0k_\text{B}T\left(\frac\phi{\phi_0}\right)^{1/3}
$$

This is a form of the equation found by Paul Flory and John Rehner in 1943. The left side is the osmotic pressure of mixing, which pulls solvent in. The right side is the elastic pressure of the network. The original equation has one more term there, $-\frac12\nu_0k_\text{B}T\,\phi/\phi_0$, from an entropy attributed to the cross-links. Its presence is debated, and we leave it out.

## Derivation

**Elastic energy.** By the polymers page a strand of $N$ segments of length $b$ with end-to-end vector $\vec R$ has free energy $3k_\text{B}TR^2/2Nb^2$, plus a constant. Assume that at preparation the strands are ideal, so that $\langle R_x^2\rangle = Nb^2/3$ along each axis. Assume also that the cross-links move in proportion to the sample, which is called an **affine** deformation. If the sample is stretched by the factors $\lambda_x,\lambda_y,\lambda_z$, the mean free energy per strand is $\frac12k_\text{B}T(\lambda_x^2+\lambda_y^2+\lambda_z^2)$. The chemistry of the chain has dropped out.

**Shear modulus.** First swell the gel by the same factor $\lambda = (V/V_0)^{1/3}$ in all directions, then shear it by a small amount $\gamma$, so that $x\to x+\gamma y$. The sum of the squares grows by $\lambda^2\gamma^2$. There are $\nu_0/\lambda^3$ strands per unit of present volume, so the energy density is $\frac12\nu_0k_\text{B}T\gamma^2/\lambda$. By definition it equals $\frac12G\gamma^2$. Therefore $G = \nu_0k_\text{B}T/\lambda$, which is the formula above.

**Elastic pressure.** Under swelling alone the energy is $F_\text{el} = \frac32\nu_0V_0k_\text{B}T(V/V_0)^{2/3}$. The network pushes outward with pressure

$$
\Pi_\text{el} = -\frac{\partial F_\text{el}}{\partial V} = -\nu_0k_\text{B}T\left(\frac{V_0}V\right)^{1/3}
$$

The negative sign means that it pulls inward.

**Mixing pressure.** The $n_\text{s}$ solvent molecules in the gel can be anywhere in the free space. Maurice Huggins and Flory described this with a lattice model, which gives

$$
F_\text{mix} = k_\text{B}T\left[n_\text{s}\ln(1-\phi)+\chi n_\text{s}\phi\right]
$$

The strands contribute no mixing entropy of their own, because they are fixed to the network. Adding one solvent molecule increases $V$ by $v_\text{s}$ and changes $\phi$ by $-\phi v_\text{s}/V$. Using $n_\text{s}v_\text{s}/V = 1-\phi$,

$$
\Pi_\text{mix} = -\frac1{v_\text{s}}\frac{\partial F_\text{mix}}{\partial n_\text{s}} = -\frac{k_\text{B}T}{v_\text{s}}\left[\ln(1-\phi)+\phi+\chi\phi^2\right]
$$

In equilibrium the total free energy is a minimum, so $\Pi_\text{mix}+\Pi_\text{el} = 0$. This is the equation stated above. Comparing its right side with $G$ shows a simple fact: within this model, the modulus of a neutral gel at equilibrium equals its osmotic pressure of mixing.

## Worked example: a hydrogel

Take $\phi_0 = 0.10$ and $\nu_0 = 1.0\times10^{25}\unit{m^{-3}}$, with water at $298\unit K$ as the solvent. Each strand has $\phi_0/\nu_0 = 10\unit{nm^3}$ of polymer. A water molecule occupies $v_\text{s} = 0.030\unit{nm^3}$.

- **Modulus as prepared.** $G = \nu_0k_\text{B}T = 41\unit{kPa}$. Steel has a shear modulus of about $80\unit{GPa}$, two million times larger.
- **Swelling.** Let $\chi = 0.45$. Solving the equation numerically gives $\phi = 0.060$, so $V/V_0 = 1.67$, and each side grows by $19\%$.
- **Modulus after swelling.** $G = 41\times(0.597)^{1/3} = 35\unit{kPa}$. The left side of the equation, with $k_\text{B}T/v_\text{s} = 137\unit{MPa}$, gives the same value. The bracket is therefore only about $-2.5\times10^{-4}$: the swelling is set by a small difference between large terms.

## Charged gels and the volume transition

Suppose that each strand releases $f$ small ions into the solvent. The gel as a whole must stay neutral, so the ions remain inside, where they act like a gas. Their pressure is $f\nu_0k_\text{B}T\,\phi/\phi_0$, and it adds to $\Pi_\text{mix}$.

If the ions dominate, they balance the elastic pressure alone: $f\phi/\phi_0 = (\phi/\phi_0)^{1/3}$. Then

$$
\frac V{V_0} = f^{3/2}
$$

For the example with $f = 4$ this gives $8$. The full equation at $\chi = 0.45$ gives $8.6$. In this swollen state a few charges per strand matter more than the quality of the solvent. Absorbent materials that take up many times their weight in water are weakly cross-linked charged networks. Dissolved salt weakens the effect, because ions then push from outside too.

![Left: sketch of one network collapsed and swollen, with the same cross-links. Right: equilibrium volume, on a logarithmic scale, against the solvent parameter for 0, 2 and 4 mobile ions per strand (dotted, dashed, solid). For 4 ions the volume jumps; the thin curve marks states that are not of lowest free energy](../../../figures/condensed-matter-physics/soft-matter/gel-swelling.svg)

Now let the solvent become poorer. For $f = 0$ and $f = 2$ the volume decreases smoothly. For $f = 4$ the curve bends back: near $\chi = 0.64$ the equation has three solutions. The middle one is unstable. The other two are minima of the free energy, and the lower minimum wins. At $\chi = 0.637$ they are equal, and the volume jumps from $5.9V_0$ to $0.44V_0$, by a factor of $13$. This is a first-order **volume phase transition**, similar to the condensation of a gas. The swollen gel plays the role of the vapour. For the numbers of this example the jump first appears at $f = 2.7$, which is a critical point.

Toyoichi Tanaka reported such transitions in 1978, in polyacrylamide gels in mixtures of acetone and water. Temperature can also trigger them. Poly(N-isopropylacrylamide) in water collapses on *heating*, slightly above $30\unit{\degree C}$. Its $\chi$ grows with temperature, because water molecules ordered around the chains are set free when the chains come together.

## When does a gel form?

Suppose that units which can form up to $z$ bonds are joined at random, and let $q$ be the fraction of possible bonds that exist. Arrive at a unit along a bond. It has $z-1$ further places, of which on average $q(z-1)$ are bonded. If this number is below $1$, the branches die out and the molecules stay finite. Above it they can continue forever. The network appears at

$$
q_c = \frac1{z-1}
$$

For $z = 4$ this is $\frac13$. The argument neglects closed loops, so real systems need somewhat more bonds. The onset is an example of *percolation*.

## Checks

**Dimensions.** $\nu_0k_\text{B}T$ and $k_\text{B}T/v_\text{s}$ are energies per volume, that is pressures.

**Weak cross-linking.** For small $\phi$ the bracket is approximately $-(\frac12-\chi)\phi^2$. The neutral equation then gives $V/V_0 = \left[(\frac12-\chi)\phi_0^2/\nu_0v_\text{s}\right]^{3/5}$. For $\chi<\frac12$ and $\nu_0\to0$ the gel swells without limit: loose chains simply dissolve. The value $\chi = \frac12$ corresponds to the theta solvent of the polymers page.

**No temperature.** $G\to0$ as $T\to0$ at fixed volume, because the elasticity is purely entropic. The model does not apply when chains freeze.

## Common mistakes and limits

- **Thinking of a gel as a thick liquid.** At rest a permanent gel supports a shear stress indefinitely. A viscous liquid does not.
- **Confusing the two moduli.** Shear costs tens of kilopascals. Compressing the gel quickly, before solvent can leave, meets the resistance of water itself, about $2\unit{GPa}$.
- **Forgetting the time.** Solvent must diffuse through the network, so a piece ten times larger takes about a hundred times longer to swell.
- **Trusting the numbers.** Real networks have loops, loose ends and entangled chains, and cross-links that fluctuate rather than follow the sample. These change $G$ by factors of order one or more, and measurements on polyacrylamide gels found large errors in the elastic term. In practice $\chi$ also depends on $\phi$.

## Connections

The page adds the entropic springs of [polymers](polymers.md) to the [osmotic pressure](../../thermodynamics/open-and-chemical-systems/osmotic-pressure.md) of a solution. The jump in volume follows the logic of the *Landau theory* of first-order transitions. Suspended particles can also form solid networks at low density, as in gels of [colloids](colloids.md).
