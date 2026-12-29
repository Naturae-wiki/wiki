---
id: environmental-chemistry/water-and-carbon/water-hardness-and-treatment
title: Water hardness and treatment
summary: Where the calcium and magnesium in natural water come from, how hardness is expressed, how it is removed by lime precipitation or ion exchange, and the main steps that turn raw river or lake water into drinking water.
prerequisites: [general-chemistry/equilibrium-acids-and-bases/solubility-equilibria, inorganic-chemistry/main-group-elements/alkaline-earth-metals]
tags: [environmental-chemistry, water-hardness, water-treatment, ion-exchange, precipitation]
aliases: [durezza dell'acqua, addolcimento dell'acqua, potabilizzazione]
references:
  - title: "Chemistry 2e, Precipitation and Dissolution"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68811/index.cnxml
    license: CC-BY-4.0
    note: Checked the Ksp values of calcium carbonate (8.7e-9) and magnesium hydroxide (8.9e-12), precipitation of magnesium by lime, and phosphate removal with lime.
  - title: "Chemistry 2e, Coupled Equilibria"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68814/index.cnxml
    license: CC-BY-4.0
    note: Checked the increased solubility of calcium carbonate in acid through the bicarbonate equilibrium, and fluoride in drinking water.
  - title: "Chemistry 2e, Colloids"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68784/index.cnxml
    license: CC-BY-4.0
    note: Checked that soaps form insoluble calcium and magnesium compounds in hard water while detergents do not, and that charged colloids can be neutralised and removed.
  - title: "Chemistry 2e, Occurrence, Preparation, and Properties of Halogens"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68839/index.cnxml
    license: CC-BY-4.0
    note: Checked that chlorine is used to kill bacteria in community water supplies and that it forms hypochlorous acid with water.
  - title: "Chemistry 2e, Occurrence, Preparation, and Properties of Transition Metals and Their Compounds"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68842/index.cnxml
    license: CC-BY-4.0
    note: Checked that ion exchange resins are used in home water softeners.
  - title: "Chemistry 2e, Coordination Chemistry of Transition Metals"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68843/index.cnxml
    license: CC-BY-4.0
    note: Checked that EDTA binds metal ions tightly through six donor atoms, forming one hexadentate complex per metal ion.
  - title: "Chemistry 2e, Formula Mass and the Mole Concept"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68700/index.cnxml
    license: CC-BY-4.0
    note: Checked that aluminium sulfate is used in water purification processes.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Rain is nearly free of dissolved salts, but water that has soaked through soil and rock picks up ions on the way. Where the rock is limestone, chalk or dolomite, the most important of these are calcium and magnesium. Water rich in them is called **hard**, from the old observation that it is hard to raise a lather with soap. Hardness is harmless to drink and is not a measure of purity, yet it matters in practice: it leaves scale in kettles, boilers and pipes and wastes soap. Removing it, and the other steps that make raw water safe to drink, are applications of the precipitation and exchange equilibria of the [alkaline earth metals](../../inorganic-chemistry/main-group-elements/alkaline-earth-metals.md). The picture to keep in mind is a cycle: carbon dioxide helps water dissolve limestone underground, and losing carbon dioxide, by heating or by adding a base, makes the calcium carbonate come back out.

## Where hardness comes from

Calcium carbonate is only sparingly soluble, with $K_\text{sp} = 8.7\times10^{-9}$ at 25 °C. Pure water would dissolve very little of it. Groundwater, however, carries carbon dioxide from the decay of organic matter in soils, and the acid converts carbonate to bicarbonate. Adding the reverse of the second ionization of carbonic acid to the solubility equilibrium gives the overall weathering reaction

$$
\mathrm{CaCO_3(s) + CO_2(aq) + H_2O(l) \rightleftharpoons Ca^{2+}(aq) + 2\,HCO_3^-(aq)}.
$$

More dissolved carbon dioxide pushes the reaction to the right, so water percolating through limestone can carry far more calcium than the bare solubility product suggests. Dolomite, $\mathrm{CaMg(CO_3)_2}$, supplies magnesium in the same way, and gypsum supplies calcium with sulfate. The [carbonate system](carbonate-system-and-ocean-acidification.md) page treats the acid-base side of these equilibria in detail.

Two kinds of hardness are distinguished by what happens on heating. When water is warmed, carbon dioxide escapes, the equilibrium above runs to the left, and calcium carbonate precipitates as scale:

$$
\mathrm{Ca^{2+}(aq) + 2\,HCO_3^-(aq) \rightarrow CaCO_3(s) + CO_2(g) + H_2O(l)}.
$$

The part of the hardness that is balanced by bicarbonate can be removed in this way and is called **temporary** (or carbonate) hardness. Calcium and magnesium balanced by sulfate or chloride stay in solution on boiling and form **permanent** hardness.

## How hardness is measured and expressed

Total hardness is the sum of the molar concentrations of the divalent cations, chiefly $\mathrm{Ca^{2+}}$ and $\mathrm{Mg^{2+}}$. Because waters contain different mixtures, it is customary to express the total as the mass of calcium carbonate that would contain the same number of moles of divalent cation, in milligrams per litre "as $\mathrm{CaCO_3}$". With a molar mass of $100.09\unit{g/mol}$, a total of $1\unit{mmol/L}$ of $\mathrm{Ca^{2+}}$ plus $\mathrm{Mg^{2+}}$ is $100\unit{mg/L}$ as $\mathrm{CaCO_3}$. In the laboratory the divalent ions can be found by titration with a chelating agent such as EDTA, which wraps around each metal ion and binds it one to one, with an indicator that changes colour when the last free metal ion has been taken up.

The practical effects follow from solubility. Soaps are sodium salts of long-chain fatty acids; their calcium and magnesium salts are insoluble, so in hard water the soap first precipitates as scum and only then begins to clean. Synthetic detergents with sulfate or sulfonate head groups form soluble calcium compounds, which is one reason they replaced soap for laundry.

## Softening by precipitation

Lime softening removes hardness by making the water basic enough to precipitate calcium as carbonate and magnesium as hydroxide. Slaked lime, $\mathrm{Ca(OH)_2}$, converts bicarbonate to carbonate:

$$
\mathrm{Ca^{2+} + 2\,HCO_3^- + Ca(OH)_2 \rightarrow 2\,CaCO_3(s) + 2\,H_2O}.
$$

It looks odd to remove calcium by adding calcium, but each mole of lime precipitates two moles of calcium carbonate, its own calcium and the calcium already in the water. Magnesium needs a higher pH, because $\mathrm{Mg(OH)_2}$, with $K_\text{sp} = 8.9\times10^{-12}$, precipitates only when hydroxide is plentiful; at $[\mathrm{OH^-}] = 1.0\times10^{-3}\unit{mol/L}$ the remaining magnesium can be at most $8.9\times10^{-12}/(10^{-3})^2 = 8.9\times10^{-6}\unit{mol/L}$. Permanent hardness needs sodium carbonate in addition, which supplies carbonate without bicarbonate. After softening, the water is too basic to distribute, and carbon dioxide is bubbled through it to bring the pH back down, a step called recarbonation. The same lime treatment also removes phosphate as calcium hydroxyapatite.

## Worked example: lime dose and sludge

Take, as an illustrative raw water, $2.0\unit{mmol/L}$ of $\mathrm{Ca^{2+}}$ balanced entirely by $4.0\unit{mmol/L}$ of $\mathrm{HCO_3^-}$, with no magnesium. Its hardness is $2.0\times100.09 = 200\unit{mg/L}$ as $\mathrm{CaCO_3}$, all of it temporary.

By the softening equation one mole of lime is needed per mole of calcium bicarbonate, so the dose is $2.0\unit{mmol/L}$, or $2.0\times74.09 = 148\unit{mg/L}$ of $\mathrm{Ca(OH)_2}$. The precipitate is $4.0\unit{mmol/L}$ of $\mathrm{CaCO_3}$, $400\unit{mg/L}$ of sludge, or $400\unit{kg}$ for every million litres treated. How low can the calcium go? If the softened water keeps a small excess of carbonate, say $1.0\times10^{-4}\unit{mol/L}$, the solubility product allows at most

$$
[\mathrm{Ca^{2+}}] = \frac{8.7\times10^{-9}}{1.0\times10^{-4}} = 8.7\times10^{-5}\unit{mol/L} = 3.5\unit{mg/L},
$$

a hardness of about $9\unit{mg/L}$ as $\mathrm{CaCO_3}$, against 200 before. In practice the precipitation is slower and less complete than equilibrium predicts, and real plants leave rather more.

**Check.** The units of the dose reduce to mass per volume; doubling the calcium doubles the lime and the sludge, as the stoichiometry demands. The residual depends on the excess carbonate: with no excess the residual would be fixed by the much smaller carbonate that bicarbonate supplies, and softening would be poor.

## Softening by ion exchange

Household softeners and many industrial ones use ion exchange resins: polymer beads that carry fixed negative groups, initially balanced by sodium ions. Divalent ions bind more strongly to the fixed charges than monovalent ones, so as hard water flows through,

$$
\mathrm{2\,R{-}Na + Ca^{2+}(aq) \rightleftharpoons R_2Ca + 2\,Na^+(aq)},
$$

and the same for magnesium. Each mole of calcium removed puts two moles of sodium into the water; softening the example water above by exchange would add $4.0\unit{mmol/L}$ of sodium, $92\unit{mg/L}$. When the resin is spent, a concentrated brine is passed through it; the enormous excess of sodium drives the equilibrium back to the left by Le Chatelier's principle and regenerates the beads.

## The main steps of drinking water treatment

Softening is optional; making water safe is not. Surface water carries suspended clay, organic colloids and microbes, and a typical treatment train deals with them in turn. Screens remove debris. **Coagulation** adds aluminium salts such as aluminium sulfate, whose highly charged cations and hydroxide precipitates neutralise the negative charge that keeps fine colloids apart, and gentle stirring (**flocculation**) lets them grow into flocs. These settle in large tanks, and **filtration** through beds of sand removes what remains. **Disinfection**, most often with chlorine, which forms hypochlorous acid in water, kills bacteria; a small residual is kept so that the water stays protected in the pipes. Some supplies also adjust fluoride.

![The treatment train of a typical drinking water plant, from left to right: intake and screening, coagulation and flocculation with aluminium salts, settling of the flocs, sand filtration, optional softening by lime or ion exchange shown with a dashed outline because plants place it at different points, and disinfection with chlorine before distribution.](../../../figures/environmental-chemistry/water-and-carbon/drinking-water-treatment-train.svg)

## Common misconceptions

"Hard water is dirty or unhealthy." Hardness is dissolved calcium and magnesium; it says nothing about microbes or toxic substances, and soft water can be unsafe while hard water is clean. "Boiling removes all hardness." It removes only the temporary part balanced by bicarbonate. "A softener purifies water." Ion exchange swaps calcium for sodium and does not remove other ions or microbes. "Adding lime makes water harder." Lime precipitates twice its own calcium as carbonate when bicarbonate is present.

## Connections

The equilibria come from [solubility equilibria](../../general-chemistry/equilibrium-acids-and-bases/solubility-equilibria.md) and the chemistry of the [alkaline earth metals](../../inorganic-chemistry/main-group-elements/alkaline-earth-metals.md). The acid-base side of hardness, alkalinity, is the subject of the [carbonate system](carbonate-system-and-ocean-acidification.md) page, and phosphate removal at treatment plants is the defence against eutrophication described in [nitrogen and phosphorus cycles](nitrogen-and-phosphorus-cycles.md).
