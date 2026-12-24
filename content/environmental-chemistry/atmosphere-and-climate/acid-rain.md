---
id: environmental-chemistry/atmosphere-and-climate/acid-rain
title: "Acid rain"
summary: "The natural acidity of rain, its increase by sulfur and nitrogen oxides, the damage it causes and the effect of emission limits."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/polyprotic-acids, inorganic-chemistry/main-group-elements/oxygen-group, inorganic-chemistry/main-group-elements/nitrogen-group]
tags: [acid-rain, ph, sulfur-dioxide, nitrogen-oxides, air-pollution, buffering]
aliases: ["Piogge acide", "Deposizione acida"]
references:
  - title: "Chemistry 2e, pH and pOH"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68804/index.cnxml"
    license: "CC-BY-4.0"
    note: "Normal rain at pH 5 to 6 from CO2, acid rain below 5, sources of the oxides, damage to trees, lakes and marble, effect of regulations."
  - title: "Chemistry 2e, Ionization Constants of Weak Acids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68866/index.cnxml"
    license: "CC-BY-4.0"
    note: "Ka at 25 °C of carbonic acid and of the hydrogensulfate ion, used for the computed pH values."
  - title: "Chemistry 2e, Solubility Products"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68868/index.cnxml"
    license: "CC-BY-4.0"
    note: "Solubility product of aluminium hydroxide, 2e-32, used for the solubility of aluminium against pH."
  - title: "Synergistic Reaction of SO2 with NO2 in Presence of H2O and NH3: A Potential Source of Sulfate Aerosol"
    author: "Zehua Wang, Chenxi Zhang, Guochun Lv, Xiaomin Sun, Ning Wang, Zhiqiang Li"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC6696214/"
    license: "CC-BY-4.0"
    note: "Introduction: SO2 from fuels, industry and volcanoes is oxidised to sulfuric acid in the gas by OH and in clouds by dissolved ozone and hydrogen peroxide."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Rain is never pure water. It has been in contact with air, and air contains gases that dissolve to give acids. Even far from any chimney, rain is slightly acidic because of carbon dioxide. **Acid rain** is rain made more acidic than that, mostly by sulfuric and nitric acids that form in the air from sulfur dioxide and nitrogen oxides. A common threshold is a pH below 5.

The amounts look tiny, some tens of micromoles per litre. They matter for two reasons. The acids are strong, so nearly every molecule delivers its protons, and rain falls year after year on soils and lakes that may have little to neutralise it with.

## The natural acidity of rain

Carbon dioxide dissolves in a drop in proportion to its partial pressure $p$ (Henry's law):

$$
[\mathrm{CO_2(aq)}] = K_\text{H}\,p, \qquad K_\text{H} \approx 0.034\unit{mol/(L\,bar)}\ \text{at}\ 25\unit{^\circ C}
$$

At $420$ parts per million in air at $1.013\unit{bar}$, $p = 4.25\times10^{-4}\unit{bar}$ and the concentration is $1.45\times10^{-5}\unit{mol/L}$. A little of it gives protons:

$$
\mathrm{CO_2(aq) + 2\,H_2O \rightleftharpoons H_3O^+ + HCO_3^-}, \qquad K_\text{a1} = 4.3\times10^{-7}
$$

The second step to carbonate can be ignored in acid solution, as the page on [polyprotic acids](../../general-chemistry/equilibrium-acids-and-bases/polyprotic-acids.md) explains. Then $[\mathrm{HCO_3^-}] \approx [\mathrm{H_3O^+}]$. The gas keeps replacing what reacts, so $[\mathrm{CO_2(aq)}]$ stays fixed and

$$
[\mathrm{H_3O^+}] = \sqrt{K_\text{a1}[\mathrm{CO_2(aq)}]} = \sqrt{4.3\times10^{-7}\times1.45\times10^{-5}} = 2.5\times10^{-6}\unit{mol/L}
$$

or pH 5.6. This is a reference, not a universal natural value. Sulfur from volcanoes and the sea and nitric acid from lightning lower it, while dust containing carbonates and ammonia from soils raises it.

## From oxides to strong acids

Sulfur dioxide comes mainly from burning coal and oil that contain sulfur and from roasting sulfide ores. The nitrogen oxides $\mathrm{NO}$ and $\mathrm{NO_2}$ form in hot flames and engines from the nitrogen and oxygen of the air. Neither $\mathrm{SO_2}$ nor $\mathrm{NO}$ gives a strong acid by simply dissolving: they must first be oxidised.

**In the gas.** The hydroxyl radical, made by sunlight, starts the process:

$$
\begin{aligned}
\mathrm{SO_2 + OH + M} &\rightarrow \mathrm{HOSO_2 + M}\\
\mathrm{HOSO_2 + O_2} &\rightarrow \mathrm{HO_2 + SO_3}\\
\mathrm{SO_3 + H_2O} &\rightarrow \mathrm{H_2SO_4}\\[4pt]
\mathrm{NO_2 + OH + M} &\rightarrow \mathrm{HNO_3 + M}
\end{aligned}
$$

M is any molecule of the air that carries away excess energy. The first route takes days, the last about a day or less.

**In cloud drops.** Sulfur dioxide dissolves and ionises to hydrogensulfite, which dissolved hydrogen peroxide oxidises quickly, even in acidic drops. Ozone also does so, but it is fast only in less acidic drops, above about pH 5. With the peroxide:

$$
\mathrm{HSO_3^- + H_2O_2 \rightarrow SO_4^{2-} + H^+ + H_2O}
$$

Because this takes time, the wind can carry the gases hundreds of kilometres before the acid falls. Tall chimneys protect the neighbourhood and move the problem elsewhere. Part of the material arrives without rain, as gas or particles that settle on surfaces. The full term is therefore **acid deposition**, wet and dry.

## The pH of polluted rain

Let $s$ and $n$ be the concentrations of dissolved sulfuric and nitric acid. Nitric acid and the first step of sulfuric acid are complete. The second step has $K_\text{a2} = 1.2\times10^{-2}$, much larger than $[\mathrm{H_3O^+}]$ in rain, so it is nearly complete too. The charge balance becomes

$$
[\mathrm{H_3O^+}] \approx 2s + n + \frac{K_\text{a1}[\mathrm{CO_2(aq)}]}{[\mathrm{H_3O^+}]}
$$

The last term is the contribution of carbon dioxide. It shrinks as the solution becomes more acidic.

**Example.** With $s = 1.0\times10^{-5}\unit{mol/L}$ and no nitric acid, neglecting carbon dioxide gives $[\mathrm{H_3O^+}] = 2.0\times10^{-5}\unit{mol/L}$ and pH 4.70. The full balance gives 4.69. With as much nitric acid, $2s+n = 3.0\times10^{-5}$ and the pH is 4.52.

![Computed pH of rain in equilibrium with atmospheric carbon dioxide against dissolved sulfuric acid. The dotted line marks carbon dioxide alone, pH 5.6. A few micromoles per litre bring the pH below 5 (solid line); the same amount of nitric acid in addition lowers it further (dashed line).](../../../figures/environmental-chemistry/atmosphere-and-climate/rain-ph-against-sulfate.svg)

The curve falls steeply at first and then flattens, since pH is logarithmic. Rain of pH 4.2 is only 1.4 units below 5.6, yet it holds 25 times more $\mathrm{H_3O^+}$.

**From coal to rain.** One tonne of coal with 2.0% sulfur contains $20\unit{kg}$ of S, or $624\unit{mol}$. Burned without treatment it releases $40\unit{kg}$ of $\mathrm{SO_2}$. If all of it became sulfuric acid, it would give $1.25\times10^{3}\unit{mol}$ of protons, enough to bring about $2\times10^{7}\unit{L}$ of water, or $20\,000\unit{m^3}$, to pH 4.2.

## What the acid does

**Stone.** Marble and limestone are calcium carbonate, which acid dissolves:

$$
\mathrm{CaCO_3(s) + 2\,H^+(aq) \rightarrow Ca^{2+}(aq) + CO_2(g) + H_2O(l)}
$$

A cubic metre of rain at pH 4.2 carries $0.063\unit{mol}$ of protons and can dissolve in this way about $3.2\unit{g}$ of stone. Dry sulfur dioxide also attacks the surface and, with air and moisture, turns it into gypsum:

$$
\mathrm{2\,CaCO_3 + 2\,SO_2 + O_2 + 4\,H_2O \rightarrow 2\,CaSO_4\cdot 2H_2O + 2\,CO_2}
$$

Gypsum takes up more room than the calcite and is more soluble, so it flakes or washes off, and carved detail is lost.

**Lakes.** Water in limestone country contains hydrogencarbonate, which consumes the acid: $\mathrm{HCO_3^- + H^+ \rightarrow CO_2 + H_2O}$. The pH hardly moves until this reserve is spent, then it drops fast, as in a titration. Lakes on granite have a small reserve and suffer first.

**Soils.** Protons displace $\mathrm{Ca^{2+}}$, $\mathrm{Mg^{2+}}$ and $\mathrm{K^+}$ from clay and humus, and the rain washes these nutrients away. They also bring aluminium into solution. For the hydroxide, with $K_\text{sp} = 2\times10^{-32}$,

$$
\mathrm{Al(OH)_3(s) + 3\,H^+ \rightleftharpoons Al^{3+} + 3\,H_2O}, \qquad K = \frac{K_\text{sp}}{K_\text{w}^3} = 2\times10^{10}
$$

so $[\mathrm{Al^{3+}}] = 2\times10^{10}\,[\mathrm{H^+}]^3$: about $2\times10^{-8}\unit{mol/L}$ at pH 6 and $2\times10^{-5}$ at pH 5. One unit of pH changes it a thousandfold. Dissolved aluminium harms roots and the gills of fish, often more than the acid itself. The estimate counts only the free ion, and real soils contain less soluble minerals too.

## Emission limits

Since the acids come from identifiable gases, the remedy is to stop those gases.

- **Sulfur** can be removed from the fuel, or from the smoke by an alkaline slurry of limestone or lime. The [oxygen group](../../inorganic-chemistry/main-group-elements/oxygen-group.md) page gives the reaction with lime. One mole of $\mathrm{CaCO_3}$ holds one mole of $\mathrm{SO_2}$, so the tonne of coal above needs at least $62\unit{kg}$ of limestone.
- **Nitrogen oxides** cannot be avoided by choosing a purer fuel, since much of the nitrogen comes from the air. Cooler flames form less, and catalysts reduce the rest to $\mathrm{N_2}$, the very stable molecule described in the [nitrogen group](../../inorganic-chemistry/main-group-elements/nitrogen-group.md).

Regulations of this kind have reduced the damage in North America and Europe. Rain responds within days or weeks of a cut in emissions, because the gases do not stay long in the air. Soils respond much more slowly: lost calcium returns only as minerals weather.

## Common mistakes

- **"Neutral rain has pH 7."** Water in contact with ordinary air tends to 5.6.
- **"Carbon dioxide causes acid rain."** At present levels it accounts for the 5.6. Doubling it would lower the value by only $\tfrac12\log_{10}2 = 0.15$.
- **"pH 4.6 is a little worse than 5.6."** It is ten times more acidic.
- **"The pH tells all."** Ammonia raises the pH of rain, but in the soil bacteria oxidise ammonium to nitrate and release protons.

The calculation assumes $25\unit{^\circ C}$ and very dilute solutions. In colder rain more carbon dioxide dissolves and the constants change slightly.

## Connections

The calculation joins [polyprotic equilibria](../../general-chemistry/equilibrium-acids-and-bases/polyprotic-acids.md) with the chemistry of the [sulfur oxides](../../inorganic-chemistry/main-group-elements/oxygen-group.md) and [nitrogen oxides](../../inorganic-chemistry/main-group-elements/nitrogen-group.md). The hydroxyl radical and $\mathrm{NO_x}$ are also the actors of *photochemical smog*. The reserve of hydrogencarbonate that protects lakes is studied, for the sea, in the *carbonate system and ocean acidification*.
