---
id: solar-physics/solar-atmosphere/granulation-and-supergranulation
title: Granulation and supergranulation
summary: The cellular pattern of convective cells at the solar surface on scales from a thousand to thirty thousand kilometres.
prerequisites: [solar-physics/solar-atmosphere/solar-photosphere]
tags: [solar-physics, photosphere, convection, doppler-effect, magnetic-network]
aliases: [granulazione solare, supergranulazione, granuli solari]
references:
  - title: Dynamics of Large-Scale Solar Flows
    author: H. Hotta, Y. Bekki, L. Gizon, Q. Noraz and M. Rast
    url: https://doi.org/10.1007/s11214-023-01021-6
    license: CC-BY-4.0
    note: Checked sizes, speeds, lifetimes and intensity contrast of the cells, the cell-size estimate of four density scale heights, mesogranulation, and the convective conundrum.
  - title: Astronomy 2e, The Structure and Composition of the Sun
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Checked granule diameters, lifetimes, speeds and temperature contrast, supergranule size and lifetime, and the density of the photosphere.
  - title: Supergranulation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Supergranulation
    license: CC-BY-SA-4.0
    note: Checked the flow speed of 300 to 500 m/s and the discovery by Hart in the 1950s and by Leighton, Noyes and Simon in the 1960s.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Through a good telescope the Sun's surface is not smooth. It looks like a tray of rice grains: bright patches about 1,000 km across, separated by narrow dark lanes, all of them changing within minutes. These **granules** are the tops of rising columns of hot gas. Measure velocities instead of brightness and a second, larger pattern appears, with cells about 30,000 km across in which the gas streams sideways from the centre to the edge. These are **supergranules**. Together the two patterns are the visible end of the convection that carries the Sun's energy through its outer 200,000 km.

## Two patterns side by side

Values differ between methods, so the table gives typical ranges. One megametre (Mm) is 1,000 km.

| | Granules | Supergranules |
|---|---|---|
| Diameter | about 1 Mm | about 30 to 35 Mm |
| Lifetime | 5 to 10 min | about a day |
| Main motion | vertical, 1 to 3 km/s | horizontal, 0.1 to 0.5 km/s |
| Temperature contrast | centres 50 to 100 K hotter | about 1 K |
| Best seen in | brightness | Doppler shift, magnetic maps |

The table explains why granules were known to William Herschel by 1801, while supergranules had to wait for A. B. Hart's Doppler measurements in the 1950s and the work of Robert Leighton, Robert Noyes and George Simon in the 1960s. A blackbody's brightness grows as $T^4$, so a small change $\Delta T$ changes it by the fraction $4\Delta T/T$. At $T = 5800\unit K$, $100\unit K$ gives 7 percent, an obvious contrast. One kelvin gives 0.07 percent, lost among the granules.

![Vertical section through one supergranule, with depth and width on the same scale. About thirty granules fit across it. The cool downdrafts of the granules, drawn schematically, merge into fewer and wider spaced ones with depth, while the surface flow carries magnetic field to the edges, where it collects as the magnetic network.](../../../figures/solar-physics/solar-atmosphere/granules-and-supergranule-section.svg)

## A granule is driven from above

In a pan of water the heat source is below. In a granule the action is at the top. Gas rises almost without losing heat until it reaches the [photosphere](solar-photosphere.md), where photons can suddenly escape. Within a short distance it cools, its hydrogen ions recombine, and it becomes heavier than the hot gas around it. The cold gas slides sideways and falls through the narrow lanes between the granules. It is this sinking cold gas, more than any push from beneath, that drives the flow.

The lanes are narrow for a reason. Rising gas enters thinner layers and must expand, so upflows are broad and smooth. Sinking gas is squeezed, so downflows are narrow, fast and turbulent.

**How fast must the gas rise?** Fast enough to replace the energy radiated away, $F = 6.3\times10^7\unit{W/m^2}$. Just below the surface take $T\approx10^4\unit K$, a tenth of the hydrogen ionised (an illustrative value) and, per hydrogen atom, a mass of $1.35$ atomic units to allow for helium. Each hydrogen atom then delivers heat $\frac52k_\text BT = 2.15\unit{eV}$ and ionisation energy $0.1\times13.6 = 1.36\unit{eV}$, so, as a rough estimate that ignores the heat still left in the sinking gas,

$$
e = \frac{(2.15+1.36)\times1.60\times10^{-19}\unit J}{1.35\times1.66\times10^{-27}\unit{kg}} = 2.5\times10^8\unit{J/kg}.
$$

With the photospheric density, about one ten-thousandth of that of air or $\rho\approx1.2\times10^{-4}\unit{kg/m^3}$, the flux $F = \rho v e$ requires

$$
v = \frac{F}{\rho e} = \frac{6.3\times10^7}{1.2\times10^{-4}\times2.5\times10^8}\approx2\unit{km/s}.
$$

That is within the observed range, and about a quarter of the local speed of sound. A slower granule cannot keep up with its own radiation, and its centre darkens.

## What sets the size of a cell

Density falls quickly with height. Over one **density scale height** $H$ it drops by a factor $e$, so gas rising through that distance cannot all fit into the layer above. Most of it must leave sideways. Model a cell as a cylinder of diameter $d$ and height $H$. What enters through the bottom leaves, roughly, through the side:

$$
\frac{\pi d^2}{4}\,\rho v_z = \pi d H\,\rho v_h
\quad\Rightarrow\quad
d = 4H\,\frac{v_h}{v_z}.
$$

If the horizontal speed $v_h$ is similar to the vertical speed $v_z$, a cell is about four scale heights wide.

**Granules.** Near the surface $k_\text BT/\mu m_\text ug$, with $T\approx10^4\unit K$, a mean particle mass $\mu\approx1.25$ and $g = 274\unit{m/s^2}$, is about $240\unit{km}$. This gives $d\approx1\unit{Mm}$, as observed. There is also an upper limit. A wide granule needs a fast sideways flow to empty it, while $v_z$ must stay near $2\unit{km/s}$ to keep it bright. Since $v_h$ can hardly exceed the speed of sound, some $8\unit{km/s}$, granules cannot grow much beyond $4\times240\times8/2\approx4000\unit{km}$. Large granules do in fact go dark in the middle and split.

**Deeper cells.** Below the surface layers the gas follows an adiabat. If partial ionisation is ignored, $T$ grows in proportion to the depth $z$ and $\rho\propto T^{3/2}$. Hence $H = \rho/(\dd\rho/\dd z) = \frac23z$ and

$$
d\approx4H = \tfrac83\,z .
$$

The deeper the layer, the larger its cells. A width of $30\unit{Mm}$ belongs to a depth of about $11\unit{Mm}$, only a twentieth of the way through the convection zone. At its bottom, at $200\unit{Mm}$, the same rule gives several hundred megametres: the *giant cells*.

## Why supergranules stand out

The estimate gives cells of every size, with nothing special at $30\unit{Mm}$. Yet the spectrum of horizontal velocities at the surface has a clear peak there. The origin of supergranulation is still debated. An early suggestion, that the ionisation of helium at a certain depth picks out the scale, is not supported by simulations. A recent proposal turns the question round: the scale marks the largest cells that are still strongly driven, and the motion below them is weaker than expected. Most computer models, including those that reproduce granules in detail, predict instead that power keeps growing towards larger scales. Giant cells as strong as in the models would be easy to observe, and they are not. This disagreement is known as the *convective conundrum*.

Between the two patterns, cells of 5 to 10 Mm called *mesogranules* have been reported. Most recent studies find no separate peak at that size, only a continuous range of motions.

## Seeing flows with the Doppler effect

Light from gas approaching at speed $v$ is shifted by $\Delta\lambda = -\lambda v/c$. At $600\unit{nm}$, a supergranular speed of $300\unit{m/s}$ gives only $6\times10^{-4}\unit{nm}$, but averaging over many granules and several minutes brings it out. The signal has a telling geometry. A horizontal flow has no component along the line of sight at the centre of the disc, so the pattern fades there. Towards the limb each cell shows one side approaching and the other receding.

Granules leave a mark even when they are not resolved. Suppose upflows cover two thirds of the area at $1\unit{km/s}$. Equal mass flux in the remaining third then requires $2\unit{km/s}$ downwards. If the lanes are 7 percent fainter, as found above for $100\unit K$, the mean velocity weighted by brightness is

$$
\frac{\frac23(1)(1)-\frac13(0.93)(2)}{\frac23+\frac13(0.93)} = 0.05\unit{km/s}\ \text{upwards}.
$$

No net mass moves, yet spectral lines from the whole surface are slightly blueshifted, because the rising gas is brighter. This **convective blueshift** must be allowed for when the velocities of stars are measured to metres per second.

## The magnetic network

Weak magnetic field is carried along by the gas. A supergranule sweeps it from centre to edge, $15\unit{Mm}$ at $300\unit{m/s}$, in about 14 hours, which is less than the cell's lifetime. (Some studies give speeds nearer $100\unit{m/s}$. The crossing then takes 42 hours, longer than one cell lasts.) The field collects in the boundaries and forms the **magnetic network**, visible in magnetic maps and as a bright mesh in the violet calcium K line from the [chromosphere](chromosphere-and-transition-region.md). Supergranules can therefore be traced without measuring any velocity.

## Common misconceptions

- **"Granules are small."** They look small beside the Sun. Each is as wide as a large country, and close to eight million would be needed to cover the surface.
- **"The dark lanes are cold."** They are cooler by one or two percent and still thousands of kelvin hot.
- **"Sunspots are big granules."** Spots are dark because strong magnetic fields hold convection back.
- **"Supergranules are just clusters of granules."** They have their own flow, one that carries granules along with it.

## Connections

The page builds on the [photosphere](solar-photosphere.md), whose sudden transparency drives the flow, and applies the results of the [convection zone](../solar-interior/solar-convection-zone.md). The classical laboratory relative, with its regular cells, is [Rayleigh–Bénard convection](../../fluid-dynamics/instabilities-and-turbulence/rayleigh-benard-convection.md). Granular motions shake magnetic field lines and excite sound waves, which leads on to the *coronal heating problem* and to [helioseismology](../solar-interior/helioseismology.md).
