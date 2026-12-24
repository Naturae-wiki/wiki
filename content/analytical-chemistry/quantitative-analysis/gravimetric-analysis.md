---
id: analytical-chemistry/quantitative-analysis/gravimetric-analysis
title: "Gravimetric analysis"
summary: "Finding the amount of a substance by weighing a precipitate of known composition, and the conditions for a pure and complete one."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/solubility-equilibria, general-chemistry/chemical-reactions/stoichiometry]
tags: [analytical-chemistry, gravimetry, precipitation, solubility-product, stoichiometry]
aliases: ["Analisi gravimetrica", "Gravimetria", "Fattore gravimetrico"]
references:
  - title: "Chemistry 2e, Quantitative Chemical Analysis"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68716/index.cnxml"
    license: "CC-BY-4.0"
    note: "Principle of precipitation and volatilisation gravimetry, sulfate as barium sulfate. Own sample and numbers."
  - title: "Gravimetric analysis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gravimetric_analysis"
    license: "CC-BY-SA-4.0"
    note: "Desired properties of a precipitate, occlusion and adsorption, homogeneous precipitation, nickel with dimethylglyoxime, calcium oxalate, advantages and drawbacks."
  - title: "Chemistry 2e, Colloids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68784/index.cnxml"
    license: "CC-BY-4.0"
    note: "Electric charge of colloidal particles."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A balance is one of the most reliable instruments in a laboratory. An ordinary analytical balance weighs half a gram with an uncertainty of a few tenths of a milligram, better than one part in a thousand, and needs no standard of the substance being analysed. Gravimetric analysis exploits this. The substance to be determined is converted completely into a solid of exactly known composition, the solid is weighed, and [stoichiometry](../../general-chemistry/chemical-reactions/stoichiometry.md) does the rest.

The arithmetic is the easy part. The skill lies in the words "completely" and "exactly known composition". A little of the substance always stays in solution, and a growing solid tends to trap whatever is around it. The experimental conditions are chosen to keep both errors below the uncertainty of the weighing.

## From the mass of the precipitate to the analyte

Let the analyte be A, and let the weighed solid P contain $\nu$ units of A per formula unit. If $m_\mathrm{P}$ is the mass of the solid and $M$ denotes molar masses, the amount of A is $\nu\,m_\mathrm{P}/M_\mathrm{P}$, and its mass is

$$
m_\mathrm{A} = m_\mathrm{P}\,\underbrace{\frac{\nu M_\mathrm{A}}{M_\mathrm{P}}}_{f}
$$

The pure number $f$ is the **gravimetric factor**, the mass of analyte per gram of precipitate.

| Analyte | Weighed solid | $f$ |
|---|---|---|
| $\mathrm{SO_4^{2-}}$ | $\mathrm{BaSO_4}$ | $0.4116$ |
| $\mathrm{Cl^-}$ | $\mathrm{AgCl}$ | $0.2474$ |
| $\mathrm{Ni}$ | $\mathrm{Ni(C_4H_7N_2O_2)_2}$ | $0.2032$ |
| $\mathrm{Fe}$ | $\mathrm{Fe_2O_3}$ | $0.6994$ |

For iron $\nu = 2$. A small factor is an advantage: a little analyte gives a heavy precipitate, and a weighing error of $0.2\unit{mg}$ in the precipitate means only $0.04\unit{mg}$ of nickel but $0.14\unit{mg}$ of iron.

**Example: sulfate in a fertiliser.** A sample of $0.4120\unit{g}$ is dissolved and the sulfate is precipitated with an excess of barium chloride:

$$
\mathrm{Ba^{2+}(aq) + SO_4^{2-}(aq) \rightarrow BaSO_4(s)}
$$

The dry precipitate weighs $0.5136\unit{g}$. Then $m = 0.5136\times0.4116 = 0.2114\unit{g}$ of sulfate, and the mass fraction is $0.2114/0.4120 = 51.3\%$. Pure potassium sulfate would contain $55.1\%$, so the product is $93\%$ potassium sulfate if there is no other sulfate in it.

## Is the precipitation complete?

The precipitate has a [solubility product](../../general-chemistry/equilibrium-acids-and-bases/solubility-equilibria.md). For barium sulfate at $25\unit{^\circ C}$ it is about $K_{sp} = 1.1\times10^{-10}$, with concentrations divided by $1\unit{mol/L}$. The sample above contained $n = 0.5136/233.39 = 2.20\unit{mmol}$ of sulfate. Let the volume be $V = 250\unit{mL}$.

*Exactly equal amounts of barium and sulfate.* Then $[\mathrm{SO_4^{2-}}] = \sqrt{K_{sp}} = 1.05\times10^{-5}\unit{mol/L}$. In $250\unit{mL}$ this is $2.6\times10^{-3}\unit{mmol}$, or $0.12\%$ of the sulfate, equivalent to $0.61\unit{mg}$ of precipitate. The loss is about three times a weighing error of $0.2\unit{mg}$.

*Ten per cent more barium than needed.* The excess is $0.10\times2.20\unit{mmol}/0.250\unit{L} = 8.8\times10^{-4}\unit{mol/L}$. The common ion pushes the sulfate down to

$$
[\mathrm{SO_4^{2-}}] = \frac{K_{sp}}{[\mathrm{Ba^{2+}}]} = \frac{1.1\times10^{-10}}{8.8\times10^{-4}} = 1.25\times10^{-7}\unit{mol/L}
$$

The loss falls to $0.0014\%$, or $0.007\unit{mg}$ of precipitate, which is negligible.

In general, let $d$ be the excess concentration of barium and $x$ the sulfate left. Then $x(d+x) = K_{sp}$, so $x = \left(-d+\sqrt{d^2+4K_{sp}}\right)/2$. For $d = 0$ this returns $\sqrt{K_{sp}}$, and for $d\gg\sqrt{K_{sp}}$ it becomes $K_{sp}/d$, the two cases just computed. The left graph shows the whole curve. A small excess does almost all the good; a large one brings little more, contaminates the solid and, with ions such as chloride on silver, may even dissolve it as a complex.

![Left: calculated share of 2.2 mmol of sulfate that stays in 250 mL of solution at 25 °C, on a logarithmic scale. It falls from 0.12% with equal amounts of barium and sulfate to 0.0014% with 10% more barium. Right: relative rates of nucleation (solid) and crystal growth (dashed) against supersaturation, from the classical nucleation law with an illustrative barrier. At low supersaturation growth goes on while almost no new crystals form.](../../../figures/analytical-chemistry/quantitative-analysis/precipitation-losses-and-crystal-growth.svg)

These numbers are optimistic in one respect. Other salts in the solution lower the activities of the ions, and the real solubility may be a few times larger. With an excess of the common ion the loss is still negligible.

## Large crystals or a fine slime

A good precipitate can be filtered and washed. This needs large particles, and their size is decided in the first moments. Two processes compete:

1. **Nucleation**: ions meet and form new crystals. A tiny crystal has a large surface for its volume, which costs energy, so there is a barrier. The rate rises very steeply once the solution is sufficiently supersaturated.
2. **Growth**: ions attach to crystals that already exist. This needs no large supersaturation, and its rate rises gently.

If $c$ is the concentration before precipitation and $s$ the solubility, the relative supersaturation is $(c-s)/s$. When it is high, a great many nuclei form at once and share the material: the result is a fine or even colloidal solid. When it is low, the few nuclei present grow. The right graph shows the reason. The recipe follows:

- keep $c$ small: dilute solutions, reagent added slowly with stirring;
- keep $s$ large *during* the precipitation: a hot solution, or a pH at which the solid is somewhat more soluble;
- then cool, or complete the precipitation with a slight excess, so that $s$ is small *at the end*.

The most elegant way is **homogeneous precipitation**: the precipitating ion is generated slowly by a reaction inside the solution, so that no region ever becomes strongly supersaturated.

After precipitation the solid is left in contact with the warm solution, a step called **digestion**. Small and imperfect crystals are slightly more soluble than large, perfect ones. They dissolve, and their ions are deposited on the larger ones. The mean size increases and trapped impurities are partly released.

## Impurities carried down

Substances that would stay dissolved on their own can still end up in the solid. This is **coprecipitation**.

- **Adsorption.** The surface of a crystal binds ions, first those of its own lattice that are in excess, then ions of opposite charge from the solution. The effect is large when the particles are small. Washing helps.
- **Occlusion.** A fast-growing crystal closes over pockets of solution. Washing does not reach them. Slow growth and digestion reduce the amount.
- **Inclusion.** A foreign ion of similar size and charge takes a place in the lattice. Neither washing nor digestion helps much, so the interfering ion must be removed beforehand.

When the precipitate is dissolved and precipitated again (**reprecipitation**), the impurity is far more dilute the second time, and much less is carried down.

Coprecipitation may give an error of either sign. In a determination of sulfate, occluded barium chloride adds mass and makes the result too high. If potassium sulfate takes the place of some barium sulfate, the same sulfate weighs less, since $174.3$ is smaller than $233.4\unit{g/mol}$, and the result is too low. A pleasant agreement of parallel results does not reveal this: a bias repeats itself.

## Washing, drying and igniting

Small particles in water are often held apart by the electric charge of the ions adsorbed on them. An electrolyte in the solution screens this charge and lets the particles clump together. If the precipitate is then washed with pure water, the electrolyte is removed, the particles repel each other again and run through the filter. This is **peptisation**. The remedy is to wash with a dilute solution of a volatile electrolyte, for example dilute nitric acid for silver chloride. It keeps the solid together and leaves on heating.

Washing also dissolves some solid. If $100\unit{mL}$ of pure water became saturated with barium sulfate, it would take away $0.24\unit{mg}$, or $0.05\%$ of the precipitate above. Several small portions are better than a large one, and the water should not stay in contact for long.

Finally the solid is brought to its **weighing form** and heated until two successive weighings agree. The weighing form may differ from the precipitated one. Silver chloride only needs drying. Calcium is precipitated as the oxalate, which on strong heating becomes the oxide, by way of the carbonate; the temperature decides which formula to use in $f$. *Thermal analysis* shows where the safe plateaus are.

## Choosing a precipitate

The ideal solid is very insoluble, easy to filter, selective, stable in air, and of high molar mass. Organic reagents often come close. Dimethylglyoxime, $\mathrm{C_4H_8N_2O_2}$, binds nickel(II) as a neutral, bright red complex in ammoniacal solution:

$$
\mathrm{Ni^{2+} + 2\,C_4H_8N_2O_2 \rightarrow Ni(C_4H_7N_2O_2)_2(s) + 2\,H^+}
$$

The large organic part makes the solid heavy, and the reagent precipitates few other metals under these conditions.

Precipitation is not the only way. In **volatilisation** methods a component is driven off as a gas, and either the loss of mass or the mass gained by an absorber is measured. The determination of water by drying is the commonest case.

## Common mistakes and limits

- **Using the wrong formula for the weighed solid.** The factor must refer to what is on the balance, including any water of crystallisation.
- **Adding a huge excess of reagent.** The gain in completeness is nil and the contamination grows.
- **Taking a constant mass for a proof of purity.** It shows only that nothing more evaporates.
- **Handling a warm crucible.** Hot objects cause air currents and seem lighter; let them cool in a dry vessel.
- **Applying the method to traces.** With an error of $0.2\unit{mg}$ on each weighing, a precipitate of a few milligrams is known to several per cent at best.

Gravimetry is slow and usually determines one component at a time. In exchange it is traceable to mass and atomic masses alone, and it remains useful for checking standards and faster methods.

## Connections

The page rests on [stoichiometry](../../general-chemistry/chemical-reactions/stoichiometry.md), on the common-ion effect of [solubility equilibria](../../general-chemistry/equilibrium-acids-and-bases/solubility-equilibria.md), and on [precipitation reactions](../../general-chemistry/chemical-reactions/precipitation-reactions.md). *Redox* and *complexometric titrations* measure volumes instead of masses and are faster. *Calibration and standards* treats methods that, unlike this one, need a standard of the analyte itself.
