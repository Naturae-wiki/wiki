---
id: stellar-astronomy/young-stars/t-tauri-stars
title: T Tauri stars
summary: Young low-mass stars that have nearly reached their final mass but still contract and accrete from a disc. How a stellar magnetic field truncates the disc and channels gas onto hot spots, what that does to their spectra and brightness, and how they are recognised.
prerequisites: [stellar-astronomy/young-stars/pre-main-sequence-evolution]
tags: [astrophysics, stars, star-formation, young-stars, accretion]
aliases: [stelle T Tauri, stelle di pre-sequenza principale]
references:
  - title: "Star Formation, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59923/index.cnxml
    license: CC-BY-4.0
    note: Checked the definition of the T Tauri stage, that only stars up to about a solar mass pass through it, the disc and polar jets, and winds of a few hundred km/s.
  - title: "Evidence That Planets Form around Other Stars, Astronomy 2e"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59920/index.cnxml
    license: CC-BY-4.0
    note: Checked disc sizes of 10 to 1000 au, disc masses of 1 to 10 per cent of a solar mass, infrared excess from dust, and ages near a million years in Taurus and Orion.
  - title: "The Accretion Process on Protostars"
    author: Fiorellino, Somigliana
    url: https://arxiv.org/abs/2605.13189
    license: CC-BY-4.0
    note: Checked disc truncation by kilogauss stellar fields with flow along field lines, the boundary-layer alternative for weak fields, corotation at a few stellar radii, and Class II and III.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A T Tauri star is a young star of about a solar mass or less caught between birth and adulthood. It has already gathered almost all of its mass and blown away the dusty envelope that hid it as a protostar, so it can be seen in visible light. But it is still contracting down its [pre-main-sequence track](pre-main-sequence-evolution.md), still surrounded by a disc of gas and dust, and in many cases still swallowing gas from that disc. That last process sets the character of the class. The star's magnetic field holds the inner disc at arm's length, and gas reaches the surface by sliding down field lines and crashing onto it at high latitude. The crash produces hot spots, excess ultraviolet light, strong emission lines and irregular changes in brightness, and the star's spin is held in check by the same field. The class is named after the star T Tauri in Taurus, one of the brightest and best studied of the group.

## Where T Tauri stars fit

OpenStax *Astronomy 2e* gives the T Tauri label to a young star once almost all the available material has been accreted and the star has nearly its final mass, and notes that only stars up to about the mass of the Sun pass through this stage; more massive stars reach the main sequence too quickly. In the classification by spectral energy distribution described on [protostars](protostars.md), most T Tauri stars belong to Class II, with a strong infrared excess from a disc, and Class III, where the disc has largely gone. Observers make the same distinction from the spectrum: a *classical* T Tauri star shows strong emission lines and signs of ongoing accretion, while a *weak-lined* T Tauri star has little or none and is usually disc-poor.

The discs are substantial. OpenStax reports that discs around very young stars range from $10$ to $1000$ au across and contain typically $1$ to $10$ per cent of a solar mass, more than all the planets of the Solar System combined. Heated by the star, their dust radiates in the infrared, which is how they are detected when they cannot be imaged.

## The magnetic truncation radius

Far from the star, gas in the disc moves on nearly Keplerian orbits and drifts slowly inwards. Near the star, its dipole magnetic field $B(r) = B_\ast(R_\ast/r)^3$ grows steeply, and so does the magnetic pressure $B^2/2\mu_0$. The disc is truncated where that pressure matches the pressure of the infalling gas. A standard estimate takes the gas to fall freely and spherically at rate $\dot M$, so that $\dot M = 4\pi r^2\rho v$ with $v = \sqrt{2GM_\ast/r}$. The ram pressure is then

$$
\rho v^2 = \frac{\dot M v}{4\pi r^2} = \frac{\dot M\sqrt{2GM_\ast}}{4\pi}\,r^{-5/2}.
$$

Setting it equal to the magnetic pressure,

$$
\frac{B_\ast^2R_\ast^6}{2\mu_0 r^6} = \frac{\dot M\sqrt{2GM_\ast}}{4\pi}\,r^{-5/2}
\quad\Rightarrow\quad
r_T = \left(\frac{2\pi B_\ast^2R_\ast^6}{\mu_0\dot M\sqrt{2GM_\ast}}\right)^{2/7}.
$$

Dimensionally, $B^2/\mu_0$ is a pressure ($\mathrm{N\,m^{-2}}$), and $\dot M\sqrt{GM}$ has units of $\mathrm{kg\,s^{-1}\,m^{3/2}\,s^{-1}}$, which is $\mathrm{N\,m^{-1/2}}$; their ratio times $R^6$ is $\mathrm{m^{7/2}}$, and the power $2/7$ leaves a length. A disc is flatter than a sphere, so real models multiply $r_T$ by a factor somewhat below one, but the steep dependence on $B_\ast$ and the weak dependence on $\dot M$ survive.

Inside $r_T$ the gas is ionized enough to be tied to the field. It rises out of the disc plane, follows the closed field lines and lands near the magnetic poles in narrow accretion columns.

![Side view of a T Tauri star and its disc. The disc stops at the truncation radius, about six stellar radii in the worked example; gas from its inner edge follows the dipole field line drawn in red up and over to two hot spots at high latitude on the star, while other closed field lines are drawn in grey.](../../../figures/stellar-astronomy/young-stars/magnetospheric-accretion.svg)

## A worked example

Take illustrative values for a classical T Tauri star: $M_\ast = 0.5\,M_\odot$, $R_\ast = 2\,R_\odot$ (large, because the star is still contracting), a dipole field of $0.1\unit{T}$ ($1$ kilogauss) at the surface, an accretion rate of $10^{-8}\,M_\odot$ per year, and a rotation period of $7$ days. These numbers are chosen to be typical, not taken from one star.

```python
import math
G, mu0, Msun, Rsun, yr = 6.674e-11, 4e-7 * math.pi, 1.989e30, 6.957e8, 3.156e7
M, R, B, Mdot, P = 0.5 * Msun, 2 * Rsun, 0.1, 1e-8 * Msun / yr, 7 * 86400
rT = (2 * math.pi * B**2 * R**6 / (mu0 * Mdot * math.sqrt(2 * G * M)))**(2 / 7)
rco = (G * M * P**2 / (4 * math.pi**2))**(1 / 3)
v = math.sqrt(2 * G * M / R * (1 - R / rT))
L = G * M * Mdot / R * (1 - R / rT)
print(f"r_T = {rT/R:.1f} R*, r_co = {rco/R:.1f} R*, v = {v/1e3:.0f} km/s, L_acc = {L/3.828e26:.3f} Lsun")
```

```output
r_T = 5.9 R*, r_co = 6.1 R*, v = 281 km/s, L_acc = 0.065 Lsun
```

The first number is the truncation radius, about six stellar radii. The second is the corotation radius $r_\text{co} = (GM_\ast P^2/4\pi^2)^{1/3}$, where a Keplerian orbit has the same period as the star's spin. The third is the speed of gas falling from $r_T$ to the surface, from energy conservation, $v^2 = 2GM_\ast(1/R_\ast - 1/r_T)$. The last is the accretion luminosity, $L_\text{acc} = GM_\ast\dot M(1/R_\ast - 1/r_T)$, the kinetic energy delivered per second. Almost all of it is released in a shock at the base of the column, over a small fraction of the surface, so the spots are much hotter than the photosphere and radiate strongly in the ultraviolet and blue.

## Spin regulation: a check on the picture

The two radii in the example are nearly equal, and this is not a coincidence of the chosen numbers. If $r_T$ lay well inside $r_\text{co}$, gas at the inner edge would orbit faster than the star and would spin it up as it accreted. If $r_T$ lay well outside $r_\text{co}$, the field would try to fling the gas outwards and the star would be braked. The equilibrium sits near $r_T\approx r_\text{co}$, so the star's period is tied to its field and accretion rate rather than growing ever shorter as it contracts and accretes angular momentum. This disc locking is one explanation offered for why many young stars rotate well below break-up speed. A limiting case shows the role of the field: as $B_\ast\to0$, $r_T\to R_\ast$, the disc reaches the surface through a thin boundary layer, and the free-fall factor $1 - R_\ast/r_T$ drops to zero, so half of the energy would instead be radiated in the disc and half in that layer.

## What is observed

The accretion should leave signatures that follow from the numbers above. Gas moving at a few hundred kilometres per second along the columns is hot and dense enough to emit, and its spread of speeds broadens the emission lines to widths of that order; where the column lies between the observer and a hot spot, gas falling towards the star can absorb on the red side of a line. The shocks add a hot continuum that partly fills in the photosphere's absorption lines and adds blue and ultraviolet light, and measuring that excess is a natural route to $L_\text{acc}$ and hence, through the formula of the example, to $\dot M$. OpenStax describes the outflows that accompany accretion: winds of protons and electrons at a few hundred kilometres per second, channelled by the disc towards the poles, and in some stars collimated jets.

The same processes make T Tauri stars variable in brightness on several timescales. Hot spots carried round by rotation give periodic changes at the spin period; cool magnetic spots do the same in weak-lined stars; and changes in the accretion rate or in dust passing across the line of sight give irregular dips and bursts.

## Common misconceptions

T Tauri stars are not protostars in the strict sense: the infalling envelope has gone, and accretion from the disc adds only a small fraction of the final mass. Nor need they shine mainly by accretion: in the example the accretion luminosity is under a tenth of a solar luminosity, while a contracting star of that size can be brighter, so the accretion light is often an addition rather than the main output. Their emission lines do not mean the stars are hot; the photospheres of these low-mass stars are cool, and the lines come from the accretion flow and the shocks. Finally, not every young low-mass star with emission lines is accreting: magnetic activity alone gives weaker emission, which is why the classical and weak-lined classes are separated by line strength and width.

## Place in the wiki

T Tauri stars occupy the later part of [pre-main-sequence evolution](pre-main-sequence-evolution.md) and the Class II and III stages on [protostars](protostars.md). Their accretion is a magnetized case of the general theory on [accretion](../../astrophysics/compact-objects/accretion.md), the same physics that, at far higher field strengths, channels gas onto magnetic white dwarfs and neutron stars. Their lighter relatives that never ignite hydrogen are [brown dwarfs](brown-dwarfs.md). Their outflows are the subject of *Protostellar jets and Herbig-Haro objects*, and their discs are where *planet formation* takes place.
