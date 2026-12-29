---
id: materials-engineering/mechanical-behaviour/classes-of-engineering-materials
title: "Classes of engineering materials"
summary: "Metals, ceramics, polymers and composites: how bonding and structure explain their typical stiffness, strength, density and conductivity."
prerequisites: [general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures, general-chemistry/chemical-bonding/metallic-bonding]
tags: [materials, stiffness, density, bonding, composites]
aliases: ["classi di materiali", "materiali per l'ingegneria", "metalli, ceramici, polimeri e compositi"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Material selection"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Material_selection
    license: CC-BY-SA-4.0
    note: "Checked: for a light, stiff rod in tension the specific modulus (modulus divided by density) is the quantity to compare; property charts use logarithmic scales."
---

A steel spoon, a china cup, a plastic bag and a carbon-fibre bicycle frame behave so differently that they seem to need four separate theories. Most of the difference comes from two questions: **what holds the atoms together**, and **how the atoms are arranged**. Strong bonds in every direction make a solid stiff. Electrons that are free to move make it conduct. Bonds that let planes of atoms slide make it bend before it breaks. Engineers group solids into **metals**, **ceramics**, **polymers** and **composites** because each group answers these questions in its own way, so knowing the class of a material already gives a rough idea of its properties.

## The four classes

- **Metals** are held by [metallic bonding](../../general-chemistry/chemical-bonding/metallic-bonding.md): positive ions in a shared sea of electrons. The bond has little preferred direction, so atoms pack closely, usually in crystals. Examples are steel, aluminium and copper alloys.
- **Ceramics** are inorganic, non-metallic solids held by [ionic](../../general-chemistry/chemical-bonding/ionic-bonding.md) or [covalent](../../general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures.md) bonds, or a mixture of the two. Examples are alumina and silicon carbide. Glasses have the same kinds of bond without the crystalline order, and are usually discussed with them.
- **Polymers** are long chain molecules. Along a chain the bonds are covalent and strong. Between chains there are mostly weak [intermolecular forces](../../general-chemistry/chemical-bonding/intermolecular-forces.md), sometimes with a few covalent cross-links.
- **Composites** combine two or more materials that stay distinct, for example stiff fibres in a polymer matrix. Wood is a natural composite of cellulose fibres in a softer matrix.

## Stiffness from bonds

Stiffness is measured by [Young's modulus](../../continuum-mechanics/stress-and-constitutive-laws/elastic-moduli.md) $E$, in $\mathrm{Pa}$: the tensile stress $\sigma$ (force per area) divided by the strain $\varepsilon$ (relative elongation) it causes in the elastic range. A simple model connects it to one bond.

Let $U(r)$ be the potential energy of two neighbouring atoms at distance $r$, with its minimum at the spacing $r_0$. For a small extra separation $\delta$, expand $U$ to second order. The first derivative is zero at the minimum, so the bond pulls back like a spring:

$$
|F| = S_0\,\delta, \qquad S_0 = \left.\frac{\dd^2U}{\dd r^2}\right|_{r_0} .
$$

$S_0$ is the bond stiffness, in $\mathrm{N/m}$. Now place the atoms on a simple cubic lattice of side $r_0$ and pull along one edge.

1. Each bond crossing a plane perpendicular to the pull occupies an area $r_0^2$, so the stress is $\sigma = S_0\,\delta/r_0^2$.
2. Each bond of length $r_0$ stretches by $\delta$, so the strain is $\varepsilon = \delta/r_0$.
3. Dividing the two, $\delta$ cancels:

$$
E = \frac{\sigma}{\varepsilon} \approx \frac{S_0}{r_0} .
$$

The units agree: $\mathrm{(N/m)/m = N/m^2}$. Real lattices have other geometries, so only the order of magnitude is reliable. It is still instructive to turn the formula round and find $S_0 \approx E\,r_0$ from measured values:

| Solid | $E$ | $r_0$ | $E\,r_0$ | Bonds being stretched |
|---|---|---|---|---|
| Diamond | $1050\unit{GPa}$ | $0.154\unit{nm}$ | $162\unit{N/m}$ | covalent, in a three-dimensional network |
| Iron | $210\unit{GPa}$ | $0.248\unit{nm}$ | $52\unit{N/m}$ | metallic |
| Aluminium | $70\unit{GPa}$ | $0.286\unit{nm}$ | $20\unit{N/m}$ | metallic |
| Glassy polymer | $3\unit{GPa}$ | about $0.4\unit{nm}$ | $1.2\unit{N/m}$ | mostly between chains |

Spacings differ by less than a factor of three, bond stiffnesses by more than a hundred. The polymer is the surprising row, because its chains contain the same carbon-carbon bond as diamond. But in a tangled polymer the load must also pass from chain to chain. The strong and weak links act like springs in series, and the soft ones supply most of the stretch. When the chains are aligned with the load, as in drawn polyethylene fibres, the modulus can reach about $100\unit{GPa}$.

## Density, conductivity and strength

**Density** $\rho$ depends on the mass of the atoms and on how tightly they are packed. A cubic crystal cell of side $a$ with $N$ atoms of mass $m$ has $\rho = Nm/a^3$. Iron has $N = 2$, $m = 55.85\unit{u}$ and $a = 0.2867\unit{nm}$, which gives $7.87\times10^3\unit{kg/m^3}$. Aluminium has $N = 4$, $m = 26.98\unit{u}$ and $a = 0.4050\unit{nm}$, which gives $2.70\times10^3\unit{kg/m^3}$. Many structural ceramics contain light atoms such as oxygen, carbon and silicon, and lie between $2$ and $6\times10^3\unit{kg/m^3}$. Common polymers are made mainly of carbon and hydrogen, loosely packed, and lie near $1\times10^3\unit{kg/m^3}$.

**Electrical conductivity** needs mobile charges. Metals have them, and copper reaches about $6\times10^7\unit{S/m}$. In most ceramics and polymers the electrons are held in bonds, so these materials are typically insulators; the reason is the filling of the [energy bands](../../condensed-matter-physics/electrons-in-solids/metals-insulators-and-semiconductors.md). Heat is different, since vibrations of the lattice carry it too. Diamond is an electrical insulator but conducts heat better than copper.

**Strength** is not fixed by bond stiffness alone, because real solids contain defects. In a metal, [dislocations](../../continuum-mechanics/stress-and-constitutive-laws/dislocations.md) move at a stress far below the one needed to separate whole planes of atoms. The metal yields and deforms before breaking. In a ceramic, dislocations are hard to move at room temperature, and small cracks decide the strength. For an internal crack of length $2a$ in a large plate, [fracture mechanics](../../continuum-mechanics/stress-and-constitutive-laws/fracture-mechanics.md) gives the breaking stress $\sigma_f = K_{Ic}/\sqrt{\pi a}$, where $K_{Ic}$ is the fracture toughness. With $a = 50\unit{\mu m}$:

- a ceramic with $K_{Ic} = 4\unit{MPa\,m^{1/2}}$ breaks at $\sigma_f \approx 320\unit{MPa}$;
- a metal with $K_{Ic} = 50\unit{MPa\,m^{1/2}}$ would need about $4000\unit{MPa}$. Common structural alloys yield long before that, so a crack this small does not decide their strength.

Compression tends to close cracks, so ceramics are much stronger in compression than in tension.

## Worked example: a light, stiff rod

A rod of length $L = 1.0\unit{m}$ must have axial stiffness $k = 1.0\times10^7\unit{N/m}$. Which material makes it lightest?

An area $A$ gives $k = EA/L$, so $A = kL/E$. The mass is

$$
m = \rho A L = kL^2\,\frac{\rho}{E} .
$$

Only $E/\rho$, the **specific modulus**, depends on the material. One composite is included: epoxy ($E_m = 3\unit{GPa}$, $1200\unit{kg/m^3}$) with a volume fraction $V_f = 0.6$ of parallel carbon fibres ($E_f = 230\unit{GPa}$, $1800\unit{kg/m^3}$). Along the fibres both parts have the same strain, so their stresses add in proportion to area:

$$
E = V_fE_f + (1 - V_f)E_m = 0.6\cdot230 + 0.4\cdot3 = 139\unit{GPa} .
$$

Its density is $0.6\cdot1800 + 0.4\cdot1200 = 1560\unit{kg/m^3}$.

| Material | $E$ | $\rho$ | $A$ | $m$ |
|---|---|---|---|---|
| Steel | $210\unit{GPa}$ | $7850\unit{kg/m^3}$ | $48\unit{mm^2}$ | $0.374\unit{kg}$ |
| Aluminium | $70\unit{GPa}$ | $2700\unit{kg/m^3}$ | $143\unit{mm^2}$ | $0.386\unit{kg}$ |
| Titanium alloy | $114\unit{GPa}$ | $4430\unit{kg/m^3}$ | $88\unit{mm^2}$ | $0.389\unit{kg}$ |
| Nylon | $2.5\unit{GPa}$ | $1140\unit{kg/m^3}$ | $4000\unit{mm^2}$ | $4.56\unit{kg}$ |
| Alumina | $380\unit{GPa}$ | $3950\unit{kg/m^3}$ | $26\unit{mm^2}$ | $0.104\unit{kg}$ |
| Carbon-epoxy | $139\unit{GPa}$ | $1560\unit{kg/m^3}$ | $72\unit{mm^2}$ | $0.112\unit{kg}$ |

The three structural metals agree within $4\%$: for pure tension, replacing steel by aluminium saves nothing at equal stiffness. Nylon is the least dense material here, yet it gives a rod twelve times heavier than steel. Alumina wins on paper, but a small crack could break it without warning. The composite weighs $30\%$ of the steel rod.

![Young's modulus against density at room temperature, both on logarithmic scales, with typical values. Composites have about 60 % fibre by volume and are loaded along the fibres, wood along the grain. Materials on the same dashed line have the same specific modulus, so they give equally heavy tension rods of the same stiffness.](../../../figures/materials-engineering/mechanical-behaviour/modulus-density-chart.svg)

## Common mistakes and limits

- **"Stiff means strong."** Stiffness measures elastic stretch, strength the stress at yield or fracture. Heat treatment can multiply the yield strength of a steel while its modulus hardly changes.
- **"Metals are heavy and stiff."** Magnesium is less dense than alumina, and lead is much less stiff than steel. Classes overlap.
- **Forgetting direction.** Across the fibres the same carbon-epoxy is far softer. If fibres and matrix carry equal stress, $1/E = V_f/E_f + (1-V_f)/E_m$ gives only about $7\unit{GPa}$.
- **Forgetting temperature and time.** Polymers soften strongly near their glass transition, and their stiffness depends on the loading rate. Rubber has a modulus of a few megapascals or less, which comes from the entropy of its chains, so $S_0/r_0$ does not apply to it.

The class is a starting point, and actual design needs measured values. The [tensile test](tensile-test.md) supplies stiffness, strength and ductility. [Materials selection](materials-selection.md) extends the rod argument to beams, plates and cost, and [fibre composites](../ceramics-polymers-composites/fibre-composites.md) derives the mixture rules with their conditions.
