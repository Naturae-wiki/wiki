---
id: oceanography/coasts-and-sea-ice/sea-ice-dynamics-and-extent
title: "Sea ice dynamics and extent"
summary: "Drift of sea ice under wind and currents, leads and ridges, and the seasonal cycle of Arctic and Antarctic ice extent."
prerequisites: [oceanography/coasts-and-sea-ice/sea-ice-formation]
tags: [sea-ice, ice-drift, pressure-ridges, polar-oceans, climate-change]
aliases: [dinamica del ghiaccio marino, deriva dei ghiacci, estensione del ghiaccio marino]
references:
  - title: "Sea ice"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_ice"
    license: "CC-BY-SA-4.0"
    note: "Fast and drift ice, driving forces, leads, polynyas, ridges, timing of the seasonal cycle, September trend of about 12% per decade."
  - title: "Arctic sea ice decline"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Arctic_sea_ice_decline"
    license: "CC-BY-SA-4.0"
    note: "Definition of extent (15%), minima of 2007, 2012 and 2020, maximum of March 2026, share of old ice, IPCC AR6 statement on ice-free Septembers."
  - title: "Antarctic sea ice"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Antarctic_sea_ice"
    license: "CC-BY-SA-4.0"
    note: "Mean maximum and minimum, record values of 2022 and 2023, IPCC AR6 assessment for 1979-2020, change of behaviour since 2016."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Seen from a ship, pack ice looks like a frozen landscape. Seen from a satellite, it is a crowd in motion. Plates called **floes**, from tens of metres to more than ten kilometres across, drift, turn, separate and collide. Where they part, dark water opens and freezes again within hours. Where they collide, blocks pile up into walls. The ice cover at any moment is the result of both freezing and melting, treated in [sea ice formation](sea-ice-formation.md), and of this traffic.

Ice attached to the coast or grounded is called **fast ice**. All the rest is **drift ice** or pack ice, and this page is mainly about it.

## The forces on a floe

Consider ice of thickness $h$ and density $\rho_i$, so with mass $m=\rho_ih$ per unit area, moving horizontally with speed $u$. Newton's second law per unit area contains five forces:

- the **wind stress** on the upper surface, usually the main driver;
- the **water stress** below, a drag if the ocean is at rest, a push if there is a current;
- the **Coriolis force**, of size $mfu$, with $f$ the Coriolis parameter;
- the weight component along the sloping sea surface, $mg$ times the slope;
- the **internal stress**, the push and shear of neighbouring floes.

Acceleration is negligible over a day or more. In summer, or near the ice edge, floes are far apart and the internal stress is small too. This limit is called **free drift**.

Let the sea be at rest and level. With quadratic drag laws, the wind stress is $\tau_a=\rho_aC_aU^2$, for wind speed $U$, and the water drag is $\tau_w=\rho_wC_wu^2$, opposite to the motion. The Coriolis force is perpendicular to the motion, to its right in the northern hemisphere. The wind stress must cancel both, so by Pythagoras

$$
\left(\rho_wC_wu^2\right)^2+\left(\rho_ihfu\right)^2=\left(\rho_aC_aU^2\right)^2,\qquad
\tan\alpha=\frac{\rho_ihf}{\rho_wC_wu},
$$

where $\alpha$ is the angle by which the drift lies to the right of the wind (to the left in the southern hemisphere).

For thin ice the Coriolis term disappears and

$$
\frac uU=\sqrt{\frac{\rho_aC_a}{\rho_wC_w}} .
$$

With assumed, typical coefficients $C_a=1.2\times10^{-3}$ and $C_w=5.5\times10^{-3}$, and densities $1.3$ and $1025\unit{kg/m^3}$, the ratio is $1.7\%$: the ice moves at roughly one sixtieth of the wind speed.

**Example.** A wind of $10\unit{m/s}$ blows over ice $2\unit{m}$ thick, with $\rho_i=910\unit{kg/m^3}$ and $f=1.4\times10^{-4}\unit{s^{-1}}$. The wind stress is $0.156\unit{N/m^2}$. Solving the first equation gives $u=0.163\unit{m/s}$, about $14\unit{km}$ a day. The drag is $0.150$ and the Coriolis force $0.042\unit{N/m^2}$; indeed $\sqrt{0.150^2+0.042^2}=0.156$. The angle is $15^\circ$.

Nansen, drifting in the Arctic in the 1890s, observed $20^\circ$ to $40^\circ$. Our angle is smaller because the water was treated as a passive brake. In reality the water dragged by the ice is itself deflected, in the spiral that explains [Ekman transport](../circulation/ekman-transport.md), and this adds to the turning.

## Leads, polynyas and ridges

When the pack is compact, floes transmit forces and the free-drift solution overestimates the speed. The ice cover then behaves like a material that resists compression strongly and tension hardly at all. How to describe this *rheology* is still an open problem in models, because most of the deformation is concentrated in narrow cracks.

**Divergence** opens **leads**, long cracks from metres to kilometres wide. Larger openings are **polynyas**. Some are kept open by warm water rising from below, others by steady winds that push new ice away from a coast. The second kind are ice factories: they produce ice, and reject brine, all winter.

Leads matter more than their area suggests. Take air $28\unit{K}$ below freezing and an assumed transfer coefficient of $20\unit{W/(m^2\,K)}$. Open water loses $20\times28=560\unit{W/m^2}$, while ice $2\unit{m}$ thick with conductivity $2.2\unit{W/(m\,K)}$ passes $28/(2/2.2+1/20)=29\unit{W/m^2}$. With $3\%$ of leads the average is $45\unit{W/m^2}$: a small fraction of open water raises the heat loss by more than half.

**Convergence** makes thin ice slide over itself (*rafting*) and breaks thicker ice into **pressure ridges**, with a *sail* above the water and a much deeper *keel* below. Floating requires the weight of the ridge to equal that of the displaced water. For a compact ridge with cross-sections $A_s$ and $A_k$ above and below the water line,

$$
\rho_i(A_s+A_k)=\rho_wA_k\quad\Longrightarrow\quad\frac{A_k}{A_s}=\frac{\rho_i}{\rho_w-\rho_i}\approx8 .
$$

If sail and keel were similar triangles, the keel would be $\sqrt8\approx2.8$ times as deep as the sail is high. Real keels differ, because the blocks leave voids and the slopes are not equal. Ridging explains how ice can exceed the thickness that freezing alone would give.

## Two polar oceans

![Left: balance of the horizontal forces per unit area on ice 2 m thick in free drift, northern hemisphere, drawn to scale for the example in the text. Right: seasonal range of ice extent. The Arctic bar runs from the September 2012 record minimum to the March 2026 maximum; the Antarctic bar from the typical February minimum to the typical September maximum. Dots: September 2020, February 2022 and September 2023.](../../../figures/oceanography/coasts-and-sea-ice/ice-drift-and-extent.svg)

**Extent** is the total area of the map cells in which at least $15\%$ of the surface is ice. **Area** counts the ice alone and is smaller. A cell of $625\unit{km^2}$ that is $60\%$ covered adds $625$ to the extent but $375$ to the area. Passive microwave sensors have measured both nearly continuously since the end of the 1970s, through clouds and darkness.

The Arctic is an ocean surrounded by land. Ice stays inside, survives some summers and thickens by ridging. Its extent peaks in late February or March and is smallest in September. In March 2026 the maximum was about $14.2$ million $\mathrm{km^2}$; the lowest September minimum reported in the source, $3.4$ million, was reached in 2012.

The Antarctic is the reverse, land surrounded by ocean. Nothing stops the ice from drifting north into warmer water, where it melts. The typical range is wide, from about $3$ million $\mathrm{km^2}$ in February to $18$ million in September, and most of the ice is less than a year old.

*Estimate.* Melting $15$ million $\mathrm{km^2}$ of ice, taken as $1\unit{m}$ thick, needs $15\times10^{12}\times910\times3.34\times10^5=4.6\times10^{21}\unit{J}$. Spread over five months it is $23\unit{W/m^2}$ over that area, a modest part of the summer sunlight. The seasonal cycle is therefore easily paid for by the Sun, as long as the energy is absorbed and not reflected.

## Observed changes

**Arctic (observed, 1979 onwards).** Extent has decreased in every month. The September trend is about $-12\%$ per decade relative to the 1981–2010 mean; in March the decline is only a few per cent per decade. Old ice has shrunk too: ice at least four years old was $26\%$ of the cover in 1988 and $7\%$ in 2013. The decline is attributed mainly to warming caused by greenhouse gases, with natural variability superimposed, so that single years, and even decades, depart from the trend. The minima of 2007, 2012 and 2020 were $4.2$, $3.4$ and $3.7$ million $\mathrm{km^2}$. The sixth IPCC report (2021) assessed as likely that the area will fall below $1$ million $\mathrm{km^2}$, the conventional limit for "practically ice-free", in at least one September before 2050.

**Antarctic.** For 1979–2020 the same report found, with high confidence, no significant trend in area. Extent grew slightly until about 2015 and has been mostly below average since 2016. The summer minimum of February 2022 was $1.9$ million $\mathrm{km^2}$, lower still in 2023, and the winter maximum of September 2023 was $17.0$ million, about one million below the previous record low, set in 1986. Whether this is a lasting change of regime, and how much is due to a warmer upper ocean, is under study.

Common mistakes are comparing an extent with an area, judging a trend from two years, and expecting melting sea ice to raise sea level appreciably: it already floats, and the effect is very small. Its role in the energy balance, through the [ice–albedo feedback](../../climate-science/feedbacks-and-sensitivity/ice-albedo-feedback.md) and the insulation of the ocean, is treated in [snow and sea ice in climate](../../climate-science/carbon-ocean-and-cryosphere/snow-and-sea-ice-in-climate.md).
