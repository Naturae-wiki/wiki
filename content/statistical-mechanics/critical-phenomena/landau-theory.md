---
id: statistical-mechanics/critical-phenomena/landau-theory
title: Landau theory
summary: A phenomenological theory of phase transitions based on expanding the free energy in an order parameter.
prerequisites: [statistical-mechanics/critical-phenomena/mean-field-theory]
tags: [statistical-mechanics, landau-theory, order-parameter, phase-transitions, symmetry-breaking]
aliases: [teoria di Landau, teoria di Landau delle transizioni di fase]
references:
  - title: Landau theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Landau_theory
    license: CC-BY-SA-4.0
    note: Checked the 1937 origin, the even expansion, the finite heat capacity jump, first-order transitions with a sixth-order term, and validity above four dimensions.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A magnet losing its magnetization, an alloy losing the regular arrangement of its atoms and a crystal losing a small distortion have little in common microscopically. Yet each passes from a more symmetric state to a less symmetric one on cooling. Landau theory, proposed by Lev Landau in 1937, describes such transitions using only their symmetry and a smooth free energy, without a microscopic model.

## The idea in words

Choose a quantity that is zero in the symmetric phase and nonzero in the ordered phase. It is called the **order parameter**. For a magnet it is the magnetization. Imagine holding this quantity at a chosen value and asking for the free energy. The result is a landscape, and equilibrium lies at its lowest point.

At high temperature the landscape is a single valley centred at zero. As the temperature falls, the bottom of the valley becomes flatter, and then a hill rises in the middle with a new valley on each side. The system must settle in one of them. The landscape remains symmetric, but the state chosen by the system does not. This is **spontaneous symmetry breaking**.

Near the transition the order parameter is small, so only the first few terms of the landscape matter. Symmetry says which terms are allowed.

## Precise statement

Let $m$ be the order parameter, taken dimensionless, and $f(m,T)$ the free energy per spin (or other unit), in joules, when the order parameter is held at $m$. Three assumptions are made:

1. The equilibrium value of $m$ minimizes $f$.
2. Near the transition $f$ can be expanded in powers of $m$, with coefficients that are smooth functions of $T$.
3. $f$ has the symmetry of the system. If $m$ and $-m$ are equivalent, only even powers appear.

With a field $h$ in joules coupled to the order parameter, the simplest form is

$$
f(m,T) = f_0(T) + \frac a2(T-T_\text{c})\,m^2 + \frac b4m^4 - hm
$$

Here $a>0$ has units of $\mathrm{J/K}$ and $b>0$ units of $\mathrm J$. The coefficient of $m^2$ must change sign at $T_\text{c}$, and a linear term is the simplest smooth way to do so. The condition $b>0$ keeps $f$ bounded from below.

## Link with mean-field theory

For the Ising model these coefficients can be computed. The [mean-field](mean-field-theory.md) free energy per spin is

$$
f = -\tfrac12zJm^2-hm+k_\text{B}T\left[\tfrac{1+m}2\ln\tfrac{1+m}2+\tfrac{1-m}2\ln\tfrac{1-m}2\right]
$$

where $z$ is the number of neighbours and $J$ the coupling. Expanding the bracket in powers of $m$ gives $-\ln2+\tfrac12m^2+\tfrac1{12}m^4+\dots$ With $k_\text{B}T_\text{c}=zJ$, the free energy has the Landau form with

$$
a = k_\text{B},\qquad b = \tfrac13k_\text{B}T_\text{c}
$$

where $T$ has been replaced by $T_\text{c}$ in the quartic term. Landau's step was to notice that the form itself does not depend on this model.

## Continuous transition: the consequences

**Order parameter.** At $h=0$, $\partial f/\partial m = m\,[a(T-T_\text{c})+bm^2] = 0$. Above $T_\text{c}$ the only real solution is $m=0$. Below $T_\text{c}$ there are also

$$
m_0 = \pm\sqrt{\frac{a(T_\text{c}-T)}{b}}
$$

The second derivative $a(T-T_\text{c})+3bm^2$ equals $a(T-T_\text{c})<0$ at $m=0$ and $2a(T_\text{c}-T)>0$ at $m_0$, so the nonzero solutions are the minima. The order parameter grows continuously from zero.

**Susceptibility.** With a field, $a(T-T_\text{c})m+bm^3=h$. Differentiating, $\chi = \partial m/\partial h = 1/[a(T-T_\text{c})+3bm^2]$. As $h\to0$,

$$
\chi = \frac{1}{a(T-T_\text{c})}\ (T>T_\text{c}),\qquad \chi = \frac{1}{2a(T_\text{c}-T)}\ (T<T_\text{c})
$$

**Critical isotherm.** Exactly at $T_\text{c}$ the linear term is absent and $m = (h/b)^{1/3}$. The response is not proportional to the field, however small.

**Heat capacity.** Inserting $m_0$ gives $f = f_0-a^2(T_\text{c}-T)^2/(4b)$ below $T_\text{c}$, and $f=f_0$ above. The entropy $-\partial f/\partial T$ is continuous, so there is no latent heat. The heat capacity $c=-T\,\partial^2f/\partial T^2$ is larger just below $T_\text{c}$ by the finite amount

$$
\Delta c = \frac{a^2T_\text{c}}{2b}
$$

In the [Ehrenfest classification](../../thermodynamics/thermodynamic-phase-transitions/ehrenfest-classification.md) this is a second-order transition.

![Left: free energy difference f(m) − f(0) for a continuous transition; above Tc (dotted) and at Tc (dashed) the only minimum is at m = 0, below Tc (solid) there are two minima at opposite values. Right: a first-order transition; at coexistence (dashed) the minima at zero and at m = ±0.87 are equally deep, and below it (solid) the outer ones win](../../../figures/statistical-mechanics/critical-phenomena/landau-free-energy.svg)

## First-order transitions

If $b<0$, the quartic term no longer keeps $f$ bounded and a sixth-order term is needed:

$$
f-f_0 = \frac A2m^2-\frac{|b|}4m^4+\frac c6m^6,\qquad A = a(T-T_0),\quad c>0
$$

Here $T_0$ is the temperature at which the quadratic coefficient vanishes. Two phases coexist when a minimum at $m_*\neq0$ has the same free energy as $m=0$, that is when both $f-f_0=0$ and $\partial f/\partial m=0$ at $m_*$. Dividing by $m^2$ and $m$,

$$
\frac A2-\frac{|b|}4m_*^2+\frac c6m_*^4=0,\qquad A-|b|m_*^2+cm_*^4=0
$$

Subtracting half the second equation from the first gives $\frac{|b|}4m_*^2 = \frac c3m_*^4$, so

$$
m_*^2=\frac{3|b|}{4c},\qquad A_*=\frac{3b^2}{16c}
$$

Since $A_*>0$, the transition happens at $T_*=T_0+A_*/a$, before the symmetric state becomes unstable. The order parameter jumps from $0$ to $|m_*|$. The entropy per unit jumps by $\tfrac12am_*^2$, so the latent heat is $\tfrac12aT_*m_*^2$. The other phase survives as a local minimum on either side of $T_*$, which explains supercooling and superheating. A cubic term, allowed when $m$ and $-m$ are not equivalent, also makes the transition first order.

## Worked example

**Barrier in an Ising-like magnet.** Take $T_\text{c}=500\unit K$ with $a=k_\text{B}$ and $b=k_\text{B}T_\text{c}/3$, at $T=490\unit K$. Then $m_0=\sqrt{3\times10/500}=0.245$. The hill at $m=0$ is higher than the valleys by $a^2(T_\text{c}-T)^2/(4b) = k_\text{B}\times0.15\unit K = 2.1\times10^{-24}\unit J$ per spin, far below $k_\text{B}T$. A uniform region must contain about $490/0.15\approx3300$ spins before the barrier equals $k_\text{B}T$. Smaller regions are easily flipped by thermal fluctuations. The heat capacity jump is $\Delta c=\tfrac32k_\text{B}$ per spin, as on the mean-field page.

**A first-order case.** Let $a=k_\text{B}$, $|b|/k_\text{B}=200\unit K$, $c/k_\text{B}=300\unit K$ and $T_0=300\unit K$. Then $A_*/a = 3\times200^2/(16\times300)=25\unit K$, so $T_*=325\unit K$. The jump is $m_*=\sqrt{0.5}=0.71$ and the latent heat is $\tfrac12\times325\unit K\times0.5\,k_\text{B}=k_\text{B}\times81\unit K$, that is $7.0\unit{meV}$ per unit. The ordered minimum exists up to $A=b^2/(4c)$, here $333\unit K$. Between $300$ and $333\unit K$ either phase can persist for some time.

## Checks and limits

**Dimensions.** In $a^2T_\text{c}/b$ the units are $(\mathrm{J/K})^2\,\mathrm K/\mathrm J=\mathrm{J/K}$, a heat capacity.

**Joining the two cases.** As $|b|\to0$ the jump, the latent heat and $T_*-T_0$ all vanish, so the first-order line ends in a continuous transition, at a **tricritical point**.

**When the theory fails.** Let $m$ vary in space and add a cost $\tfrac g2|\nabla m|^2$ per spin, with $g>0$ in $\mathrm{J\,m^2}$. Comparing it with the quadratic term gives a length, the **correlation length** $\xi=\sqrt{g/[a(T-T_\text{c})]}$ above $T_\text{c}$ and $\sqrt{g/[2a(T_\text{c}-T)]}$ below. In $d$ dimensions, with $\ell$ the lattice spacing, a region of size $\xi$ contains $(\xi/\ell)^d$ spins, and its average order parameter has a variance of about $k_\text{B}T\chi\,(\ell/\xi)^d$. Landau theory neglects this in comparison with $m_0^2$. With $\varepsilon=1-T/T_\text{c}$, we have $\chi\propto\varepsilon^{-1}$, $\xi\propto\varepsilon^{-1/2}$ and $m_0^2\propto\varepsilon$, so

$$
\frac{\text{variance}}{m_0^2}\propto\varepsilon^{(d-4)/2}
$$

This is the **Ginzburg criterion**. For $d>4$ the ratio vanishes at $T_\text{c}$ and the theory describes the critical behaviour correctly. For $d<4$ it grows without limit, so the theory fails close enough to $T_\text{c}$. How close depends on the range of the interaction. In conventional superconductors, where $\xi$ is large, the failing region is extremely narrow. In a magnet with nearest-neighbour coupling it is wide.

## Common mistakes

- **Reading $f(m)$ as the equilibrium free energy.** Only its minimum is. Other values refer to constrained states.
- **Letting $b$ carry the transition.** The sign change is in the quadratic coefficient. The exact temperature dependence of $b$ does not matter near a continuous transition.
- **Including odd powers by habit, or excluding them by habit.** Symmetry decides.
- **Using the expansion far from $T_\text{c}$.** With mean-field coefficients $m_0=\sqrt{3\varepsilon}$ exceeds $1$ for $\varepsilon>1/3$, which is impossible for spins.
- **Believing the exponents.** Because $f$ is assumed smooth, the theory always gives $m_0\propto\varepsilon^{1/2}$ when $b>0$. Measured magnets and fluids in three dimensions follow a different power.

## Connections

Landau theory distils [mean-field theory](mean-field-theory.md), and its two valleys are a thermodynamic version of the [pitchfork bifurcation](../../mechanics/nonlinear-dynamics-and-chaos/bifurcations.md). The powers derived here are collected on the *critical exponents* page. Keeping the gradient term and summing over all shapes of $m$, instead of taking the minimum, is the starting point of the *renormalization group*. With a complex order parameter coupled to a magnetic field the theory becomes the *Ginzburg-Landau theory* of superconductors.
