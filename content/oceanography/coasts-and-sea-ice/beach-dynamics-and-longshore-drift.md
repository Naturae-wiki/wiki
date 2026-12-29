---
id: oceanography/coasts-and-sea-ice/beach-dynamics-and-longshore-drift
title: "Beach dynamics and longshore drift"
summary: "Seasonal beach profiles, longshore currents and sediment transport, rip currents and the effects of coastal structures."
prerequisites: [oceanography/waves-and-tides/wave-shoaling-refraction-and-breaking]
tags: [beach, longshore-drift, surf-zone, rip-current, sediment-transport]
aliases: [dinamica dei litorali, deriva litoranea, correnti di risucchio]
references:
  - title: "Longshore drift"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Longshore_drift"
    license: "CC-BY-SA-4.0"
    note: "Swash and backwash, drift in the surf zone, sediment budget, spits, groynes, detached breakwaters and the port of Timaru."
  - title: "Beach"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Beach"
    license: "CC-BY-SA-4.0"
    note: "Berm, face, trough and bars; higher profile in calm summers, lower in the storm season with sand stored offshore."
  - title: "Rip current"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rip_current"
    license: "CC-BY-SA-4.0"
    note: "Feeder, neck and head; set-up over the bar and flow through the gap; no downward pull; life of several minutes at La Jolla."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A beach looks permanent, but its sand is always travelling. Every wave lifts some grains and puts them down a little further on. Part of this motion is across the beach, towards the sea or the land, and makes the beach thinner or wider with the seasons. Part is along the coast, and can carry a very large volume of sand past a given point in a year. A stretch of coast is stable only when what arrives equals what leaves.

The energy comes from waves that have [shoaled, refracted and broken](../waves-and-tides/wave-shoaling-refraction-and-breaking.md). This page follows what they do between the breaker line and the dry sand, the **surf zone**, and in the **swash zone** covered and uncovered by each wave.

## The profile and its seasons

From land to sea, a sandy beach usually shows a nearly flat **berm**, a sloping **face** washed by the swash, often a trough, and one or more **bars** near the point where waves break.

Gentle, long-period waves tend to push sand up the face. The onshore stroke under a shallow-water crest is short and strong, the return flow long and weak, and part of the backwash sinks into the sand. The berm grows. Storm waves are steep and close together. They keep sand in suspension, and a return flow near the bed, the *undertow*, carries it offshore, where it builds bars. In temperate regions with stormy winters the beach is therefore high in summer and low in winter.

Much of this sand is not lost. The winter bar makes waves break further out, which protects the shore, and calmer waves bring the sand back. A photograph taken after a storm says little about long-term erosion; surveys over several years are needed. Sand carried beyond the reach of ordinary waves, or washed inland, may not return.

## Waves that push along the shore

Waves carry momentum as well as energy. The mean flux of momentum due to waves is called **radiation stress**. When waves reach the shore at an angle $\theta$ between their direction and the shore normal, they carry shoreward a flux of momentum parallel to the coast,

$$
S_{xy} = E\,\frac{c_\text{g}}{c}\,\sin\theta\cos\theta ,
$$

in $\mathrm{N/m}$, with $E=\tfrac18\rho gH^2$ the energy per unit area, $H$ the wave height, $c$ the phase speed and $c_\text{g}$ the group speed. Take a straight coast with parallel depth contours, $x$ towards the shore. Seaward of the breakers two quantities are constant along $x$: the energy flux $Ec_\text{g}\cos\theta$ and, by Snell's law, $\sin\theta/c$. Their product is $S_{xy}$, so the waves exert no net force along the shore there. In the surf zone $E$ is lost, $S_{xy}$ falls, and the water receives a thrust along the shore. This is why the **longshore current** is concentrated inside the breakers.

To estimate it, assume that broken waves keep $H=\gamma h$, with $h$ the depth and $\gamma\approx0.78$, that $c=c_\text{g}=\sqrt{gh}$ and that $\cos\theta\approx1$. Let $s_0=\sin\theta/c$ and let the bed rise with slope $\tan\beta$, so $\dd h/\dd x=-\tan\beta$. Then

$$
S_{xy}=\tfrac18\rho\gamma^2g^{3/2}s_0\,h^{5/2},\qquad
-\frac{\dd S_{xy}}{\dd x}=\tfrac5{16}\,\rho\gamma^2g^{3/2}s_0\,h^{3/2}\tan\beta .
$$

This force is balanced by bed friction. For a current $V$ weak compared with the wave orbital motion, the mean stress is $\rho C_f\,\overline{|u|}\,V$. The orbital amplitude is $\tfrac\gamma2\sqrt{gh}$ and the mean of $|\cos|$ is $2/\pi$, so $\overline{|u|}=\gamma\sqrt{gh}/\pi$. Equating,

$$
V = \frac{5\pi}{16}\,\frac{\gamma\tan\beta}{C_f}\,\sqrt{gh}\,\sin\theta .
$$

**Example.** Waves $1\unit{m}$ high break in $h_b=1/0.78=1.28\unit{m}$ at $5^\circ$, on a slope of $0.02$, with an assumed $C_f=0.01$. At the breaker line $V=0.47\unit{m/s}$. The formula falls abruptly to zero just outside; turbulent mixing smooths the real profile and lowers its peak. If $\theta\to0$ the current vanishes, as symmetry demands.

## How much sand moves

**Longshore drift** is the sediment carried by this current in the surf zone, together with the zigzag of grains in the swash: up the beach obliquely with the wave, down along the steepest slope with the backwash.

The simplest estimate assumes that the immersed weight of sand carried per second is proportional to the longshore component of the wave energy flux at breaking. This is the **CERC formula**. With $s$ the density of the grains relative to water and $p$ the porosity of the deposit, the volume transported per second is

$$
Q_s = \frac{K}{16\,(s-1)(1-p)}\sqrt{\frac g\gamma}\;H_b^{5/2}\sin2\theta_b .
$$

It follows from $K\,(Ec_\text{g})_b\sin\theta_b\cos\theta_b=\rho g(s-1)(1-p)Q_s$ with $E=\tfrac18\rho gH_b^2$, $c_\text{g}=\sqrt{gH_b/\gamma}$ and $\sin\theta\cos\theta=\tfrac12\sin2\theta$. The factor $K$ is empirical. The value most often used with the root-mean-square height is $0.77$; later analyses of field data proposed about half (these values are reviewed in the open textbook [Coastal Dynamics](https://geo.libretexts.org/Bookshelves/Oceanography/Coastal_Dynamics_%28Bosboom_and_Stive%29/09%3A_Longshore_transport_and_coastline_changes/9.02%3A_Longshore_transport_formulations/8.2.3%3A_Bulk_longshore_transport_formulations) by Bosboom and Stive). With the significant height, about $0.4$ of these values applies. Mixing up the two heights is a common error.

**Example, continued.** For $H_b=1\unit{m}$, $\theta_b=5^\circ$, $s=2.65$, $p=0.4$ and $K=0.77$,

$$
Q_s = 0.0486\times3.55\times0.174 = 0.030\unit{m^3/s}\approx2600\unit{m^3/day}.
$$

Kept up all year this would be $9\times10^5\unit{m^3}$; real waves change direction, so the *net* drift is smaller than the *gross*. *Check:* the surf zone is $64\unit{m}$ wide with a section of $41\unit{m^2}$. At a mean speed of about half the peak, $10\unit{m^3/s}$ of water flows along the shore, so the sand is $0.3\%$ of the volume: a plausible load.

![Left: schematic summer and winter profiles of the same sandy beach, with vertical exaggeration. Right: longshore transport from the CERC formula with K = 0.77, for three root-mean-square breaker heights; the dot is the worked example.](../../../figures/oceanography/coasts-and-sea-ice/beach-profile-and-longshore-transport.svg)

The formula ignores grain size, beach slope and currents due to tide or wind. It should be calibrated for each site. The spread of $K$ alone shows that an uncalibrated estimate can be wrong by a factor of two.

## Rip currents

Breaking also raises the mean water level towards the shore, the **set-up**. In the surf zone the onshore momentum flux of shallow-water waves is $S_{xx}=\tfrac32E$, and the balance $\rho gh\,\dd\overline\eta/\dd x=-\dd S_{xx}/\dd x$ makes the mean surface rise shoreward. Where a bar has a gap, waves break strongly on the bar but less in the deeper gap. Water piled up behind the bar flows along the shore as *feeder* currents, then out through the gap in a narrow jet, the **rip current**, and spreads beyond the breakers.

A small head is enough. Without friction, a level difference of $5\unit{cm}$ gives $\sqrt{2g\Delta\eta}=1.0\unit{m/s}$, faster than most people can swim for long. A rip is strongest near the surface. It carries swimmers outward, not down, and it fades past the breaking waves. The gap can look deceptively calm because waves do not break there. The term "rip tide" is misleading, although the tide can switch a rip on and off by changing the depth over the bar.

## Structures and the sediment budget

Let $y$ be the position of the shoreline, $\ell$ the distance along the coast in the direction of drift, and $D$ the height of the active profile. Conservation of sand reads

$$
D\,\frac{\partial y}{\partial t} = -\frac{\partial Q_s}{\partial\ell} + q ,
$$

where $q$ is the supply per unit length from rivers, cliffs or nourishment. It is the *gradient* of the drift that erodes a beach. A strong but uniform drift changes nothing.

A **groyne** or a harbour wall interrupts $Q_s$. Sand accumulates updrift and the shore retreats downdrift. If a wall stops $10^5\unit{m^3}$ a year and $D=8\unit{m}$ (assumed values), the beach gains $12\,500\unit{m^2}$ a year on one side and loses as much on the other. The port of Timaru in New Zealand, built in the late nineteenth century, shows the effect: coarse sediment piled up to the south, while to the north the barrier enclosing a lagoon was lost in the 1930s. A **detached breakwater** acts by sheltering the shore behind it, where the weaker waves drop their sand.

The same drift builds **spits** where the coast turns away, for instance at the mouth of an [estuary](estuaries.md). Rivers are a main source of beach sand, so changes in their [sediment load](../../hydrology/water-quality/sediment-load-of-rivers.md) reach the coast, and a [rising sea level](../../climate-science/carbon-ocean-and-cryosphere/sea-level-rise.md) adds a slow shift of the whole profile.
