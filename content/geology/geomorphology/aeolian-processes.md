---
id: geology/geomorphology/aeolian-processes
title: Wind as a geological agent
summary: Saltation and suspension by wind, deflation and abrasion, loess, and the threshold of grain motion in air.
prerequisites: [geology/weathering-and-sedimentary-rocks/erosion-and-sediment-transport]
tags: [geomorphology, wind, saltation, loess, sediment-transport]
aliases: [processi eolici, erosione eolica]
references:
  - title: Aeolian processes
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Aeolian_processes
    license: CC-BY-SA-4.0
    note: Checked the shares of saltation, suspension and creep, fluid and impact thresholds, blowouts, yardangs, ventifacts, dust in ice cores and Loess Plateau thickness.
  - title: Saltation (geology)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Saltation_(geology)
    license: CC-BY-SA-4.0
    note: Checked the mechanism of saltation and splash, the release of dust by bombardment, and the 70 micrometre limit for suspension in air.
  - title: Loess
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Loess
    license: CC-BY-SA-4.0
    note: Checked grain size, land cover, glacial and desert sources, the history of the aeolian interpretation, luminescence dating and soil erosion rates.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Air is a poor carrier of sediment. It is about 800 times less dense than water, so a wind has to blow hard before a single grain of sand stirs. Over the whole Earth, running water erodes far more than wind does. Wind matters where its few requirements are met together: loose, dry, fine grains and little vegetation. That means deserts, but also beaches, river beds that dry out, and the plains in front of melting ice. There the wind does something water rarely does so well: it sorts. Pebbles stay, sand hops along the ground and piles up nearby, and dust leaves for another continent.

## Three ways to travel

Processes due to wind are called **aeolian**, from Aeolus, the Greek keeper of the winds. As in [transport by water](../weathering-and-sedimentary-rocks/erosion-and-sediment-transport.md), grains move in three modes.

- **Saltation.** A sand grain leaves the bed, is pushed downwind by the faster air above, and falls back on a low, lopsided arc. On landing it bounces and may throw up other grains, an effect called **splash**. Saltation accounts for roughly 50 to 70% of the material that wind removes.
- **Suspension.** Grains smaller than about $0.07\unit{mm}$ fall so slowly that eddies keep them aloft. They make up about 30 to 40%.
- **Creep.** Grains too heavy to hop are nudged forward by the impacts of saltating ones. They make up about 5 to 25%.

Most blown sand stays within half a metre of the ground. To rise that high, a grain must leave the bed at $\sqrt{2gh} = 3.1\unit{m/s}$ if drag is ignored; one leaving at $1\unit{m/s}$ rises only $5\unit{cm}$ and lands after $0.2\unit{s}$.

## The threshold of motion

What moves a grain is the shear stress $\tau$ of the wind on the ground. It is usually expressed as the [friction velocity](../../fluid-dynamics/instabilities-and-turbulence/turbulence-modeling.md) $u_* = \sqrt{\tau/\rho}$, where $\rho = 1.2\unit{kg/m^3}$ is the density of air. The drag on a grain of diameter $d$ is proportional to $\tau d^2 = \rho u_*^2d^2$. Its weight is proportional to $(\rho_s - \rho)gd^3$, with $\rho_s = 2650\unit{kg/m^3}$ for quartz. The grain starts to roll when the first reaches a fixed fraction of the second:

$$
u_{*t} = A\sqrt{\frac{\rho_s - \rho}{\rho}\,g\,d}.
$$

This is Bagnold's threshold, with $A \approx 0.1$ found from experiments. The density ratio under the root is about 2200 in air and 1.65 in water, which is why wind must be so much faster than a stream.

The law says that finer grains are easier to move, but dust is not. Very small grains stick together, and the cohesive force grows only as $d$, while weight grows as $d^3$. A widely used fit adds a term for it:

$$
u_{*t} = \sqrt{A_N\left(\frac{\rho_s - \rho}{\rho}\,g\,d + \frac{\gamma}{\rho\,d}\right)},\qquad A_N = 0.0123,\quad \gamma \approx 3\times10^{-4}\unit{kg/s^2}.
$$

The two terms are equal at $d \approx 0.11\unit{mm}$, where the threshold has its minimum, $0.24\unit{m/s}$. Fine sand is therefore the easiest material to move. At $0.01\unit{mm}$ the threshold is $0.56\unit{m/s}$, more than twice as large.

![Left: calculated threshold friction velocity (solid) and settling velocity (dashed) of quartz grains in air. Where the wind exceeds the threshold but not the settling velocity, grains hop or creep; where it exceeds both, they stay suspended. The curves cross near 0.06 mm. Right: sketch of the three modes, not to scale](../../../figures/geology/geomorphology/wind-transport-threshold.svg)

**Example: how strong a wind?** For sand of $0.25\unit{mm}$, $u_{*t} = 0.28\unit{m/s}$. Over a smooth sand bed the mean wind follows a logarithmic profile, $U(z) = (u_*/\kappa)\ln(z/z_0)$, with $\kappa = 0.41$ and a roughness length $z_0 \approx d/30$. At $z = 10\unit{m}$ this gives $U = (0.28/0.41)\ln(1.2\times10^6) = 9.6\unit{m/s}$, a fresh breeze. A rougher or damp surface needs a different, usually stronger, wind.

Once grains are flying, their impacts dislodge others, and saltation continues even if the wind drops somewhat below $u_{*t}$. The lower limit is the **impact** or **dynamic threshold**; the higher one, needed to start from rest, is the **fluid** or **static threshold**. Impacts also explain dust storms. Dust sheltered by its own cohesion is mostly not lifted by the wind directly: saltating sand knocks it loose.

## Why sand and dust part company

A grain stays up if turbulent gusts, whose vertical speed is of the order of $u_*$, exceed its settling velocity $w$. For small grains [Stokes' law](../../fluid-dynamics/viscous-fluids/stokes-flow.md) gives $w = \rho_sgd^2/18\eta$, with $\eta = 1.8\times10^{-5}\unit{Pa\,s}$. A $20\unit{\mu m}$ grain falls at $3.2\unit{cm/s}$. Dropped from $1\unit{km}$ into a $10\unit{m/s}$ wind, it lands after $8.7\unit{h}$ and about $310\unit{km}$. A $2\unit{\mu m}$ particle falls a hundred times more slowly and would take 36 days, so in practice rain usually brings it down first, perhaps after it has crossed an ocean. Sand of $0.25\unit{mm}$ falls at about $1.7\unit{m/s}$ and lands almost at once. (Stokes' law would give $5\unit{m/s}$; it fails here because the flow around the grain is no longer viscous.)

This single comparison explains a map: dune fields lie near the source, and blankets of silt lie farther downwind.

## Erosion: deflation and abrasion

**Deflation** is the removal of loose fines. It lowers the ground until coarse stones cover it or damp sediment is reached. Hollows made this way, called *blowouts*, are usually small, but a few are kilometres across and tens of metres deep.

**Abrasion** is sandblasting by saltating grains. It polishes and facets stones into **ventifacts** and carves soft material into streamlined ridges, **yardangs**, aligned with the wind. Its importance was once overrated: mushroom rocks and honeycombed cliffs are now attributed mainly to other weathering processes. The grains themselves wear too, becoming rounded and frosted.

## Loess: dust as an archive

**Loess** is wind-laid dust, mostly silt, with typical grains of 20 to $50\unit{\mu m}$. It is porous, usually without layering, often lightly cemented by calcium carbonate, and stands in vertical banks. Loess and similar deposits cover about a tenth of the land. Much of it formed in the ice ages, when rivers of glacial meltwater shrank in autumn and winter and left bare flats of rock flour. The great deposits of China came instead mainly from deserts. Early writers thought loess was laid down by rivers; observations such as Richthofen's in China (1878) made the case for wind.

**A budget.** Loess in China reaches a thickness of about $350\unit{m}$. If it accumulated through the whole Quaternary, about 2.6 million years, the mean rate is $0.14\unit{mm}$ per year. With a dry density near $1500\unit{kg/m^3}$ that is $0.2\unit{kg}$ per square metre per year. Even well-managed loess farmland can lose more than $2.5\unit{kg/m^2}$ per year, over twelve times faster than this long-term gain.

Fossil soils between loess layers mark mild, moist intervals when less dust fell. Luminescence dating gives the time since grains last saw daylight, and [radiocarbon](../stratigraphy-and-dating/radiocarbon-dating.md) dates shells and charcoal back to 40 to 45 ka. Ice cores agree that glacial air was dusty: non-volcanic dust rose about tenfold at glacial maxima.

## Common mistakes and limits

- **"Smaller grains always move first."** This is true only above about $0.1\unit{mm}$; below it cohesion wins.
- **Confusing $u_*$ with the wind speed.** At $10\unit{m}$ the wind is some 30 times faster than $u_*$ over smooth sand.
- **"Wind deposits mean desert."** Coasts and glacial plains produce them too.
- **Using the formulas on real ground.** Moisture, crusts, pebbles and plants all raise the threshold. A plant cover of about 15% can stop most sand transport. The cohesion constant $\gamma$ is uncertain by a factor of about two.

## Connections

Sand gathered by saltation builds the landforms of [deserts and dunes](deserts-and-dunes.md). Glacial sources of silt are described with [glacial landforms](glacial-landforms.md) and the world that produced most loess in [the last glacial maximum](../../climate-science/paleoclimate/last-glacial-maximum-and-deglaciation.md). Ripples and cross-beds belong to [bedforms and sedimentary structures](../weathering-and-sedimentary-rocks/bedforms-and-sedimentary-structures.md).
