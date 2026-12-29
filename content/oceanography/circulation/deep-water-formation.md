---
id: oceanography/circulation/deep-water-formation
title: "Deep water formation"
summary: "Cooling and brine rejection in the Nordic, Labrador, Weddell and Ross Seas, open-ocean convection and overflows."
prerequisites: [oceanography/circulation/water-masses-and-ts-diagrams]
tags: [deep-convection, north-atlantic-deep-water, antarctic-bottom-water, brine-rejection, overflow]
aliases: [formazione di acque profonde, convezione profonda oceanica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Open ocean convection"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Open_ocean_convection"
    license: "CC-BY-SA-4.0"
    note: "Sites, three phases, plume and chimney sizes, vertical speed, deepening law, role of eddies, Labrador and Greenland Sea trends."
  - title: "North Atlantic Deep Water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/North_Atlantic_Deep_Water"
    license: "CC-BY-SA-4.0"
    note: "Labrador Sea Water, overflow sills and depths, composition of the overflows, Denmark Strait transport of 2.5 Sv growing to 10 Sv, CFC ages."
  - title: "Antarctic bottom water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Antarctic_bottom_water"
    license: "CC-BY-SA-4.0"
    note: "Four formation regions, coastal polynyas, 2,000 km³ of ice (10% of Southern Ocean sea ice), Mertz Glacier event of 2010."
  - title: "Southern Ocean overturning circulation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Southern_Ocean_overturning_circulation"
    license: "CC-BY-SA-4.0"
    note: "Formation of 5 ± 5 Sv of bottom water in the lower cell, weakening of the lower cell by 10-20% in recent decades."
---

Most of the deep ocean is close to freezing, even under the tropical sun. That water was not cooled where it lies. It was at the surface once, in winter, in one of a few stormy or icy places near the poles, and it sank.

Sinking to the bottom is hard. The ocean is layered, light water on top, and surface water must become denser than everything beneath it. Two processes can do that: **cooling** by cold winds, and the addition of **salt**, by evaporation or by the freezing of sea ice. This page explains how much each contributes, and the two routes by which the dense water goes down: convection in the open sea, and flow down a slope.

## Making water dense

For small changes the density of sea water varies as $\Delta\rho/\rho=-\alpha\,\Delta T+\beta\,\Delta S$, with $\alpha$ the thermal expansion coefficient and $\beta$ the coefficient for salt (see [equation of state](../seawater/equation-of-state-of-seawater.md)).

Take Atlantic water of salinity $34.9\unit{g/kg}$. The equation of state shows that cooling it from $10$ to $3\unit{^\circ C}$ raises its surface density by $0.93\unit{kg/m^3}$. But the last degrees count little. Between $0\unit{^\circ C}$ and freezing at $-1.9\unit{^\circ C}$, water of $34.5\unit{g/kg}$ gains just $0.07\unit{kg/m^3}$, because $\alpha$ is small in the cold: about $2.5\times10^{-5}\unit{K^{-1}}$ at freezing, against $9.0\times10^{-5}$ at $3\unit{^\circ C}$. Adding $0.3\unit{g/kg}$ of salt gives $0.24\unit{kg/m^3}$.

At the freezing point the ocean cannot cool further, and the heat it loses comes from making ice. A growing crystal expels most of the salt; this is **brine rejection**, described in [sea ice formation](../coasts-and-sea-ice/sea-ice-formation.md). We can compare the two uses of the same heat loss. One joule per kilogram of water,

- used for cooling, changes the density by a fraction $\alpha/c_p=2.5\times10^{-5}/3990=6.3\times10^{-9}$, with $c_p$ the specific heat in $\mathrm{J/(kg\,K)}$;
- used for freezing, makes $1/L$ kilograms of ice, with $L=3.34\times10^5\unit{J/kg}$. If water of $34\unit{g/kg}$ becomes ice of $5\unit{g/kg}$, the fraction is $\beta\times29/L=7.9\times10^{-4}\times29/3.34\times10^5=6.9\times10^{-8}$.

Freezing is eleven times as effective, provided that the ice is carried away. If it melts in the same place, the gain is lost.

## Convection in the open ocean

Deep convection is observed in the Labrador and Greenland Seas, in the Weddell Sea and in the north-western Mediterranean. It goes through three phases.

1. **Preconditioning.** A cyclonic circulation lifts the density surfaces like a dome, so that weakly stratified water comes near the surface.
2. **Deep mixing.** Strong heat loss makes the surface water overturn in **plumes**, $100\unit{m}$ to $1\unit{km}$ wide, with vertical speeds up to $10\unit{cm/s}$. Together they mix a **chimney**, $10$ to $50\unit{km}$ across and $1$ to $2\unit{km}$ deep.
3. **Spreading.** The dense column collapses under gravity and rotation. [Eddies](mesoscale-eddies.md) carry it sideways, while light water closes over the top.

**How fast does the mixed layer deepen?** Let the water have a uniform buoyancy frequency $N$, defined by $N^2=-(g/\rho)\,\partial\rho/\partial z$. The surface loses heat at a constant rate $Q$, in $\mathrm{W/m^2}$. We neglect all horizontal exchange, and assume that convection mixes the water without digging into the layer below. The loss of buoyancy per unit area and time is

$$
B=\frac{g\alpha Q}{\rho c_p}.
$$

After a time $t$ the layer is uniform down to a depth $h$, where its density equals the initial density at that depth. At depth $z'$ below the surface the buoyancy has therefore decreased by $N^2(h-z')$. The sum over the layer must equal what was taken out:

$$
\int_0^hN^2(h-z')\,\dd z'=\frac{N^2h^2}2=Bt
\quad\Longrightarrow\quad
h=\frac{\sqrt{2Bt}}N .
$$

The depth grows as $\sqrt t$ and is inversely proportional to $N$.

## Worked example: a winter in the Labrador Sea

Assume $Q=300\unit{W/m^2}$, water at $3\unit{^\circ C}$ with $\alpha=9.0\times10^{-5}\unit{K^{-1}}$, and weak stratification, $N=5\times10^{-4}\unit{rad/s}$. These are round values chosen for the example. Then

$$
B=\frac{9.81\times9.0\times10^{-5}\times300}{1028\times3990}=6.5\times10^{-8}\unit{m^2/s^3}.
$$

After $60$ days $h=\sqrt{2\times6.5\times10^{-8}\times5.2\times10^6}/(5\times10^{-4})=1640\unit{m}$. *Check:* observed winter mixing in the Labrador Sea reaches between $1000$ and $2000\unit{m}$. With $N$ four times larger the same winter would mix $410\unit{m}$. That is why deep convection needs preconditioning, and why it is confined to a few places.

In reality eddies bring light water in from the sides, and deepening stops when they supply as much buoyancy as the surface loses.

![Depth of a convecting mixed layer against time for a heat loss of 300 watts per square metre, computed from the formula in the text for three values of the buoyancy frequency $N$. The shaded band is the range of winter mixing depths observed in the Labrador Sea](../../../figures/oceanography/circulation/convective-deepening.svg)

## Overflows from the Nordic Seas

North of the Greenland-Iceland-Scotland Ridge, warm salty Atlantic water loses its heat and becomes dense. It cannot leave at depth, since the ridge closes the basin like the rim of a bathtub. The dense water fills the basin until it spills over the lowest gaps: the Denmark Strait, at about $600\unit{m}$, and the Faroe Bank Channel, at about $850\unit{m}$.

Beyond the sill it runs down the slope as a dense current, turned by the Coriolis force so that it follows the depth contours more than it descends. On the way it **entrains** the water around it, that is, it draws in and mixes with it. One estimate gives $30\%$ of entrained water in the overflows. The transport of the Denmark Strait branch grows from $2.5\unit{Sv}$ ($1\unit{Sv}=10^6\unit{m^3/s}$) to $10\unit{Sv}$ south of Greenland, as it mixes and other deep waters join it. The final properties are thus those of a mixture, warmer and less dense than the source. Together with Labrador Sea Water above, the overflows form **North Atlantic Deep Water**.

## Antarctic shelves

The densest large water mass, **Antarctic Bottom Water**, forms at the edge of Antarctica: in the Weddell and Ross Seas, off the Adélie Coast and near Cape Darnley. Here salt is the main agent. Winds blowing off the continent push new ice away from the coast and keep areas of open water, called *coastal polynyas*, in which ice forms all winter. The salty shelf water then flows down the continental slope, mixing with the warmer deep water of the Southern Ocean.

**An estimate.** The coastal polynyas make about $2000\unit{km^3}$ of ice in a season. With an ice density of $910\unit{kg/m^3}$ and $29\unit{g/kg}$ of salt left behind, they release $2\times10^{12}\times910\times0.029=5.3\times10^{13}\unit{kg}$ of salt. Suppose the shelf water needs $0.3\unit{g/kg}$ more salt to sink. The salt suffices for $1.8\times10^{17}\unit{kg}$ of water, or, spread over a year, $5\unit{Sv}$. This agrees with a published estimate of $5\pm5\unit{Sv}$ formed in the cell near the continent, but both numbers are uncertain.

## Evidence and variability

Newly sunk water carries a signature of the surface: high oxygen, and man-made gases such as chlorofluorocarbons. These gases showed that Denmark Strait water found $450\unit{km}$ downstream had left the surface less than two years before.

Formation varies. In the Labrador Sea it follows the strength of winter storms, and thus the [North Atlantic Oscillation](../../climate-science/variability-and-natural-forcing/north-atlantic-oscillation.md), and in some years hardly any new deep water forms. When the tongue of the Mertz Glacier broke off in 2010, the export of bottom water near Adélie Land fell by up to $23\%$. Over recent decades the bottom-water cell is estimated to have weakened by $10$-$20\%$, in part because meltwater from the ice sheet freshens the shelves, and in part through natural variability. How fast this continues is a matter of active research.

## Common mistakes

- **Imagining a wide downward stream.** Plumes go down while other water rises between them. A chimney mainly mixes; net sinking happens largely near slopes and boundaries.
- **Thinking that the coldest water sinks deepest.** In the Arctic very cold water floats at the surface because it is fresh.
- **Equating deep mixing with the strength of the circulation.** They are linked, but not proportional: see [thermohaline circulation](thermohaline-circulation.md) and the [Atlantic overturning](atlantic-meridional-overturning-circulation.md).
