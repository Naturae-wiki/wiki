---
id: environmental-chemistry/water-and-carbon/nitrogen-and-phosphorus-cycles
title: Nitrogen and phosphorus cycles
summary: How microbes move nitrogen between the air, soils and waters by fixation, nitrification and denitrification, why phosphorus cycles far more slowly through rocks, and how fertiliser runoff drives eutrophication and oxygen loss in rivers, lakes and coastal seas.
prerequisites: [inorganic-chemistry/main-group-elements/nitrogen-group]
tags: [environmental-chemistry, biogeochemistry, nitrogen-cycle, phosphorus-cycle, eutrophication]
aliases: [ciclo dell'azoto, ciclo del fosforo, eutrofizzazione]
references:
  - title: "Biology 2e, Biogeochemical Cycles"
    author: OpenStax
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66705/index.cnxml
    license: CC-BY-4.0
    note: Checked the steps and organisms of the nitrogen cycle, phosphate residence time of 20,000 to 100,000 years, phosphorus as a limiting nutrient and the dead zones figures.
  - title: "Chemistry 2e, Shifting Equilibria: Le Chatelier's Principle"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68799/index.cnxml
    license: CC-BY-4.0
    note: Checked the Haber-Bosch equilibrium, its reaction enthalpy of minus 92.2 kJ and the catalysed operating range of 400 to 500 C.
  - title: "Chemistry 2e, Precipitation and Dissolution"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68811/index.cnxml
    license: CC-BY-4.0
    note: Checked the removal of phosphate from wastewater by precipitation with calcium salts, iron(III) chloride or aluminium sulfate.
  - title: "Chemistry 2e, Solubility"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68782/index.cnxml
    license: CC-BY-4.0
    note: Checked the Henry's law constant of oxygen in water, 1.3e-3 mol/L per atm at 25 C, used for the oxygen budget example.
  - title: "Atmosphere of Earth"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Atmosphere_of_Earth
    license: CC-BY-SA-4.0
    note: Checked the mole fractions of nitrogen (78.08 percent) and oxygen (20.95 percent) in dry air.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Living matter needs nitrogen for proteins and nucleic acids and phosphorus for nucleic acids, membranes and bone. Both elements are plentiful on Earth, yet both are often scarce where organisms need them. Nitrogen is abundant as the gas $\mathrm{N_2}$, which makes up 78 percent of dry air, but the triple bond makes it useless to almost every organism until a few kinds of microbe, or an industrial plant, convert it. Phosphorus has no significant gas phase at all; it reaches living things mainly as phosphate weathered out of rocks, and it moves between land and sea on geological timescales. The picture to keep in mind is therefore two very different loops: a fast, mostly biological loop for nitrogen that runs through the air, and a slow, mostly geological loop for phosphorus that runs through rocks and sediments. Modern agriculture adds large amounts of both elements to soils, and much of the excess ends up in rivers, lakes and coastal seas.

## The nitrogen cycle as a sequence of redox steps

The clearest way to follow nitrogen is by its oxidation state, which ranges from $-3$ in ammonium and in the amino groups of organic matter to $+5$ in nitrate. Each step of the cycle is a reduction or an oxidation carried out by particular microbes, which gain energy or building material from it.

**Fixation** turns $\mathrm{N_2}$ (oxidation state 0) into ammonia ($-3$). In nature it is done by bacteria that carry the enzyme nitrogenase: cyanobacteria in lit waters, free-living soil bacteria such as *Azotobacter*, and *Rhizobium* living in the root nodules of legumes. Industrially it is done by the Haber-Bosch process,

$$
\mathrm{N_2(g) + 3\,H_2(g) \rightleftharpoons 2\,NH_3(g)}, \qquad \Delta H^\circ = -92.2\unit{kJ/mol},
$$

run over a catalyst at 400 to 500 °C and high pressure. As the [nitrogen group](../../inorganic-chemistry/main-group-elements/nitrogen-group.md) page explains, the reaction is thermodynamically favoured at room temperature and is held back only by the strength of the triple bond, which is why a catalyst, biological or industrial, is indispensable.

**Ammonification** releases ammonium from the proteins and wastes of dead organisms; bacteria and fungi do it without a change of oxidation state. **Nitrification** oxidises ammonium in two steps, first to nitrite ($+3$) by bacteria such as *Nitrosomonas*, then to nitrate ($+5$). The overall reaction is

$$
\mathrm{NH_4^+ + 2\,O_2 \rightarrow NO_3^- + 2\,H^+ + H_2O}.
$$

Nitrifiers are chemoautotrophs: they use the energy of this oxidation to fix carbon, and they need dissolved oxygen. **Denitrification** closes the loop. Where oxygen is absent, in waterlogged soils and in sediments, bacteria such as *Pseudomonas* use nitrate in place of oxygen to oxidise organic matter, and return nitrogen to the air as $\mathrm{N_2}$, with some nitrous oxide $\mathrm{N_2O}$ as a by-product. Writing organic matter as $\mathrm{CH_2O}$, a balanced form is

$$
\mathrm{5\,CH_2O + 4\,NO_3^- + 4\,H^+ \rightarrow 2\,N_2 + 5\,CO_2 + 7\,H_2O}.
$$

The electron count checks the balance: five carbon atoms go from 0 to $+4$, giving up 20 electrons, and four nitrogen atoms go from $+5$ to 0, taking up 20. Plants and algae also take up ammonium and nitrate directly (**assimilation**) and reduce nitrate back to the $-3$ state inside their cells.

![The nitrogen cycle drawn against the oxidation state of nitrogen, from minus 3 at the bottom to plus 5 at the top. Fixation, natural or by the Haber-Bosch process, brings nitrogen gas down to the minus 3 state; ammonification releases ammonium from organic matter; nitrification climbs through nitrite to nitrate; denitrification descends through nitrous oxide back to nitrogen gas.](../../../figures/environmental-chemistry/water-and-carbon/nitrogen-cycle-oxidation-states.svg)

## The phosphorus cycle

Phosphorus occurs in nature almost entirely as phosphate, in the $+5$ oxidation state, so its cycle involves no redox chemistry of the element and no exchange with the air beyond dust and aerosols. Weathering of phosphate-bearing rock releases it to soils, where plants take it up; runoff carries it to rivers and the sea, where it passes through marine food webs. Part of it sinks with dead organisms and faeces and is buried in sediments, which tectonic uplift may return to land after millions of years. The cycle is slow: an average phosphate ion stays in the ocean for between 20,000 and 100,000 years before it is buried.

Phosphate binds strongly to calcium, iron and aluminium. In soils this keeps much of it in forms that plants cannot reach; in wastewater treatment the same chemistry removes it, by precipitating it with calcium salts, iron(III) chloride or aluminium sulfate, as described under [solubility equilibria](../../general-chemistry/equilibrium-acids-and-bases/solubility-equilibria.md). Because there is no atmospheric reservoir from which microbes can draw more, phosphorus is often the nutrient that limits growth in aquatic ecosystems, although nitrogen, or both together, can limit it elsewhere. Which nutrient limits a given water is an experimental question, not one settled by the lower concentration.

## Fertiliser, eutrophication and oxygen

When nitrogen and phosphorus wash from fields and towns into waters that were short of them, algae and cyanobacteria grow far beyond the usual level. This is **eutrophication**. The algae themselves produce oxygen while they live, but when they die and sink, bacteria decompose them and consume oxygen in the deeper water, which is cut off from the air in a stratified lake or coastal sea. Fish and bottom animals that cannot escape die. Areas where this happens are called dead zones; more than 400 were known worldwide as of 2008, and the one at the mouth of the Mississippi in the Gulf of Mexico has exceeded 8,463 square miles, about 21,900 km². Combustion adds nitrogen oxides to the cycle as well, and the nitric acid formed from them contributes to [acid rain](../atmosphere-and-climate/acid-rain.md).

## Worked example: the oxygen cost of nitrification

How much oxygen does nitrification take from a river that receives ammonium, and how does that compare with what the water can hold? The overall reaction uses 2 mol of $\mathrm{O_2}$ for every mole of nitrogen, so per gram of nitrogen

$$
\frac{2\times32.00\unit{g}}{14.007\unit{g}} = 4.57\unit{g\ O_2\ per\ g\ N}.
$$

Water in equilibrium with air at 25 °C holds oxygen according to Henry's law, with $K_\text{H} = 1.3\times10^{-3}\unit{mol\,L^{-1}\,atm^{-1}}$ and an oxygen partial pressure of $0.2095\unit{atm}$:

$$
[\mathrm{O_2}] = 1.3\times10^{-3}\times0.2095 = 2.72\times10^{-4}\unit{mol/L} = 8.7\unit{mg/L}.
$$

Suppose, as an illustrative case, a stretch of river receives effluent that raises its ammonium nitrogen to $2.0\unit{mg/L}$. Full nitrification would consume $2.0\times4.57 = 9.1\unit{mg/L}$ of oxygen, slightly more than the whole saturated content. Unless the river takes up oxygen from the air as fast as the nitrifiers use it, the oxygen falls towards zero. The same reaction releases 2 mol of $\mathrm{H^+}$ per mole of nitrogen, $0.143\unit{mmol}$ per milligram, which uses up alkalinity in the sense of the [carbonate system](carbonate-system-and-ocean-acidification.md) page: $2.0\unit{mg/L}$ of ammonium nitrogen consumes $0.29\unit{mmol/L}$ of alkalinity.

**Check.** The units reduce to mass of oxygen per mass of nitrogen, and the ratio does not depend on the volume of water. The limiting case of zero ammonium gives zero demand. If the water is colder, oxygen is more soluble and the margin is a little larger, but the conclusion that a few milligrams per litre of ammonium can exhaust the oxygen is robust.

## Common misconceptions

"Plants take nitrogen from the air." Almost none do; legumes obtain it from symbiotic bacteria, and most plants depend on ammonium and nitrate in the soil. "Nitrate is the harmful form, ammonium the harmless one." In water, ammonium carries a large hidden oxygen demand because nitrifiers will oxidise it, as the example shows. "Algae use up the oxygen." Living algae produce oxygen in the light; the deficit comes from their decomposition and from respiration at night. "Phosphorus cycles like nitrogen." It has no gaseous form that microbes can tap, which is why its natural supply is slow and why removing phosphate from sewage is often the most effective defence against eutrophication of lakes.

## Connections

The redox chemistry and the inertness of $\mathrm{N_2}$ come from the [nitrogen group](../../inorganic-chemistry/main-group-elements/nitrogen-group.md) page. Nitrogen and phosphorus as limiting nutrients link to [primary production](../../ecology/ecosystems-and-biosphere/primary-production.md). The acid released by nitrification connects to the alkalinity of the [carbonate system](carbonate-system-and-ocean-acidification.md), and phosphate removal by precipitation is one of the treatment steps described in [water hardness and treatment](water-hardness-and-treatment.md). The planned page on the *global carbon cycle* shows how nutrient supply limits how much carbon living things can take up.
