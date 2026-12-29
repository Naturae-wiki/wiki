---
id: materials-engineering/microstructure-and-metals/titanium-alloys-and-superalloys
title: "Titanium alloys and superalloys"
summary: "Alloys for low weight and high temperature: alpha and beta titanium, and the gamma-prime structure of nickel turbine blades."
prerequisites: [materials-engineering/microstructure-and-metals/precipitation-hardening, materials-engineering/mechanical-behaviour/creep-of-materials]
tags: [titanium, superalloys, gamma-prime, turbine-blades, creep]
aliases: ["leghe di titanio", "superleghe di nichel", "superleghe"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Superalloy"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Superalloy
    license: CC-BY-SA-4.0
    note: "Checked: FCC gamma, ordered L1_2 gamma-prime Ni3(Al,Ti), 50 to 70 % by volume in single crystals, antiphase boundaries and paired dislocations, yield anomaly, rafting, use up to 0.9 of melting point."
---

A blade in a jet engine is pulled outwards by its own rotation. At the cold front of the engine the best blade is a light one, because its own mass is the load. Behind the combustion chamber the metal is so hot that ordinary alloys would stretch slowly and fail by [creep](../mechanical-behaviour/creep-of-materials.md), so there resistance to heat matters more than weight. Two families of alloys answer these two needs: **titanium alloys** and **nickel superalloys**. Both owe their properties to two phases mixed on a fine scale.

## The load: why density counts

Take a blade of uniform cross-section $A$, made of a material of density $\rho$, turning at angular speed $\omega$ (in $\mathrm{rad/s}$). It runs from the root radius $r_h$ to the tip radius $r_t$. A slice of thickness $\dd r$ at radius $r$ has mass $\rho A\,\dd r$ and needs the centripetal force $\rho A\omega^2 r\,\dd r$. The tensile stress $\sigma(r)$ at the root must supply this force for all the slices beyond it:

$$
\sigma_\text{root} = \int_{r_h}^{r_t}\rho\omega^2 r\,\dd r = \tfrac12\rho\omega^2\left(r_t^2 - r_h^2\right) = \tfrac12\rho u_t^2\left[1 - \left(\frac{r_h}{r_t}\right)^2\right],
$$

where $u_t = \omega r_t$ is the tip speed. The area has cancelled: **a thicker uniform blade is no less stressed**. The stress is proportional to $\rho$, so the useful quantity is the **specific strength** $\sigma_y/\rho$, with $\sigma_y$ the yield strength.

For $u_t = 400\unit{m/s}$ and $r_h/r_t = 0.75$, a superalloy with $\rho = 8700\unit{kg/m^3}$ carries $\tfrac12\cdot8700\cdot400^2\cdot0.4375 = 305\unit{MPa}$. The titanium alloy Ti-6Al-4V, with $4430\unit{kg/m^3}$, carries $155\unit{MPa}$. With typical room-temperature yield strengths of $900\unit{MPa}$ for the titanium alloy and $1000\unit{MPa}$ for the superalloy, the specific strengths are $203$ and $115\unit{kN\,m/kg}$. When cold, titanium wins clearly.

![Mean centrifugal stress at the root of a uniform blade against tip speed, for a root radius equal to 0.75 of the tip radius. At equal speed the stress is proportional to density. The dots mark 400 m/s, where the stresses are 305 and 155 MPa.](../../../figures/materials-engineering/microstructure-and-metals/blade-root-stress-and-tip-speed.svg)

## Titanium: alpha and beta

Pure titanium changes its [crystal structure](../../condensed-matter-physics/crystal-structure/crystal-lattices.md) at $882\unit{°C}$. Below this temperature the stable phase is $\alpha$, hexagonal close-packed. Above it is $\beta$, body-centred cubic. Alloying elements move the change:

- **Alpha stabilisers**, such as aluminium and oxygen, raise the temperature up to which $\alpha$ survives. They also strengthen it as dissolved atoms.
- **Beta stabilisers**, such as vanadium and molybdenum, lower it. With enough of them, $\beta$ can be kept at room temperature.

This gives three groups of alloys. **Alpha and near-alpha** alloys resist creep best, partly because atoms diffuse much more slowly in the close-packed structure than in the more open $\beta$. **Beta** alloys can be shaped more easily and hardened by precipitating fine $\alpha$ in them, by the same route as in [precipitation hardening](precipitation-hardening.md). **Alpha-beta** alloys lie in between. The best known is Ti-6Al-4V, with $6\%$ aluminium and $4\%$ vanadium by mass.

In an alpha-beta alloy the heat treatment sets the shape of the phases. Slow cooling from the $\beta$ region gives long plates of $\alpha$ separated by thin layers of $\beta$. Working and heating in the two-phase region gives rounded $\alpha$ grains instead. Plates tend to slow down creep and long cracks, and fine rounded grains tend to give better ductility and resistance to the start of [fatigue](../mechanical-behaviour/fatigue-of-materials.md) cracks.

Titanium melts at $1941\unit{K}$, above nickel at $1728\unit{K}$, yet its conventional alloys are limited to about $600\unit{°C}$, or less. That is only $873/1941 = 0.45$ of the melting temperature. Above it they creep too fast, and they absorb oxygen, which makes the surface brittle.

## Superalloys: gamma and gamma-prime

A nickel superalloy has a matrix called $\gamma$, a face-centred cubic solid solution. Inside it are particles of $\gamma'$, based on $\mathrm{Ni_3Al}$. This phase has almost the same lattice but an **ordered** arrangement, named $\mathrm{L1_2}$: aluminium (or titanium) at the corners of the cube and nickel at the centres of the faces. Each cell holds $8\cdot\tfrac18 = 1$ aluminium atom and $6\cdot\tfrac12 = 3$ nickel atoms, as the formula requires.

The two lattice parameters differ by a fraction of a percent, so the particles are coherent. Their interface energy is low, and they coarsen slowly even when hot. In modern blade alloys $\gamma'$ fills about $50$ to $70\%$ of the volume, as cubes with edges of a few tenths of a micrometre. The matrix is reduced to thin channels between them.

**Order is an obstacle.** The Burgers vector of a dislocation in $\gamma$ has length $b$ and leads from a corner to the centre of a face. In $\gamma'$ this step puts aluminium where nickel should be. The dislocation leaves behind a sheet of wrong neighbours, an **antiphase boundary**, with energy $\gamma_\text{APB}$ per unit area. When a unit length of line advances by $\dd x$, the applied shear stress does the work $\tau b\,\dd x$, and the sheet costs $\gamma_\text{APB}\,\dd x$. A single dislocation can therefore enter a large particle only if

$$
\tau \ge \frac{\gamma_\text{APB}}{b} .
$$

A second identical dislocation following the first restores the order, so in $\gamma'$ dislocations travel in pairs.

**The channels are narrow.** Below that stress the dislocation must squeeze through the matrix. To pass between two cubes a distance $h$ apart it must bend to a semicircle of diameter $h$, which by the argument of [strengthening](strengthening-of-metals.md) needs

$$
\tau \approx \frac{Gb}{h} .
$$

For cubes of edge $a$ in a regular array the volume fraction is $f = a^3/(a+h)^3$, so $h = a\,(f^{-1/3} - 1)$.

![Left: the unit cell of gamma-prime, with aluminium at the corners and nickel at the face centres. Right: section through a regular array of gamma-prime cubes filling 70 percent of the volume, drawn to scale. A dislocation can advance along the narrow matrix channel only if it bends to a semicircle, and it leaves two straight segments on the channel walls.](../../../figures/materials-engineering/microstructure-and-metals/gamma-prime-cell-and-channels.svg)

## Worked example: a blade alloy

Take realistic round values for a hot alloy: $G = 60\unit{GPa}$, $b = 0.254\unit{nm}$, $\gamma_\text{APB} = 0.15\unit{J/m^2}$, $a = 450\unit{nm}$, $f = 0.70$. The blade is pulled along a cube edge of the crystal, for which the largest ratio of resolved shear stress to tensile stress is $1/\sqrt6 = 0.408$.

- Channel width: $h = 450\,(0.70^{-1/3} - 1) = 57\unit{nm}$.
- Passing along a channel: $\tau = 60\times10^9\cdot0.254\times10^{-9}/(57\times10^{-9}) = 268\unit{MPa}$, or $268/0.408 = 657\unit{MPa}$ in tension.
- Entering a cube with one dislocation: $\tau = 0.15/(0.254\times10^{-9}) = 591\unit{MPa}$, or $1447\unit{MPa}$ in tension.

The channel is the easier path. The blade stress of $305\unit{MPa}$ found above is less than half of $657\unit{MPa}$, so dislocations do not simply glide through. At high temperature, however, they can climb slowly by diffusion, and this is one source of creep. If the cubes coarsen to $900\unit{nm}$ at the same $f$, the channels double in width and the stress halves, to $329\unit{MPa}$. Keeping the particles small during service is essential.

*Checks.* $\gamma_\text{APB}/b$ is $\mathrm{(J/m^2)/m = Pa}$, and $Gb/h$ is a stress. For $f \to 1$, $h \to 0$ and the matrix path closes. For $f \to 0$ the channels become wide and offer no resistance.

## Creep, grain boundaries and coatings

At high temperature [grain boundaries](../../condensed-matter-physics/crystal-structure/crystal-defects.md) slide and let atoms diffuse quickly, and cavities open on those perpendicular to the load. Blades are therefore often solidified so that the boundaries run along the blade, or as a **single crystal** without grain boundaries. With this, superalloys can work at up to about $0.9$ of their melting temperature. Heavy, slowly diffusing elements such as rhenium and tungsten strengthen the matrix. Chromium and aluminium supply protective oxide films. A ceramic coating and internal air cooling keep the metal cooler than the gas, which matters for the efficiency of [gas turbines](../../energy-engineering/thermal-power-and-refrigeration/gas-turbines-and-combined-cycles.md).

## Common mistakes and limits

- **"A higher melting point means a higher service temperature."** Titanium shows the opposite. Diffusion, creep and oxidation decide.
- **"Heating always weakens a metal."** The yield strength of $\gamma'$ itself *rises* with temperature over a wide range, because parts of the paired dislocations move onto another plane and become locked. At still higher temperatures it falls.
- **"Finer grains are always better."** They help at room temperature, but they speed up diffusion creep.
- **Treating the estimates as design values.** The slip planes cross the channels at an angle, so the gap in the plane is about $1.2h$ and the channel stress is nearly a fifth lower than computed above. The internal stresses due to the lattice mismatch are also ignored. Under load at about $1000\unit{°C}$ and above, the cubes also merge into flat plates (*rafting*), so $h$ changes with time.
- **Using titanium as a hot sliding part.** It tends to seize against other metals, and thin pieces can burn in hot compressed air.
