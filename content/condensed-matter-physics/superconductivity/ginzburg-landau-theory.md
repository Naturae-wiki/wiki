---
id: condensed-matter-physics/superconductivity/ginzburg-landau-theory
title: Ginzburg-Landau theory
summary: Order-parameter theory of superconductivity giving the coherence length, penetration depth and spatial variation near the transition.
prerequisites:
  - condensed-matter-physics/superconductivity/london-theory
tags: [condensed-matter, superconductivity, order-parameter, coherence-length, phase-transitions]
aliases: [teoria di Ginzburg-Landau, equazioni di Ginzburg-Landau]
references:
  - title: Ginzburg–Landau theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ginzburg%E2%80%93Landau_theory
    license: CC-BY-SA-4.0
    note: Checked the 1950 paper, the complex order parameter, the meaning of the two lengths and of kappa, Gor'kov's derivation from BCS theory, and Abrikosov's 1957 work.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

[London theory](london-theory.md) assumes that the density of superconducting electrons is the same everywhere. It therefore cannot describe a boundary between a normal and a superconducting region, or say what happens when a strong field weakens superconductivity in one place more than in another. In 1950 Vitaly Ginzburg and Lev Landau proposed a theory in which this density becomes a quantity that varies in space and is determined by minimizing a free energy. It contains the London equation as a special case. It also shows why superconductors come in two types.

## The idea in words

The superconducting state is described by a complex function $\psi(\vec r)$, the **order parameter**. It is zero in the normal state. Its squared modulus measures how strongly superconducting the material is at the point $\vec r$, and its phase, when it varies in space, describes a current. It resembles the wave function of a single particle, but it represents a collective property of very many electrons.

Three tendencies compete. Below the critical temperature the material lowers its energy by making $\psi$ nonzero. Changing $\psi$ over a short distance costs energy. Expelling or bending a magnetic field also costs energy. From this competition two lengths emerge. The **coherence length** $\xi$ is the shortest distance over which $\psi$ can change without a large cost. The **penetration depth** $\lambda$ is the distance over which the field dies away. Their ratio decides the behaviour in a strong field.

![Order parameter, solid, and magnetic field, dashed, across a wall between a normal region at the critical field and a superconducting one, computed from the Ginzburg-Landau equations. Left: ratio of lengths 0.3; there is a zone where both are well below their full values, and the wall costs energy. Right: ratio 3; field and order parameter overlap, and the wall lowers the energy](../../../figures/condensed-matter-physics/superconductivity/normal-superconducting-wall.svg)

## Precise statement

Near the critical temperature $T_c$ the free energy per unit volume, in $\mathrm{J/m^3}$, is taken to be

$$
f=f_n+\alpha|\psi|^2+\frac\beta2|\psi|^4+\frac1{2m^*}\left|(-\mathrm i\hbar\nabla-q\vec A)\psi\right|^2+\frac{B^2}{2\mu_0}.
$$

The symbols are:

- $f_n$, the free energy density of the normal state in zero field;
- $\alpha=\alpha_0(T-T_c)$ with $\alpha_0>0$, negative below $T_c$, and $\beta>0$, taken as constant;
- $\vec A$, the vector potential, with $\vec B=\nabla\times\vec A$;
- $q$ and $m^*$, the charge and mass of the carriers. *BCS theory* shows that they are pairs of electrons, so $q=-2e$. The value of $m^*$ is a convention, because a change in it can be absorbed in the size of $\psi$. We take $m^*=2m_e$.

With this choice $|\psi|^2$ is a density of pairs, in $\mathrm{m^{-3}}$. The first terms are the expansion of *Landau theory* in a small order parameter. The gradient term has the form of the kinetic energy of a charged particle, which ensures that the choice of gauge for $\vec A$ has no physical effect.

The free energy $\int f\,\dd^3r$ is smallest when the two **Ginzburg-Landau equations** hold:

$$
\alpha\psi+\beta|\psi|^2\psi+\frac1{2m^*}(-\mathrm i\hbar\nabla-q\vec A)^2\psi=0,
$$

$$
\vec J=\frac1{\mu_0}\nabla\times\vec B=\frac{q}{m^*}|\psi|^2\left(\hbar\nabla\theta-q\vec A\right),
$$

where $\theta$ is the phase in $\psi=|\psi|e^{\mathrm i\theta}$ and $\vec J$ the supercurrent density.

## Derivation

**First equation.** Treat $\psi$ and $\psi^*$ as independent, as is usual in the [calculus of variations](../../analysis/variational-and-asymptotic-methods/calculus-of-variations.md), and change $\psi^*$ by $\delta\psi^*$. The first two terms change by $(\alpha\psi+\beta|\psi|^2\psi)\,\delta\psi^*$. Put $\vec\Pi=-\mathrm i\hbar\nabla-q\vec A$. The gradient term changes by $\frac1{2m^*}(\vec\Pi\,\delta\psi)^*\cdot\vec\Pi\psi$. Integrating by parts moves $\vec\Pi$ onto the other factor and leaves $\frac1{2m^*}\delta\psi^*\,\vec\Pi^2\psi$, plus a surface term. The surface term vanishes if the component of $\vec\Pi\psi$ normal to the surface is zero, the condition at a boundary with an insulator. Since $\delta\psi^*$ is arbitrary, its total coefficient must vanish.

**Second equation.** Change $\vec A$ by $\delta\vec A$. The field energy changes by $\frac1{\mu_0}\vec B\cdot\nabla\times\delta\vec A$, which after integration by parts is $\frac1{\mu_0}(\nabla\times\vec B)\cdot\delta\vec A$. In terms of modulus and phase, the gradient term is $\frac1{2m^*}\left[\hbar^2(\nabla|\psi|)^2+|\psi|^2(\hbar\nabla\theta-q\vec A)^2\right]$. It changes by $-\frac q{m^*}|\psi|^2(\hbar\nabla\theta-q\vec A)\cdot\delta\vec A$. Setting the sum to zero gives the second equation.

## Consequences

**Uniform state.** Without field or gradients the first equation is $\alpha+\beta|\psi|^2=0$, so below $T_c$

$$
|\psi|^2=\psi_0^2=\frac{|\alpha|}\beta,\qquad f_n-f=\frac{\alpha^2}{2\beta}=\frac{B_c^2}{2\mu_0}.
$$

The last equality is the condensation energy of the [phenomenology page](superconductivity-phenomenology.md), with $B_c$ the critical field. So $B_c$ goes to zero linearly at $T_c$.

**Penetration depth.** If $|\psi|=\psi_0$ everywhere, the curl of the second equation is $\nabla\times\vec J=-\frac{q^2\psi_0^2}{m^*}\vec B$, the second London equation. Hence

$$
\lambda=\sqrt{\frac{m^*}{\mu_0q^2\psi_0^2}} .
$$

With $q=-2e$ and $m^*=2m_e$ this agrees with London's formula for $n_s=2\psi_0^2$, two electrons per pair.

**Coherence length.** Without a field, let $\psi=\psi_0g(x)$ with $g$ real. Dividing the first equation by $|\alpha|\psi_0$,

$$
-\xi^2\frac{\dd^2g}{\dd x^2}-g+g^3=0,\qquad\xi=\sqrt{\frac{\hbar^2}{2m^*|\alpha|}} .
$$

If $\psi$ is forced to zero at $x=0$, the solution is $g=\tanh\!\big(x/\sqrt2\,\xi\big)$, as substitution confirms. The order parameter recovers over a distance of order $\xi$.

**The parameter $\kappa$.** Both $\lambda$ and $\xi$ grow as $(T_c-T)^{-1/2}$. Their ratio does not depend on temperature in this theory:

$$
\kappa=\frac\lambda\xi .
$$

Multiplying the expressions for $\lambda$, $\xi$ and $B_c$, all of $\alpha$ and $\beta$ cancels, and

$$
B_c=\frac{\hbar}{\sqrt2\,|q|\lambda\xi}=\frac{\Phi_0}{2\sqrt2\,\pi\lambda\xi},\qquad\Phi_0=\frac h{2e}=2.07\times10^{-15}\unit{Wb}.
$$

**Flux quantization.** Deep inside a thick ring $\vec J=0$, so $\hbar\nabla\theta=q\vec A$. Integrate around the hole. The left side gives $\hbar$ times a multiple of $2\pi$, because $\psi$ must return to the same value. The right side gives $q$ times the magnetic flux $\Phi$, by [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md). So $\Phi=N\Phi_0$ with $N$ an integer.

## Two types of superconductor

Start with the normal state in a strong uniform field $B$ and lower it. Superconductivity can appear when the first equation has a solution with very small $\psi$. The cubic term is then negligible:

$$
\frac1{2m^*}(-\mathrm i\hbar\nabla-q\vec A)^2\psi=|\alpha|\psi .
$$

This is the Schrödinger equation of a charged particle in a magnetic field. Take $\vec B$ along $z$, $\vec A=(0,Bx,0)$ and $\psi=g(x)e^{\mathrm iky}$. The equation becomes that of a harmonic oscillator of angular frequency $|q|B/m^*$, whose lowest energy is $\hbar|q|B/2m^*$. A solution first exists when this equals $|\alpha|$, that is at

$$
B_{c2}=\frac{2m^*|\alpha|}{\hbar|q|}=\frac{\Phi_0}{2\pi\xi^2}=\sqrt2\,\kappa\,B_c .
$$

If $\kappa<1/\sqrt2$, then $B_{c2}<B_c$. On lowering the field, full expulsion becomes favourable first, at $B_c$. This is **type I**. If $\kappa>1/\sqrt2$, superconductivity appears already at $B_{c2}>B_c$, in a state that the field still penetrates. This is **type II**.

The figure shows the same division through the energy of a wall. Letting the field enter to a depth $\lambda$ saves part of the cost of expulsion, while suppressing $\psi$ over a depth of about $\xi$ loses condensation energy. Write the net energy per unit area as $\delta\,B_c^2/2\mu_0$. Solving the equations numerically gives $\delta=+0.72\,\xi$ for $\kappa=0.3$, zero for $\kappa=1/\sqrt2$, and $\delta=-2.9\,\xi$ for $\kappa=3$. A type-II material gains by filling itself with walls. The field then enters as fine tubes, the *vortices* predicted by Alexei Abrikosov in 1957.

## Worked example

**Lead.** Use $\lambda=37\unit{nm}$ and $B_c=80\unit{mT}$. Solving the formula for $B_c$,

$$
\xi=\frac{\Phi_0}{2\sqrt2\,\pi\lambda B_c}=\frac{2.07\times10^{-15}}{8.886\times3.7\times10^{-8}\times0.080}\unit m=79\unit{nm}.
$$

So $\kappa=0.47$, below $0.707$: lead is type I. Numerically $\delta=0.83\lambda=31\unit{nm}$, and a wall costs $3.1\times10^{-8}\times2.5\times10^3=7.8\times10^{-5}\unit{J/m^2}$. These low-temperature inputs lie outside the strict range of the theory, so this is an estimate.

**A magnet alloy.** Suppose that $B_{c2}=11\unit T$ and $\lambda=240\unit{nm}$, illustrative values of the size found in niobium-titanium. Then $\xi=\sqrt{\Phi_0/2\pi B_{c2}}=5.5\unit{nm}$, $\kappa=44$ and $B_c=B_{c2}/(\sqrt2\,\kappa)=0.18\unit T$. The material remains superconducting in a field sixty times larger than $B_c$.

## Checks

**Dimensions.** $\alpha$ is in joules and $\hbar^2/m^*$ in $\mathrm{J\,m^2}$, so $\xi$ is a length. $\Phi_0/\xi^2$ is in $\mathrm{Wb/m^2}=\mathrm T$.

**Specific heat.** From $f_n-f=\alpha_0^2(T_c-T)^2/2\beta$, the jump of $c=-T\,\partial^2f/\partial T^2$ at $T_c$ is $T_c\alpha_0^2/\beta$. Since $\dd B_c/\dd T=-\alpha_0\sqrt{\mu_0/\beta}$, this equals $(T_c/\mu_0)(\dd B_c/\dd T)^2$, the Rutgers formula of the phenomenology page.

## Common mistakes and limits

- **Reading $\psi$ as the wave function of one electron or one pair.** Its equation is nonlinear, and its size is fixed by $|\alpha|/\beta$, not by normalization to one.
- **Using $e$ in place of $2e$.** The flux quantum would come out twice too large.
- **Confusing $\xi$ with the size of a pair.** The pair size hardly varies with temperature, while $\xi$ diverges at $T_c$.
- **Trusting it far from $T_c$.** The expansion assumes that $\psi$ is small and varies slowly. Lev Gor'kov derived the equations from BCS theory near $T_c$ in 1959. Far below $T_c$ they are only a qualitative guide.
- **Ignoring fluctuations.** Extremely close to $T_c$ minimizing $f$ is not enough. In conventional superconductors this region is too narrow to matter.

## Connections

The theory joins the electrodynamics of [London](london-theory.md) to the expansion used in *Landau theory*. *Vortices* and *Type-II superconductors* develop the case $\kappa>1/\sqrt2$, and the phase $\theta$ is the central quantity of the *Josephson effect*. *BCS theory* supplies the values of $\alpha$, $\beta$ and $q$.
