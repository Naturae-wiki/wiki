---
id: oceanography/ocean-chemistry-and-life/ocean-carbon-pumps
title: "Solubility and biological carbon pumps"
summary: "How the ocean stores carbon: the solubility pump, the biological pump of sinking organic matter and the carbonate counter-pump."
prerequisites: [environmental-chemistry/water-and-carbon/carbonate-system-and-ocean-acidification, oceanography/ocean-chemistry-and-life/marine-primary-productivity]
tags: [oceanography, carbon-cycle, biological-pump, solubility-pump, dissolved-inorganic-carbon]
aliases: [pompa di solubilità, pompa biologica, pompa del carbonio oceanica]
references:
  - title: "Biological pump"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Biological_pump"
    license: "CC-BY-SA-4.0"
    note: "Export 10.2 Gt/yr, 1300 Gt over 127 years, 400 ppm without the pump, carbon pools, export and sequestration depths, share reaching the sea floor, counter pump."
  - title: "Solubility pump"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Solubility_pump"
    license: "CC-BY-SA-4.0"
    note: "Two causes of the pump, outgassing where deep water rises in the tropics, alkalinity, role in the uptake of anthropogenic carbon dioxide, effect of warming."
  - title: "Revelle factor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Revelle_factor"
    license: "CC-BY-SA-4.0"
    note: "Definition as a ratio of fractional changes and typical range 8 to 13."
  - title: "Henry's law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Henry%27s_law"
    license: "CC-BY-SA-4.0"
    note: "Temperature coefficient of 2400 K for the solubility of carbon dioxide in water, van 't Hoff form and its limited range."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
If the ocean were stirred until it was uniform, its surface would hold more dissolved carbon than it does now, and carbon dioxide would escape into the air. Something keeps the surface poor in carbon and the depths rich, against the mixing that tries to even them out. Oceanographers call the processes that maintain this difference **pumps**. They work without any machine: one uses the sinking of cold water, another the sinking of dead plankton. A third, the formation of shells, moves carbon downwards and yet pushes carbon dioxide *out* of the surface.

## What is being pumped

Carbon dioxide reacts with water. The sum of its dissolved forms is **dissolved inorganic carbon**,

$$
\mathrm{DIC} = [\mathrm{CO_2}]+[\mathrm{HCO_3^-}]+[\mathrm{CO_3^{2-}}],
$$

where $[\mathrm{CO_2}]$ includes the small amount of carbonic acid. Most of it is bicarbonate; the reactions belong to *the carbonate system and ocean acidification*. The ocean holds about $38\,000\unit{Pg}$ of carbon as DIC ($1\unit{Pg} = 10^{15}\unit{g} = 1\unit{Gt}$). Divided by the molar mass and the ocean volume,

$$
\frac{3.8\times10^{19}\unit{g}}{12.0\unit{g/mol}\times1.335\times10^{18}\unit{m^3}} = 2.4\unit{mol/m^3}.
$$

Dissolved organic carbon adds about $660\unit{Pg}$. Living and dead particles together hold only $2.3\unit{Pg}$, but they are renewed many times a year.

The air exchanges gas with the surface water only. What it "feels" is the partial pressure of $\mathrm{CO_2}$ there, proportional to $[\mathrm{CO_2}]$ divided by the solubility. The useful question for each pump is therefore: what does it do to $[\mathrm{CO_2}]$ at the surface?

## The solubility pump

Two facts act together. Carbon dioxide is more soluble in cold water, and the deep ocean is filled by water that sinks where the surface is cold.

With the temperature coefficient for pure water, $2400\unit{K}$, the solubility at $2\unit{^\circ C}$ compared with $20\unit{^\circ C}$ is

$$
\frac{H(275\unit{K})}{H(293\unit{K})} = \exp\!\left[2400\left(\frac1{275.15}-\frac1{293.15}\right)\right] = 1.7 .
$$

At the same pressure in the air, cold water holds about $1.7$ times more $\mathrm{CO_2}$ as gas. Salt lowers both values but changes their ratio little. DIC rises by much less than this factor, because most of it is bicarbonate; the buffer factor derived below measures how much less.

In [regions of deep-water formation](../circulation/deep-water-formation.md) this carbon-rich water sinks and spreads. Where it returns to the surface and warms, as in the tropics, it gives $\mathrm{CO_2}$ back. In a steady climate the two flows balance over the globe, and the pump keeps a *stock* at depth, not a net flow. The stock is smaller than the solubility alone would allow, because water often sinks before it has had time to equilibrate with the air.

## The biological pump

[Phytoplankton](marine-primary-productivity.md) turn DIC into organic matter in the light. Most is eaten and respired near the surface. A part sinks as dead cells, faecal pellets and loose aggregates called *marine snow*, is carried down by animals that feed at night near the surface and spend the day below, or is mixed down in dissolved form. At depth, bacteria respire it and return the carbon to DIC, together with [nitrate and phosphate](nutrients-in-the-ocean.md).

The flux of particles weakens with depth. Suppose that they sink at speed $w$ and are respired at rate $k$. In a steady state the flux $F$ obeys

$$
\frac{\dd F}{\dd z} = -\frac{k}{w}F .
$$

With $k/w$ constant the flux would fall exponentially. The most easily decomposed matter goes first and larger particles sink faster, so $k/w$ decreases with depth. If it decreases as $b/z$, with $b$ a pure number, then $\dd F/F = -b\,\dd z/z$ and integration from the depth $z_0$ gives

$$
F(z) = F(z_0)\left(\frac{z}{z_0}\right)^{-b}.
$$

*Estimating* $b$. About $10\%$ of the $50$ to $60\unit{Pg}$ fixed each year leaves the surface layer, at about $100\unit{m}$, and $0.5$ to $1\%$ reaches the sea floor, on average at $3700\unit{m}$. The flux thus falls by a factor between $10$ and $20$ while depth grows $37$ times:

$$
b = \frac{\ln 10}{\ln 37}\ \text{to}\ \frac{\ln 20}{\ln 37} = 0.64\ \text{to}\ 0.83 .
$$

At $1000\unit{m}$ there remains $10^{-b}$, or $15$ to $23\%$ of the exported flux. This depth matters, since carbon respired below it is out of contact with the air for a century or more; carbon respired at $200\unit{m}$ can return within a few winters.

![Left: fraction of the carbon exported at 100 m that is still sinking at each depth, for the two exponents derived in the text; dotted, the depth of 1000 m. Right: calculated change of dissolved carbon dioxide in surface water when carbon is removed as organic matter (falls) or as calcium carbonate (rises), starting from DIC 2.0 and alkalinity 2.3 mmol/kg.](../../../figures/oceanography/ocean-chemistry-and-life/sinking-flux-and-counter-pump.svg)

*How much is stored?* A recent estimate of the whole biological pump, including dissolved matter and animal migration, gives an export of $10.2\unit{Pg/yr}$ and a mean return time of $127$ years. In a steady state the stock is flux times time:

$$
10.2\unit{Pg/yr}\times127\unit{yr} = 1.3\times10^3\unit{Pg}.
$$

This is $3$ to $4\%$ of the DIC of the ocean. The number is small, but this carbon would otherwise be shared with the surface and the air. Models without biology give an atmosphere with much more $\mathrm{CO_2}$: the source used here quotes about $400$ parts per million more. The result depends on the model and on what else is held fixed. Estimates of export also differ: the $10\%$ used above corresponds to only $5$ to $6\unit{Pg/yr}$ of sinking matter, partly because the depth at which export is counted differs.

## The carbonate counter-pump

Coccolithophores, foraminifera and other organisms build shells of calcium carbonate:

$$
\mathrm{Ca^{2+}+2\,HCO_3^- \rightarrow CaCO_3+CO_2+H_2O}.
$$

The shell carries carbon down, but the reaction *releases* $\mathrm{CO_2}$. A short calculation shows the size of both effects. **Alkalinity** $A$ is the net positive charge of the strong ions, balanced mainly by $[\mathrm{HCO_3^-}]+2[\mathrm{CO_3^{2-}}]$. Neglecting borate and the small $[\mathrm{CO_2}]$,

$$
[\mathrm{CO_3^{2-}}]\approx A-\mathrm{DIC},\qquad [\mathrm{HCO_3^-}]\approx 2\,\mathrm{DIC}-A .
$$

From the equilibrium $\mathrm{CO_2+CO_3^{2-}+H_2O\rightleftharpoons2\,HCO_3^-}$, at fixed temperature,

$$
[\mathrm{CO_2}]\ \propto\ \frac{[\mathrm{HCO_3^-}]^2}{[\mathrm{CO_3^{2-}}]} = \frac{(2\,\mathrm{DIC}-A)^2}{A-\mathrm{DIC}} .
$$

*Worked example.* Start from rounded surface values, $\mathrm{DIC} = 2.00$ and $A = 2.30\unit{mmol/kg}$. The right-hand side is $1.70^2/0.30 = 9.63$.

- **Remove $0.02$ as organic matter.** DIC becomes $1.98$ and $A$ hardly changes. Now $1.66^2/0.32 = 8.61$: $[\mathrm{CO_2}]$ falls by $10.6\%$.
- **Remove $0.02$ as $\mathrm{CaCO_3}$.** DIC becomes $1.98$, but the calcium removed carries two charges, so $A$ falls to $2.26$. Now $1.70^2/0.28 = 10.32$: $[\mathrm{CO_2}]$ *rises* by $7.1\%$.

*Check:* the first case changes DIC by $1\%$ and $[\mathrm{CO_2}]$ by about $11\%$. Their ratio, the **Revelle factor**, has observed values between $8$ and $13$.

Shell formation therefore opposes the uptake due to organic matter. Carbonate production is only $0.8$ to $1.4\unit{Pg/yr}$ of carbon, and at least $65\%$ dissolves again in the upper water, so the organic pump wins. The shells also act as ballast: they are dense, and the organic flux in the deep sea is strongly correlated with that of minerals. Whether ballast speeds the sinking or protects the organic matter is not settled. The fate of shells on the bottom is described in [biogenous oozes and the carbonate compensation depth](../seafloor/biogenous-oozes-and-carbonate-compensation.md).

## Pumps and human emissions

The biological pump does not remove emitted $\mathrm{CO_2}$ merely by existing. It was running before industry, in near balance with the return of carbon from below. Only a *change* in it would add to the uptake, since extra $\mathrm{CO_2}$ does not generally fertilise plankton limited by light, nitrogen or iron. The present uptake is driven mainly by the higher pressure of $\mathrm{CO_2}$ in the air and carried down by the circulation, along the path of the solubility pump. Its size is discussed in [airborne fraction and carbon sinks](../../climate-science/carbon-ocean-and-cryosphere/airborne-fraction-and-carbon-sinks.md).

Warming lowers solubility and makes the upper ocean more stratified, and both slow the uptake. The response of the biological pump is less certain: a weaker nutrient supply reduces export, but slower circulation also leaves respired carbon longer at depth.

## Common mistakes

- **Confusing a flux with a stock.** The pumps maintain a gradient; they are not a permanent sink of $10\unit{Pg/yr}$.
- **"Shells lock away carbon dioxide from the air."** On the scale of ocean mixing, making them raises surface $\mathrm{CO_2}$.
- **Counting all export as storage.** What matters is the depth of respiration and the time to return.
