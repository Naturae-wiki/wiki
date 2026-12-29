---
id: hydrology/groundwater/porosity-and-storage-in-aquifers
title: "Porosity and storage in aquifers"
summary: "Total and effective porosity, specific yield, specific storage and storativity of confined and unconfined aquifers."
prerequisites: [hydrology/groundwater/aquifers-and-aquitards, structural-engineering/geotechnical-and-hydraulic-engineering/soil-phase-relations]
tags: [groundwater, porosity, storativity, specific-yield]
aliases: [porosità efficace, coefficiente di immagazzinamento, immagazzinamento specifico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Specific storage"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Specific_storage"
    license: "CC-BY-SA-4.0"
    note: "Definitions of specific storage, storativity and specific yield, formula with the two compressibilities, table of specific yields, drainage caveats."
  - title: "Compressibility"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Compressibility"
    license: "CC-BY-SA-4.0"
    note: "Table of vertical drained compressibilities of clay, sand, gravel and rock, and compressibility of water at 25 °C."
  - title: "Porosity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Porosity"
    license: "CC-BY-SA-4.0"
    note: "Definition, range from granite to clay, effect of sorting, connected porosity, methods of measurement, particle density."
---

How much water is there under a field, and how much of it can a well obtain? The two answers can be very different. A clay may be half water by volume and give up almost none of it. A deep sand may deliver water for years while remaining completely full. The first case shows that pores differ: small ones hold their water against gravity. The second shows that there are two ways to release water. An aquifer can drain, so that air replaces water in the pores, or it can stay saturated while the water expands a little and the grains are pressed closer together. The second mechanism gives far less water, often by a factor of a hundred or more.

## Total and effective porosity

The **porosity** is the volume of voids divided by the total volume, $n=V_v/V$, a number between $0$ and $1$ ([phase relations](../../structural-engineering/geotechnical-and-hydraulic-engineering/soil-phase-relations.md)). It ranges from less than $0.005$ in solid granite to more than $0.5$ in peat and clay. Three things control it in a sediment:

- **Sorting.** Grains of one size leave more space than a mixture, in which small grains fill the gaps between large ones.
- **Compaction.** Burial squeezes the pores, and porosity generally decreases with depth.
- **Cement.** Minerals that grow between the grains take up space.

The size of the grains does not appear in the list. Equal spheres packed in the same way have the same porosity, whether they are marbles or fine sand. In rocks one also separates *primary* porosity, formed with the rock, from *secondary* porosity, such as fractures and cavities formed later.

Not every pore takes part in the flow. Some are isolated, some are dead ends, and water close to clay surfaces hardly moves. The **effective porosity** $n_e\le n$ counts only the connected space through which water moves. It sets the average speed of the water: if the Darcy flux is $q$ (volume per unit area and time), the mean velocity is $v=q/n_e$. Its value depends somewhat on how it is measured, and it should not be confused with the next quantity.

## Specific yield: water that drains

Lower the water table by $\Delta h$ under an area $A$ and wait. The volume of water that drains by gravity, divided by the volume of ground drained, is the **specific yield**

$$
S_y=\frac{V_{\text{drained}}}{A\,\Delta h}.
$$

The water left behind, clinging to the grains and held by capillarity in the fine pores, defines the **specific retention** $S_r$. Since the pores held one or the other,

$$
n=S_y+S_r .
$$

Clay has large $n$ and nearly all of it is $S_r$. Sand has a smaller $n$ but releases most of it. The figure shows typical values. The yield rises from clay to coarse sand, and falls slightly in coarse gravel. Poor sorting, with fines between the pebbles, is a likely reason.

![Specific yield of unconsolidated deposits: the bars span the minimum and maximum, the dots mark the average. Data from the table in the cited article on specific storage.](../../../figures/hydrology/groundwater/specific-yield-ranges.svg)

Drainage is not instantaneous. Fine pores can go on releasing water for weeks or longer, so a short test gives a value of $S_y$ that is too small.

## Specific storage: water from a full aquifer

In a confined aquifer the pores stay full. The **specific storage** $S_s$ is the volume of water released by a unit volume of saturated aquifer when the head falls by one metre. Its unit is $\mathrm{m^{-1}}$. We derive it with four assumptions: the load above does not change, the strain is only vertical, the individual grains are incompressible, and everything is elastic.

If the head falls by $\Delta h$ at a fixed point, the pore pressure falls by $\gamma_w\Delta h$, with $\gamma_w=9.81\times10^3\unit{N/m^3}$. Two things happen in a volume $V$.

**The skeleton is squeezed.** The total stress $\sigma$ is carried partly by the water and partly by the grains: the [effective stress](../../structural-engineering/geotechnical-and-hydraulic-engineering/effective-stress.md) is $\sigma'=\sigma-u$. With $\sigma$ constant, $\Delta\sigma'=-\Delta u=\gamma_w\Delta h$: the grains take over the load that the water no longer carries. Let the vertical compressibility of the skeleton be $\alpha=-\dfrac{1}{V}\dfrac{\dd V}{\dd\sigma'}$, in $\mathrm{Pa^{-1}}$. The volume shrinks by $\alpha V\gamma_w\Delta h$. The grains do not change volume, so the pores do, and they expel the same volume of water.

**The water expands.** The volume of water is $nV$. With compressibility $\beta=-\dfrac{1}{V_w}\dfrac{\dd V_w}{\dd u}$, it grows by $\beta\,nV\gamma_w\Delta h$, and the excess must leave.

We add the two and divide by $V\Delta h$:

$$
S_s=\gamma_w\,(\alpha+n\beta).
$$

**Dimensions.** $\mathrm{(N/m^3)\times(m^2/N)=m^{-1}}$, as required. **Limit.** For a rigid skeleton, $\alpha\to0$, only the expansion of the water remains. For $n\to0$ and $\alpha=0$ there is no release at all.

For water $\beta=4.6\times10^{-10}\unit{Pa^{-1}}$. For the skeleton, tables give about $1.3$ to $2\times10^{-8}\unit{Pa^{-1}}$ in dense sand, $7\times10^{-8}$ to $2\times10^{-6}$ in clays, and $3$ to $7\times10^{-10}$ in fissured rock. In loose sediments the skeleton therefore dominates, while in rock both terms may count.

## Storativity

For a whole aquifer we integrate over its thickness. The **storativity** $S$, or storage coefficient, is the volume of water released per unit horizontal area for a unit fall in head. It is a pure number.

- **Confined**, with thickness $b$ and uniform $S_s$: $S=S_s\,b$.
- **Unconfined**, with saturated thickness $b$: $S=S_y+S_s\,b\approx S_y$, since the elastic part is normally much smaller.

Confined aquifers have $S$ well below $0.01$, and unconfined ones above it. A pumping test that yields $S=3\times10^{-4}$ therefore indicates confinement, even if the geology is unclear.

A small $S$ means that little water comes from each square metre, so a well must reach far to collect its supply. For the same discharge and transmissivity the depression spreads faster and wider in a confined aquifer, as the [groundwater flow equation](groundwater-flow-equation.md) shows.

## Worked example: the same fall in two aquifers

Pumping lowers the head by $10\unit{m}$ over $20\unit{km^2}$.

**Confined dense sand**, $b=30\unit{m}$, $n=0.30$, $\alpha=1.3\times10^{-8}\unit{Pa^{-1}}$:

$$
S_s=9810\,(1.3\times10^{-8}+0.30\times4.6\times10^{-10})=1.29\times10^{-4}\unit{m^{-1}},
\qquad S=S_sb=3.9\times10^{-3}.
$$

The volume released is $V=S\,A\,\Delta h=3.9\times10^{-3}\times2\times10^7\times10=7.7\times10^5\unit{m^3}$. Only $1\%$ of this comes from the expansion of the water. The rest is squeezed out, so the layer becomes thinner by $\alpha\gamma_w\Delta h\,b=3.8\unit{cm}$.

**Unconfined fine sand**, $S_y=0.21$: $V=0.21\times2\times10^7\times10=4.2\times10^7\unit{m^3}$, more than fifty times as much.

As a check, $S=3.9\times10^{-3}$ lies in the confined range, well below $0.01$. In fissured rock with $\alpha=3.3\times10^{-10}\unit{Pa^{-1}}$, $n=0.10$ and $b=50\unit{m}$, the same formula gives $S_s=3.7\times10^{-6}\unit{m^{-1}}$ and $S=1.8\times10^{-4}$, and the water supplies $12\%$ of the release.

Centimetres of compaction in sand are mostly recovered when the head returns. In clay layers $\alpha$ is about five to a hundred times larger, and much of the compaction can be permanent: see [land subsidence](land-subsidence-from-groundwater.md).

## How they are measured, and common mistakes

Porosity is found on a core from the dry bulk density, $n=1-\rho_b/\rho_s$, with $\rho_s\approx2.65\unit{g/cm^3}$ for quartz-rich grains, or from the water a sample absorbs. A core with $\rho_b=1.75\unit{g/cm^3}$ has $n=0.34$. Compressibility comes from a laboratory consolidation test. $S$ and $S_y$ are best obtained from [pumping tests](well-hydraulics.md), which sample a large volume.

Mistakes to avoid:

- **Taking porosity as the water available.** The available part is $S_y$ if the ground drains, and $S_sb$ if it stays full.
- **Using a confined $S$ after dewatering begins.** When the head falls below the top of the aquifer, the pores start to drain and $S$ jumps to $S_y$.
- **Confusing $S_s$ and $S$.** The first has units of $\mathrm{m^{-1}}$ and belongs to the material. The second belongs to the layer.
- **Using $S_y$ for the velocity.** The two numbers may be close in clean sand, but not in clay.
