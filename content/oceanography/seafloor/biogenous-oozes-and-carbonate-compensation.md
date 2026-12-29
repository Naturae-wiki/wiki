---
id: oceanography/seafloor/biogenous-oozes-and-carbonate-compensation
title: "Biogenous oozes and the carbonate compensation depth"
summary: "Calcareous and siliceous oozes, the lysocline and carbonate compensation depth, and why carbonate is absent from the deepest seafloor."
prerequisites: [oceanography/seafloor/marine-sediments, environmental-chemistry/water-and-carbon/carbonate-system-and-ocean-acidification]
tags: [oceanography, carbonate-compensation-depth, lysocline, calcareous-ooze, siliceous-ooze]
aliases: [profondità di compensazione dei carbonati, fanghi biogenici, lisoclino]
references:
  - title: "Carbonate compensation depth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbonate_compensation_depth"
    license: "CC-BY-SA-4.0"
    note: "Definitions of saturation horizon, lysocline and CCD, depths in the Pacific, Atlantic and Indian Oceans, role of deep-water age, past and present changes."
  - title: "Marine sediment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Marine_sediment"
    license: "CC-BY-SA-4.0"
    note: "30% definition of ooze, organisms, opal undersaturation, areas covered, accumulation rates of ooze and clay, thickness against distance from ridges."
  - title: "Lysocline"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lysocline"
    license: "CC-BY-SA-4.0"
    note: "Ranges for lysocline and compensation depth in the Atlantic and Pacific, carbonate content of 85-95% above and 2-10% at the CCD."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Seen without its water, the deep sea floor would look a little like a mountain landscape in winter. The ridges and the tops of the seamounts are white with carbonate shells; below a certain level the white stops and brown clay begins. The shells fall everywhere the organisms live. Below that "snow line" they dissolve as fast as they arrive.

The level is the **carbonate compensation depth**, or CCD. It lies between about $4$ and $5\unit{km}$ in most of the ocean today, and it records the chemistry of the deep water above it.

## Two kinds of ooze

An **ooze** is a fine [marine sediment](marine-sediments.md) with at least $30\%$ of skeletal remains of microscopic organisms.

**Calcareous ooze** is made of calcium carbonate, $\mathrm{CaCO_3}$, mainly as calcite: the chambered tests of planktonic foraminifera and the tiny plates, called coccoliths, of coccolithophore algae. It dominates about $48\%$ of the sea floor. Buried and hardened, it becomes chalk and limestone. Some organisms, such as pteropods, build aragonite, a second [carbonate mineral](../../geology/minerals/carbonate-minerals.md) with the same formula but a higher solubility; it disappears at a shallower depth.

**Siliceous ooze** is made of opal, a hydrated form of $\mathrm{SiO_2}$, from diatoms and radiolarians. It covers about $15\%$ of the sea floor.

The two behave in opposite ways. Surface seawater is supersaturated with calcite, and the deepest water is not. Opal, instead, is undersaturated throughout the ocean, and dissolves faster in warm surface water than in cold deep water. A silica shell is always dissolving; it survives only where so many fall that some are buried in time. Siliceous ooze therefore marks *fertile surface water*: the equatorial upwelling zone, rich in radiolarians, and the polar oceans, rich in diatoms. Calcareous ooze marks *shallow bottom*.

## Why carbonate dissolves at depth

Calcite dissolves according to

$$
\mathrm{CaCO_3(s) \rightleftharpoons Ca^{2+} + CO_3^{2-}}
$$

The **saturation state** compares the ions present with those at equilibrium:

$$
\Omega = \frac{[\mathrm{Ca^{2+}}][\mathrm{CO_3^{2-}}]}{K_{sp}'}
$$

where $K_{sp}'$ is the [solubility product](../../general-chemistry/equilibrium-acids-and-bases/solubility-equilibria.md) in seawater, at the local temperature, salinity and pressure. If $\Omega>1$ the water is supersaturated; if $\Omega<1$ calcite tends to dissolve. Calcium is almost uniform in the ocean, so depth acts through the other two factors.

**Pressure.** At constant temperature the equilibrium constant obeys

$$
\left(\frac{\partial\ln K_{sp}'}{\partial p}\right)_T = -\frac{\Delta V}{RT}
$$

This follows from $\Delta G^\circ = -RT\ln K$ and $(\partial\Delta G/\partial p)_T = \Delta V$, where $\Delta V$ is the volume of the dissolved ions minus that of the solid, per mole. Doubly charged ions pull water molecules tightly around them, so the solution shrinks: $\Delta V<0$, and solubility rises with pressure. If $\Delta V$ is constant,

$$
\frac{K_{sp}'(p)}{K_{sp}'(0)} = \exp\!\left(-\frac{p\,\Delta V}{RT}\right)
$$

with $p$ the pressure above atmospheric. How large must $\Delta V$ be to matter? At $4000\unit{m}$, $p = \rho g z = 1025\times9.81\times4000 = 4.0\times10^7\unit{Pa}$. With $T = 275\unit{K}$, a doubling of the solubility needs $\Delta V = -RT\ln2/p = -39\unit{cm^3/mol}$. This is of the size of the molar volume of the solid itself, so a contraction of a few tens of cubic centimetres is enough to make pressure a leading effect.

**Carbon dioxide.** Organic matter sinks and is respired at depth. The carbon dioxide produced consumes carbonate ions, $\mathrm{CO_2 + CO_3^{2-} + H_2O \rightarrow 2\,HCO_3^-}$, and lowers $\Omega$. The equilibria involved are those of the [carbonate system and ocean acidification](../../environmental-chemistry/water-and-carbon/carbonate-system-and-ocean-acidification.md). The longer a water mass has been away from the surface, the more respired $\mathrm{CO_2}$ it holds.

Cold also raises the solubility slightly. Since almost all deep water is cold, this does little to explain the differences between ocean basins.

## Three levels, not one

- The **saturation horizon** is the depth where $\Omega=1$, a property of the water.
- The **lysocline** is the depth, about $3.5\unit{km}$ on average, below which the preservation of shells worsens rapidly. It lies at or below the saturation horizon, because dissolution is very slow while $\Omega$ is only just under $1$. Some authors use the word for the whole interval down to the CCD.
- The **CCD** is the depth where dissolution equals supply, a property of the budget. In practice it is placed where carbonate falls below a few per cent of the sediment.

A simple balance shows why sediment stays white well below the lysocline. Let $F_c$ be the carbonate rain, $F_n$ the rain of insoluble material (clay), and $D$ the dissolution at the sea floor, all as thickness of sediment per unit time, for equal densities. The carbonate fraction of what remains is

$$
X = \frac{F_c-D}{F_c-D+F_n} \qquad (D\le F_c)
$$

Take $F_c = 9$ and $F_n = 1\unit{mm/kyr}$, so that the total without dissolution is the typical $10\unit{mm/kyr}$ of ooze. Then:

- $D = 0$ gives $X = 90\%$;
- half of the carbonate dissolved gives $X = 4.5/5.5 = 82\%$;
- nine tenths dissolved gives $X = 0.9/1.9 = 47\%$;
- $99\%$ dissolved gives $X = 0.09/1.09 = 8\%$.

Percentages barely register the first half of the loss and then collapse. The extremes agree with observation: sediments at intermediate depth contain $85$ to $95\%$ of carbonate, those at the CCD $2$ to $10\%$. If dissolution grows linearly below the lysocline depth $z_l$, $D = k(z-z_l)$, setting $D = F_c$ gives

$$
z_{\mathrm{CCD}} = z_l + \frac{F_c}{k}
$$

A larger rain of shells pushes the CCD deeper. This is one reason why it reaches about $5000\unit{m}$ beneath the productive equatorial Pacific, against $4200$ to $4500\unit{m}$ in the rest of that ocean.

![Left: carbonate content of the sediment in the model of the text, a schematic with the lysocline at 3.5 km and the compensation depth at 4.5 km; the dashed line is the fraction of the carbonate rain that is preserved. Right: approximate present compensation depths given in the source.](../../../figures/oceanography/seafloor/carbonate-preservation-and-ccd.svg)

## Differences between oceans

The CCD is at about $5000\unit{m}$ in the tropical and temperate Atlantic, $4300\unit{m}$ in the Indian Ocean and $4200$ to $4500\unit{m}$ in most of the Pacific. Sources differ by several hundred metres or more, partly because they use different thresholds. The contrast between the Atlantic and the Pacific follows the age of the deep water. Water sinks in the North Atlantic and around Antarctica, and has collected much more respired $\mathrm{CO_2}$ when it reaches the North Pacific. The Pacific is also deeper on average, so a larger part of its floor lies below the limit and is covered by clay.

## A plate sinking through the CCD

*Example.* A piece of crust forms at a ridge crest at $2500\unit{m}$ and deepens as it cools, by $0.36\unit{km}\times\sqrt{t}$ with $t$ in millions of years. (The coefficient follows from the mass gained by cooling, computed in [plate tectonics](../../geophysics/solid-earth/plate-tectonics.md): $7.3\times10^6\unit{kg/m^2}$ at $80\unit{Myr}$, divided by the density difference between mantle and water, $2275\unit{kg/m^3}$, is $3.2\unit{km}$.) With the levels of the figure:

- it reaches the lysocline, $1\unit{km}$ deeper, after $(1/0.36)^2 = 7.7\unit{Myr}$, having collected $10\unit{m/Myr}\times7.7\unit{Myr} = 77\unit{m}$ of ooze;
- it reaches the CCD, $2\unit{km}$ deeper, after $31\unit{Myr}$. Integrating the shrinking rate $F_c-D+F_n$ along the way adds $116\unit{m}$, for a total near $190\unit{m}$;
- afterwards it gathers only clay, about $1\unit{m/Myr}$.

*Check.* At $30\unit{km/Myr}$ the plate has travelled $930\unit{km}$. Observed sediment thickens by $100$ to $200\unit{m}$ every $1000\unit{km}$, so the result is at the upper end, as expected for a model without compaction. It predicts carbonate *below* clay on old, deep sea floor, protected by its cover, and this is what drilling finds.

## The CCD through time

The CCD was much shallower than now from the Cretaceous to the Eocene, and it deepened in the late Eocene, when the climate cooled. Such shifts, read from cores, constrain the past carbon cycle, although separating changes of supply, circulation and atmospheric $\mathrm{CO_2}$ is difficult.

The present uptake of anthropogenic $\mathrm{CO_2}$ lowers $\Omega$ and is expected to raise the saturation horizon and the CCD, first where surface water sinks. Dissolving sea-floor carbonate then neutralises part of the added acid, but slowly. The link with the export of shells and organic matter is treated in [ocean carbon pumps](../ocean-chemistry-and-life/ocean-carbon-pumps.md).

## Common mistakes

- **"Calcite dissolves while falling."** Most sinking particles travel fast; the greater part of the dissolution below the lysocline takes place on the sea floor.
- **"No carbonate is found below the CCD."** It cannot accumulate there steadily, but turbidity currents may bury it rapidly, and old layers can sink there under a cover.
- **"The deeper the water, the more siliceous the ooze."** Without fertile water above, the sediment below the CCD is clay.
