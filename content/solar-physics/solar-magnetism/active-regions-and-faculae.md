---
id: solar-physics/solar-magnetism/active-regions-and-faculae
title: Active regions, plages and faculae
summary: Concentrations of magnetic flux around sunspots, their bright faculae and plages, and how flux emerges through the surface.
prerequisites: [solar-physics/solar-magnetism/sunspots]
tags: [solar-physics, active-regions, faculae, magnetic-buoyancy]
aliases: [regioni attive, facole solari, facole cromosferiche]
references:
  - title: "Flare-productive active regions"
    author: Toriumi and Wang, Living Reviews in Solar Physics 16, 3 (2019)
    url: https://doi.org/10.1007/s41116-019-0019-7
    license: CC-BY-4.0
    note: Checked magnetic buoyancy, plasma beta at the base of the convection zone, emergence, the flux classes, rise speed, polarity rules and region 12192.
  - title: "Historical records in solar physics"
    author: Chatzistergos, Living Reviews in Solar Physics 23, 1 (2026)
    url: https://doi.org/10.1007/s41116-026-00044-9
    license: CC-BY-4.0
    note: Checked the visibility of faculae and plage, plage areas of 2 to 8 percent at cycle maxima, polar faculae, and that faculae outlast spots.
  - title: "Combined Surface Flux Transport and Helioseismic Far-Side Active Region Model (FARM)"
    author: Yang et al., Solar Physics 299, 161 (2024)
    url: https://doi.org/10.1007/s11207-024-02405-9
    license: CC-BY-4.0
    note: Checked the supergranular diffusion coefficient of 250 km2/s, typical fluxes of modelled active regions, and the use of Hale's and Joy's laws.
  - title: "On Identifying and Mitigating Bias in Inferred Measurements for Solar Vector Magnetic-Field Data"
    author: Leka et al., Solar Physics 297, 121 (2022)
    url: https://doi.org/10.1007/s11207-022-02039-9
    license: CC-BY-4.0
    note: Checked that plage consists of unresolved bundles of field in nearly field-free gas, and the 200 Mx/cm2 threshold used to select it.
  - title: "Astronomy 2e, Solar Activity above the Photosphere"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59879/index.cnxml
    license: CC-BY-4.0
    note: Checked the definitions of plage and active region and the lines of hydrogen and calcium in which plages are seen.
  - title: "Intensity contrast of solar network and faculae close to the solar limb, observed from two vantage points"
    author: Albert et al. (2023), arXiv:2309.01474
    url: https://arxiv.org/abs/2309.01474
    license: CC-BY-4.0
    note: Checked the evacuated flux tube with a deeper visible layer, the lateral heating and the hot wall effect, with the walls coming into view towards the limb.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Sunspots catch the eye, but they are only the densest knots in a larger magnetic patch. Around them, over an area many times greater, the surface is studded with thousands of thin strands of field. These strands do the opposite of a spot: they make the Sun brighter. The whole patch, with its spots, its bright surroundings and the glowing arches above, is an **active region**. The picture to keep in mind is a rope of magnetic field that has floated up from the interior and broken through the surface as an arch. Its two feet have opposite polarity, one with field pointing out of the Sun and one with field pointing in.

## The parts of an active region

The same strands carry different names at different heights.

In the photosphere they are **faculae** ("little torches"), bright points and threads between the granules. In white light they stand out only towards the edge of the disc, the *limb*, and even there faintly.

In the chromosphere, above the faculae, lie the **plages**, bright extended patches seen in the light of hydrogen and, most clearly, in the K line of ionized calcium. Plages are visible all over the disc. At the maxima of the solar cycle they cover some 2 to $8\%$ of it, roughly ten times the area of the spots.

In the corona the field lines joining the two polarities trap hot gas, which shines in the extreme ultraviolet and X-rays as bright loops.

A magnetogram shows what these layers share: two patches of opposite polarity, side by side, each containing any spots, pores and faculae of that sign. The patches usually lie nearly east and west of each other, with the leading one slightly nearer to the equator. In one hemisphere the leading polarity is nearly always the same during one cycle, and in the other hemisphere it is the opposite. Between 3 and $9\%$ of regions break this rule.

![Schematic cut through a simple active region, not to scale. A loop of magnetic flux has risen from the convection zone. Where its legs cross the photosphere there are sunspots of opposite polarity, marked plus and minus, with faculae around them, plage above the faculae in the chromosphere, and arches in the corona.](../../../figures/solar-physics/solar-magnetism/active-region-emergence.svg)

## Why magnetic flux floats

The balance of pressures used for [sunspots](sunspots.md) also explains why flux rises. Consider a horizontal tube of field $B$ inside the convection zone, in pressure balance and at the same temperature $T$ as its surroundings:

$$
p_\text{e}-p_\text{i}=\frac{B^2}{2\mu_0}.
$$

In an ideal gas at one temperature, density is proportional to pressure. Dividing by $p_\text{e}$,

$$
\frac{\rho_\text{e}-\rho_\text{i}}{\rho_\text{e}}=\frac{B^2/2\mu_0}{p_\text{e}}=\frac1\beta ,
$$

where $\beta$ is the ratio of gas pressure to magnetic pressure. The gas in the tube is lighter than the gas around it, so by Archimedes' principle the tube is pushed upwards with an initial acceleration of about $g/\beta$. This is **magnetic buoyancy**, pointed out by Eugene Parker in 1955.

At the base of the convection zone models often assume a field of $10\unit{T}$, for which $\beta\approx10^5$. Gravity there is about $500\unit{m/s^2}$, so the acceleration is only $5\times10^{-3}\unit{m/s^2}$. Even so, a free rise through $2\times10^8\unit{m}$ would take $\sqrt{2\times2\times10^8/0.005}\unit{s}\approx3$ days. The drag of the surrounding gas makes the real journey longer, but the estimate shows that strong flux cannot stay buried for years unless something holds it down. If one part of a tube is lifted, gas also drains along the field lines towards the lower parts and makes the crest lighter still. The result is an arch shaped like the letter $\Omega$. How deep the flux of active regions really comes from is still debated.

## Emergence at the surface

Below the surface the pressure falls so fast that the rising tube swells and flattens, and convection shreds it. The new region therefore appears not as one arch but as many small elements of both polarities mixed together. Within hours to days the elements drift, those of one sign to one side and those of the other sign to the other. Equal signs merge into pores, and pores into spots.

The outcome depends on how much flux arrives. If the region brings less than about $10^{12}\unit{Wb}$ in all ($10^{20}\unit{Mx}$), it does not grow beyond a small, short-lived *ephemeral region*. Within larger regions, concentrations of $2.5\times10^{11}$ to $5\times10^{12}\unit{Wb}$ become pores, and larger ones become spots with penumbrae. A big active region holds some $10^{14}\unit{Wb}$. Region 12192, in October 2014, had spots covering 2750 millionths of the solar hemisphere, about $8\times10^9\unit{km^2}$, more than 60 times the cross-section of the Earth.

Local helioseismology can sometimes detect the flux before it surfaces. In one well-studied region the disturbance rose from a depth of $65\,000\unit{km}$ at about $0.6\unit{km/s}$. That takes $1.1\times10^5\unit{s}$, or 30 hours, roughly the warning time such a detection could give.

## Why faculae are bright near the limb

A strand of kilogauss field is evacuated like a small spot, so its visible floor also lies below the normal surface. But it is narrow, a few hundred kilometres or less, and light from the hot granules on both sides leaks in and warms it. A spot is far too wide for this.

From above, one looks down at the small floor. From the side, one looks through the thin gas of the strand onto its far wall, which is the flank of a granule. That gas is hotter than the layer normally seen at the same slanting angle, so it looks bright. This is the **hot wall** effect.

![A strand of magnetic flux 200 kilometres wide, with its visible floor 205 kilometres below the normal surface, drawn to scale. Seen from above, the walls are edge-on. Seen at 50 degrees from the vertical, the line of sight crosses the thin gas and ends on the hot wall on the side of the limb, drawn as a thick bar.](../../../figures/solar-physics/solar-magnetism/facula-hot-wall.svg)

## Worked example: one strand

Take a strand $w=200\unit{km}$ wide with $B=0.14\unit{T}$ at the level where the outside pressure is $p_\text{e}=10^4\unit{Pa}$, and the scale height $H=135\unit{km}$ of the previous page (rounded, illustrative values).

**Depth of the floor.** The magnetic pressure is $0.14^2/2\mu_0=7.8\times10^3\unit{Pa}$, so $p_\text{i}=0.22\,p_\text{e}$. If the ratio stays the same at all depths, the inside pressure reaches $10^4\unit{Pa}$ at a depth

$$
h=H\ln\frac{1}{0.22}=205\unit{km}.
$$

**Visible wall.** At an angle $\theta$ from the vertical, a ray that grazes the near edge meets the far wall at a depth $w/\tan\theta$. The visible height of wall is the smaller of this and $h$. Projected on the sky it measures

$$
h\sin\theta\ \text{ for }\tan\theta<w/h,\qquad w\cos\theta\ \text{ for }\tan\theta>w/h .
$$

It is zero at the disc centre, grows to about $140\unit{km}$ at $44^\circ$, and shrinks to $52\unit{km}$ at $75^\circ$. All of this is below about $0.2''$ as seen from the Earth, which is why the walls were resolved only with large telescopes. Foreshortening shrinks the ordinary surface as well, so the walls remain a sizeable share of what is seen near the limb.

**Spreading with height.** With a constant ratio $p_\text{i}/p_\text{e}$, $B^2$ falls like the pressure, $B\propto e^{-z/2H}$. The flux $\pi R^2B$ of a round strand is conserved, so its radius grows as $R\propto e^{z/4H}$. If strands fill $5\%$ of the surface, they touch when $R$ has grown by $\sqrt{20}$, at $z=4H\ln\sqrt{20}=810\unit{km}$. This is in the chromosphere. There the field fills all the space, which is one reason why plages look continuous while faculae are speckled.

## How a region fades

Emergence takes days, decay takes weeks to months. Spots break up first. The shifting cells of supergranulation then carry the fragments in random directions, and the effect over many cells resembles diffusion, with a coefficient of about $\eta=250\unit{km^2/s}$ in models. In one solar rotation of 27 days the flux spreads by about $\sqrt{4\eta t}=4.8\times10^4\unit{km}$. Faculae and plage thus outlive the spots and end as part of a weak network over the whole Sun. Where opposite polarities meet, they cancel.

## Checks and misconceptions

- **Limit of weak field.** For $B\to0$, $\beta\to\infty$: buoyancy, depression and brightening all vanish.
- **"Faculae are hotter gas lying on the surface."** They are openings that show deeper, hotter layers from the side.
- **"No spots, no activity."** Many regions have plage and no spots, either because their flux is small or because the spots have already decayed.
- **"Faculae belong only to active regions."** Small faculae near the poles are most numerous around the *minimum* of the sunspot cycle.
- **Limits of the example.** Real strands have curved, irregular walls and flowing gas. The model gives sizes and trends, not the measured contrast.

## Connections

The order of the polarities and the latitudes where regions appear are taken up in *the solar cycle*. The balance between dark spots and bright faculae sets the small changes in sunlight described in *variation of the solar irradiance*. Active regions with tangled polarities are the seat of most large *solar flares*.
