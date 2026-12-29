---
id: hydrology/water-quality/water-quality-parameters
title: "Water quality parameters"
summary: "Temperature, pH, conductivity, turbidity, dissolved solids, nutrients and pathogens as measures of water quality."
prerequisites: [environmental-chemistry/water-and-carbon/water-hardness-and-treatment]
tags: [water-quality, monitoring, conductivity]
aliases: [Parametri di qualità dell'acqua, Indicatori di qualità delle acque]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Water quality"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Water_quality"
    license: "CC-BY-SA-4.0"
    note: "Quality depends on use; lists of physical, chemical and biological indicators; which are measured on site; sampling problems, blanks and spikes, EPT insects."
  - title: "Water Resources Data 2004: Definition of Terms"
    author: "U.S. Geological Survey"
    url: "https://water.usgs.gov/ADR_Defs_2004.pdf"
    license: "public-domain"
    note: "Dissolved solids 55-75% of specific conductance, factor 0.4917 for bicarbonate, turbidity units, bacteria counted as colonies per 100 mL at 44.5 C."
  - title: "Specific Conductance (Techniques and Methods 9-A6.3)"
    author: "U.S. Geological Survey"
    url: "https://pubs.usgs.gov/tm/09/a6.3/tm9-a6_3.pdf"
    license: "public-domain"
    note: "Temperature compensation formula and coefficients."
  - title: "Specific Conductance: Theoretical Considerations (Water-Supply Paper 2311)"
    author: "U.S. Geological Survey"
    url: "https://pubs.usgs.gov/wsp/2311/report.pdf"
    license: "public-domain"
    note: "Limiting equivalent conductances of the ions at 25 C."
  - title: "National Primary Drinking Water Regulations"
    author: "U.S. Environmental Protection Agency"
    url: "https://www.epa.gov/ground-water-and-drinking-water/national-primary-drinking-water-regulations"
    license: "public-domain"
    note: "US limits for nitrate and nitrite as nitrogen, and turbidity of filtered water (page as read in December 2026)."
  - title: "Secondary Drinking Water Standards"
    author: "U.S. Environmental Protection Agency"
    url: "https://www.epa.gov/sdwa/secondary-drinking-water-standards-guidance-nuisance-chemicals"
    license: "public-domain"
    note: "pH 6.5-8.5, dissolved solids 500 mg/L, chloride and sulfate 250 mg/L."
---

"Is this water good?" has no answer until we say what the water is for. A stream full of trout may be unsafe to drink, and distilled water, harmless in a glass, is no home for the trout. Water quality is therefore described by a list of measurable properties, each of which is then compared with what a given use requires. Some are physical, such as temperature and cloudiness; some chemical, such as acidity and dissolved salts; some biological, such as the presence of bacteria from faeces. A few of them can be read in seconds by a probe in the river, and they often reveal that something has changed before a laboratory finds out what.

## Temperature, pH and turbidity

**Temperature** controls the others. Warm water dissolves less oxygen, chemical reactions and microbial growth usually go faster in it, and many organisms live only within a certain range. It has to be measured on the spot, because a sample drifts towards the temperature of the air.

**pH** is $-\log_{10}a_{\mathrm{H^+}}$, where $a_{\mathrm{H^+}}$ is the [activity of hydrogen ions](../../general-chemistry/equilibrium-acids-and-bases/ph-and-autoionisation-of-water.md). One unit is a factor of ten. In many natural waters it is set by dissolved carbon dioxide and the bicarbonate that comes from weathered rock. The bicarbonate acts as a buffer; the capacity to neutralise acid is the *alkalinity*. pH decides in which form many substances occur: ammonium, $\mathrm{NH_4^+}$, turns into the more toxic ammonia, $\mathrm{NH_3}$, as it rises, and many metals dissolve more readily as it falls.

**Turbidity** is cloudiness, measured by the light that a sample scatters at $90^\circ$ to a beam. The scale is fixed by a standard suspension of formazin. Results are in NTU when the light is white and in FNU when it is near infrared. These are optical units and not a concentration. The same mass of clay scatters differently from the same mass of sand, so turbidity gives the mass of *suspended solids* (in $\mathrm{mg/L}$, found by filtering and weighing) only after a calibration at the site.

## Conductivity and dissolved solids

Dissolved salts split into ions, and ions carry current. The electrical conductivity $\kappa$ is therefore a quick measure of the salt content. For ions $i$ with equivalent concentration $c_i$ (millimoles of charge per litre, $\mathrm{meq/L}$), the [independent motion of ions](../../physical-chemistry/electrochemistry/ionic-conductivity.md) in a dilute solution gives

$$
\kappa=\sum_i\lambda_i\,c_i ,
$$

where $\lambda_i$ is the equivalent conductance. With $\lambda_i$ in $\mathrm{\mu S\,cm^{-1}}$ per $\mathrm{meq/L}$, $\kappa$ comes out in $\mathrm{\mu S/cm}$. In this approximation each ion moves as if the others were absent.

Conductivity rises with temperature, since warmer water is less viscous. To compare measurements, they are referred to $25\,^\circ\mathrm{C}$ and called **specific conductance**:

$$
\kappa_{25}=\frac{\kappa_t}{1+a\,(t-25)},\qquad a\approx0.02\ \mathrm{^\circ C^{-1}} .
$$

A reading of $300\ \mathrm{\mu S/cm}$ at $10\,^\circ\mathrm{C}$ thus corresponds to $300/(1-0.30)\approx430\ \mathrm{\mu S/cm}$. Omitting the correction would give an error of $30\%$.

**Total dissolved solids** (TDS) is the mass of dissolved matter per litre, traditionally the residue left after evaporating a filtered sample. During drying, bicarbonate turns into carbonate and loses carbon dioxide and water, so in a sum of ions its mass is multiplied by $0.4917$. In practice TDS in $\mathrm{mg/L}$ is commonly between $0.55$ and $0.75$ times the specific conductance in $\mathrm{\mu S/cm}$. The factor depends on which ions are present.

## Worked example: checking an analysis

A laboratory reports the following for a river, with the limiting values of $\lambda$ at $25\,^\circ\mathrm{C}$:

| Ion | $\mathrm{mg/L}$ | $\mathrm{meq/L}$ | $\lambda$ | $\lambda c$ |
|---|---|---|---|---|
| $\mathrm{Ca^{2+}}$ | 40.1 | 2.0 | 59.5 | 119 |
| $\mathrm{Mg^{2+}}$ | 9.7 | 0.8 | 53.1 | 42 |
| $\mathrm{Na^{+}}$ | 16.1 | 0.7 | 50.1 | 35 |
| $\mathrm{HCO_3^-}$ | 158.7 | 2.6 | 44.5 | 116 |
| $\mathrm{SO_4^{2-}}$ | 24.0 | 0.5 | 80.0 | 40 |
| $\mathrm{Cl^-}$ | 14.2 | 0.4 | 76.4 | 31 |

*First check: charge.* Water is electrically neutral. Cations add up to $2.0+0.8+0.7=3.5\ \mathrm{meq/L}$ and anions to $2.6+0.5+0.4=3.5\ \mathrm{meq/L}$. The analysis is consistent. A large imbalance would point to an error or to an ion that was not measured.

*Second check: conductance.* The last column adds up to $383\ \mathrm{\mu S/cm}$. This is an upper estimate, since at finite concentration ions slow each other down; a measured value somewhat lower is expected, and a value of $600$ would mean that something is missing.

*Third check: dissolved solids.* With the bicarbonate reduced to $158.7\times0.4917=78\ \mathrm{mg/L}$, the sum is $182\ \mathrm{mg/L}$, and $182/383=0.48$. This is a little below the usual range, as it should be when the denominator is overestimated and silica, which carries no charge, has not been counted.

![Contribution of each ion to the conductance in the worked example, from the limiting equivalent conductances at 25 °C.](../../../figures/hydrology/water-quality/conductance-by-ion.svg)

## Nutrients and organic matter

Nitrogen and phosphorus feed algae and aquatic plants. In excess, from fertiliser, manure or sewage, they cause dense growth, whose later decay consumes oxygen: this is **eutrophication**. The main dissolved forms are nitrate, nitrite, ammonium and orthophosphate.

Results may be expressed as the ion or as the element, and confusing the two is a classic mistake. The US limit for drinking water is $10\ \mathrm{mg/L}$ of nitrate *as nitrogen*. As nitrate ion this is

$$
10\times\frac{62.0}{14.0}=44\ \mathrm{mg/L}.
$$

Organic matter is measured by the oxygen that it takes to break it down, either by microbes (*biochemical oxygen demand*) or by a strong oxidant (*chemical oxygen demand*). Its effect on a river is the subject of [dissolved oxygen in rivers](dissolved-oxygen-in-rivers.md).

## Pathogens and living indicators

Viruses, bacteria and protozoa that cause disease are many, often scarce and difficult to detect one by one. Routine tests look instead for **indicator organisms** that live in the gut of warm-blooded animals, above all *Escherichia coli*. Their presence points to faecal contamination, usually recent, and therefore to possible pathogens. In a common method, a measured volume is filtered, the membrane is incubated on a selective medium at $44.5\,^\circ\mathrm{C}$ for about a day, and the colonies are counted. The result is in colonies per $100\ \mathrm{mL}$.

Counting has a statistical limit. If cells are scattered at random, the count follows a Poisson distribution, and $36$ colonies carry an uncertainty of about $\sqrt{36}=6$. A sample with zero colonies does not prove that the river has none. Nor do indicators match all pathogens: some protozoa and viruses survive longer than *E. coli*.

Communities of animals tell a longer story. The larvae of mayflies, stoneflies and caddisflies are generally sensitive to pollution. Finding many kinds of them suggests that conditions have been good for months, whereas a probe describes one moment.

## Sampling, limits and common mistakes

Temperature, pH, dissolved oxygen, conductivity and turbidity are best read in the water itself. A bottle begins to change as soon as it is filled: gases escape or enter, microbes go on living, particles settle. Samples for the laboratory are cooled or preserved, and are accompanied by *blanks* (clean water that has travelled with them) and *spikes* (samples with a known addition).

Limits depend on the country and on the purpose. For comparison, US guidance for drinking water, which is not binding for these properties, gives pH 6.5 to 8.5, TDS $500\ \mathrm{mg/L}$, and $250\ \mathrm{mg/L}$ each for chloride and sulfate. After conventional filtration, the binding US rule is that turbidity must never exceed 1 NTU, and must be at most 0.3 NTU in 95% of the monthly samples. A natural river can exceed such values without being polluted, for example during a flood.

- **Trusting one sample.** Storms can bring much of the yearly pollution in a few days, so sampling must include high flows.
- **Confusing concentration with load.** The load is concentration times [discharge](../surface-water/river-discharge-measurement.md). A river carrying $5\ \mathrm{mg/L}$ at $20\ \mathrm{m^3/s}$ transports $100\ \mathrm{g/s}$, or $8.6\ \mathrm{t}$ per day. Dilution lowers the first and leaves the second unchanged.
- **Reading conductivity as a verdict.** It says how many ions there are, not which. Water with little salt can contain dangerous amounts of an uncharged pesticide.

The treatment that brings water to the required values, and the special role of calcium and magnesium, belong to [water hardness and treatment](../../environmental-chemistry/water-and-carbon/water-hardness-and-treatment.md). In coastal aquifers, conductivity and chloride give the first warning of [saltwater intrusion](../groundwater/saltwater-intrusion.md).
