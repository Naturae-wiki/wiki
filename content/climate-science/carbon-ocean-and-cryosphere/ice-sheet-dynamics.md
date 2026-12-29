---
id: climate-science/carbon-ocean-and-cryosphere/ice-sheet-dynamics
title: "Ice sheet dynamics and marine ice sheet instability"
summary: "Ice streams, ice shelves and grounding lines, buttressing, and the instability of ice sheets resting below sea level."
prerequisites: [climate-science/carbon-ocean-and-cryosphere/ice-sheet-mass-balance]
tags: [climate, cryosphere, ice-streams, ice-shelves, grounding-line, instability]
aliases: [dinamica delle calotte glaciali, instabilità delle calotte marine, linea di galleggiamento]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Ice sheet"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ice-sheet_dynamics"
    license: "CC-BY-SA-4.0"
    note: "Flow, Larsen B collapse in 2002 and its glaciers, buttressing, Weertman's proposal, marine ice sheet and ice cliff instability, Thwaites, Pine Island and Totten, West Antarctic time scales."
  - title: "Ice stream"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ice_stream"
    license: "CC-BY-SA-4.0"
    note: "Speeds upwards of 1000 m per year, widths up to 50 km, thickness about 2 km; basal water and soft sediment; 90% of Antarctic and 50% of Greenland loss."
  - title: "Ice shelf"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ice_shelf"
    license: "CC-BY-SA-4.0"
    note: "Definition of shelf and grounding line, thickness 100-1000 m, densities of ice and sea water, basal melt and calving each about half of the shelf loss."
---

An ice sheet spreads under its own weight, like a heap of very stiff honey. Most of it creeps, but near the coast the ice gathers into fast rivers of ice, slides over wet ground and finally floats. Much of West Antarctica rests on a bed far below sea level, which in places gets deeper towards the interior. There, a retreat of the point where the ice begins to float may bring thicker ice to the edge, which flows out faster, which causes more retreat. Whether and how fast this can happen is the largest uncertainty in the future of sea level.

## Creep and sliding

A layer of ice of thickness $H$ and surface slope $\alpha$ is driven by gravity with a stress $\tau_d=\rho_igH\alpha$ at its base. Ice deforms by creep according to **Glen's law**: the strain rate is $\dot\epsilon=A\tau^n$, with $n\approx3$ and a rate factor $A$ that increases strongly with temperature. In simple shear above a frozen bed, $\dd u/\dd z=2A\,[\tau_d(1-z/H)]^n$, and integrating from the bed to the surface gives

$$
u_s=\frac{2A}{n+1}\,\tau_d^{\,n}H .
$$

For $H=1000\unit{m}$, $\tau_d=10^5\unit{Pa}$ and $A=10^{-24}\unit{Pa^{-3}\,s^{-1}}$, a value for ice not far below melting, $u_s=5\times10^{-7}\unit{m/s}\approx16\unit{m}$ per year.

**Ice streams** move at up to $1000\unit{m}$ per year and more, with small surface slopes. Creep cannot explain this: they slide. Beneath thick ice geothermal and frictional heat can melt the base; the water carries part of the weight, and soft wet sediment offers little resistance. Up to $50\unit{km}$ wide, ice streams carry about $90\,\%$ of the ice that Antarctica loses and about half of Greenland's.

## Shelves, grounding lines and buttressing

Where the ice becomes thin enough, it floats and forms an **ice shelf**, typically $100$ to $1000\unit{m}$ thick. The boundary is the **grounding line**. There the weight of the ice equals that of the displaced water: if $D$ is the depth of the bed below sea level,

$$
\rho_iH_g=\rho_wD\quad\Longrightarrow\quad H_g=\frac{\rho_w}{\rho_i}D\approx1.12\,D ,
$$

with $\rho_i=917$ and $\rho_w=1028\unit{kg/m^3}$. Thicker ice stays on the bed.

A floating shelf also spreads. The ice pushes outwards with the depth-integrated pressure $\tfrac12\rho_igH^2$, and the water pushes back with $\tfrac12\rho_wg(H\rho_i/\rho_w)^2$. The difference must be carried by the stretching stress. For a shelf that spreads in one direction this is $2\tau_{xx}H$, where $\tau_{xx}$ is the deviatoric stress, so

$$
\tau_{xx}=\frac{\rho_igH}{4}\left(1-\frac{\rho_i}{\rho_w}\right).
$$

This is the free, unconfined case. Real shelves often lie in bays or rest on submerged rises, and friction at the sides pushes back on the ice behind. This is **buttressing**, and it reduces $\tau_{xx}$ to a fraction $\theta<1$ of the value above.

The evidence is direct. When the Larsen B shelf in the Antarctic Peninsula broke up within weeks in early 2002, the glaciers that had fed it accelerated strongly, while two neighbours still held by a remnant of the shelf did not. The shelf was floating, so its loss itself added almost nothing to the sea; the land ice behind it did.

## Flux at the grounding line

How much ice crosses the grounding line? Assume a wide, sliding ice stream (velocity $u$ uniform in depth and across the flow), a basal friction $\tau_b=Cu^m$, and a thickness that changes smoothly there.

1. *Stretching.* Glen's law at the grounding line gives $\dfrac{\dd u}{\dd x}=A(\theta\tau_{xx})^n$.
2. *Mass.* Locally snowfall is negligible, so $uH$ is constant along the flow: $u\dfrac{\dd H}{\dd x}=-H\dfrac{\dd u}{\dd x}$.
3. *Force.* Just upstream friction balances the driving stress: $Cu^m=-\rho_igH\dfrac{\dd H}{\dd x}$, where the slope of the surface has been replaced by that of the thickness.

Inserting 1 and 2 in 3, $Cu^{m+1}=\rho_igH^2A(\theta\tau_{xx})^n$. Since $\tau_{xx}\propto H$, the flux per unit width $q=uH$ is

$$
q=\left[\frac{A(\rho_ig)^{n+1}(1-\rho_i/\rho_w)^n}{4^nC}\right]^{\frac1{m+1}}\theta^{\frac{n}{m+1}}\,H_g^{\frac{m+n+3}{m+1}} .
$$

With $n=3$ and $m=1/3$ the exponents are $4.75$ for the thickness and $2.25$ for the buttressing. Christian Schoof obtained this law from a careful boundary-layer analysis ([2007](https://www.eoas.ubc.ca/~cschoof/hysteresis_published.pdf)); the steps above are its scaling skeleton.

**Worked example.** Use $C=7.6\times10^6\unit{Pa\,m^{-1/3}\,s^{1/3}}$ and $A=4.2\times10^{-25}\unit{Pa^{-3}\,s^{-1}}$, values taken from that model study, with $\theta=1$. For a bed $500\unit{m}$ deep, $H_g=561\unit{m}$ and $q=2.8\times10^5\unit{m^2}$ per year, that is, a speed $q/H_g\approx500\unit{m}$ per year. At a depth of $600\unit{m}$ the flux is $6.6\times10^5\unit{m^2}$ per year and the speed about $980\unit{m}$ per year. The speeds agree in order of magnitude with those of observed ice streams. A bed $20\,\%$ deeper gives a flux $1.2^{4.75}=2.4$ times larger. Halving the stress by buttressing divides the flux by $2^{2.25}=4.8$, so losing a shelf can matter as much as a large change of depth.

## The marine ice sheet instability

Let $L$ be the distance from the ice divide to the grounding line and $a$ the mean accumulation, in metres of ice per year. The ice sheet gains $aL$ per unit width and loses $q$. A steady grounding line needs $q=aL$. Now displace it seawards by a small $\delta L$. The gain grows by $a\,\delta L$ and the loss by $q'(L)\,\delta L$. If the loss grows more, the sheet thins and the line returns. The steady state is therefore stable when

$$
\frac{\dd q}{\dd L}>a,\qquad\text{where}\qquad \frac{\dd q}{\dd L}=4.75\,\frac{q}{D}\,\frac{\dd D}{\dd L}.
$$

If the bed becomes *shallower* seawards, $\dd D/\dd L<0$, the condition fails. On such a **retrograde** bed, deepening inland, an unbuttressed grounding line has no stable position: a small retreat grows until the bed rises again. This is the **marine ice sheet instability**, proposed in the 1970s by Johannes Weertman. It works in both directions: a small advance would grow too.

![Upper: schematic section of an ice sheet on an idealised bed, not a real place, with strong vertical exaggeration. Lower: flux out at the grounding line from the formula of the text, without buttressing, and snowfall of 0.3 m per year collected upstream, for each possible position of the grounding line. Crossings are steady states](../../../figures/climate-science/carbon-ocean-and-cryosphere/grounding-line-flux-balance.svg)

In the figure the outer state at about $1350\unit{km}$ is stable. If a warmer sea pushes the line back past the unstable crossing near $1070\unit{km}$, it does not come back when the cause is removed; it continues to about $680\unit{km}$. This is hysteresis.

The theory has a clear limit. With a confined shelf, $\theta$ depends on the shelf's own length and shape, and a retrograde bed can then hold a stable grounding line. The slope of the bed indicates vulnerability; it does not decide the outcome alone.

## What is known and what is debated

- **Observed.** The Thwaites and Pine Island glaciers, on beds that deepen inland, have been thinning, accelerating and retreating in recent decades. Warm deep water melts their shelves from below.
- **Well established.** Loss of buttressing accelerates grounded ice, and retrograde beds favour retreat.
- **Not settled.** Whether a self-sustaining retreat is already under way, and how fast it would be. Published estimates for the loss of the West Antarctic ice sheet range over roughly 2,000 to 13,000 years, perhaps down to 500 with strong warming.
- **Contested.** In the *marine ice cliff instability*, cliffs more than about $90\unit{m}$ above the water collapse under their own weight. It would give faster rises. Evidence for it is scarce, and later work found that it needs shelves to vanish implausibly fast.

Common mistakes are to think that melting of the shelf itself raises the sea, and that "instability" means a collapse within years: the ice still has to flow out, at a rate set by the flux law. Consequences for the coast are treated in [sea level rise](sea-level-rise.md); other thresholds in [climate tipping points](../observed-and-projected-change/climate-tipping-points.md).
