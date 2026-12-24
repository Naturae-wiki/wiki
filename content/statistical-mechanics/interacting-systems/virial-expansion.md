---
id: statistical-mechanics/interacting-systems/virial-expansion
title: Virial expansion
summary: Expansion of the equation of state of a gas in powers of density with coefficients from molecular interactions.
prerequisites:
- statistical-mechanics/canonical-and-grand-canonical-ensembles/classical-ideal-gas
tags: [statistical-mechanics, virial-expansion, real-gases, equation-of-state, intermolecular-forces]
aliases: [sviluppo del viriale, espansione del viriale]
references:
  - title: Virial coefficient
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Virial_coefficient
    license: CC-BY-SA-4.0
    note: Checked that the second coefficient depends only on the pair interaction, that the third also feels three-body forces, and the origin of the Mayer function.
  - title: Virial expansion
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Virial_expansion
    license: CC-BY-SA-4.0
    note: Checked the attribution of the virial equation of state to Kamerlingh Onnes and its date.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Real gases do not obey $pV=Nk_\text{B}T$ exactly, because their molecules repel each other at short distance and attract each other a little farther away. The virial expansion corrects the ideal gas law step by step, in powers of the density. Its value is that each correction can be calculated from the force between molecules. Measurements of pressure therefore become measurements of molecular forces.

## The idea in words

In a dilute gas a molecule spends most of its time far from all others. Occasionally two molecules come within reach of each other's forces. Encounters of three at once are much rarer, and encounters of four rarer still. So the gas can be described by a hierarchy: first independent molecules, then isolated pairs, then isolated triples.

The number of pairs that are close together grows as the square of the density, the number of close triples as its cube. The pressure is then a series: a term proportional to the density for free molecules, a term in the density squared for pairs, and so on. Repulsion in a pair raises the pressure, since each molecule takes away room from the other. Attraction lowers it, since molecules that linger near each other act partly as one particle. Which effect wins depends on temperature.

## Precise statement

Let $n=N/V$ be the number density in $\mathrm{m^{-3}}$, $T$ the absolute temperature and $\beta=1/k_\text{B}T$. The **virial expansion** of the pressure $p$ is

$$
\frac{p}{k_\text{B}T}=n+B_2(T)\,n^2+B_3(T)\,n^3+\dots
$$

The **virial coefficients** $B_2$ (in $\mathrm{m^3}$), $B_3$ (in $\mathrm{m^6}$) and so on depend on temperature but not on density. Kamerlingh Onnes proposed the series in 1901 as a way to represent measured data.

Assume classical, spherical molecules whose potential energy is a sum over pairs, $\sum_{i<j}u(r_{ij})$, where $u(r)$ is the energy of two molecules at distance $r$ and $u\to0$ faster than $1/r^3$ at large $r$. Define the dimensionless **Mayer function**

$$
f(r)=e^{-\beta u(r)}-1
$$

It vanishes wherever the molecules do not interact. The second virial coefficient is

$$
B_2(T)=-\frac12\int f(r)\,\dd^3r=-2\pi\int_0^\infty\left(e^{-\beta u(r)}-1\right)r^2\,\dd r
$$

Tables often use moles: the molar coefficient, written $B(T)$ on the page on the [virial equation of state](../../thermodynamics/thermodynamic-phase-transitions/virial-equation-of-state.md), is $N_\text{A}B_2$ in $\mathrm{m^3/mol}$, with $N_\text{A}$ the Avogadro constant.

## Derivation

It is convenient to let the particle number fluctuate, using the *grand canonical ensemble*. There the grand partition function is $\Xi=\sum_Ne^{\beta\mu N}Z_N$, with $\mu$ the chemical potential and $Z_N$ the canonical partition function of $N$ molecules, and the pressure is $pV=k_\text{B}T\ln\Xi$.

**Step 1: separate the momenta.** The momentum integrals are those of the [ideal gas](../canonical-and-grand-canonical-ensembles/classical-ideal-gas.md), so $Z_N=Q_N/(N!\,\lambda^{3N})$, where $\lambda$ is the thermal wavelength and

$$
Q_N=\int e^{-\beta\sum_{i<j}u(r_{ij})}\,\dd^3r_1\dots\dd^3r_N
$$

is the configuration integral. In terms of the **activity** $\zeta=e^{\beta\mu}/\lambda^3$, which has the units of a density,

$$
\Xi=1+\zeta Q_1+\tfrac12\zeta^2Q_2+\dots
$$

**Step 2: one and two molecules.** Clearly $Q_1=V$. For two molecules write $e^{-\beta u}=1+f$. The term $1$ gives $V^2$. In the term $f$, use the position of the first molecule and the relative position $\vec r$. Since $f$ has short range, the integral over $\vec r$ does not depend on where the first molecule is, except in a negligible layer at the walls. So

$$
Q_2=V^2+V\int f(r)\,\dd^3r
$$

**Step 3: the logarithm.** With $\ln(1+x)=x-\tfrac12x^2+\dots$, to second order in $\zeta$

$$
\ln\Xi=\zeta V+\tfrac12\zeta^2\left(Q_2-V^2\right)+\dots=V\left(\zeta+b_2\zeta^2+\dots\right),\qquad b_2=\frac12\int f(r)\,\dd^3r
$$

The terms in $V^2$ have cancelled. This is essential, because the pressure of a large system cannot depend on its volume at fixed $\zeta$ and $T$. We have $\beta p=\zeta+b_2\zeta^2+\dots$.

**Step 4: from activity to density.** The mean number of molecules is $\langle N\rangle=\zeta\,\partial\ln\Xi/\partial\zeta$, so $n=\zeta+2b_2\zeta^2+\dots$. Inverting to second order, $\zeta=n-2b_2n^2+\dots$. Substituting,

$$
\beta p=n-2b_2n^2+b_2n^2+\dots=n-b_2n^2+\dots
$$

Therefore $B_2=-b_2$, which is the stated result. Only pairs enter $B_2$, whatever the total number of molecules. The same method at the next order gives $B_3$ from triples; the *cluster expansion* organises all orders.

**Other quantities.** Adding $Nk_\text{B}T\,nB_2$ to the ideal free energy reproduces the pressure through $p=-(\partial F/\partial V)_{T,N}$. With $U=-T^2\,\partial(F/T)/\partial T$, the energy of a monatomic gas becomes $U=\tfrac32Nk_\text{B}T-Nk_\text{B}T^2n\,\dd B_2/\dd T$ to this order. It now depends on volume, unlike that of an ideal gas.

## Repulsion against attraction

For **hard spheres** of diameter $\sigma$, $u=\infty$ for $r<\sigma$ and $u=0$ beyond. Then $f=-1$ inside and $0$ outside, and

$$
B_2=\frac{2\pi}{3}\sigma^3\equiv b
$$

at every temperature. This is four times the volume $\pi\sigma^3/6$ of a sphere: each pair excludes a sphere of radius $\sigma$, and the exclusion is shared by two molecules.

Now add a weak attraction $u(r)<0$ for $r>\sigma$. If $\beta|u|\ll1$, then $f\simeq-\beta u$ there and

$$
B_2\simeq b-\frac{a}{k_\text{B}T},\qquad a=-2\pi\int_\sigma^\infty u(r)\,r^2\,\dd r>0
$$

This is the coefficient found by expanding the [van der Waals equation](../../thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation.md). Its two constants acquire a microscopic meaning, but only as an approximation for weak attraction. $B_2$ is negative at low temperature, positive at high temperature, and vanishes at the **Boyle temperature** $T_\text{B}$, where pairs give no net correction.

## Worked example: argon

A common model for noble gases is the Lennard-Jones potential $u(r)=4\varepsilon\left[(\sigma/r)^{12}-(\sigma/r)^6\right]$, with depth $\varepsilon$ and $u(\sigma)=0$. Frequently used parameters for argon are $\varepsilon/k_\text{B}=119.8\unit K$ and $\sigma=0.3405\unit{nm}$. The figure shows $f$ and the resulting $B_2$, integrated numerically.

![Left: the Mayer function of argon in the Lennard-Jones model at 120 K (dashed) and 300 K (solid, shaded area); it equals −1 in the repulsive core and is positive in the attractive tail, which grows on cooling. Right: the second virial coefficient against temperature, negative below the Boyle temperature of 409 K and positive above; at 300 K it is −15.5 cubic centimetres per mole](../../../figures/statistical-mechanics/interacting-systems/mayer-function-and-b2.svg)

- **Scale:** $\tfrac{2\pi}{3}N_\text{A}\sigma^3=49.8\unit{cm^3/mol}$.
- **At $300\unit K$:** the region $r<\sigma$ contributes $+42.9$ and the region $r>\sigma$ contributes $-58.4$, so $N_\text{A}B_2=-15.5\unit{cm^3/mol}$, or $B_2=-2.57\times10^{-29}\unit{m^3}$ per molecule. The core counts for less than $49.8$ because fast molecules penetrate it slightly.
- **At $p=10^5\unit{Pa}$:** $n\simeq p/k_\text{B}T=2.41\times10^{25}\unit{m^{-3}}$, and $B_2n=-6.2\times10^{-4}$. The ideal law is wrong by only $0.06\%$.
- **At $p=10^7\unit{Pa}$:** the next coefficient matters. For the same model a numerical integration gives $N_\text{A}^2B_3=944\unit{cm^6/mol^2}$. Solving the series for $n$ gives $n=2.54\times10^{27}\unit{m^{-3}}$. The two corrections are $B_2n=-0.065$ and $B_3n^2=+0.017$, so $p/(nk_\text{B}T)=0.952$. Stopping at $B_2$ and solving again for $n$ would give $0.934$.

The model's Boyle temperature is $3.418\,\varepsilon/k_\text{B}=409\unit K$. The parameters were chosen to fit argon data, so agreement with experiment tests the shape of $u(r)$, not its scale.

## Checks

**Dimensions.** $f$ is a pure number, so $\int f\,\dd^3r$ is a volume, and $B_2n$ is dimensionless.

**No interaction.** If $u=0$, then $f=0$, $B_2=0$, and the ideal gas law returns.

**High temperature.** For hard spheres $B_2$ is constant. For the Lennard-Jones potential it reaches a maximum of $0.53$ times $\tfrac{2\pi}3\sigma^3$ near $k_\text{B}T=25\varepsilon$ and then slowly decreases, because the core is not perfectly hard.

**Long-range forces.** If $u\propto-1/r^s$ at large distance, the integrand behaves as $r^{2-s}$, and the integral converges only for $s>3$. For the $1/r^6$ attraction between neutral atoms it does. For Coulomb forces it does not: a plasma has no expansion in integer powers of density.

## Common mistakes

- **Keeping $B_2$ at liquid densities.** The series is useful only while $B_2n$, $B_3n^2$, … decrease. No finite number of terms describes condensation.
- **Reading $B_2<0$ as an attractive force at all distances.** It is a balance of the whole integral.
- **Expanding $e^{-\beta u}$ in the core.** There $\beta u$ is huge or infinite. The Mayer function stays between $-1$ and a moderate value, which is why it is used.
- **Mixing conventions.** Some tables expand in powers of $p$ instead of $n$. The coefficients differ: the first one is $B_2/k_\text{B}T$, and the next involves $B_3-B_2^2$.
- **Forgetting the assumptions.** Forces that act only among three molecules at once change $B_3$, though not $B_2$. For light gases at low temperature, when $\lambda$ is comparable with $\sigma$, $B_2$ needs quantum mechanics.

## Connections

The page adds interactions to the [classical ideal gas](../canonical-and-grand-canonical-ensembles/classical-ideal-gas.md) and explains the empirical [virial equation of state](../../thermodynamics/thermodynamic-phase-transitions/virial-equation-of-state.md). The systematic treatment of higher coefficients is the *cluster expansion*. At liquid densities, where the series fails, the natural description is the *pair correlation function*.
