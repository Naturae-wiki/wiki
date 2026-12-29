---
id: geology/minerals/carbonate-minerals
title: "Carbonate minerals"
summary: "Calcite, aragonite and dolomite: structures, solubility, biological precipitation and the reaction with acid used to identify them."
prerequisites: [geology/minerals/what-is-a-mineral, general-chemistry/equilibrium-acids-and-bases/solubility-equilibria]
tags: [minerals, carbonates, calcite, aragonite, dolomite]
aliases: ["minerali carbonatici", "carbonati", "calcite, aragonite e dolomite"]
references:
  - title: "Carbonate mineral"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Carbonate_mineral
    license: CC-BY-SA-4.0
    note: "Checked: calcite, aragonite and dolomite groups with their members and crystal systems, hydroxyl carbonates."
  - title: "Calcite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Calcite
    license: CC-BY-SA-4.0
    note: "Checked: unit cell, hardness, density, cleavage, acid and carbon dioxide reactions, retrograde solubility, magnesium limit, organisms, calcite seas."
  - title: "Aragonite"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Aragonite
    license: CC-BY-SA-4.0
    note: "Checked: unit cell, hardness, stability only above about 3000 bar, role of magnesium, organisms, conversion in 10 to 100 million years, scarcity before the Carboniferous."
  - title: "Dolomite (mineral)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Dolomite_(mineral)
    license: CC-BY-SA-4.0
    note: "Checked: unit cell, ordering of calcium and magnesium, slow reaction with cold dilute acid, modern occurrences, difficulty of low-temperature synthesis, naming in 1792."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Put a drop of dilute acid on a piece of limestone and it fizzes. The same mineral can dissolve in rain to open a cave, then come out of the dripping water to build a stalactite. Oysters and corals make their hard parts from the same substance. All this follows from one ion, carbonate ($\mathrm{CO_3^{2-}}$), which holds metal ions in solid crystals but is taken apart by acids, even one as weak as carbonic acid.

**Carbonate minerals** are [minerals](what-is-a-mineral.md) that contain this ion. Three matter most in rocks: calcite and aragonite, both $\mathrm{CaCO_3}$, and dolomite, $\mathrm{CaMg(CO_3)_2}$.

## Three structures

The carbonate ion is flat: a carbon atom at the centre of a triangle of oxygen atoms. In **calcite** (trigonal system) layers of calcium alternate with layers of these triangles, all perpendicular to one axis, called $c$. Each calcium ion has six oxygen neighbours. Magnesium, iron, manganese and zinc form minerals with the same structure: magnesite, siderite, rhodochrosite and smithsonite.

In **aragonite** (orthorhombic) the packing is denser and each calcium ion has nine oxygen neighbours. That suits larger ions, so the carbonates of strontium, barium and lead also have this structure. Two minerals with the same composition and different structures are called **polymorphs**. A third polymorph, vaterite, is rarer and even less stable.

**Dolomite** is like calcite with every second layer of calcium replaced by magnesium. It is an *ordered* compound, not a random mixture. Calcite with a few per cent of magnesium scattered among the calcium sites is a different thing, called high-magnesium calcite when the content exceeds about $4\%$.

The size of the unit cell gives the density. Calcite has $a = 0.49896\unit{nm}$, $c = 1.7061\unit{nm}$ and six formula units in a hexagonal cell of volume $\frac{\sqrt3}{2}a^2c = 0.3678\unit{nm^3}$. Multiplying by Avogadro's number and dividing by six gives $36.9\unit{cm^3/mol}$, and with $M = 100.09\unit{g/mol}$ the density is $2.71\unit{g/cm^3}$, as measured. The other values are found in the same way:

| | Calcite | Aragonite | Dolomite |
|---|---|---|---|
| Molar volume / ($\mathrm{cm^3/mol}$) | $36.9$ | $34.1$ | $64.1$ |
| Density / ($\mathrm{g/cm^3}$) | $2.71$ | $2.93$ | $2.88$ (ideal) |
| Mohs hardness | $3$ | $3.5$ to $4$ | $3.5$ to $4$ |
| Cleavage | perfect rhombohedral | one good direction | rhombohedral |
| Cold dilute acid | fizzes strongly | fizzes strongly | slowly, unless powdered |

![Left: order of the layers along the c axis in calcite and dolomite; the heights of the two repeats, 1.71 and 1.60 nanometres, are to the same scale, while the ion sizes and horizontal spacing are schematic. Right: calculated dissolved calcium in water saturated with calcite (solid) or aragonite (dashed) at 25 °C, against carbon dioxide pressure; the dots mark open air (0.66 mmol/L) and soil air with a hundred times more carbon dioxide (3.05 mmol/L)](../../../figures/geology/minerals/carbonate-layers-and-solubility.svg)

## Which polymorph is stable?

At the pressures of the Earth's surface calcite is the stable form, and aragonite is **metastable**. Because aragonite is denser, pressure favours it, and the balance is reached near $3000\unit{bar}$ or more, depending on temperature. That is why it forms in rocks metamorphosed at high pressure in subduction zones.

The size of this pressure tells how small the difference is. At balance the volume saved pays for the difference in [Gibbs free energy](../../thermodynamics/thermodynamic-potentials/gibbs-free-energy.md). Taking $3000\unit{bar} = 3\times10^8\unit{Pa}$ at room temperature,

$$
\Delta G \approx p\,\Delta V = 3\times10^8\unit{Pa}\times2.8\times10^{-6}\unit{m^3/mol} = 0.84\unit{kJ/mol}.
$$

This is only a third of $RT = 2.48\unit{kJ/mol}$. It also fixes the ratio of the [solubility products](../../general-chemistry/equilibrium-acids-and-bases/solubility-equilibria.md): $e^{\Delta G/RT} = 1.4$, with aragonite the more soluble. Water that is saturated with aragonite is therefore supersaturated with calcite. Aragonite can dissolve while calcite grows beside it, and most ancient aragonite shells have been converted in this way, commonly over ten to a hundred million years. Aragonite older than the Carboniferous is practically unknown.

Yet aragonite precipitates readily from sea water. With so small a difference, speed decides: dissolved magnesium hinders the growth of calcite, and aragonite wins.

## Dissolving and precipitating

With a strong acid the reaction is

$$
\mathrm{CaCO_3 + 2\,H^+ \rightarrow Ca^{2+} + H_2O + CO_2(g)}.
$$

In nature the usual acid is dissolved carbon dioxide:

$$
\mathrm{CaCO_3(s) + CO_2 + H_2O \rightleftharpoons Ca^{2+} + 2\,HCO_3^-}.
$$

Add carbon dioxide, and limestone dissolves. Remove it, and carbonate precipitates. Rain that passes through soil takes up carbon dioxide from roots and microbes, dissolves limestone below and, on reaching a cave with less of the gas, releases it and deposits calcite.

If $p$ is the pressure of carbon dioxide in bar, the equilibrium constant $K$ gives $[\mathrm{Ca^{2+}}][\mathrm{HCO_3^-}]^2 = Kp$. Charge balance requires $[\mathrm{HCO_3^-}] \approx 2[\mathrm{Ca^{2+}}]$, so

$$
[\mathrm{Ca^{2+}}] \approx \left(\frac{Kp}{4}\right)^{1/3},\qquad K = \frac{K_{sp}K_\text{a1}K_\text{H}}{K_\text{a2}}.
$$

With $K_{sp} = 8.7\times10^{-9}$, $K_\text{a1} = 4.3\times10^{-7}$, $K_\text{a2} = 4.7\times10^{-11}$ and Henry's constant $K_\text{H} = 0.034$ (in $\mathrm{mol/L}$ per bar), $K = 2.7\times10^{-6}$ at $25\unit{^\circ C}$. In contact with open air, $p = 4.2\times10^{-4}\unit{bar}$, a litre dissolves $0.66\unit{mmol}$, or $66\unit{mg}$, of $\mathrm{CaCO_3}$. A hundredfold increase of $p$ raises this only by $100^{1/3} = 4.6$, to $305\unit{mg}$. Published values of $K_{sp}$ differ, and some lower ones for pure calcite reduce these amounts by about a quarter.

Unlike most salts, calcite becomes *less* soluble as water warms. It is more soluble at higher pressure.

## Made by organisms, and the dolomite problem

Much limestone consists of the remains of organisms. Planktonic foraminifera, coccoliths, brachiopods and echinoderms build with calcite. Modern reef corals and most molluscs use aragonite, though some shells contain both. Cells control the local chemistry, so the mineral need not be the stable one. The chemistry of the ocean has also changed: at times in the last $540$ million years low-magnesium calcite was the main inorganic precipitate ("calcite seas"), at others, as today, aragonite and high-magnesium calcite.

Dolomite is a puzzle. Vast amounts exist in old rocks, but it is relatively rare in modern sediments, and it has not been made reproducibly at low temperature without organisms, although sea water has plenty of magnesium. The obstacle seems to be the slow ordering of the two cations. Proposed ways round it include microbes, very saline lagoons, repeated dissolution and regrowth, and hot fluids during burial. The question is not settled. Much dolomite replaces older limestone:

$$
\mathrm{2\,CaCO_3 + Mg^{2+} \rightarrow CaMg(CO_3)_2 + Ca^{2+}}.
$$

Two moles of calcite occupy $73.8\unit{cm^3}$ and one of dolomite $64.1\unit{cm^3}$. If no carbonate is added, the solid shrinks by $13\%$, which can create pores for water or oil.

## The acid test

Why is a single drop enough? A drop of $0.05\unit{mL}$ of $10\%$ hydrochloric acid, about $2.9\unit{mol/L}$, holds $0.144\unit{mmol}$ of acid. It consumes $7.2\unit{mg}$ of calcite and gives $0.072\unit{mmol}$ of gas. At $24.5\unit{L/mol}$ that is $1.8\unit{mL}$, some $35$ times the volume of the drop.

## Common mistakes and limits

- **"Every carbonate fizzes."** Dolomite needs powdering or warm acid to react clearly. Always scratch the surface and test again.
- **"If it fizzes, it is calcite."** Aragonite does too, and so does a sandstone with calcite cement.
- **Mineral and rock.** *Dolomite* names both. The rock is also called dolostone.
- **Stable means present.** Aragonite shells exist because conversion is slow, not because they are in equilibrium.
- **Ideal solutions.** The estimate above ignores other ions and assumes equilibrium. Sea water needs activities, as in the [carbonate system](../../environmental-chemistry/water-and-carbon/carbonate-system-and-ocean-acidification.md).

## Connections

Carbonates build the [carbonate sedimentary rocks](../weathering-and-sedimentary-rocks/carbonate-sedimentary-rocks.md) and, recrystallised, marble. Their dissolution shapes [karst and caves](../geomorphology/karst-and-caves.md) and is part of [chemical weathering](../weathering-and-sedimentary-rocks/chemical-weathering.md). The strong double refraction of clear calcite is explained in [birefringence](../../optics/wave-optics/birefringence.md).
