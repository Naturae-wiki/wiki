---
id: botany/plant-physiology/c4-and-cam-photosynthesis
title: "C4 and CAM photosynthesis"
summary: "Two ways to concentrate carbon dioxide around rubisco, in space and in time, and where each one pays."
prerequisites: [botany/plant-physiology/stomata, biochemistry/metabolism/photosynthesis]
tags: [c4-photosynthesis, cam, photorespiration, rubisco, water-use-efficiency]
aliases: [fotosintesi C4, metabolismo acido delle crassulacee, piante CAM]
references:
  - title: "How Do Environmental Conditions Modulate the Ecophysiological and Biochemical Responses of C3, C4, and CAM Plants in Different Cropping Systems?"
    author: "Lady Daiane Costa de Sousa Martins et al."
    url: "https://doi.org/10.3390/plants15223542"
    license: "CC-BY-4.0"
    note: "Photorespiration, C4 cell roles and two extra ATP per carbon dioxide, four phases of CAM, facultative CAM, heat risk behind closed stomata."
  - title: "Advancements in photosynthetic efficiency: Pathways, regulation, and biotechnological applications for enhancing crop productivity"
    author: "Tanveer Alam Khan, Sunil Mundra, Mayank Anand Gururani"
    url: "https://doi.org/10.1080/15592324.2025.2596483"
    license: "CC-BY-4.0"
    note: "Phosphoglycolate salvage through chloroplasts, peroxisomes and mitochondria, release of carbon dioxide and ammonia, repeated evolution of C4."
  - title: "Exploring the Relationship between Crassulacean Acid Metabolism (CAM) and Mineral Nutrition with a Special Focus on Nitrogen"
    author: "Paula Natália Pereira, John C. Cushman"
    url: "https://doi.org/10.3390/ijms20184363"
    license: "CC-BY-4.0"
    note: "Night fixation and vacuolar malate, decarboxylating enzymes, starch and sugars as source of PEP, facultative CAM."
  - title: "Photorespiration: The Futile Cycle?"
    author: "Xiaoxiao Shi, Arnold Bloom"
    url: "https://doi.org/10.3390/plants10050908"
    license: "CC-BY-4.0"
    note: "3.5 ATP and 2 NADPH per oxygenation against 3 ATP and 2 NADPH per carboxylation; ratio of oxygenation to carboxylation as twice Gamma* over C; ammonia release."
  - title: "Uncertainty in measurements of the photorespiratory CO2 compensation point and its impact on models of leaf photosynthesis"
    author: "Berkley J. Walker et al."
    url: "https://doi.org/10.1007/s11120-017-0369-8"
    license: "CC-BY-4.0"
    note: "Gamma* in tobacco, soybean and wheat: 3.6 to 4.5 Pa at 25 °C (about 36 to 45 ppm), rising with temperature, dependent on method."
  - title: "C4 carbon fixation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/C4_carbon_fixation"
    license: "CC-BY-SA-4.0"
    note: "Share of species and of land carbon fixation, number of origins, crops, subtypes, PEP remade via AMP, single-cell C4, water lost per carbon dioxide in C3 and C4 grasses at 30 °C."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Rubisco, the enzyme that brings carbon dioxide into the Calvin cycle, also reacts with oxygen. The mistake becomes expensive when a leaf is warm and its internal carbon dioxide is low, which is what happens when [stomata](stomata.md) narrow in dry air. C4 and CAM plants run a pump in front of rubisco. A second enzyme, blind to oxygen, captures the carbon first, and the carbon is then released next to rubisco at a high concentration. In **C4** plants capture and release happen in two places; in **CAM** plants they happen at two times of day. The pump costs ATP, so it is an advantage in some climates and a burden in others.

## The problem: rubisco's second reaction

Plants that use rubisco directly are called **C3**, because the first stable product, 3-phosphoglycerate, has three carbons. When rubisco takes up $\mathrm{O_2}$ instead of $\mathrm{CO_2}$, ribulose 1,5-bisphosphate splits into one 3-phosphoglycerate and one 2-phosphoglycolate. The second product has two carbons, inhibits other enzymes and is useless to the Calvin cycle. **Photorespiration** salvages it through chloroplasts, peroxisomes and mitochondria: two phosphoglycolates (four carbons) become one 3-phosphoglycerate (three carbons), with the release of one $\mathrm{CO_2}$ and one ammonia, which must be captured again.

So, in the standard accounting, each oxygenation loses half a $\mathrm{CO_2}$. Let $\phi$ be the number of oxygenations per carboxylation. The net gain per carboxylation is

$$
1 - \tfrac{1}{2}\phi .
$$

Oxygen and carbon dioxide compete for the same site, so at fixed oxygen $\phi$ is inversely proportional to the carbon dioxide concentration $C$. Call $\Gamma^*$ the concentration at which the net gain is zero, that is $\phi = 2$. Then

$$
\phi = \frac{2\,\Gamma^*}{C}.
$$

$\Gamma^*$ rises with temperature, for two reasons: rubisco discriminates less well between the gases when warm, and $\mathrm{CO_2}$ loses solubility faster than $\mathrm{O_2}$ does. A typical value for C3 leaves in air is about $43$ parts per million (ppm) at 25 °C; measurements range from about 36 to 45, depending on the method and the species. With an internal concentration of $280\unit{ppm}$ this gives $\phi = 0.31$: about three oxygenations for every ten carboxylations, and 15% of the carbon fixed is released again.

## C4: a pump between two cells

In most C4 leaves the veins are ringed by large **bundle-sheath cells**, themselves surrounded by **mesophyll cells**. This wreath is called *Kranz anatomy*. The steps are:

1. **Capture.** In the mesophyll, $\mathrm{CO_2}$ is hydrated to bicarbonate, and *phosphoenolpyruvate carboxylase* (PEP carboxylase) joins it to PEP, a three-carbon acid. The product, oxaloacetate, has four carbons, hence the name. The enzyme does not react with oxygen and works well at low $\mathrm{CO_2}$.
2. **Transport.** Oxaloacetate is converted to malate or aspartate, which diffuses into the bundle sheath through plasmodesmata.
3. **Release.** A decarboxylase frees $\mathrm{CO_2}$ there. Three enzymes can do this, and species differ in which one dominates.
4. **Refixation.** Rubisco, largely confined to the bundle sheath, meets a high $\mathrm{CO_2}$ concentration and rarely takes up oxygen.
5. **Return.** A three-carbon acid goes back to the mesophyll, where PEP is remade. This step splits ATP to AMP, which costs the equivalent of **two ATP**.

A C4 leaf therefore needs $3 + 2 = 5$ ATP and 2 NADPH per $\mathrm{CO_2}$, if nothing leaks. In reality some $\mathrm{CO_2}$ escapes from the bundle sheath and has to be pumped again.

![Two diagrams. Left, C4 by day: a mesophyll cell fixes CO₂ with PEP carboxylase into a C₄ acid, which moves to a bundle-sheath cell and releases concentrated CO₂ for rubisco; a C₃ acid returns and PEP is remade at a cost of 2 ATP. Right, CAM: one cell fixes CO₂ at night with stomata open and stores malic acid in the vacuole; by day the acid releases CO₂ behind mostly shut stomata.](../../../figures/botany/plant-physiology/c4-in-space-cam-in-time.svg)

## CAM: a pump between night and day

**Crassulacean acid metabolism** is named after the stonecrop family, Crassulaceae. It is also found in cacti, agaves, pineapple and many orchids. It uses the same first enzyme, but within one cell. The day is usually divided into four phases:

1. **Night.** Stomata are open. PEP, made from stored starch or sugar, is carboxylated, and the resulting malic acid accumulates in the vacuole.
2. **Early morning.** A short transition in which both enzymes may fix outside $\mathrm{CO_2}$.
3. **Most of the day.** Stomata are shut. Malic acid leaves the vacuole and is decarboxylated, and rubisco refixes the $\mathrm{CO_2}$ in the light at a high internal concentration.
4. **Late afternoon.** The acid is used up. If water is available, stomata may reopen and the leaf behaves like a C3 leaf.

CAM is a matter of degree. *Facultative* species use C3 photosynthesis when well watered and switch to CAM under drought or salt.

The vacuole sets a limit. Suppose a leaf takes up $5\unit{\mu mol.m^{-2}.s^{-1}}$ for ten hours. That is $5\times10^{-6}\times 36\,000 = 0.18\unit{mol/m^2}$ of $\mathrm{CO_2}$, and as much malic acid. If the vacuoles hold $2.4\unit{L}$ of water per square metre, a layer $2.4\unit{mm}$ thick, the acid rises by $75\unit{mmol/L}$. A thin leaf could not store that much. This is one reason why strong CAM goes with succulent tissue. A C3 leaf fixing $15\unit{\mu mol.m^{-2}.s^{-1}}$ over a ten-hour day gains $0.54\unit{mol/m^2}$, three times as much.

## Where C4 pays: counting photons

The [light reactions](../../biochemistry/metabolism/photosynthesis.md) give 2 NADPH and $18/7 = 2.57$ ATP for 8 photons in linear flow. Extra ATP can come from cyclic flow: one photon moves one electron, which carries 2 protons, and an ATP needs $14/3$ protons, so an ATP costs $7/3$ photons.

**C4 leaf.** The missing ATP is $5 - 18/7 = 17/7$, so the cost is

$$
8 + \frac{17}{7}\times\frac{7}{3} = 13.7 \ \text{photons per}\ \mathrm{CO_2}.
$$

**C3 leaf.** A carboxylation costs 3 ATP and 2 NADPH. An oxygenation, with its salvage and the recapture of ammonia, costs 3.5 ATP and 2 NADPH. Per carboxylation the leaf needs $2 + 2\phi$ NADPH, which take $8(1+\phi)$ photons and bring $\tfrac{18}{7}(1+\phi)$ ATP. The missing ATP is

$$
3 + 3.5\phi - \tfrac{18}{7}(1+\phi) = \tfrac{3}{7} + \tfrac{13}{14}\phi ,
$$

which costs $1 + \tfrac{13}{6}\phi$ photons. Dividing by the net gain,

$$
n_\text{C3} = \frac{9 + \tfrac{61}{6}\phi}{1 - \tfrac{1}{2}\phi}.
$$

Without oxygenation, $\phi \to 0$, the C3 leaf needs 9 photons and wins easily: the pump is pure cost. At $\phi = 2$ the cost becomes infinite, as it should when there is no net gain. The two costs are equal at $\phi = 14/51 = 0.27$. For $280\unit{ppm}$ this means $\Gamma^* = 38\unit{ppm}$, reached at about 23 °C.

![Photons needed per net CO₂ against leaf temperature. The C₄ line is flat at 13.7. The C₃ curves rise with temperature: at 180 ppm of internal CO₂ (dotted) the curve crosses the C₄ line at 15 °C, at 280 ppm (solid) at 23 °C, at 560 ppm (dashed) at 37 °C. Left of each crossing C₃ is cheaper, right of it C₄ is.](../../../figures/botany/plant-physiology/photon-cost-c3-c4-temperature.svg)

The model is idealised. It neglects leaks, other uses of light, and any change of internal $\mathrm{CO_2}$ with temperature, so the crossing points are only indicative. The direction is robust: warmth and low $\mathrm{CO_2}$ favour C4, cool conditions and high $\mathrm{CO_2}$ favour C3. In bright light, when photons are plentiful, C4 leaves gain in another way: rubisco works near its full speed, so less of it is needed.

## Water: a second gain

From the stomatal equations, the water lost per $\mathrm{CO_2}$ gained is $1.6\,(w_i-w_a)/(c_a-c_i)$. Take $c_a = 420\unit{ppm}$ and assume plausible values for the rest:

| Leaf | Conditions | $w_i - w_a$ | $c_a - c_i$ | Water per $\mathrm{CO_2}$ |
|---|---|---|---|---|
| C3 | day, 30 °C, 40% humidity | 0.0251 | 140 ppm | 290 |
| C4 | day, the same air | 0.0251 | 270 ppm | 150 |
| CAM | night, 15 °C, 70% humidity | 0.0051 | 200 ppm | 40 |

C4 leaves save water because the pump holds $c_i$ low, which steepens the inward gradient. CAM leaves save it because night air is cooler and closer to saturation. Published values for grasses at 30 °C are 833 molecules for C3 and 277 for C4. These are higher, and their ratio is 3.0 rather than 1.9. Both depend strongly on the dryness of the air and on $c_i$, so compare such numbers only under equal conditions.

## Who uses them

C4 plants are about 3% of known plant species but do an estimated 23% of the carbon fixation on land. Many are grasses of warm, open places, among them maize, sugar cane, sorghum and several millets. The pathway arose from C3 ancestors at least 62 times, in 19 families of flowering plants. Its enzymes already exist in C3 plants with other tasks; what changed was mostly where and how strongly they are expressed.

## Common mistakes and limits

- **"C4 plants do not use rubisco or the Calvin cycle."** They do. PEP carboxylase only delivers carbon; the net gain in sugar comes from the Calvin cycle.
- **"C4 is simply better."** In cool or shaded places its extra ATP is a handicap, and C3 species, most of the flora, usually dominate there.
- **"C4 plants are drought-proof."** They use less water per carbon, but many need a good supply, and severe drought stops them too.
- **"CAM plants fix carbon in the dark, without light."** The night step only stores $\mathrm{CO_2}$ as acid. The Calvin cycle then runs mainly by day.
- **"Closed stomata are free of risk."** A leaf that does not transpire is not cooled by evaporation, and extreme heat can damage CAM plants.
- **"C4 always needs two cell types."** A few species run the cycle between two regions of a single cell.

## Connections

The page joins the trade of water for carbon in [stomata](stomata.md) with the ATP and NADPH budget of [photosynthesis](../../biochemistry/metabolism/photosynthesis.md). The arrangement of veins and mesophyll that C4 plants modify is described in [leaves](../plant-structure/leaves.md).
