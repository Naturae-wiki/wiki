---
id: materials-engineering/ceramics-polymers-composites/engineering-polymers
title: "Engineering polymers"
summary: "Glass transition, crystallinity, thermoplastics, thermosets and elastomers, and how temperature and time change their stiffness."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/viscoelasticity, materials-engineering/mechanical-behaviour/classes-of-engineering-materials]
tags: [polymers, glass-transition, crystallinity, viscoelasticity, elastomers]
aliases: ["polimeri per l'ingegneria", "transizione vetrosa", "materie plastiche ed elastomeri"]
references:
  - title: "Glass transition"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Glass_transition"
    license: "CC-BY-SA-4.0"
    note: "Checked: gradual, reversible transition; dependence on cooling rate; effect of plasticisers; Tg values of rubber, polystyrene, PMMA, polycarbonate. WLF equation not checked."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A plastic ruler is stiff on a cold day and floppy in boiling water. A rubber band stretches easily at room temperature, but cooled in liquid nitrogen it shatters. Both are made of long chain molecules, and the difference lies in whether the chains can **move past one another in the time available**. When they are frozen in place the polymer is a glass, with a modulus of a few gigapascals. When segments of the chains can wriggle, the modulus can fall a thousandfold. To choose a polymer is therefore to ask three questions: at what temperature do the chains start to move, what still holds them together above it, and for how long will the load act?

## Three families

[Polymers](../../condensed-matter-physics/soft-matter/polymers.md) are one of the [classes of engineering materials](../mechanical-behaviour/classes-of-engineering-materials.md). They are divided by what connects the chains.

- **Thermoplastics** have separate chains, held by weak forces and by entanglement. They soften on heating and can be melted and shaped again. Examples are polyethylene, polystyrene, polycarbonate and nylon.
- **Thermosets**, such as epoxy, are cured into a dense three-dimensional network of covalent bonds. They soften somewhat on heating but do not melt. Strong heating decomposes them.
- **Elastomers**, or rubbers, have a sparse network of cross-links and are used above their glass transition. The chains between the links uncoil when pulled and coil again when released.

The **glass transition temperature** $T_g$ marks the passage from the glassy to the rubbery or liquid state in the amorphous parts of a polymer. It is about $-70\,^\circ\mathrm C$ for tyre rubber, $95\,^\circ\mathrm C$ for polystyrene, $105\,^\circ\mathrm C$ for PMMA and $145\,^\circ\mathrm C$ for polycarbonate. The passage is gradual and has no latent heat, and faster cooling gives a higher $T_g$. Small molecules added as **plasticisers** separate the chains and lower it.

## Crystallinity

Chains with a regular structure can fold side by side into small crystals. The crystals are separated by amorphous regions, so the polymer is **semicrystalline**: it has both a $T_g$ and a melting temperature $T_m > T_g$. Between the two, the crystals act as stiff particles and as knots that hold the soft regions together.

The mass fraction of crystal, $X_c$, follows from the density. Let a sample of mass $m$ and density $\rho$ contain crystals of density $\rho_c$ and amorphous material of density $\rho_a$, all in $\mathrm{kg/m^3}$. The volumes add:

$$
\frac{m}{\rho} = \frac{X_c\,m}{\rho_c} + \frac{(1 - X_c)\,m}{\rho_a} .
$$

Cancel $m$, and solve for $X_c$:

$$
X_c = \frac{1/\rho_a - 1/\rho}{1/\rho_a - 1/\rho_c} = \frac{\rho_c\,(\rho - \rho_a)}{\rho\,(\rho_c - \rho_a)} .
$$

For polyethylene, take $\rho_c = 1000$ and $\rho_a = 852\unit{kg/m^3}$. A low-density grade with $\rho = 920\unit{kg/m^3}$ has $X_c = 0.50$. A high-density grade with $955\unit{kg/m^3}$ has $X_c = 0.73$, and is stiffer. As checks, $\rho = \rho_a$ gives 0 and $\rho = \rho_c$ gives 1.

## Stiffness against temperature

The left panel of the figure compares three model polymers with the same $T_g$, loaded for $10\unit{s}$.

- **Amorphous thermoplastic.** The modulus drops from a few gigapascals to a few megapascals near $T_g$. Entanglements then hold it on a short plateau, until the chains slide apart and the polymer flows. As a solid it is useful below $T_g$.
- **Semicrystalline thermoplastic.** The drop at $T_g$ is much smaller, and stiffness lasts until the crystals melt. Polyethylene is used far above its $T_g$.
- **Cross-linked rubber.** There is a drop to the plateau but no flow, because the links are permanent.

![Left: modulus after 10 seconds of loading against temperature measured from the glass transition, from a simple model with illustrative values, for an amorphous (dashed), a half-crystalline (solid) and a cross-linked (dash-dotted) polymer; the dotted line marks melting of the crystals. Right: decimal logarithm of the WLF shift factor, with the two temperatures of the worked example marked.](../../../figures/materials-engineering/ceramics-polymers-composites/polymer-modulus-and-wlf.svg)

The rubber plateau comes from entropy. A strand of chain resists being straightened, with a force proportional to the absolute temperature $T$. For a network with density $\rho$ and molar mass $M_c$ between cross-links, the simplest theory gives the tensile modulus at small strain

$$
E = \frac{3\rho RT}{M_c} , \qquad R = 8.314\unit{J/(mol\,K)} .
$$

With $\rho = 920\unit{kg/m^3}$, $T = 298\unit{K}$ and $E = 1.0\unit{MPa}$ this gives $M_c = 6.8\unit{kg/mol}$, about 100 isoprene units of $0.068\unit{kg/mol}$. More cross-links mean a smaller $M_c$ and a stiffer rubber.

## Time and temperature are linked

Polymers are [viscoelastic](../../continuum-mechanics/stress-and-constitutive-laws/viscoelasticity.md): under a constant strain the stress relaxes, and under a constant stress the strain grows. Heating speeds up the motion of the chains. If all relaxation times are multiplied by the same **shift factor** $a_T$, then the relaxation modulus obeys

$$
E(t,\,T) = E\!\left(\frac{t}{a_T},\,T_g\right), \qquad a_T = \frac{\tau(T)}{\tau(T_g)} ,
$$

where $\tau$ is a relaxation time in seconds. This is **time-temperature superposition**. Polymers that obey it are called thermorheologically simple.

To find $a_T$, assume that a segment needs free space to move. Let $f$ be the fraction of the volume that is free, and let $\tau \propto e^{1/f}$, an empirical law. Above $T_g$ let $f$ grow linearly, $f = f_g + \alpha_f\,(T - T_g)$. Then

$$
\ln a_T = \frac{1}{f} - \frac{1}{f_g} = \frac{f_g - f}{f\,f_g} = -\frac{1}{f_g}\,\frac{T - T_g}{f_g/\alpha_f + T - T_g} .
$$

Divide by $\ln 10 = 2.303$ to obtain the **Williams-Landel-Ferry (WLF) equation**:

$$
\log_{10}a_T = -\frac{C_1\,(T - T_g)}{C_2 + T - T_g}, \qquad C_1 = \frac{1}{2.303\,f_g}, \quad C_2 = \frac{f_g}{\alpha_f} .
$$

Rough average values are $C_1 = 17.44$ and $C_2 = 51.6\unit{K}$, which correspond to $f_g = 0.025$. Constants fitted to the polymer itself are better. The equation is used roughly from $T_g$ to $T_g + 100\unit{K}$. At $T = T_g$ it gives $a_T = 1$, as it must.

## Worked example: a long test made short

A polystyrene part with $T_g = 95\,^\circ\mathrm C$ is held at constant strain at $105\,^\circ\mathrm C$. How long must a test at $115\,^\circ\mathrm C$ last to show the relaxation that takes $1000\unit{s}$ at $105\,^\circ\mathrm C$?

$$
\log_{10}a_{105} = -\frac{17.44\cdot10}{61.6} = -2.83, \qquad
\log_{10}a_{115} = -\frac{17.44\cdot20}{71.6} = -4.87 .
$$

Relaxation is faster by $10^{4.87-2.83} = 10^{2.04} = 110$, so the test takes $1000/110 = 9.1\unit{s}$. Ten kelvins replace a factor of one hundred in time.

The same formula explains why $T_g$ depends on the rate. Close to $T_g$ the slope is $C_1/C_2 = 0.34$ decades per kelvin. An experiment ten times faster therefore sees the transition about $3\unit{K}$ higher.

## Common mistakes and limits

- **Quoting one modulus.** A value without temperature and loading time is incomplete. A shelf loaded for years needs the [creep](../mechanical-behaviour/creep-of-materials.md) modulus, which is lower than that from a short [tensile test](../mechanical-behaviour/tensile-test.md).
- **Confusing $T_g$ and $T_m$.** Melting belongs to the crystals. A fully amorphous polymer has no melting point.
- **"Above $T_g$ a polymer is useless."** Rubbers and polyethylene are normally used there.
- **Extrapolating WLF below $T_g$.** It diverges at $T_g - C_2$. A real glass is out of equilibrium, and its properties also change slowly with age.
- **Superposing data blindly.** If crystals melt or grow between the test temperatures, one shift factor is not enough.
- **Forgetting the environment.** Absorbed water plasticises nylon, and some solvents cause cracking under stress.

Glassy polymers serve as the matrix of [fibre composites](fibre-composites.md), which lose compressive strength when the matrix softens. The size and elasticity of a single coil are derived in [polymers](../../condensed-matter-physics/soft-matter/polymers.md). $T_g$ and $T_m$ are commonly measured by [thermal analysis](../../analytical-chemistry/electroanalytical-and-thermal-methods/thermal-analysis.md).
