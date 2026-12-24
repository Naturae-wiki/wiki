---
id: botany/plant-physiology/plant-mineral-nutrition
title: "Plant mineral nutrition"
summary: "The elements plants need, how roots take them up, and the partnerships with fungi and nitrogen-fixing bacteria."
prerequisites: [botany/plant-structure/roots]
tags: [plant-nutrition, roots, mycorrhiza, nitrogen-fixation, ion-uptake]
aliases: ["nutrizione minerale delle piante", "elementi essenziali"]
references:
  - title: "Biology 2e, Nutritional Requirements of Plants"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66603/index.cnxml
    license: CC-BY-4.0
    note: "Criteria of essentiality, list of macronutrients and micronutrients, carbon, oxygen and hydrogen shares of dry mass, deficiency symptoms."
  - title: "Biology 2e, Nutritional Adaptations of Plants"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66605/index.cnxml
    license: CC-BY-4.0
    note: "Nitrogenase equation, rhizobia and nodules, depletion zones, two types of mycorrhiza, up to 20% of plant carbon to the fungus."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most of the dry mass of a plant comes from air and water: carbon, oxygen and hydrogen make up about 96% of it. The small remainder comes mostly from the soil, and it often decides how much the plant can grow. The difficulty is seldom that the soil lacks an element altogether. The element may be dissolved at very low concentration, move too slowly, or be in a chemical form that roots cannot use. Much of plant nutrition is about these three obstacles.

## Which elements are essential

An element is **essential** if the plant cannot complete its life cycle without it, if no other element can replace it, and if it takes part directly in the plant's metabolism or structure. The test is made by growing plants in water with a known mixture of salts and leaving out one element at a time.

**Macronutrients** are needed in large amounts. Besides carbon, hydrogen and oxygen they are:

- **nitrogen**, in proteins, nucleic acids and chlorophyll;
- **phosphorus**, in nucleic acids, phospholipids and ATP;
- **potassium**, which stays a dissolved ion and serves turgor and enzyme activity;
- **sulfur**, in the amino acids cysteine and methionine;
- **calcium**, in cell walls and in signalling;
- **magnesium**, at the centre of chlorophyll and with ATP in many enzymes.

**Micronutrients** are needed in traces, often as parts of enzymes: iron, manganese, zinc, copper, molybdenum, nickel, boron and chlorine. Lists differ at the edges. Sodium, silicon and cobalt help some plants or are required by some, but have not been shown to be essential for all.

Where a deficiency appears tells whether the element can move. Nitrogen, potassium and magnesium are exported from old leaves to growing ones, so the **old leaves** turn yellow first. Iron and calcium move poorly once deposited, so the **young tissues** suffer first.

## From the soil to the root surface

Roots absorb dissolved ions. Clay and humus carry mostly negative charge, so they hold cations such as $\mathrm{K^+}$, $\mathrm{Ca^{2+}}$ and $\mathrm{NH_4^+}$, which can be exchanged for protons or other cations. Nitrate, an anion, is held weakly and is easily washed out. Phosphate is an anion too, but it binds to iron and aluminium oxides or precipitates with calcium, so very little stays in solution.

An ion reaches the root in two main ways: carried by the water that the plant transpires (**mass flow**), or by **diffusion** when uptake has lowered the concentration near the root. Compare the two for a crop.

**Worked example.** A crop makes $10\,000\ \unit{kg}$ of dry matter per hectare, with 1.5% nitrogen and 0.2% phosphorus, and transpires $300\ \unit{kg}$ of water per kilogram of dry matter. It needs $150\ \unit{kg}$ of nitrogen and $20\ \unit{kg}$ of phosphorus, and draws $3\times10^{6}$ litres of water. For mass flow to supply everything, the soil solution would have to contain

$$
\frac{150\times10^{6}\ \unit{mg}}{3\times10^{6}\ \unit{L}} = 50\ \unit{mg/L}\ \text{of N},
\qquad
\frac{20\times10^{6}\ \unit{mg}}{3\times10^{6}\ \unit{L}} = 6.7\ \unit{mg/L}\ \text{of P}.
$$

The first value is possible in a fertilised soil. The second is not usual: if the solution holds $0.05\ \unit{mg/L}$ of phosphorus, a reasonable order of magnitude, the water brings only $0.15\ \unit{kg}$, under 1% of the need. The rest must arrive by diffusion, and be released from the solid as the solution is depleted.

## Why phosphate runs out next to the root

Treat the root surface as a flat sink that takes every ion arriving. The concentration at distance $x$ after time $t$ is

$$
\frac{C}{C_0} = \operatorname{erf}\!\left(\frac{x}{2\sqrt{Dt}}\right),
$$

where $D$ is the effective diffusion coefficient in soil, which includes the delay from binding. Half the initial value is found at $x_{1/2} = 0.95\sqrt{Dt}$. Take $D = 5\times10^{-10}\ \unit{m^2/s}$ for nitrate, $D = 10^{-13}\ \unit{m^2/s}$ for phosphate, and $t = 10$ days $= 8.64\times10^{5}\ \unit{s}$. Then $x_{1/2}$ is about $20\ \unit{mm}$ for nitrate and $0.28\ \unit{mm}$ for phosphate.

![Calculated concentration near a root after ten days of uptake, against distance on a logarithmic scale. Phosphate (solid curve) is depleted only in the first millimetre, while nitrate (dashed curve) is drawn from centimetres away. The bars below show that root hairs reach past the distance where phosphate has fallen to half, and that fungal hyphae go far beyond it.](../../../figures/botany/plant-physiology/nutrient-depletion-around-a-root.svg)

A root can therefore draw nitrate from the soil between roots, but it empties a thin sleeve of phosphate and then starves beside a full supply. More transporters would not help. More explored volume does: new roots, root hairs, or the hyphae of a fungus. The model is flat and assumes a perfect sink; around a real cylindrical root the profile differs, but the contrast between the ions stays.

## Across the membrane

Most ions must enter a living cell before they reach the xylem, because the [Casparian strip](../plant-structure/roots.md) blocks the path through the walls. Uptake is powered by proton pumps, which use ATP to export $\mathrm{H^+}$. This leaves the inside negative, often by more than $100\ \unit{mV}$, and the outside more acidic.

Cations are pulled in by the voltage. At $-120\ \unit{mV}$ and 298 K, potassium would be at equilibrium with a ratio

$$
\frac{c_{\text{in}}}{c_{\text{out}}} = \exp\!\left(\frac{F \times 0.12}{RT}\right) \approx 107,
$$

so accumulation a hundredfold can occur through a channel, paid for indirectly by the pump. When the soil solution is very dilute, this is not enough and potassium is carried in together with protons.

Anions are pushed out by the same voltage. To bring nitrate from $0.1$ to $5\ \unit{mol/m^3}$ costs $RT\ln 50 + 0.12F = 21.3\ \unit{kJ/mol}$. A proton moving from pH 5.5 outside to 7.2 inside releases $2.303\,RT \times 1.7 + 0.12F = 21.3\ \unit{kJ/mol}$. One proton would only just balance the cost; two release $42.6\ \unit{kJ/mol}$ and drive uptake with a margin. Nitrate is indeed taken up with about two protons. Uptake therefore needs respiration, and this is why roots in waterlogged soil, short of oxygen, absorb badly even among plentiful nutrients.

## Mycorrhizae: longer reach through fungi

In a **mycorrhiza** a fungus lives in or on the root and extends into the soil. The plant receives mainly phosphate, with zinc, copper and some nitrogen; the fungus receives sugars and, in the arbuscular type, lipids, up to about 20% of the carbon fixed by the plant.

- **Arbuscular mycorrhizae** are found in most land plant species. Hyphae enter the root cortex and form branched arbuscules inside the cell walls, but outside the plasma membrane, of cortical cells.
- **Ectomycorrhizae** occur in many forest trees, such as pines, birches and oaks. The fungus forms a sheath around the root tip and grows between the cells.

The gain is geometric. For the same volume of tissue, length goes as $1/d^2$. One cubic centimetre makes $32\ \unit{m}$ of root $0.2\ \unit{mm}$ thick, or about $140\ \unit{km}$ of hypha $3\ \unit{\mu m}$ thick, over four thousand times more. Hyphae also enter pores too narrow for a root. The partnership has a price, and in soil rich in phosphate many plants reduce colonisation.

## Nitrogen fixation: a gas turned into ammonia

Nitrogen gas is abundant around every plant, but plants have no enzyme that can break its triple bond. Some bacteria and archaea have one, **nitrogenase**:

$$
\mathrm{N_2 + 8\,H^+ + 8\,e^- + 16\,ATP \longrightarrow 2\,NH_3 + H_2 + 16\,ADP + 16\,P_i}
$$

The cost is at least 8 ATP for each ammonia, besides the electrons. Oxygen inactivates nitrogenase, yet the bacteria need respiration to make the ATP. The root **nodule** of legumes resolves the conflict:

1. The root releases flavonoids; compatible **rhizobia** answer with signal molecules, the Nod factors.
2. In many legumes a root hair curls around the bacteria, which enter through an infection thread, while cortical cells divide to form the nodule.
3. The bacteria are released into plant cells, each group wrapped in a plant membrane, and begin to fix nitrogen.
4. The plant supplies organic acids and makes leghaemoglobin, which carries oxygen quickly while keeping its free concentration very low.
5. Ammonia passes to the plant and is built into amino acids.

An observation supports this account: active nodules are pink inside from leghaemoglobin, and legumes given abundant nitrate usually form fewer nodules, as expected of an expensive source.

## Common mistakes and limits

- **"Plants feed on soil."** The mass comes mainly from carbon dioxide and water; the soil supplies a few per cent.
- **"Legumes fix nitrogen."** Their bacteria do. Alder and some other plants have a similar partnership with *Frankia*, a different bacterium.
- **"More fertiliser means more growth."** Growth responds to the scarcest resource, and excess salts can harm roots and pollute water.
- **"Transpiration brings all the minerals."** The phosphorus calculation shows otherwise.
- **"All plants have mycorrhizae."** Most cabbages and their relatives, for example, do not.

## Connections

The hairs, endodermis and xylem used here are described in [roots](../plant-structure/roots.md). The water stream that carries nitrate depends on *Stomata* and on *Transpiration and cohesion-tension*, and *Phloem transport* moves elements out of old leaves and feeds the symbionts with sugar.
