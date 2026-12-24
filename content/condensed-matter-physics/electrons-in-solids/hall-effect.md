---
id: condensed-matter-physics/electrons-in-solids/hall-effect
title: Hall effect
summary: Transverse voltage in a conductor carrying current in a magnetic field, used to measure carrier sign and density.
prerequisites:
  - condensed-matter-physics/electrons-in-solids/semiclassical-electron-dynamics
tags: [condensed-matter, hall-effect, charge-carriers, holes, magnetotransport]
aliases: [effetto Hall, coefficiente di Hall]
references:
  - title: Hall effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hall_effect
    license: CC-BY-SA-4.0
    note: Checked the 1879 discovery, the definition of the Hall coefficient, the opposite polarity for holes, the anomalous effect in ferromagnets and the use in sensors.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The conductivity of a material tells us the product of how many charges move and how easily they move. It cannot separate the two, and it says nothing about the sign of the charges. Placing the conductor in a magnetic field gives the missing information. A voltage appears across the current, small but easy to measure, and its size and sign reveal the density and the charge of the carriers. Edwin Hall found it in 1879, eighteen years before the electron was discovered.

## The idea in words

Let a current flow along a bar, with a magnetic field perpendicular to it. The magnetic force pushes the moving charges sideways. They cannot leave the bar, so they collect on one edge and leave a deficit on the other. The edges become charged, and an electric field grows across the bar. It stops growing when it balances the magnetic force on average. From then on the current flows straight, and there is a steady voltage between the edges.

The direction of the push is the same for both signs of charge. For a given current, negative carriers move the opposite way to positive ones, and the two changes of sign cancel in the force $q\vec v\times\vec B$. Both kinds go to the *same* edge, and charge it with *opposite* signs. This is why the Hall voltage distinguishes them, while the resistance does not.

![Left: bars with the same current and field. Electrons and holes are pushed to the same edge, so the Hall field has opposite directions. Right: Hall coefficient, in units of 1/ne, for electrons of density n with half as many holes, twice as mobile, against magnetic field. It is positive in weak fields, dotted level, and tends to a negative value in strong ones, dashed level](../../../figures/condensed-matter-physics/electrons-in-solids/hall-geometry-and-two-carriers.svg)

## Precise statement

Let the current density $j_x$ (in $\mathrm{A/m^2}$) flow along $x$ and the field $B$ point along $z$. In the steady state, with no current along $y$, a transverse electric field $\mathcal E_y$ is present. The **Hall coefficient** is

$$
R_\text H=\frac{\mathcal E_y}{j_xB} ,
$$

in $\mathrm{m^3/C}$. For one kind of carrier, electrons of density $n$ or holes of density $p$, with a single collision time,

$$
R_\text H=-\frac1{ne}\quad\text{(electrons)},\qquad R_\text H=+\frac1{pe}\quad\text{(holes)} .
$$

For a bar of thickness $d$ measured along $\vec B$ and width $w$, carrying a total current $I=j_xwd$, the **Hall voltage** $V_\text H=\mathcal E_yw$ is

$$
V_\text H=\frac{R_\text HIB}d .
$$

The width cancels. Thin samples give large voltages.

## Derivation for one kind of carrier

The [semiclassical equations](semiclassical-electron-dynamics.md) give, for an electron near a band minimum with [effective mass](effective-mass.md) $m^*$, an acceleration $-e(\vec{\mathcal E}+\vec v\times\vec B)/m^*$. Collisions remove the average velocity in a time $\tau$, at the rate $-\vec v/\tau$. In the steady state the two balance:

$$
\vec v=-\mu_e\left(\vec{\mathcal E}+\vec v\times\vec B\right),\qquad \mu_e=\frac{e\tau}{m^*} .
$$

Here $\vec v$ is the mean velocity, and $\mu_e$ is the **mobility**, the drift speed per unit field, in $\mathrm{m^2/(V\,s)}$. With $\vec B$ along $z$, $\vec v\times\vec B=(v_yB,-v_xB,0)$. The $y$ component is

$$
v_y=-\mu_e(\mathcal E_y-v_xB) .
$$

No transverse current means $v_y=0$, so $\mathcal E_y=v_xB$. The current density is $j_x=-nev_x$. Hence $\mathcal E_y=-j_xB/(ne)$, the stated result. The mass and the collision time have disappeared. The $x$ component with $v_y=0$ gives $j_x=ne\mu_e\mathcal E_x$, so in this simple model the field does not change the resistance.

For holes, replace $-e$ by $+e$ and $\mu_e$ by $\mu_h$. The sign of $R_\text H$ changes.

A conductivity $\sigma=ne\mu_e$ measured on the same sample gives the mobility, $\mu_e=|R_\text H|\sigma$. The angle between the total electric field and the current satisfies $\tan\theta_\text H=\mu_eB=\omega_c\tau$, with $\omega_c=eB/m^*$ the cyclotron frequency.

## Two kinds of carrier

Many metals and semiconductors contain electrons and holes together. The *total* transverse current must vanish, not that of each kind. Consider a weak field, $\mu B\ll1$ for both. To first order in $B$ we may use $v_x=-\mu_e\mathcal E_x$ for electrons and $v_x=\mu_h\mathcal E_x$ for holes in the $y$ equation:

$$
v_y^{(e)}=-\mu_e\mathcal E_y-\mu_e^2B\,\mathcal E_x,\qquad v_y^{(h)}=\mu_h\mathcal E_y-\mu_h^2B\,\mathcal E_x .
$$

Setting $j_y=e(pv_y^{(h)}-nv_y^{(e)})=0$ gives $\mathcal E_y$, and $j_x=e(p\mu_h+n\mu_e)\mathcal E_x$. Their ratio is

$$
R_\text H=\frac{p\mu_h^2-n\mu_e^2}{e\,(p\mu_h+n\mu_e)^2}\qquad(\mu B\ll1) .
$$

The mobility enters squared: a fast minority can decide the sign. In a strong field, $\mu B\gg1$, collisions matter little. In the $y$ equation the bracket $\mathcal E_y-v_xB$ must then nearly vanish, for both kinds. All carriers drift with $v_x=\mathcal E_y/B$, so $j_x=e(p-n)\mathcal E_y/B$ and

$$
R_\text H=\frac1{e(p-n)}\qquad(\mu B\gg1,\;p\ne n) .
$$

The mobilities have dropped out, and only the net count remains. This second result is more general than the model. It holds for bands of any shape if all the orbits in $\vec k$-space are closed, because a drifting closed orbit averages $\hbar\,\dd\vec k/\dd t$ to zero.

## Worked examples

**A copper strip.** Take $d=0.1\unit{mm}$, $I=1\unit A$, $B=1\unit T$. The measured coefficient is $-5.4\times10^{-11}\unit{m^3/C}$, so $|V_\text H|=0.54\unit{\mu V}$. With conductivity $6.0\times10^7\unit{S/m}$ the mobility is $0.0032\unit{m^2/(V\,s)}$, and $\mu_eB=0.003$. This is the weak-field regime.

**A semiconductor.** A crystal with $10^{22}$ holes per cubic metre has $R_\text H=+6.2\times10^{-4}\unit{m^3/C}$, ten million times larger than copper. With the same thickness, only $1\unit{mA}$ and $0.5\unit T$, the voltage is $3.1\unit{mV}$. This is why sensors of magnetic field based on the Hall effect use semiconductors.

**Counting electrons in metals.** The table compares quoted values with $-1/ne$ for $n$ equal to the density of valence electrons. The aluminium value was measured near $4\unit K$ in a strong field, the others by the conventional method.

| metal | valence electrons per atom | $-1/ne$ ($10^{-11}\unit{m^3/C}$) | measured |
|---|---|---|---|
| copper | $1$ | $-7.4$ | $-5.4$ |
| silver | $1$ | $-10.6$ | $-9.0$ |
| aluminium | $3$ | $-3.5$ | $+10.2$ |
| beryllium | $2$ | $-2.5$ | $+24$ |

For copper and silver the simple formula is right within about $30\%$. For aluminium it fails completely, sign included. Bands explain why. Aluminium has one atom per primitive cell and three valence electrons. Two fill the first band. The third is shared between the second and the third band: if the second has $p$ holes per atom and the third $n$ electrons, then $(2-p)+n=1$, so $p-n=1$. The strong-field formula with one net hole per atom gives $+10.4\times10^{-11}\unit{m^3/C}$, within $2\%$ of the measured value. In a weak field, at room temperature, the coefficient of aluminium is instead negative.

Beryllium has an even number of electrons per cell, hence equal numbers of electrons and holes. No density can be read from its coefficient.

## Checks

**Dimensions.** $\mathcal E_y/(j_xB)$ has units $\mathrm{(V/m)/(A\,m^{-2}\,T)}$. Since $1\unit T=1\unit{V\,s/m^2}$, this is $\mathrm{m^3/(A\,s)}=\mathrm{m^3/C}$.

**One carrier.** Setting $p=0$ in either two-carrier formula gives $-1/ne$.

**A pure semiconductor.** With $n=p=n_i$ the weak-field coefficient is $(\mu_h-\mu_e)/[en_i(\mu_h+\mu_e)]$. Electrons are usually the more mobile, so it is negative although the two densities are equal.

## Common mistakes and limits

- **Predicting the sign from the charge alone.** First find the direction of the velocity for the given current. The force then follows from $q\vec v\times\vec B$.
- **Reading $1/|R_\text H|e$ as the carrier density without checking.** It is exact for one simple band, and in strong fields it gives $|p-n|$ if the orbits are closed. In weak fields the shape of the Fermi surface and the variation of $\tau$ over it also enter, as copper shows.
- **Mixing up thickness and width.** $d$ in $V_\text H$ is measured along the field.
- **Ignoring misaligned contacts.** If the two voltage contacts do not face each other exactly, part of the ordinary voltage drop is added. Reversing $B$ and taking half the difference removes it, because the Hall voltage changes sign and this part does not.
- **Applying the formula to ferromagnets.** They have an additional *anomalous* contribution, related to their magnetization and often much larger.

## Connections

The effect is the first application of [semiclassical dynamics](semiclassical-electron-dynamics.md) with collisions, and the positive sign in some metals is direct evidence for [holes](metals-insulators-and-semiconductors.md). It is the standard way to find the result of *doping*. In a thin layer at low temperature and high field, the ratio $V_\text H/I$ takes values fixed by $h/e^2$: the *integer quantum Hall effect*. When $\omega_c\tau\gg1$ and the metal is cold, the magnetization oscillates with the field, as described in the *de Haas-van Alphen effect*.
