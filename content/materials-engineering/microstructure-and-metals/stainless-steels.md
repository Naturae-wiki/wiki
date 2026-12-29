---
id: materials-engineering/microstructure-and-metals/stainless-steels
title: "Alloy and stainless steels"
summary: "What chromium, nickel and other elements do in steel, the passive film, and the families of stainless steel."
prerequisites: [materials-engineering/microstructure-and-metals/heat-treatment-of-steel]
tags: [stainless-steel, alloying-elements, passive-film, chromium, sensitisation]
aliases: ["acciai inossidabili", "acciai legati", "acciai inox"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Stainless steel"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Stainless_steel
    license: CC-BY-SA-4.0
    note: "Checked: 10.5 % chromium, self-repairing oxide film, role of Ni, Mo and N, structure, magnetism and strength of the families, terms of PREN. Not a source for the depletion model."
---

Leave a plain steel knife wet and it is brown by morning. A stainless one stays bright, although it is also mostly iron. The difference is chromium. A steel with enough of it covers itself with an oxide film a few nanometres thick, too thin to see, that separates the metal from the water and repairs itself when scratched. Adding other elements to steel does more than this. They decide how deeply the steel hardens, which crystal structure it has at room temperature, and whether it is magnetic. **Alloy steels** contain deliberate additions beyond carbon, and **stainless steels** are those with at least about $10.5\%$ chromium by mass.

## What alloying elements do

An added atom has three main ways to act.

**It delays the change of austenite.** In a [heat-treated steel](heat-treatment-of-steel.md), one or two percent of manganese, chromium, nickel or molybdenum slows the formation of pearlite, so thick parts can be hardened with a gentle quench. This is the main purpose of low-alloy steels for shafts and gears.

**It forms carbides or stays in solution.** Chromium, molybdenum, vanadium, titanium and niobium attract carbon and form hard carbides that resist wear and softening. Nickel and silicon do not form carbides in steel. They stay in the iron and strengthen it, and nickel also improves toughness at low temperature.

**It favours one crystal structure.** *Ferrite stabilisers*, such as chromium, molybdenum, silicon and titanium, widen the range of the bcc structure. *Austenite stabilisers*, such as nickel, manganese, carbon and nitrogen, widen that of the fcc structure. With enough nickel, austenite survives down to room temperature. All contents below are percentages by mass.

## The passive film

Chromium reacts with oxygen more readily than iron does. When a steel with little chromium corrodes, the oxide is mostly iron oxide, porous and poorly attached. Above roughly $10.5\%$ chromium the surface forms a continuous film rich in chromium oxide. The metal is then **passive**: the reaction with water is still favoured by thermodynamics, but the film makes it extremely slow, as explained under [corrosion](../../physical-chemistry/electrochemistry/corrosion.md). A scratch exposes fresh metal, and with oxygen or another oxidiser present the film forms again.

The film has a weak point. Chloride ions, as in sea water, can break it locally. The small bare spot becomes an anode surrounded by a large passive cathode, and a deep **pit** grows. Molybdenum and nitrogen help to resist this. A rough ranking uses the **pitting resistance equivalent number**

$$
\mathrm{PREN} = \mathrm{Cr} + 3.3\,\mathrm{Mo} + 16\,\mathrm{N} ,
$$

in which each symbol is the content in percent. The coefficients are empirical, and some versions use other values for nitrogen. A higher number means better resistance in chloride solutions, for steels in good condition. It is a tool for comparison and does not give a corrosion rate.

## The families

The families are named after their structure.

| Family | Example, typical content (%) | Structure | Magnetic | Hardened by |
|---|---|---|---|---|
| Ferritic | 430: 17 Cr | bcc | yes | cold work |
| Martensitic | 420: 13 Cr, 0.3 C | bct | yes | quenching and tempering |
| Austenitic | 304: 18 Cr, 8.5 Ni | fcc | usually no | cold work |
| Duplex | 2205: 22 Cr, 5.5 Ni, 3.1 Mo, 0.17 N | bcc and fcc | yes | mixed structure, nitrogen |
| Precipitation hardening | 17-4 PH: 16 Cr, 4 Ni, 4 Cu | mostly martensite | yes | ageing |

**Austenitic** grades are ductile, tough even when very cold, and easy to form and weld. An annealed 304 yields at only about $210\unit{MPa}$, but cold work can raise this to about $1000\unit{MPa}$. Their fcc structure stays from high temperature to room temperature, so they cannot be hardened by quenching. Grade 316 contains about $2\%$ molybdenum to resist chlorides. **Ferritic** grades need little or no nickel, which makes them cheaper, but they are less tough, especially in thick sections. **Martensitic** grades have enough carbon to harden and serve for blades and valves. **Duplex** grades have roughly equal parts of ferrite and austenite, and about twice the yield strength of common austenitic grades. **Precipitation-hardening** grades gain strength from fine particles, as described under [precipitation hardening](precipitation-hardening.md).

![Left: typical chromium and nickel contents of common grades, by family; the plus sign is the precipitation-hardening grade. The dotted line is the chromium minimum for a stainless steel. Right: model chromium content across a grain boundary of a sensitised steel. In a band 1 micrometre wide it falls to 8 percent, below the 10.5 percent needed for a good passive film (broken line).](../../../figures/materials-engineering/microstructure-and-metals/stainless-compositions-and-depleted-zone.svg)

**Example.** Compare three grades by PREN. For 304 with $18\%$ Cr and $0.05\%$ N, $18 + 16\cdot0.05 = 18.8$. For 316 with $17\%$ Cr, $2.2\%$ Mo and $0.05\%$ N, $17 + 7.26 + 0.8 = 25.1$. For 2205, $22 + 10.23 + 2.72 = 35.0$. Although 316 has less chromium than 304, its molybdenum places it well ahead.

## How a little carbon spoils the film

When an austenitic steel stays for some time between about $500$ and $800^\circ\mathrm{C}$, for instance beside a weld, chromium carbide $\mathrm{Cr_{23}C_6}$ forms on the grain boundaries. The steel is then **sensitised**. How much chromium does this take? With molar masses $52.00\unit{g/mol}$ for chromium and $12.01\unit{g/mol}$ for carbon, the mass ratio in the carbide is

$$
q = \frac{23\cdot52.00}{6\cdot12.01} = 16.6 .
$$

A steel with $0.06\%$ carbon can lose at most $16.6\cdot0.06 = 1.0\%$ chromium. From $18\%$ this leaves $17\%$, which seems harmless. The mistake is to average over the whole grain. Carbon is a small interstitial atom and arrives from far away, while chromium moves by the much slower vacancy mechanism of [solid-state diffusion](solid-state-diffusion.md). The carbide must take its chromium from close by.

Estimate the effect with a simple model. Each boundary loses chromium in a band of width $w$ on both sides. For grains with mean intercept length $\ell$, the boundary area per unit volume is $2/\ell$, so the bands occupy the volume fraction

$$
\phi = \frac{2}{\ell}\cdot2w = \frac{4w}{\ell} \qquad (w \ll \ell) .
$$

If the content in the bands falls by $\Delta c_\mathrm{Cr}$, the steel as a whole gives up $\phi\,\Delta c_\mathrm{Cr}$ of chromium, and this needs the carbon content

$$
c_\mathrm{C} = \frac{\phi\,\Delta c_\mathrm{Cr}}{q} .
$$

With $w = 0.5\unit{\mu m}$ and $\ell = 50\unit{\mu m}$, $\phi = 0.04$. To fall from $18\%$ to $8\%$, below the limit for a good film, takes only $c_\mathrm{C} = 0.04\cdot10/16.6 = 0.024\%$ carbon. The steel with $0.06\%$ has more than enough. Corrosion then follows the boundaries, and grains can fall out of a metal that has lost little weight.

The model suggests the remedies:

- **Less carbon.** Low-carbon grades such as 304L contain at most about $0.03\%$, close to the estimate, and with so little carbon the carbide also takes much longer to form.
- **A stronger carbide former.** Titanium carbide TiC needs $47.87/12.01 = 4.0$ times the mass of carbon, and leaves the chromium in solution. In practice more is added, because titanium also combines with nitrogen.
- **Heat treatment.** Heating to about $1050^\circ\mathrm{C}$ dissolves the carbides, and rapid cooling prevents their return.

## Checks, mistakes and limits

- **Dimensions and limits.** $\phi$ is a length over a length. As $c_\mathrm{C} \to 0$ no band can form. Larger grains have less boundary, so the same carbon depletes a wider or deeper band.
- **The model is crude.** A real profile is smooth, not a step, and its width depends on time and temperature. For a triangular profile with the same width and minimum, half the carbon is enough.
- **"Stainless steel does not corrode."** It does so in chlorides, in reducing acids and in crevices without oxygen. Austenitic grades can also crack under tension in hot chloride solutions.
- **"If a magnet sticks, it is not stainless."** Ferritic, martensitic and duplex grades are magnetic, and cold work can make 304 slightly magnetic by turning some austenite into martensite.
- **Counting total chromium.** Only chromium *in solution* builds the film. In a martensitic steel with high carbon, a good part of it can be locked in carbides.
- **More alloying is not free of cost.** With much chromium and molybdenum, brittle intermetallic phases can form between about $600$ and $950^\circ\mathrm{C}$, so such steels must be cooled quickly.

The choice among families is an exercise in [materials selection](../mechanical-behaviour/materials-selection.md), and other defences are described under [corrosion protection](corrosion-protection.md).
