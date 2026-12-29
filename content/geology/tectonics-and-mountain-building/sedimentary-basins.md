---
id: geology/tectonics-and-mountain-building/sedimentary-basins
title: "Sedimentary basins and subsidence"
summary: "Rift, passive-margin, foreland and strike-slip basins, thermal subsidence models and basin fill."
prerequisites: [geology/tectonics-and-mountain-building/isostasy, geology/tectonics-and-mountain-building/continental-rifting]
tags: [sedimentary-basin, subsidence, mckenzie-model, foreland-basin, backstripping]
aliases: ["bacini sedimentari", "subsidenza termica", "bacini di avanfossa"]
references:
  - title: "Sedimentary basin"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Sedimentary_basin
    license: CC-BY-SA-4.0
    note: "Checked: number, size and thickness of basins, basin types with examples, stretching, flexure and thermal mechanisms, pull-apart basins, role of sediment load."
  - title: "Foreland basin"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Foreland_basin
    license: CC-BY-SA-4.0
    note: "Checked: peripheral and retroarc types, four depozones, underfilled and overfilled stages, more than 12 km of fill in the Ganges Basin."
  - title: "Back-stripping"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Back-stripping
    license: CC-BY-SA-4.0
    note: "Checked: Watts and Ryan 1976, exponential porosity law and the back-stripping equation, derived again here."
  - title: "Seafloor spreading"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Seafloor_spreading
    license: CC-BY-SA-4.0
    note: "Used the plate-model parameters: 125 km, 1350 degrees C, expansion coefficient 3.2e-5 per degree, time constant 62.8 million years."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A pile of river sand ten kilometres thick was not dropped into a hole ten kilometres deep. It was laid down in shallow water, layer after layer, while the ground below kept sinking. A **sedimentary basin** is a region where the crust has subsided for long enough to collect such a pile. The key question is therefore not where the sediment came from but why the floor went down. There are three main answers: the plate was stretched, it cooled, or it was bent by a load.

More than six hundred basins are known. They cover from tens to more than a million square kilometres, and their fill is from one to almost twenty kilometres thick. They hold most of the readable history of the Earth's surface, along with coal, oil, gas and much groundwater.

## Types of basin

| type | setting | why it sinks | examples |
|---|---|---|---|
| rift | divergent | crust stretched and thinned | East African lakes, Rhine Graben |
| passive margin | old edge of a rift, inside a plate | cooling, weight of sediment | Atlantic coast of North America |
| foreland | in front of a mountain belt | plate bent by the weight of thrust sheets | Ganges Basin, Molasse Basin |
| pull-apart | bend or step in a strike-slip fault | local stretching | Dead Sea |
| forearc and trench | above or at a subducting plate | plate bending, dam formed by the accretionary wedge | Sumatra |
| cratonic | inside an old continent | poorly understood | Michigan, Williston |

One basin may pass through several types. A rift becomes a passive margin, and if the ocean later closes, the margin is loaded by thrusts and becomes a foreland basin.

The space available for sediment is called **accommodation**. It is created by subsidence and by a rise of sea level. If sediment arrives faster than space forms, the basin fills up and rivers cross it; if slower, the water deepens.

## Stretch, then cool: the McKenzie model

Consider lithosphere of thickness $a$ with crust of thickness $c$, floating on hot mantle (the asthenosphere). It is suddenly stretched by a factor $\beta$, as in [continental rifting](continental-rifting.md), so that every layer becomes thinner by $1/\beta$. Two things happen, one at once and one slowly.

**Initial subsidence.** Light crust is replaced by denser mantle, which pulls the surface down. Cold, dense lithospheric mantle is replaced by hot, lighter asthenosphere, which pushes it up. Let $\rho_c$, $\rho_l$, $\rho_a$ and $\rho_w$ be the mean densities of crust, lithospheric mantle, asthenosphere and water. By [isostasy](isostasy.md) the mass above a fixed depth is the same before and after. Stretching removes the fraction $1 - 1/\beta$ of crust and lithospheric mantle; water of depth $S_i$ and a layer $a(1 - 1/\beta) - S_i$ of asthenosphere take their place:

$$
\left(1 - \frac1\beta\right)\left[c\rho_c + (a - c)\rho_l\right] = \left[a\left(1 - \frac1\beta\right) - S_i\right]\rho_a + S_i\rho_w .
$$

Solving,

$$
S_i = \left(1 - \frac1\beta\right)\frac{c(\rho_a - \rho_c) - (a - c)(\rho_l - \rho_a)}{\rho_a - \rho_w}.
$$

Take $a = 125\unit{km}$, $c = 35\unit{km}$ and a base at $1350\unit{^\circ C}$. Rock densities of $2800$ and $3300\unit{kg/m^3}$ at $0\unit{^\circ C}$, with thermal expansion $\alpha = 3.2\times10^{-5}\unit{K^{-1}}$, give $\rho_c = 2783$, $\rho_l = 3209$ and $\rho_a = 3157\unit{kg/m^3}$; $\rho_w = 1030\unit{kg/m^3}$. Then $S_i = 4.0\unit{km}\times(1 - 1/\beta)$. For $\beta = 2$ the floor drops by $2.0\unit{km}$. With crust only $15\unit{km}$ thick the sign changes, and stretching would *raise* the surface.

**Thermal subsidence.** The stretched plate is hot. It cools over the following tens of millions of years, back towards its original thickness, but now with more mantle and less crust. Solving the heat equation for a slab and keeping the slowest term gives

$$
S_t(t) = E_0\,\frac\beta\pi\sin\frac\pi\beta\left(1 - e^{-t/\tau}\right),\qquad E_0 = \frac{4a\rho_m\alpha T_m}{\pi^2(\rho_m - \rho_w)},\qquad \tau = \frac{a^2}{\pi^2\kappa}.
$$

Here $\rho_m = 3300\unit{kg/m^3}$ and $T_m = 1350\unit{^\circ C}$. They give $E_0 = 3.2\unit{km}$, and with diffusivity $\kappa = 8\times10^{-7}\unit{m^2/s}$ the time constant is $\tau = 63$ million years. These are the same numbers that describe the deepening of [ocean floor](mid-ocean-ridges-and-seafloor-spreading.md), because the process is the same.

For $\beta = 2$, $S_t = 1.1\unit{km}$ after 50 million years and $1.6\unit{km}$ after 100, tending to $2.0\unit{km}$. Subsidence is fast at first and then dies away. This gives a stretched basin its typical section: wedges of rift sediment between faults, covered by a broad sag, almost without faults, that reaches beyond the edges of the rift. The North Sea shows this pattern.

![(a) Subsidence of a basin under water in the stretching model, for four stretching factors: the drop at time zero is the initial subsidence, the curves are the cooling that follows. (b) Deflection of a broken elastic plate, elastic thickness 30 km, by a load at its edge, in a basin filled with sediment; the depth at the load is set to 5 km as an example, and the vertical scale is strongly exaggerated](../../../figures/geology/tectonics-and-mountain-building/basin-subsidence-and-foreland-flexure.svg)

## The weight of the fill

Water of depth $Y$ replaced by sediment of density $\rho_s$ presses the crust further down. The new thickness $S$ follows from balancing the columns, $S(\rho_m - \rho_s) = Y(\rho_m - \rho_w)$:

$$
S = Y\,\frac{\rho_m - \rho_w}{\rho_m - \rho_s}.
$$

For $\rho_s = 2400\unit{kg/m^3}$ the factor is $2270/900 = 2.5$. The $3.6\unit{km}$ reached after 100 million years at $\beta = 2$ could thus become $9\unit{km}$ of sediment. The load amplifies subsidence, but it does not start it: with $Y = 0$ there is no space to fill.

**Backstripping** runs the calculation backwards, to find what tectonics alone did. Layers are removed one at a time, those below are expanded to their thickness before compaction (porosity falls roughly as $\phi = \phi_0e^{-cz}$ with depth $z$, where $c$ is now a compaction constant), and

$$
Y = S\,\frac{\rho_m - \rho_s}{\rho_m - \rho_w} + W_d - \Delta_\text{SL}\,\frac{\rho_m}{\rho_m - \rho_w}.
$$

$W_d$ is the water depth in which the layer formed, known from fossils and sediment type, and $\Delta_\text{SL}$ is how much higher sea level stood than now. For $S = 3000\unit{m}$ of sediment with $\rho_s = 2300\unit{kg/m^3}$, $W_d = 100\unit{m}$ and $\Delta_\text{SL} = 50\unit{m}$, $Y = 1322 + 100 - 73 = 1349\unit{m}$. Plotted against age, $Y$ has a shape that identifies the cause. A steep start that levels off points to stretching and cooling. A curve that steepens with time points to an approaching mountain belt.

## Foreland basins: a bent plate

A growing [mountain belt](orogeny.md) loads the plate in front of it. The plate bends like a springboard, with the mantle pushing back. For an elastic plate broken at the load, the deflection at distance $x$ is

$$
w = w_0\,e^{-x/\lambda}\cos\frac x\lambda,\qquad \lambda = \left[\frac{4D}{(\rho_m - \rho_s)g}\right]^{1/4},\qquad D = \frac{ET_e^3}{12(1 - \nu^2)}.
$$

$D$ is the flexural rigidity, $E$ Young's modulus, $\nu$ Poisson's ratio and $T_e$ the elastic thickness. With $E = 70\unit{GPa}$, $\nu = 0.25$, $T_e = 30\unit{km}$ and $\rho_s = 2400\unit{kg/m^3}$, $\lambda = 93\unit{km}$. The basin is then $\pi\lambda/2 = 147\unit{km}$ wide. Beyond it, centred at $3\pi\lambda/4 = 220\unit{km}$, the plate bulges up by 7% of $w_0$.

These are the parts seen in nature: sediments on top of the moving thrusts (*wedge-top*), the deep **foredeep**, the **forebulge**, often marked by erosion or thin deposits, and a shallow *back-bulge*. A stiffer plate gives a wider, shallower basin. Early on the basin is *underfilled* and deep marine; the Persian Gulf is still underfilled. Later it overflows with river deposits. The Ganges Basin holds more than 12 km of fill.

## Pull-apart basins

Where a [strike-slip fault](transform-plate-boundaries.md) steps sideways, slip opens a gap at the step. Its length grows as fast as the fault slips: $10\unit{mm/yr}$ adds $10\unit{km}$ in a million years. Such basins are small and roughly rhomb-shaped, and they can sink very fast. Being narrow, they also lose heat sideways, which the model above leaves out.

## Common mistakes and limits

- **"A basin is a depression in today's landscape."** Many are full and flat, and some have been uplifted. What defines them is the thick fill.
- **"Thick sediment means deep water."** Shallow-water rocks kilometres thick only show that supply kept pace with sinking.
- **Forgetting compaction.** Mud can lose more than half its thickness when buried.
- **Using instant, uniform stretching everywhere.** Rifting lasts millions of years, crust and mantle may stretch by different amounts, and the plate has some strength during rifting. The simple model is a first estimate of $\beta$.

## Connections

The page applies [isostasy](isostasy.md) to the result of [continental rifting](continental-rifting.md). What fills the space is the subject of [sedimentary environments](../weathering-and-sedimentary-rocks/sedimentary-environments-and-facies.md) and [sequence stratigraphy](../stratigraphy-and-dating/sequence-stratigraphy.md). The heating of buried layers leads to [diagenesis](../weathering-and-sedimentary-rocks/diagenesis-and-lithification.md), [coal](../resources/coal-formation-and-rank.md) and [petroleum](../resources/petroleum-source-rocks-and-maturation.md).
