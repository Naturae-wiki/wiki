---
id: hydrology/groundwater/land-subsidence-from-groundwater
title: "Land subsidence from groundwater pumping"
summary: "Compaction of aquifer systems as heads fall, effective stress, and examples of subsiding cities and valleys."
prerequisites: [hydrology/groundwater/well-hydraulics, structural-engineering/geotechnical-and-hydraulic-engineering/effective-stress]
tags: [groundwater, subsidence, compaction]
aliases: [Subsidenza da estrazione di acque sotterranee, Subsidenza antropica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Mining Ground Water, in Land Subsidence in the United States (Circular 1182)"
    author: "U.S. Geological Survey"
    url: "https://pubs.usgs.gov/circ/circ1182/pdf/partI_pt1.pdf"
    license: "public-domain"
    note: "Aquitard drainage model, preconsolidation stress, factor 20-100; Santa Clara and San Joaquin subsidence, heads and dates; share of pumped water."
  - title: "Hydraulic and Mechanical Properties Affecting Ground-Water Flow and Aquifer-System Compaction, San Joaquin Valley (OFR 01-35)"
    author: "U.S. Geological Survey"
    url: "https://pubs.usgs.gov/of/2001/of01-35/pdf/ofr0135.pdf"
    license: "public-domain"
    note: "Effective stress and skeletal specific storage definitions; elastic, inelastic storage and vertical conductivity of aquitards."
  - title: "Land Subsidence along the Delta-Mendota Canal, 2003-10 (SIR 2013-5142)"
    author: "U.S. Geological Survey"
    url: "https://pubs.usgs.gov/sir/2013/5142/"
    license: "public-domain"
    note: "8.5 m by 1970, 540 mm in 2008-10 from InSAR, 3200 square km with 20 mm or more, methods, preconsolidation head."
  - title: "Groundwater-related subsidence"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Groundwater-related_subsidence"
    license: "CC-BY-SA-4.0"
    note: "General mechanism, irreversible consolidation of silts and clays, Mexico City, Bangkok and Jakarta, continued subsidence after recovery in Arizona."
---

Water in a buried layer of sand and clay does more than fill the pores: its pressure helps to hold up the ground. When wells lower that pressure, the grains must carry a larger share of the weight above them, and they move closer together. Sand yields little and springs back. Clay yields much more, slowly, and most of the change is permanent. Add up the shortening of many clay beds and the land surface sinks, sometimes by metres, over areas so wide that nobody notices until canals lose their slope, wells break or the sea comes closer.

## From falling head to rising stress

The starting point is [effective stress](../../structural-engineering/geotechnical-and-hydraulic-engineering/effective-stress.md). With compression positive,

$$
\sigma'=\sigma-p,
$$

where $\sigma$ is the total vertical stress, that is the weight of everything above per unit area, $p$ the pore pressure and $\sigma'$ the stress carried by the skeleton of grains.

In a confined aquifer, pumping lowers the head $h$ but hardly changes the weight of the overlying ground, so $\Delta\sigma\approx0$. At a fixed elevation $\Delta p=\rho g\,\Delta h$, hence

$$
\Delta\sigma'=-\rho g\,\Delta h .
$$

Each metre of head lost adds $1000\times9.81=9.8\ \mathrm{kPa}$ to the skeleton, about the weight of half a metre of wet soil. In an unconfined aquifer the effect is smaller, because the soil drained at the water table also becomes lighter.

## Elastic and inelastic compaction

For a layer of thickness $b$ we describe the response with the **skeletal specific storage** $S_{sk}$ (in $\mathrm{m^{-1}}$), the shortening per unit thickness and per metre of head decline. If $\alpha_k$ is the compressibility of the skeleton, the strain is $\alpha_k\,\Delta\sigma'$. For a small strain and a head decline $\Delta s=-\Delta h$ that has reached the whole layer, the shortening is

$$
\Delta b=\alpha_k\,b\,\Delta\sigma'=\alpha_k\rho g\,b\,\Delta s=S_{sk}\,b\,\Delta s,\qquad S_{sk}=\alpha_k\rho g .
$$

The deposits have a memory. The **preconsolidation stress** is the largest effective stress that they have borne in the past. Below it, grains deform elastically and $S_{sk}$ has a small value $S_{ske}$. Above it, clay particles are rearranged into a tighter packing, and the value $S_{skv}$ is 20 to 100 times larger. In terms of head, the threshold is the *preconsolidation head*, often the lowest level reached earlier.

For the aquitards of the San Joaquin Valley in California, analyses of field records gave mean values of $S_{ske}\approx1.5\times10^{-5}\ \mathrm{m^{-1}}$ and $S_{skv}\approx1.05\times10^{-3}\ \mathrm{m^{-1}}$. The coarse aquifer layers are stiffer still: models of the Central Valley used about $3\times10^{-6}\ \mathrm{m^{-1}}$ in the elastic range.

**Worked example.** An aquifer system contains clay beds with a total thickness of $60\ \mathrm{m}$ and the mean properties just given. The head falls by $50\ \mathrm{m}$, and the preconsolidation head lies $10\ \mathrm{m}$ below the initial level. Once the clays have fully adjusted,

$$
\Delta b=60\,\bigl(1.5\times10^{-5}\times10+1.05\times10^{-3}\times40\bigr)=0.009+2.52\approx2.5\ \mathrm{m}.
$$

If the head later recovers by the full $50\ \mathrm{m}$, the clays rebound elastically by $60\times1.5\times10^{-5}\times50=0.045\ \mathrm{m}$. Of the two and a half metres, less than five centimetres come back.

*Check.* In the Santa Clara Valley, the head in one well fell from above the ground to $72\ \mathrm{m}$ below it by 1964, and downtown San Jose sank by about $4.3\ \mathrm{m}$ between 1910 and 1995. That is roughly $6\ \mathrm{cm}$ per metre of decline. Our example gives $5\ \mathrm{cm}$ per metre. The agreement shows that the order of magnitude is right, not that the layers are the same.

## Why the ground sinks late

Water leaves a clay bed slowly. The sands above and below respond quickly to pumping, and the clay then drains towards both faces. With vertical hydraulic conductivity $K'_v$, Darcy's law and the conservation of water inside the bed give a [diffusion equation](../../differential-equations/partial-differential-equations/heat-equation.md) for the head:

$$
S_{skv}\frac{\partial h}{\partial t}=K'_v\frac{\partial^2h}{\partial z^2}.
$$

The problem has one length, the half-thickness $b'/2$, which is the longest path to a face. The combination with the dimension of time is

$$
\tau=\frac{S_{skv}\,(b'/2)^2}{K'_v}.
$$

After a sudden fall of head at both faces, the solution of the equation shows that $93\%$ of the final compaction has taken place at $t=\tau$. At early times the compaction grows as $\sqrt t$.

A mean value for the San Joaquin aquitards is $K'_v=2.4\times10^{-4}\ \mathrm{m/yr}$. A bed $3\ \mathrm{m}$ thick then has

$$
\tau=\frac{1.05\times10^{-3}\times1.5^2}{2.4\times10^{-4}}\approx10\ \mathrm{yr},
$$

and a bed of $10\ \mathrm{m}$ about $110\ \mathrm{yr}$. After ten years the first has done $93\%$ of its compaction and the second only $34\%$. Thick clays therefore continue to compact for decades after heads stop falling, and even while they recover: water levels in the sands rise, but the middle of the clay still has the old high pressure to lose. Such continued sinking after a recovery of about $30\ \mathrm{m}$ has been reported in Arizona.

![Compaction of clay beds of three thicknesses after a sudden and lasting fall of head, computed with the mean San Joaquin values quoted on this page.](../../../figures/hydrology/groundwater/clay-compaction-time.svg)

## Valleys and cities

**San Joaquin Valley.** Heavy pumping for irrigation from the 1920s to 1970 lowered the land locally by more than $8.5\ \mathrm{m}$. More than $13\,000\ \mathrm{km^2}$ sank by over $0.3\ \mathrm{m}$. Canals then brought surface water, pumping fell and sinking slowed. It resumed in droughts: satellite radar showed at least $0.54\ \mathrm{m}$ near one centre during 2008-10. Many deep wells there had reached historical lows, a sign that the preconsolidation head was passed again.

**Santa Clara Valley.** Subsidence reached about $20\ \mathrm{cm}$ per year in 1960-63. Imported water and recharge brought the head back, and the sinking was effectively stopped by about 1969. The land did not return to its old level.

**Other cities.** Mexico City, Bangkok and Jakarta are well-known cases. Unequal settlement cracks and tilts buildings, and in low coastal cities the lost elevation adds to the rise of the sea.

The water squeezed out of the clays is a real but one-time supply. In confined systems with large overdraft it amounts to about 10-30% of the water pumped. The corresponding pore space is lost. Since the coarse layers are nearly elastic, however, most of the storage that wells can use from year to year remains.

## Measurement and common mistakes

Repeated levelling and GPS give the height of selected points. Radar interferometry from satellites (InSAR) maps changes over whole basins. *Extensometers*, pipes or cables anchored at the bottom of a borehole, measure the compaction between the anchor and the surface, and so show at which depth it takes place. Plotting compaction against head reveals the preconsolidation head: the slope steepens when it is passed.

- **Blaming the sand.** The pumped sands lose the pressure first, but most of the permanent shortening is in the clays between them.
- **Equating recovery of water levels with recovery of the land.** Only the elastic part returns.
- **Reading every sinking as pumping.** Natural compaction, tectonics, oil and gas extraction and the wetting of dry loose soils also lower the ground, and can act together.
- **Applying the final formula too early.** $S_{sk}b\,\Delta s$ is an upper limit until $t$ exceeds $\tau$ of the thickest beds.

The falling heads themselves are computed as in [well hydraulics](well-hydraulics.md). The storage coefficients belong to [porosity and storage in aquifers](porosity-and-storage-in-aquifers.md), and coastal cities often face [saltwater intrusion](saltwater-intrusion.md) from the same pumping.
