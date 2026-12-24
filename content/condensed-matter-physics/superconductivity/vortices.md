---
id: condensed-matter-physics/superconductivity/vortices
title: Vortices
summary: Quantized flux tubes carrying a magnetic flux quantum, with a normal core surrounded by circulating supercurrent.
prerequisites:
  - condensed-matter-physics/superconductivity/ginzburg-landau-theory
tags: [condensed-matter, superconductivity, vortices, flux-quantization, topological-defects]
aliases: [vortici di Abrikosov, vortici superconduttivi, flussoni]
references:
  - title: Abrikosov vortex
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Abrikosov_vortex
    license: CC-BY-SA-4.0
    note: "Checked the 1957 prediction, one flux quantum per vortex, the roles of the two lengths, the Bessel-function field and its finite value in the core."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When a magnetic field enters a type-II superconductor it does not spread evenly. It comes in as thin parallel tubes, all with the same amount of flux. Each tube is a **vortex**: a line along which superconductivity is destroyed, with a current circulating around it. Alexei Abrikosov found these objects in 1957 as solutions of the [Ginzburg-Landau equations](ginzburg-landau-theory.md). In 1967 Uwe Essmann and Hermann Träuble made them visible by letting fine magnetic particles settle on the surface of a superconductor, where they collected at the ends of the tubes.

## The idea in words

The superconducting state has a phase $\theta(\vec r)$. Follow it around a closed path. It must come back to the same value, but it may have made one full turn on the way, like the hand of a clock. Now shrink the path to a point. A phase that makes a full turn around an arbitrarily small circle has no definite value at the centre. The only way out is that the order parameter $\psi$ vanishes there. So a full turn of the phase requires a line on which the material is not superconducting. That line is the axis of the vortex.

The turn of the phase also drives a current around the axis, and the current creates a magnetic field along it. Far away the current is screened to zero, and there [flux quantization](ginzburg-landau-theory.md) fixes the total flux in the tube to be one quantum. The vortex has two sizes. The order parameter recovers over the coherence length $\xi$, which gives the radius of the **core**. Field and current extend to the penetration depth $\lambda$.

A vortex cannot fade away gradually, because the number of turns is an integer. As long as the material around it stays superconducting, it can disappear only by moving out through the surface or by meeting a vortex that turns the other way.

![Left: a vortex computed from the Ginzburg-Landau equations for a ratio of lengths equal to 5. The order parameter, solid, rises from zero over about two coherence lengths; the field, dashed, is largest on the axis; the current density, dotted, is zero on the axis and peaks at the edge of the core. Right: view along the field; the phase arrow makes one full turn around the core](../../../figures/condensed-matter-physics/superconductivity/isolated-vortex.svg)

## Precise statement

Consider a straight vortex along $z$ in a large superconductor with uniform order parameter $\psi_0$ far from the axis, and let $r$ be the distance from the axis, $\phi$ the angle around it. As in Ginzburg-Landau theory the carriers have charge $q=-2e$ and mass $m^*=2m_e$, and $\kappa=\lambda/\xi$. Then:

- $\psi=|\psi(r)|\,e^{-\mathrm i\phi}$ for a field along $+z$. The minus sign comes from the negative charge.
- The total flux is $\displaystyle\int\vec B\cdot\dd\vec S=\Phi_0=\frac{h}{2e}=2.07\times10^{-15}\unit{Wb}$.
- Outside the core, if $\kappa\gg1$, the field and the current density are

$$
B(r)=\frac{\Phi_0}{2\pi\lambda^2}K_0\!\left(\frac r\lambda\right),\qquad
J_\phi(r)=\frac{\Phi_0}{2\pi\mu_0\lambda^3}K_1\!\left(\frac r\lambda\right).
$$

- The energy per unit length, or **line energy**, in $\mathrm{J/m}$, is

$$
\varepsilon=\frac{\Phi_0^2}{4\pi\mu_0\lambda^2}\left(\ln\kappa+0.50\right).
$$

$K_0$ and $K_1$ are modified [Bessel functions](../../differential-equations/special-functions/bessel-functions.md). For small $u$ they behave as $K_0(u)\approx\ln(1/u)+0.116$ and $K_1(u)\approx1/u$. For large $u$ both fall as $\sqrt{\pi/2u}\,e^{-u}$.

## Derivation

**Flux.** The second Ginzburg-Landau equation, divided by $q^2|\psi|^2/m^*$, says that outside the core

$$
\mu_0\lambda^2\vec J+\vec A=\frac\hbar q\nabla\theta .
$$

Integrate around a circle of radius $r$. With $\theta=-\phi$ and $q=-2e$ the right side gives $2\pi\hbar/2e=\Phi_0$. The integral of $\vec A$ is the flux $\Phi(r)$ inside the circle, by [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md). So

$$
\Phi(r)+2\pi r\,\mu_0\lambda^2J_\phi(r)=\Phi_0 .
$$

Far away $J_\phi\to0$ and the whole flux is $\Phi_0$. The result does not depend on what happens in the core.

**Field.** Ampère's law gives $\mu_0J_\phi=-\dd B/\dd r$, and $\dd\Phi/\dd r=2\pi rB$. Differentiating the last equation and dividing by $2\pi r$,

$$
\frac1r\frac{\dd}{\dd r}\left(r\frac{\dd B}{\dd r}\right)=\frac B{\lambda^2} .
$$

This is the London equation in cylindrical symmetry. Its solution that vanishes at infinity is $B=C\,K_0(r/\lambda)$. To find $C$, take $r\ll\lambda$, still outside the core. There $\Phi(r)$ is negligible, so $J_\phi\approx\Phi_0/(2\pi\mu_0\lambda^2r)$. The solution gives $\mu_0J_\phi=(C/\lambda)K_1(r/\lambda)\approx C/r$. Hence $C=\Phi_0/2\pi\lambda^2$.

**Line energy.** The kinetic energy density of the current is $\frac12\mu_0\lambda^2J^2$. Using $\mu_0\vec J=\nabla\times\vec B$, the energy outside the core per unit length is

$$
\varepsilon_\text{out}=\frac1{2\mu_0}\int\left[B^2+\lambda^2|\nabla\times\vec B|^2\right]\dd^2r .
$$

The identity $|\nabla\times\vec B|^2=\vec B\cdot\nabla\times(\nabla\times\vec B)+\nabla\cdot[\vec B\times(\nabla\times\vec B)]$ helps. The first term cancels $B^2$, because the London equation is $\lambda^2\nabla\times(\nabla\times\vec B)=-\vec B$. The divergence becomes an integral over the circle $r=\xi$ around the core, equal to $2\pi\xi\,B(\xi)\,\mu_0J_\phi(\xi)$. With $J_\phi(\xi)\approx\Phi_0/(2\pi\mu_0\lambda^2\xi)$,

$$
\varepsilon_\text{out}=\frac{\Phi_0B(\xi)}{2\mu_0}\approx\frac{\Phi_0^2}{4\pi\mu_0\lambda^2}\left(\ln\kappa+0.12\right).
$$

This estimate cuts off the integral at $r=\xi$ and leaves out the core. Lost condensation energy in a cylinder of radius $\xi$ is $\pi\xi^2B_c^2/2\mu_0$. With $B_c=\Phi_0/(2\sqrt2\,\pi\lambda\xi)$ this adds $0.25$ to the bracket. The full numerical solution, which treats the core correctly, gives $0.50$ for large $\kappa$. The number matters little, since the logarithm dominates.

**Force between vortices.** For two parallel vortices at a distance $r_{12}$, large compared with $\xi$, the fields add. The energy then contains a cross term, which by the same steps is $\Phi_0B(r_{12})/\mu_0$ per unit length. Its derivative is a force per unit length

$$
F=-\frac{\Phi_0}{\mu_0}\frac{\dd B}{\dd r_{12}}=\Phi_0\,J_\phi(r_{12}).
$$

Vortices with parallel fields repel each other; those with opposite fields attract. (The derivation assumes $\kappa$ well above $1/\sqrt2$.) The formula also holds more generally: a supercurrent of density $\vec J$ from any source pushes a vortex sideways with a force $\vec J\times\Phi_0\vers{z}$ per unit length, $\vers{z}$ being the direction of the field in the vortex.

## Worked example

Take the magnet alloy of the [Ginzburg-Landau page](ginzburg-landau-theory.md), with $\lambda=240\unit{nm}$, $\xi=5.5\unit{nm}$ and $\kappa=44$.

- **Field.** The scale is $\Phi_0/2\pi\lambda^2=5.7\unit{mT}$. At $r=\xi$ the formula gives $5.7\times(\ln44+0.12)=22\unit{mT}$; the numerical solution has $20\unit{mT}$ on the axis. At $r=100\unit{nm}$ the field is $6.2\unit{mT}$.
- **Flux.** From $\Phi(r)=\Phi_0[1-(r/\lambda)K_1(r/\lambda)]$, only $40\%$ of the flux lies within $r=\lambda$, and $96\%$ within $1\unit{\mu m}$.
- **Line energy.** $\Phi_0^2/4\pi\mu_0\lambda^2=4.7\times10^{-12}\unit{J/m}$. Multiplied by $3.78+0.50$ this is $\varepsilon=2.0\times10^{-11}\unit{J/m}$, or $0.13\unit{eV}$ per nanometre. A vortex one micrometre long costs $2.0\times10^{-17}\unit J$. That is over $3\times10^5$ times $k_\text{B}T$ at $4.2\unit K$, so in such a sample vortices do not appear by thermal agitation. The applied field must supply the energy.
- **Force.** Two vortices $100\unit{nm}$ apart feel $J_\phi=3.9\times10^{10}\unit{A/m^2}$ and repel with $8.1\times10^{-5}\unit{N/m}$.

## Checks

**Dimensions.** $\Phi_0^2/\mu_0\lambda^2$ is in $\mathrm{(T\,m^2)^2/(T\,m\,A^{-1}\,m^2)=T\,m\,A=N}$, the same as $\mathrm{J/m}$. $J\Phi_0$ is in $\mathrm{(A/m^2)(T\,m^2)=A\,T=N/m}$.

**Two quanta in one tube.** If the phase turns $N$ times, $\Phi_0$ is replaced by $N\Phi_0$, and for large $\kappa$ the energy is about $N^2\varepsilon$. Separate vortices cost $N\varepsilon$. A multiple vortex therefore splits, in agreement with the repulsion.

**The boundary between the types.** For $\kappa=1/\sqrt2$ the numerical solution gives $\varepsilon=\Phi_0B_c/\mu_0$. This is what the field supplies per vortex exactly at $B_c$. Vortices and full expulsion then break down at the same field, as they should at the border with type I.

## Common mistakes and limits

- **Picturing an empty hole.** The core contains electrons like the rest of the metal, in a nearly normal state. Its edge is gradual: $|\psi|$ reaches half its full value at about $0.9\,\xi$ for $\kappa=5$ and $0.95\,\xi$ for $\kappa=44$.
- **Letting the current grow as $1/r$ to the axis.** Its density there is zero, because $|\psi|^2$ vanishes faster than the velocity grows.
- **Expecting one flux quantum in any geometry.** The argument needs a path on which $\vec J=0$. Near a surface, or in a sample no wider than $\lambda$, a vortex carries less than $\Phi_0$.
- **Using the $K_0$ formula in the core.** It diverges logarithmically at $r=0$, while the true field is finite.
- **Trusting the core far below $T_c$.** Ginzburg-Landau theory is reliable near $T_c$. At low temperature the core holds bound electron states that need a microscopic theory. The flux quantum and the field outside the core are not affected.

## Connections

The vortex combines the two lengths and the flux quantization of [Ginzburg-Landau theory](ginzburg-landau-theory.md) with the screening of [London theory](london-theory.md). Setting the line energy against the energy supplied by the field gives the lower critical field of *type-II superconductors*, where repulsion arranges many vortices in a lattice and the force $\vec J\times\Phi_0\vers{z}$ decides whether a wire can carry current without loss. *Superfluid helium-4* has vortices of the same origin. Its atoms are neutral, so no field screens the flow: the velocity falls as $1/r$ without limit, and the circulation, not the magnetic flux, is quantized.
