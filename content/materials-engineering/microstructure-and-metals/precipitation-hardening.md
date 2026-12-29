---
id: materials-engineering/microstructure-and-metals/precipitation-hardening
title: "Aluminium alloys and precipitation hardening"
summary: "Solution treatment, quenching and ageing, and why an aluminium alloy reaches a peak strength and then softens."
prerequisites: [materials-engineering/microstructure-and-metals/phase-transformation-kinetics, materials-engineering/microstructure-and-metals/strengthening-of-metals]
tags: [aluminium, precipitation-hardening, ageing, dislocations, heat-treatment]
aliases: ["indurimento per precipitazione", "invecchiamento delle leghe di alluminio", "bonifica delle leghe di alluminio"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Precipitation hardening"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Precipitation_hardening
    license: CC-BY-SA-4.0
    note: "Checked: cutting at small radius, bowing at large radius with strength as 1/radius, peak where the two are equal, typical critical radius 5 to 30 nm, overageing, 2000, 6000 and 7000 series."
---

Pure aluminium is light but soft. Dissolve a few percent of copper in it while it is hot, cool it quickly, and then warm it gently for some hours: it becomes several times stronger, although its composition has not changed. Leave it warm for too long and it softens again. The reason is the size of the particles that form inside the crystals. The copper atoms gather into tiny particles that obstruct [dislocations](../../continuum-mechanics/stress-and-constitutive-laws/dislocations.md). At first the particles are too weak to hold a dislocation. Later they are strong but too far apart. In between there is a best size, and the art of the heat treatment is to stop there.

## The three steps

The method needs an alloying element whose solubility in the solid **falls strongly on cooling**. In aluminium with $4\%$ copper by mass, all the copper can dissolve at about $540\unit{°C}$, but at $190\unit{°C}$ only about $0.2\%$ can.

1. **Solution treatment.** The alloy is held hot, in the single-phase region, until the alloying atoms are spread evenly through the crystals. It must stay below the temperature at which any part of it melts.
2. **Quenching.** Fast cooling, often in water, leaves no time for [diffusion](solid-state-diffusion.md). The result is a **supersaturated solid solution**. The quench also traps many vacancies, which later speed up the movement of copper.
3. **Ageing.** At room temperature (*natural ageing*) or somewhat above it (*artificial ageing*) the excess atoms move short distances and form many small particles.

The stable particle in this alloy is $\mathrm{Al_2Cu}$, called $\theta$. It has a different crystal structure from aluminium, so its interface costs much energy and it nucleates with difficulty. As explained in [phase transformation kinetics](phase-transformation-kinetics.md), a smaller interface energy gives a much smaller barrier. The alloy therefore first forms less stable particles that fit the surrounding lattice better:

$$
\text{solid solution} \rightarrow \text{GP zones} \rightarrow \theta'' \rightarrow \theta' \rightarrow \theta .
$$

The Guinier-Preston (GP) zones are copper-rich discs about one or two atomic layers thick. They are **coherent**: the lattice planes run through them without interruption. The coherence is lost step by step along the sequence.

**How much second phase?** Copper makes up $54.1\%$ of the mass of $\mathrm{Al_2Cu}$. A mass balance on the copper gives the equilibrium mass fraction of $\theta$ at $190\unit{°C}$: $(4 - 0.2)/(54.1 - 0.2) = 0.0705$. With densities of $4350$ and $2700\unit{kg/m^3}$ this is a volume fraction $f \approx 0.045$.

## Cutting and bypassing

Treat the particles as spheres of radius $r$ (in $\mathrm{m}$) filling a volume fraction $f$. A slip plane meets about

$$
n = \frac{f}{\pi r^2}
$$

particles per unit area, because their sections of area about $\pi r^2$ cover the fraction $f$ of it. From the page on [strengthening](strengthening-of-metals.md) we take two results. A dislocation with Burgers vector $b$ has a line tension $T_\ell \approx Gb^2/2$, with $G$ the shear modulus. Under a shear stress $\tau$ it bends to a radius $R = T_\ell/(\tau b)$.

**Small particles are cut.** Shearing a particle creates new interface or disorder inside it. Let this cost an effective energy $\gamma$ per unit area, in $\mathrm{J/m^2}$. When the line advances by $\dd x$ through a particle of width about $2r$, it creates an area $2r\,\dd x$, so the particle resists with a force $F = 2r\gamma$.

How many particles does the line touch? Let their spacing along it be $\lambda$. When the line escapes from one of them, two shallow arcs of chord $\lambda$ become one of chord $2\lambda$. An arc of chord $c$ and large radius $R$ encloses with its chord the area $c^3/(12R)$. The area swept is therefore

$$
\frac{(2\lambda)^3 - 2\lambda^3}{12R} = \frac{\lambda^3}{2R} .
$$

In steady motion the line meets one new particle for each one it leaves, so this area is $1/n$, and $\lambda^3 = 2R/n = 2T_\ell/(\tau b n)$. At the moment of escape the stress on a length $\lambda$ balances the particle: $\tau b\lambda = F$. Cube this and insert $\lambda^3$:

$$
(\tau b)^2\,\frac{2T_\ell}{n} = F^3
\quad\Rightarrow\quad
\tau_\text{cut} = \frac1b\sqrt{\frac{F^3 n}{2T_\ell}} = \frac{2\gamma^{3/2}}{b}\sqrt{\frac{f\,r}{\pi T_\ell}} .
$$

At fixed $f$ the cutting stress **grows** as $\sqrt r$.

**Large particles are bypassed.** The line can pull on a particle with at most $2T_\ell$, one line tension on each side. If the particle resists more than this, the line bows round it and leaves a loop. The spacing is then about $L = 1/\sqrt n = r\sqrt{\pi/f}$, and

$$
\tau_\text{by} \approx \frac{Gb}{L} = \frac{Gb}{r}\sqrt{\frac f\pi} ,
$$

which **falls** as $1/r$.

**The peak.** The change takes place when $F = 2T_\ell$, that is $2r\gamma = 2T_\ell$. The critical radius and the greatest stress are

$$
r^* = \frac{T_\ell}{\gamma}, \qquad \tau^* = \frac{2\gamma}{b}\sqrt{\frac f\pi} .
$$

Putting $r^*$ into either formula gives the same $\tau^*$, so the two curves meet there.

![Left: added shear stress against particle radius for the model aluminium alloy of the worked example. The easier process, drawn solid, decides. Right: the same model against ageing time, assuming that the cube of the radius grows in proportion to time, with the peak set at 10 h at 190 °C. At 150 °C the peak comes 28 times later. In this model it has the same height, because the volume fraction is kept equal.](../../../figures/materials-engineering/microstructure-and-metals/ageing-peak-cutting-and-bypassing.svg)

## Why the alloy softens: coarsening

When most of the copper has left the solution, $f$ hardly changes, but the particles still do. Small particles have more interface per unit volume, so the matrix beside them holds slightly more copper in equilibrium. Copper diffuses from small to large particles, and the small ones vanish. For growth controlled by diffusion the mean radius follows

$$
r^3 = r_0^3 + Kt ,
$$

where $r_0$ is the radius at the start and $K$, in $\mathrm{m^3/s}$, is proportional to the diffusion coefficient. If $r_0$ is negligible, the radius doubles when the time is multiplied by eight. This is **overageing**: past the peak, the strength falls as $t^{-1/3}$.

Since $K$ contains an [Arrhenius factor](../../physical-chemistry/chemical-kinetics/arrhenius-equation.md), temperature shifts the whole curve in time. With an activation energy of $135\unit{kJ/mol}$, a typical value for copper in aluminium, going from $190$ to $150\unit{°C}$ slows the process by a factor

$$
\exp\left[\frac{135\,000}{8.314}\left(\frac1{423} - \frac1{463}\right)\right] \approx 28 .
$$

In real alloys the lower temperature often also gives a higher peak, since more particles nucleate and slightly more copper leaves the solution.

## Worked example

Take $G = 26\unit{GPa}$, $b = 0.286\unit{nm}$, $f = 0.045$ and an illustrative $\gamma = 0.10\unit{J/m^2}$.

- Line tension: $T_\ell = \tfrac12(26\times10^9)(0.286\times10^{-9})^2 = 1.06\times10^{-9}\unit{N}$.
- Critical radius: $r^* = 1.06\times10^{-9}/0.10 = 10.6\unit{nm}$, with a spacing $L = 89\unit{nm}$.
- Peak shear stress: $\tau^* = (2\cdot0.10/0.286\times10^{-9})\sqrt{0.045/\pi} = 84\unit{MPa}$. With the orientation factor $M = 3$ this adds about $251\unit{MPa}$ to the tensile yield strength.
- Underaged, $r = 5\unit{nm}$: $\tau_\text{cut} = 84\sqrt{5/10.6} = 57\unit{MPa}$.
- Overaged, $r = 30\unit{nm}$: $\tau_\text{by} = 84\cdot10.6/30 = 30\unit{MPa}$, a little over a third of the peak.

At the peak there are $n_V = f/(\tfrac43\pi r^{*3}) \approx 9\times10^{21}$ particles per cubic metre, or about nine thousand in each cubic micrometre.

*Dimensions.* $\gamma/b$ is $\mathrm{(J/m^2)/m = N/m^2}$, a stress, and $T_\ell/\gamma$ is $\mathrm{N/(N/m) = m}$.

*Limits.* For $f \to 0$ both stresses vanish. A larger $\gamma$ moves the peak to smaller particles and makes it higher.

## Common mistakes and limits

- **"The quench hardens the alloy."** In steel a quench can produce hard martensite. Here it only prepares the solid solution, which is still fairly soft. The main hardening comes during ageing.
- **"More time gives more strength."** This holds only before the peak.
- **Skipping the solution treatment.** Ageing an overaged alloy again does not divide its particles. They must first be dissolved.
- **Reading the model as exact.** Real particles in these alloys are often discs or rods, with a spread of sizes, and their coherency strain also resists dislocations. Using the free gap $L - 2r$ instead of $L$ raises the bypass stress at the peak from $84$ to $110\unit{MPa}$. Only the trends and orders of magnitude are reliable.
- **Heating a finished part.** Service or welding near the ageing temperature continues the ageing. The strength lost is not recovered on cooling.

Heat-treatable aluminium alloys include the 2000 series (with copper), the 6000 series (magnesium and silicon) and the 7000 series (zinc and magnesium). The 5000 series, with magnesium, is instead strengthened mainly by solid solution and cold work. Particles rich in copper can also make an alloy less resistant to corrosion, which matters in [corrosion protection](corrosion-protection.md). The same principle, with particles that stay stable at much higher temperatures, is the basis of nickel [superalloys](titanium-alloys-and-superalloys.md). [Hardness testing](../mechanical-behaviour/hardness-testing.md) is the usual quick way to follow an ageing curve.
