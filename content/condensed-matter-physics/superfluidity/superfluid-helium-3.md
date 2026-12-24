---
id: condensed-matter-physics/superfluidity/superfluid-helium-3
title: Superfluid helium-3
summary: Fermionic superfluid forming through Cooper pairing in a p-wave state with multiple phases.
prerequisites:
  - condensed-matter-physics/superconductivity/bcs-theory
  - condensed-matter-physics/superfluidity/superfluid-helium-4
tags: [superfluidity, helium-3, cooper-pairs, p-wave-pairing, unconventional-pairing]
aliases: [elio-3 superfluido, superfluidità dell'elio-3]
references:
  - title: Helium-3
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Helium-3
    license: CC-BY-SA-4.0
    note: Checked the 2.491 mK transition on the melting curve, the A and B phases and their gaps, the S = 1, L = 1 pairing, and the 1996 and 2003 Nobel prizes.
  - title: Supercooling of the A phase of 3He
    author: Y. Tian et al.
    url: https://arxiv.org/abs/2208.14981
    license: CC-BY-4.0
    note: Checked the polycritical point at 21.22 bar and 2.273 mK, the first-order A-B transition, and which phase is stable where.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Helium-3 and helium-4 have the same electrons and almost the same chemistry. Helium-4 becomes superfluid at $2.18\unit K$. Helium-3 needs temperatures about one to two thousand times lower, between $0.9$ and $2.5$ thousandths of a kelvin. The reason is one neutron. A helium-3 atom contains an odd number of spin-$\frac12$ particles (two protons, one neutron, two electrons) and is a fermion, so it cannot condense alone. It must first find a partner. David Lee, Douglas Osheroff and Robert Richardson discovered the superfluid in 1972. The pairs turned out to have an internal structure that the pairs of an ordinary superconductor lack, and the liquid to have more than one superfluid phase.

## The idea in words

Above the transition, liquid helium-3 resembles the electrons in a metal: a Fermi sphere of filled states. In [BCS theory](../superconductivity/bcs-theory.md) any attraction at the Fermi surface produces pairs. In a metal the lattice supplies the attraction, and the two electrons of a pair can be found at the same point. Helium atoms have no lattice around them, and at short distance they repel each other violently.

The liquid avoids the repulsion by pairing atoms that revolve around each other. With relative angular momentum $L=1$, a **p-wave** state, the probability of finding the two at the same point is zero. The attraction at larger distance comes partly from the ordinary force between atoms and partly from the liquid itself. An atom with spin up tends to align the spins of its neighbours, and another spin-up atom is attracted to this region.

A pair with $L=1$ points somewhere in space, and its spin does too. There are several ways of arranging these directions over the Fermi surface, and each is a possible phase.

![Left: phase diagram of helium-3 without magnetic field, from the fits of D. S. Greywall, Phys. Rev. B 33, 7520 (1986). The solid line is the superfluid transition, the dashed line the transition between the A and B phases. Right: weak-coupling gap for each direction at zero temperature; the B phase has the same gap everywhere, the A phase none along the axis l](../../../figures/condensed-matter-physics/superfluidity/helium-3-phases-and-gaps.svg)

## Precise statement

The state of two fermions changes sign when they are exchanged. Exchange multiplies the orbital part by $(-1)^L$. The spin part is antisymmetric for total spin $S=0$ and symmetric for $S=1$. So $L=1$ requires $S=1$, a **spin triplet** with three states:

$$
|\!\uparrow\uparrow\rangle,\qquad \tfrac1{\sqrt2}\left(|\!\uparrow\downarrow\rangle+|\!\downarrow\uparrow\rangle\right),\qquad |\!\downarrow\downarrow\rangle .
$$

For each direction $\hat k$ of the wave vector on the Fermi surface, the pair is described by a vector $\vec d(\hat k)$ with three components, in joules. Its length gives the strength of pairing. Its direction is the axis along which the pair has zero spin component. For the phases below, the energy of an excitation is

$$
E_{\vec k}=\sqrt{\xi_{\vec k}^2+|\vec d(\hat k)|^2} ,
$$

where $\xi_{\vec k}$ is the energy measured from the Fermi level. So $|\vec d(\hat k)|$ is the gap, and it may depend on direction.

- **B phase:** $\vec d=\Delta_\text B\,\hat k$, up to a fixed rotation. The gap is $\Delta_\text B$ in every direction. All three spin states occur equally.
- **A phase:** $\vec d=\Delta_\text A\,\vers d\,(\hat k_x+\mathrm i\hat k_y)$, with $\vers d$ a fixed direction. All pairs revolve the same way, about an axis $\vec l$, here $z$. The gap is $\Delta_\text A\sin\theta$, where $\theta$ is the angle from $\vec l$. It vanishes at two points, the **nodes**.

In zero field the B phase occupies most of the diagram. The A phase is stable in a corner above $21.22\unit{bar}$, between the transition line and the dashed line. The two lines meet at $2.273\unit{mK}$, and the change from A to B is first order.

## Which phase wins

**Gaps at zero temperature.** Write the gap as $\Delta_mf(\hat k)$, with $f=1$ for B and $f=\sin\theta$ for A. Suppose, as in BCS theory, a weak attraction that acts only on $L=1$ within an energy $\varepsilon_c$ of the Fermi surface. Let $V_1$ be its strength and $N_0$ the density of states for one spin direction. Each direction contributes to the gap equation in proportion to $f^2$:

$$
\frac1{N_0V_1}=\frac{\langle f^2\ln(2\varepsilon_c/\Delta_mf)\rangle}{\langle f^2\rangle}=\ln\frac{2\varepsilon_c}{\Delta_m}-\frac{\langle f^2\ln f\rangle}{\langle f^2\rangle} ,
$$

where $\langle\cdot\rangle$ is the average over directions. The left side is common to all states, and all have the same $T_c$. For $f=1$ this is the BCS equation, so $\Delta_\text B=1.764\,k_\text BT_c$. For $f=\sin\theta$ the last term is $\ln2-\frac56=-0.140$. Hence $\Delta_\text A=e^{0.140}\Delta_\text B=2.03\,k_\text BT_c$.

**Energies.** The BCS condensation energy, applied direction by direction, is $-\frac12N_0\langle|\vec d|^2\rangle$. For A, $\langle\sin^2\theta\rangle=\frac23$, and the ratio to B is

$$
\frac23\left(\frac{2.03}{1.764}\right)^2=0.88 .
$$

The B phase has the lower energy. An even gap makes better use of the Fermi surface.

**Near $T_c$.** The free energy per unit volume can be expanded for small gaps as $a\langle|\vec d|^2\rangle+\frac b2\langle|\vec d|^4\rangle$, with $a<0$ below $T_c$ and $b>0$. Minimizing with respect to the size of the gap gives $-a^2/(2b\kappa)$, with $\kappa=\langle f^4\rangle/\langle f^2\rangle^2$. This is $1$ for B and $\frac8{15}/\frac49=\frac65$ for A. Again B wins. The jump of the specific heat at $T_c$, relative to the normal value, is $1.43/\kappa$: $1.43$ for B and $1.19$ for A.

So weak-coupling theory predicts no A phase in zero field. That the A phase exists shows that something is missing. The attraction is produced by the spins of the liquid, and pairing changes how the spins respond. This feedback, the *strong-coupling* effect, favours the A phase, and it grows with pressure. The measured specific heats agree. At zero pressure the jump is $1.46$ into the B phase, close to weak coupling. At $34\unit{bar}$ Greywall's values are $2.12$ for A and $1.97$ for B. The larger jump means the lower free energy just below $T_c$.

## Worked example: numbers at zero pressure

The molar volume is $36.84\unit{cm^3}$, so $n=1.63\times10^{28}\unit{m^{-3}}$ and $k_F=(3\pi^2n)^{1/3}=7.85\unit{nm^{-1}}$. The specific heat corresponds to an effective mass of $2.80$ atomic masses, because each atom drags its neighbours. The Fermi velocity is $v_F=\hbar k_F/m^*=59\unit{m/s}$. The transition is at $T_c=0.929\unit{mK}$.

- **Degeneracy.** $\frac12\hbar k_Fv_F/k_\text B=1.8\unit K$ is the Fermi temperature. The ratio $T_c/T_F$ is $5\times10^{-4}$. The liquid is deep in the Fermi regime, and weak coupling is reasonable.
- **Gap.** $\Delta_\text B=1.764\,k_\text BT_c=0.14\unit{\mu eV}$.
- **Size of a pair.** $\hbar v_F/\pi\Delta_\text B=88\unit{nm}$, against a distance of $0.39\unit{nm}$ between atoms. The pairs overlap strongly. At the melting pressure, $34.3\unit{bar}$, where $T_c=2.49\unit{mK}$, the size falls to $18\unit{nm}$.
- **Critical velocity.** By the criterion on the page on [helium-4](superfluid-helium-4.md), excitations can appear in the B phase only when it flows past a wall faster than about $\Delta_\text B/\hbar k_F=27\unit{mm/s}$. In helium-4 the limit set by rotons is $58\unit{m/s}$.
- **Circulation.** The flowing unit is a pair, so the quantum of circulation in the B phase is $h/2m_3=6.6\times10^{-8}\unit{m^2/s}$, with $m_3$ the atomic mass.

## How the phases differ in experiments

**Low temperature.** In the B phase every excitation costs at least $\Delta_\text B$, and the specific heat falls almost as $e^{-\Delta_\text B/k_\text BT}$. In the A phase there are cheap excitations near the nodes. Their number per unit energy grows as $E^2$, which gives a specific heat proportional to $T^3$.

**Magnetism.** The nuclei carry magnetic moments. In the A phase, if $\vers d$ is perpendicular to the field, only $\uparrow\uparrow$ and $\downarrow\downarrow$ pairs occur along it, and the liquid is magnetized as easily as the normal one. In the B phase some pairs have zero spin component along any field and resist. A field therefore favours the A phase, and extends it to low pressure.

**Nuclear magnetic resonance.** The tiny magnetic interaction between two nuclei depends on how the spins of a pair are oriented relative to its orbit. All pairs are oriented alike, so the effect adds up and shifts the resonance frequency. Anthony Leggett's explanation of this shift was central to identifying the phases.

## Checks

**Dimensions.** $\hbar v_F/\Delta$ is $\mathrm{(J\,s)(m/s)/J}=\mathrm m$.

**Isotropic limit.** With $f=1$, the averages reduce to the BCS gap, energy and specific-heat jump.

**Consistency.** $T_c/T_F$ rises from $5\times10^{-4}$ to $2.3\times10^{-3}$ at melting pressure, in step with the growing departures from weak coupling.

## Common mistakes and limits

- **Imagining $\mathrm{He_2}$ molecules that condense.** Pairs are hundreds of atomic distances wide at low pressure, and they form at $T_c$ itself.
- **Assuming that a gap is needed for superfluidity.** The A phase has nodes and still carries a supercurrent.
- **Treating the A phase as an ordinary superfluid with an axis added.** Its phase and the direction of $\vec l$ are linked. If $\vec l$ varies in space, the flow need not be irrotational, and circulation is not simply quantized.
- **Thinking that the weak-coupling numbers are exact.** The specific-heat jump is right within a few per cent at zero pressure, but at $10\unit{bar}$ the measured value is already $1.70$ instead of $1.43$. The theory here takes $T_c$ from experiment and does not predict it.
- **Counting only two phases.** In a magnetic field a third, the $\text A_1$ phase, appears in a narrow range next to the normal liquid.

## Connections

The page extends [BCS theory](../superconductivity/bcs-theory.md) to pairs with angular momentum and spin. Phase, vortices and the two-fluid picture carry over from [superfluid helium-4](superfluid-helium-4.md), with the changes noted above. Gaps with nodes also occur in *high-temperature superconductors*, where the pairs have $L=2$. The A phase is a reference case for *topological superconductors*. *Superfluidity in atomic gases* offers fermion pairs whose size can be tuned from very large to molecular.
