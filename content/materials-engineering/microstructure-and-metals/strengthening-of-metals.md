---
id: materials-engineering/microstructure-and-metals/strengthening-of-metals
title: "Strengthening of metals"
summary: "Grain refinement, solid solution, work hardening and precipitates: four ways to block dislocations."
prerequisites: [materials-engineering/mechanical-behaviour/tensile-test, continuum-mechanics/stress-and-constitutive-laws/dislocations]
tags: [dislocations, hall-petch, work-hardening, solid-solution, precipitates]
aliases: ["meccanismi di rafforzamento dei metalli", "incrudimento", "legge di Hall-Petch"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Strengthening mechanisms of materials"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Strengthening_mechanisms_of_materials
    license: CC-BY-SA-4.0
    note: "Compared: the four mechanisms, Taylor relation, Hall-Petch and pile-ups, softening of very small grains, square-root law for solutes, cutting, and bowing stress Gb over the free gap."
---

A metal bar bends permanently because lines of misfit inside its crystals, the [dislocations](../../continuum-mechanics/stress-and-constitutive-laws/dislocations.md), move through the lattice. Each one that crosses a crystal shifts one half over the other by a single atomic step. Near room temperature, a metal is therefore strong when its dislocations find it hard to move. This gives one common plan for strengthening: put obstacles in their way. The obstacles can be the boundaries between crystals, foreign atoms, other dislocations, or small particles of a second phase. The bonds between the atoms, and so the elastic stiffness, stay almost the same.

## The stress to pass an obstacle

Let $\tau$ be the shear stress on the slip plane in the slip direction, $b$ the magnitude of the Burgers vector (the size of the atomic step, in $\mathrm{m}$) and $G$ the shear modulus. The stress pushes on a dislocation with a force per unit length $\tau b$, perpendicular to the line.

A dislocation also has an energy per unit length, of the order of $Gb^2/2$. Making the line longer costs energy, so it behaves like a stretched string with a **line tension**

$$
T_\ell \approx \tfrac12 Gb^2 ,
$$

in $\mathrm{J/m} = \mathrm{N}$. Suppose the line is held at two obstacles a distance $L$ apart. The stress bends it into an arc of radius $R$. Take a short piece of the arc that spans the angle $\dd\theta$. Its length is $R\,\dd\theta$, so the stress pushes it with force $\tau bR\,\dd\theta$. The tensions at its two ends pull back with $2T_\ell\sin(\dd\theta/2) \approx T_\ell\,\dd\theta$. Equilibrium gives

$$
\tau b R = T_\ell \quad\Rightarrow\quad \tau = \frac{T_\ell}{bR} \approx \frac{Gb}{2R} .
$$

A larger stress needs a smaller radius. The smallest radius of an arc through both obstacles is that of a semicircle, $R = L/2$. The largest stress the held line can balance is therefore

$$
\tau_c \approx \frac{Gb}{L} .
$$

Above it the line keeps expanding and gets past. This holds for strong obstacles. Weak ones give way before the line has bent to a semicircle, at a lower stress. **Closely spaced, strong obstacles make a strong metal.**

![A dislocation held at two obstacles a distance L apart, seen in its slip plane. As the shear stress grows from zero to half, 0.85 times and the full critical value, the line bends into arcs of smaller and smaller radius. At the critical stress the arc is a semicircle, and beyond it no equilibrium exists.](../../../figures/materials-engineering/microstructure-and-metals/dislocation-bowing-between-obstacles.svg)

In a polycrystal the grains have many orientations. The tensile yield strength $\sigma_y$ is related to the shear stress on the slip planes by $\sigma_y \approx M\tau$, where the average factor $M$ is about $3$ for common cubic metals without a preferred orientation.

## The four mechanisms

**Work hardening.** Plastic deformation multiplies dislocations. Let the dislocation density $\rho$ be the length of line per unit volume, in $\mathrm{m^{-2}}$. The typical distance between lines is $L \approx 1/\sqrt\rho$. Putting it in $\tau_c$, with a numerical factor $\alpha$ of about $0.2$ to $0.5$ because dislocations are not perfect obstacles, gives the **Taylor relation**

$$
\Delta\sigma_\rho \approx M\alpha Gb\sqrt\rho .
$$

This is the cause of the rising curve after yield in the [tensile test](../mechanical-behaviour/tensile-test.md). Cold rolling and wire drawing use it.

**Grain refinement.** At a grain boundary the slip plane changes direction, so a dislocation cannot simply continue. Dislocations from one source queue against the boundary. The number $N$ in the queue grows with the net stress $\tau_e$ on them and with the grain size $d$, as $N \approx \beta\tau_ed/(Gb)$, where $\beta$ is a number near one. The first dislocation in a queue of $N$ feels a stress $N\tau_e$. Slip starts in the next grain when this reaches a critical value $\tau^*$:

$$
\frac{\beta\tau_e^2 d}{Gb} = \tau^* \quad\Rightarrow\quad \tau_e = \sqrt{\frac{Gb\,\tau^*}{\beta d}} .
$$

Adding the stress needed to move dislocations inside a grain, and passing to tension, gives the **Hall-Petch relation**

$$
\sigma_y = \sigma_0 + \frac{k}{\sqrt d} ,
$$

with $\sigma_0$ in $\mathrm{MPa}$ and $k$ in $\mathrm{MPa\,m^{1/2}}$. In practice both are fitted to measurements. The queue is one explanation of the formula, and other models lead to a similar dependence.

**Solid solution.** Foreign atoms dissolved in the lattice are larger or smaller than the host atoms and distort it. The distortion attracts or repels dislocations. Each atom is a weak obstacle, but there are many. For an atomic fraction $c$ of solute, simple models give an increase proportional to $c^{\,p}$ with $p$ between about $1/2$ and $2/3$. Small atoms squeezed between the iron atoms, such as carbon and nitrogen, strengthen much more per dissolved atom than those that replace an iron atom, because their distortion is stronger and not the same in all directions.

**Precipitates and dispersed particles.** Fine particles can stop a dislocation in two ways. Small ones with a lattice continuous with the matrix are cut, and in common models the stress to cut them grows with their radius $r$. Large ones are bypassed: the line bows between them and leaves a loop around each. This is **Orowan bypassing**, with $\tau \approx Gb/L$, where $L$ is now the free gap between particles. At a fixed volume fraction, bigger particles are fewer and further apart, so the bypass stress falls as $1/r$. The easier process decides, and the strength peaks at an intermediate size. [Precipitation hardening](precipitation-hardening.md) explains how heat treatment reaches the peak.

![Left: Hall-Petch line for a model low-carbon iron, with yield strength 144, 218 and 440 MPa at grain sizes of 100, 25 and 4 micrometres. Right: added shear stress for particles filling 3 percent of the volume of aluminium. The falling curve is the Orowan stress, the rising one is an illustrative square-root law chosen to meet it at a radius of 5 nm. The solid parts show the easier process.](../../../figures/materials-engineering/microstructure-and-metals/grain-size-and-particle-size-strengthening.svg)

## Worked example

**Grain size.** For low-carbon iron take the realistic model values $\sigma_0 = 70\unit{MPa}$ and $k = 0.74\unit{MPa\,m^{1/2}}$. With $d = 25\unit{\mu m}$,

$$
\sigma_y = 70 + \frac{0.74}{\sqrt{25\times10^{-6}}} = 70 + 148 = 218\unit{MPa} .
$$

With $d = 4\unit{\mu m}$ the second term is $370\unit{MPa}$ and $\sigma_y = 440\unit{MPa}$. Grains $6.25$ times finer multiply the boundary term by $\sqrt{6.25} = 2.5$, and the total by $2.0$.

**Work hardening.** For iron use $G = 82\unit{GPa}$, $b = 0.248\unit{nm}$, $\alpha = 0.3$ and $M = 3$. At $\rho = 10^{12}\unit{m^{-2}}$, typical of a well-annealed metal in order of magnitude, the lines are about $1\unit{\mu m}$ apart and

$$
\Delta\sigma_\rho = 3\cdot0.3\cdot(82\times10^{3}\unit{MPa})\,(0.248\times10^{-9}\unit{m})\,(10^{6}\unit{m^{-1}}) = 18\unit{MPa} .
$$

Heavy cold work can raise $\rho$ to about $10^{15}\unit{m^{-2}}$, with lines $32\unit{nm}$ apart. The contribution becomes $579\unit{MPa}$, larger by $\sqrt{1000} \approx 32$.

**Particles.** In aluminium, $G = 26\unit{GPa}$ and $b = 0.286\unit{nm}$. For gaps $L = 50\unit{nm}$ the bypass stress is $\tau \approx 149\unit{MPa}$, or about $446\unit{MPa}$ in tension. If the particles coarsen until $L = 200\unit{nm}$, both fall to one quarter: $37\unit{MPa}$ and $112\unit{MPa}$.

## Checks

*Dimensions.* $Gb/L$ is a stress times a ratio of lengths, so it is a stress. In the Taylor relation $b\sqrt\rho$ has dimensions $[L][L^{-1}]$, a pure number. In Hall-Petch, $k/\sqrt d$ has units $\mathrm{MPa\,m^{1/2}/m^{1/2}} = \mathrm{MPa}$.

*Large spacing.* As $L \to \infty$, $\tau_c \to 0$: without obstacles only the intrinsic resistance of the lattice remains. As $d \to \infty$, $\sigma_y \to \sigma_0$.

*Very small grains.* The formula with $d = 20\unit{nm}$ would give $5300\unit{MPa}$. It should not be trusted there. Such a grain has no room for a queue of dislocations, and deformation at the boundaries themselves becomes important. Below a few tens of nanometres many metals stop strengthening, and some soften.

## Common mistakes and limits

- **"A stronger metal is stiffer."** Obstacles raise the yield strength. Young's modulus comes from the bonds and changes little.
- **Forgetting the price.** Work hardening, solutes and particles usually reduce ductility. Grain refinement is valued in ferritic steels because it raises strength and also improves [impact toughness](../mechanical-behaviour/impact-toughness.md).
- **Adding all contributions blindly.** A plain sum is a common first estimate. When two kinds of obstacle have similar strength, $\sqrt{\Delta\sigma_1^2 + \Delta\sigma_2^2}$ is often closer, since both share the same line.
- **Expecting the gain to survive heating.** Annealing removes dislocations and lets new grains grow, and particles coarsen by [diffusion](solid-state-diffusion.md). Welding can soften a cold-worked or precipitation-hardened alloy in the heated zone.
- **Using fine grains at high temperature.** Boundaries are fast paths for atoms, so in diffusion-controlled [creep](../mechanical-behaviour/creep-of-materials.md) small grains deform faster.

Real alloys combine the mechanisms. Martensite, described in [heat treatment of steel](heat-treatment-of-steel.md), holds carbon in solution, contains many dislocations and is divided into very fine units. [Titanium alloys and superalloys](titanium-alloys-and-superalloys.md) also combine solutes and particles. The simplest way to follow such changes in a workshop is [hardness testing](../mechanical-behaviour/hardness-testing.md).
