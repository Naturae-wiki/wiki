---
id: oceanography/ocean-chemistry-and-life/marine-primary-productivity
title: "Marine primary productivity"
summary: "Phytoplankton growth limited by light and nutrients, the spring bloom, Sverdrup's critical depth and global patterns."
prerequisites: [oceanography/ocean-chemistry-and-life/nutrients-in-the-ocean, oceanography/seawater/light-in-the-ocean, ecology/ecosystems-and-biosphere/primary-production]
tags: [oceanography, phytoplankton, spring-bloom, critical-depth, primary-production]
aliases: [produttività primaria marina, fioritura primaverile, profondità critica]
references:
  - title: "Critical depth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Critical_depth"
    license: "CC-BY-SA-4.0"
    note: "Sverdrup 1953: definition, four assumptions, regional applicability, criticisms, dilution recoupling and critical turbulence hypotheses."
  - title: "Marine primary production"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Marine_primary_production"
    license: "CC-BY-SA-4.0"
    note: "Net production of 45-55 Gt of carbon per year, limiting factors, diatoms about 45%, Prochlorococcus, Arctic increase reported in 2020, projected decrease of 3-10%."
  - title: "Biological pump"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Biological_pump"
    license: "CC-BY-SA-4.0"
    note: "Open ocean about 80% of carbon fixation on over 90% of the area, upwelling regions 2-3 times as productive, less than 1% of photosynthetic biomass."
  - title: "f-ratio (oceanography)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/F-ratio_(oceanography)"
    license: "CC-BY-SA-4.0"
    note: "New production on nitrate, regenerated production on ammonium, f-ratio, and nitrification in the lit layer as the main objection."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The plants of the open sea are single cells that drift. They cannot choose their place: turbulence carries them up into the light and down into the dark, and they grow only if, on average, they get enough light *and* enough nutrients. The difficulty is that light comes from above and nutrients come from below. Strong mixing brings nutrients but drags cells into darkness; weak mixing keeps them in the light but cuts the supply. Much of the geography and the calendar of marine production follows from this conflict.

Gross and net production, and the methods used to measure them, are defined in [primary production](../../ecology/ecosystems-and-biosphere/primary-production.md). Here we look at the ocean side.

## Growth of a population

Let $B$ be the phytoplankton biomass per unit volume, for example in $\unit{mg/m^3}$ of carbon. With a growth rate $\mu$ and a loss rate $r$, both per day,

$$
\frac{\dd B}{\dd t} = (\mu-r)B .
$$

The loss $r$ includes respiration, grazing by small animals, sinking and attack by viruses. Growth depends on light $E$ and on the concentration $N$ of the scarcest nutrient. A common model is

$$
\mu = \mu_\text{max}\,\min\!\left[f(E),\ \frac{N}{N+K_N}\right],
$$

where $K_N$ is the concentration at which the nutrient factor is one half, and $f(E)$ rises in proportion to weak light and saturates in strong light. This is an empirical description, not a law; the constants differ between species.

Small cells have a large surface for their volume and take up nutrients well when they are scarce. The cyanobacterium *Prochlorococcus*, less than a thousandth of a millimetre across, dominates large parts of the warm open ocean. Diatoms, larger and often quick to grow, dominate where nutrients are plentiful; they contribute about $45\%$ of marine production.

## Sverdrup's critical depth

In 1953 Harald Sverdrup asked when a population in a mixed layer can grow. His assumptions were:

1. turbulence keeps the cells evenly distributed through a mixed layer of depth $Z$;
2. nutrients are plentiful, and growth is proportional to light, $\mu = \alpha E$;
3. the loss rate $r$ is the same at all depths and constant in time;
4. [light decays](../seawater/light-in-the-ocean.md) as $E = E_0e^{-Kz}$, with $E_0$ the daily mean just below the surface.

The **compensation irradiance** $E_\text{c}$ is the light at which growth balances loss, $\alpha E_\text{c} = r$. As cells visit all depths, what matters is the mean light in the layer:

$$
\overline{E}(Z) = \frac1Z\int_0^Z E_0e^{-Kz}\,\dd z = \frac{E_0}{KZ}\left(1-e^{-KZ}\right).
$$

The net growth rate of the whole layer is $\alpha\overline{E}-r = r\,(\overline{E}/E_\text{c}-1)$. It is zero at the **critical depth** $Z_\text{cr}$:

$$
\frac{E_0}{KZ_\text{cr}}\left(1-e^{-KZ_\text{cr}}\right) = E_\text{c}.
$$

If $KZ_\text{cr}$ is larger than about $3$ the exponential is negligible and $Z_\text{cr}\approx E_0/(KE_\text{c})$. More light deepens it; murkier water makes it shallower. If $Z<Z_\text{cr}$ the biomass grows, if $Z>Z_\text{cr}$ it declines.

The critical depth is greater than the *compensation depth*, where $E = E_\text{c}$ locally. A population can afford to spend time in the dark, provided it gets enough light on the way. The ecology page uses a growth curve that saturates; the logic is the same.

## Worked example: from winter to spring

Take illustrative values: $K = 0.10\unit{m^{-1}}$ and $r = 0.10$ per day. In winter $E_0/E_\text{c} = 5$, in spring $12$.

- **Winter.** $Z_\text{cr} = 5/0.10 = 50\unit{m}$. The mixed layer is $150\unit{m}$ deep, so $\overline{E}/E_\text{c} = 5/15 = 0.33$ and the net rate is $0.10\,(0.33-1) = -0.067$ per day. Biomass falls.
- **Spring light, winter mixing.** $Z_\text{cr} = 120\unit{m}$, $\overline{E}/E_\text{c} = 12/15 = 0.80$ and the rate is still negative, $-0.02$ per day.
- **Spring light, shallow layer.** Sun and weaker winds reduce the mixed layer to $50\unit{m}$. Then $\overline{E}/E_\text{c} = (12/5)(1-e^{-5}) = 2.38$ and the rate is $+0.138$ per day. Biomass doubles every $\ln2/0.138 = 5.0$ days.

*Check:* the exact solutions of the equation for $Z_\text{cr}$ are $49.7$ and $120.0\unit{m}$, so the approximation is good.

![Mean light in the mixed layer divided by the compensation light, against mixed-layer depth, for the illustrative values of the text. The population grows above the dashed line and declines below it. Each curve meets the line at its critical depth, 50 m in winter and 120 m in spring. Dots: the three cases of the example.](../../../figures/oceanography/ocean-chemistry-and-life/mean-light-and-critical-depth.svg)

The bloom ends when nutrients run out or grazers catch up. Suppose winter mixing has left $8\unit{mmol/m^3}$ of nitrate in the $50\unit{m}$ layer, again an assumed value. With $106$ carbon atoms for $16$ of nitrogen, using it all makes

$$
8\times50\times\frac{106}{16}\times12.0\unit{mg/m^2} = 3.2\times10^4\unit{mg/m^2} = 32\unit{g/m^2}
$$

of carbon. This is a fifth to a quarter of the global average annual production per square metre found below. One bloom matters, but where the yearly production is at least average, most of it must come from nutrients used more than once or supplied later.

## How well does the idea hold?

The critical depth describes well the start of blooms in parts of the North Atlantic and western North Pacific. It fails in others, such as the eastern North Pacific and the Southern Ocean, and satellite studies question it in the subarctic Atlantic too. The debate concerns the assumptions:

- **Mixed is not the same as mixing.** A layer can have uniform density, left over from the last storm, while its turbulence has already died down. Cells then stay long enough in the light to grow, even in a deep layer (the *critical turbulence* hypothesis).
- **Losses are not constant.** Deep winter mixing dilutes both plankton and grazers, so they meet less often and losses fall. Growth in total biomass may then begin in winter, before the layer becomes shallow (the *dilution and recoupling* hypothesis).

Satellites and floats support parts of both ideas. What triggers blooms in each region remains an open question.

## Global patterns

Current estimates put marine net production at $45$ to $55\unit{Gt}$ of carbon per year, almost half of the total of the planet. Over $3.61\times10^{14}\unit{m^2}$ of ocean this is $125$ to $152\unit{g/m^2}$ per year. The cells that do it are less than $1\%$ of the world's photosynthetic biomass; they are replaced within days to weeks.

- **Subtropical gyres** have warm, light water over dense water. The [pycnocline](../seawater/thermocline-and-pycnocline.md) blocks the nutrient supply, and production per area is low throughout the year. Chlorophyll is often highest tens of metres down, near the nutricline, out of sight of satellites.
- **[Upwelling](../circulation/upwelling.md) regions** receive nutrients from below for much or all of the year and produce $2$ to $3$ times as much per area as the open ocean.
- **High latitudes** combine nutrient-rich water with strong seasons: blooms in spring and summer, little in winter.
- **Regions poor in [iron](iron-and-trace-metals-in-the-ocean.md)** stay green only faintly in spite of abundant nitrate.

The open ocean is nevertheless the largest contributor through its size. If it covers $90\%$ of the area and the rest is $2$ to $3$ times as productive, its share is $90/(90+20)$ to $90/(90+30)$, or $82$ to $75\%$. The published figure is about $80\%$.

**New and regenerated production.** Production that uses nitrate brought from below is called *new*; production that uses ammonium excreted within the surface layer is *regenerated*. The new fraction, the **f-ratio**, is low in the gyres and high in productive waters. In a steady state new production limits what can be exported to depth, which links this page to the [carbon pumps](ocean-carbon-pumps.md). The separation is not perfect, since some nitrate is also formed in the lit layer.

**Changes.** Satellite data over the two decades before 2020 showed an increase of nearly $60\%$ in the Arctic Ocean. For the whole ocean, models project a decrease of $3$ to $10\%$ with continued warming, depending on emissions. This is a model result; records are still short compared with natural variations such as [El Niño](../circulation/el-nino-and-la-nina.md).

## Common mistakes

- **Equating chlorophyll with production.** Cells in dim light contain more chlorophyll, and a high stock may be growing slowly.
- **Confusing compensation and critical depth.** The first refers to one level, the second to the average of a layer.
- **Reading Sverdrup's criterion as a prediction of bloom size.** It concerns the start; nutrients and grazing set the rest.
