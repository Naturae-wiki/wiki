---
id: condensed-matter-physics/superconductivity/type-ii-superconductors
title: Type-II superconductors
summary: Superconductors with two critical fields and a mixed state of vortex lattice, enabling high-field applications.
prerequisites:
  - condensed-matter-physics/superconductivity/vortices
tags: [condensed-matter, superconductivity, critical-field, vortex-lattice, flux-pinning]
aliases: [superconduttori di tipo II, superconduttori del secondo tipo]
references:
  - title: Type-II superconductor
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Type-II_superconductor
    license: CC-BY-SA-4.0
    note: "Checked the two critical fields, the mixed state and its vortex lattice, flux pinning, and the use of niobium-titanium wire in MRI and accelerator magnets."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A lead wire stops being superconducting in a field of $0.08\unit T$. No useful magnet can be wound from it. Alloys such as niobium-titanium remain superconducting in fields a hundred times stronger, and they carry the current of the magnets in hospital scanners and particle accelerators. They do not resist the field better. They let it in, in the form of [vortices](vortices.md), and so avoid paying for its expulsion. This page explains when that happens, how the vortices arrange themselves, and what must be done to make such a material carry a current without loss.

## The idea in words

Expelling a magnetic field costs energy, and the cost grows with the square of the field. A type-I superconductor pays it in full until, at the critical field $B_c$, it exceeds the energy gained by being superconducting. Then superconductivity disappears at once.

A type-II superconductor has a third possibility. A vortex destroys superconductivity only in a core of radius about $\xi$, the coherence length, but it lets the field into a much wider region of radius about $\lambda$, the penetration depth. If $\lambda$ is large enough compared with $\xi$, the exchange is worthwhile well below $B_c$. Vortices begin to enter at a **lower critical field** $B_{c1}$. As the field rises they crowd together. When their cores overlap, at the **upper critical field** $B_{c2}$, nothing superconducting is left in the bulk. Between the two fields the material is in the **mixed state**.

![Left: magnetization against applied field from the Ginzburg-Landau equations. Type I, dashed, expels the field completely up to Bc; type II with a ratio of lengths of 2, solid, does so up to Bc1 and then admits vortices until Bc2; the two shaded areas are equal. Right: the three critical fields against temperature, with an assumed parabolic dependence; the mixed state lies between Bc1, dotted, and Bc2, solid](../../../figures/condensed-matter-physics/superconductivity/mixed-state-magnetization.svg)

## Precise statement

Let $B_0$ be the applied field, in tesla, parallel to a long sample, and $B$ the mean field inside. The magnetization is $M=(B-B_0)/\mu_0$, in $\mathrm{A/m}$. As in [Ginzburg-Landau theory](ginzburg-landau-theory.md), $\kappa=\lambda/\xi$ and $\Phi_0=h/2e$ is the flux quantum. A superconductor is of **type II** if $\kappa>1/\sqrt2$. For $\kappa\gg1$ its critical fields are

$$
B_{c1}=\frac{\Phi_0}{4\pi\lambda^2}\left(\ln\kappa+0.50\right),\qquad
B_{c2}=\frac{\Phi_0}{2\pi\xi^2}=\sqrt2\,\kappa\,B_c .
$$

The formula for $B_{c2}$ holds for every $\kappa$. There are three regimes:

- $B_0<B_{c1}$: the **Meissner state**, with $B=0$ beyond a surface layer.
- $B_{c1}<B_0<B_{c2}$: the mixed state, with $0<B<B_0$. The number of vortices per unit area is $n_v=B/\Phi_0$.
- $B_0>B_{c2}$: the normal state, apart from a thin layer that can survive at some surfaces.

The field $B_c$ still has a meaning in a type-II material. It measures the condensation energy $B_c^2/2\mu_0$ per unit volume, but nothing happens at it.

## Where the results come from

**Lower critical field.** At fixed applied field and temperature the state chosen is the one with the lowest $f-BB_0/\mu_0$, where $f$ is the free energy per unit volume; the second term accounts for the work of the magnet. Let there be $n_v$ vortices per unit area, so few that they do not interact. Each has a line energy $\varepsilon$, so $f$ increases by $n_v\varepsilon$, while $B=n_v\Phi_0$. The total change is

$$
n_v\left(\varepsilon-\frac{\Phi_0B_0}{\mu_0}\right).
$$

It becomes negative when $B_0$ exceeds $B_{c1}=\mu_0\varepsilon/\Phi_0$. Inserting $\varepsilon=(\Phi_0^2/4\pi\mu_0\lambda^2)(\ln\kappa+0.50)$ from the [vortices](vortices.md) page gives the result above. Above $B_{c1}$ vortices enter until their mutual repulsion balances the gain.

**Upper critical field.** This was obtained on the Ginzburg-Landau page as the highest field at which a very small order parameter can grow. Its form has a direct reading. At $B_{c2}$ each flux quantum occupies an area $\Phi_0/B_{c2}=2\pi\xi^2$, which is about the size of a core.

**The lattice.** Parallel vortices repel, so they settle at equal distances, in a triangular lattice. If $a$ is the distance between neighbours, each vortex occupies an area $\frac{\sqrt3}2a^2$. Setting this equal to $\Phi_0/B$,

$$
a=\sqrt{\frac{2\Phi_0}{\sqrt3\,B}}=1.075\sqrt{\frac{\Phi_0}B} .
$$

A square lattice has nearly the same energy. In an isotropic material the triangular one is slightly lower, but the crystal structure can reverse the order.

**Area under the magnetization curve.** Let $g$ be the minimum of $f-BB_0/\mu_0$. Its derivative with respect to $B_0$ is $-B/\mu_0=-M-B_0/\mu_0$. In the normal state $M=0$. So the difference $g_n-g$ between normal and superconducting states changes at the rate $M$. It equals $B_c^2/2\mu_0$ at zero field and vanishes at $B_{c2}$, hence

$$
-\int_0^{B_{c2}}M\,\dd B_0=\frac{B_c^2}{2\mu_0} .
$$

Two materials with the same condensation energy have equal areas in the figure. Type II stretches the area to a high field by lowering its height.

## Carrying a current

A current of density $\vec J$ pushes each vortex sideways, with a force $J\Phi_0$ per unit length. If the vortices move with velocity $\vec v$, the moving flux produces an electric field $\vec E=\vec B\times\vec v$. This field is parallel to the current, so energy is dissipated. In a perfectly uniform material any current would set the lattice in motion, and the resistance would not be zero. A simple model by John Bardeen and Michael Stephen (1965) gives the resistivity of this **flux flow** as roughly

$$
\rho_\text{ff}\approx\rho_n\frac{B}{B_{c2}},
$$

where $\rho_n$ is the resistivity in the normal state: the current behaves as if it crossed the normal cores.

The remedy is to hold the vortices in place. A core that lies on a spot where superconductivity is already weak, such as a small non-superconducting particle or a grain boundary, saves condensation energy, and force is needed to pull it away. This is **flux pinning**. The **critical current density** $J_c$ is the value at which the push equals the greatest pinning force per unit volume: $J_cB=F_p$. The critical fields are properties of the ideal material. $J_c$ depends on defects, and wire makers introduce them on purpose.

## Worked example

Use the magnet alloy of the previous pages: $\lambda=240\unit{nm}$, $\xi=5.5\unit{nm}$, $\kappa=44$, $B_c=0.18\unit T$, $B_{c2}=11\unit T$.

- **Lower critical field.** $\Phi_0/4\pi\lambda^2=2.9\unit{mT}$, so $B_{c1}=2.9\times(3.78+0.50)=12\unit{mT}$. Full expulsion ends at a field nine hundred times smaller than $B_{c2}$.
- **Lattice.** At $B=5\unit T$, $n_v=5/(2.07\times10^{-15})=2.4\times10^{15}\unit{m^{-2}}$ and $a=22\unit{nm}$. This is far less than $\lambda$, so the fields of many vortices overlap and $B$ is almost uniform.
- **Pinning.** Suppose the wire must carry $J=3\times10^9\unit{A/m^2}$ at $5\unit T$. Each vortex feels $J\Phi_0=6.2\times10^{-6}\unit{N/m}$, and defects must supply $F_p=JB=1.5\times10^{10}\unit{N/m^3}$.
- **Without pinning.** Take $\rho_n=6\times10^{-7}\unit{\Omega\,m}$, a value assumed for a concentrated alloy. Then $\rho_\text{ff}=2.7\times10^{-7}\unit{\Omega\,m}$, some sixteen times the resistivity of copper at room temperature. The heat released would be $\rho_\text{ff}J^2=2.5\times10^{12}\unit{W/m^3}$, or $2.5\unit{kW}$ in every cubic millimetre.

In a field above $B_{c1}$, an unpinned type-II superconductor is therefore useless as a wire, however high its $B_{c2}$.

## Checks

**Dimensions.** $\Phi_0/\lambda^2$ is in $\mathrm{Wb/m^2}=\mathrm T$. $JB$ is in $\mathrm{(A/m^2)(N/(A\,m))=N/m^3}$.

**Limit $\kappa\to1/\sqrt2$.** With the line energy computed exactly instead of from the large-$\kappa$ formula, $B_{c1}/B_c$ is $0.43$ for $\kappa=3$, $0.55$ for $\kappa=2$, $0.82$ for $\kappa=1$ and $1.00$ for $\kappa=1/\sqrt2$. There $B_{c1}=B_c=B_{c2}$, and the mixed state shrinks to nothing.

**Area.** The curve in the figure was computed from the Ginzburg-Landau equations in a circular cell around each vortex. The area under it is $0.500\,B_c^2/\mu_0$, as required.

## Common mistakes and limits

- **Saying that type II has no Meissner effect.** Below $B_{c1}$ it expels the field like type I. In practice $B_{c1}$ is small and pinned vortices stay behind, so expulsion is often incomplete.
- **Equating a high $B_{c2}$ with a high current.** $B_{c2}$ and $J_c$ are different properties. $J_c$ falls to zero at or below $B_{c2}$.
- **Ignoring the shape of the sample.** For a flat plate perpendicular to the field, the field at the edges exceeds $B_0$, and vortices enter well below $B_{c1}$.
- **Expecting a reversible curve.** The figure describes a sample without pinning. With pinning, vortices enter and leave with difficulty, and the magnetization shows hysteresis.
- **Extending the formula for $B_{c2}$ without limit.** A field also acts on the spins of the paired electrons. In materials with very small $\xi$ this can destroy superconductivity below the $B_{c2}$ computed here.

## Connections

The page combines the line energy of [vortices](vortices.md) with the two lengths of [Ginzburg-Landau theory](ginzburg-landau-theory.md), and completes the type-I picture of the [phenomenology page](superconductivity-phenomenology.md). *High-temperature superconductors* are extreme cases of type II. There $\xi$ is so short and the temperature so high that thermal motion can melt the vortex lattice.
