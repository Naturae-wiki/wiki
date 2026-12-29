---
id: oceanography/circulation/ocean-gyres
title: "Subtropical and subpolar gyres"
summary: "The basin-scale wind-driven circulation, the great gyres, and convergence zones such as the garbage patches."
prerequisites: [oceanography/circulation/sverdrup-balance]
tags: [ocean-gyre, wind-driven-circulation, ekman-pumping, garbage-patch]
aliases: [vortici oceanici, giri oceanici, vortici subtropicali]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Ocean gyre"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_gyre"
    license: "CC-BY-SA-4.0"
    note: "Five subtropical gyres, their four limbs and sense of rotation; subpolar gyres near 60 degrees; Ekman pumping and suction, sea level at the centre, western return flow."
  - title: "Great Pacific garbage patch"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Great_Pacific_garbage_patch"
    license: "CC-BY-SA-4.0"
    note: "Position, 1.6 million square km, 80,000 t, 1.8 trillion pieces, 10-100 kg per square km (2015-2016 surveys, published 2018); 92% of mass in larger objects; not visible from space."
---

Seen on a map of average currents, each great ocean basin turns like a slow wheel. In the North Atlantic, water goes west with the trade winds, north along America, east towards Europe and south again past the Canary Islands. A closed circulation of this size, thousands of kilometres across, is called a **gyre**.

It is tempting to picture the wind pushing the water around like a spoon in a cup. The real chain of causes has more links. The wind drives water *sideways* into the middle of the basin; the water piles up in a low, broad hill; the Earth's rotation makes the water flow around the hill instead of down it. And because the Coriolis effect changes with latitude, the wheel is not centred: its axis is pushed against the western side of the basin.

## The great gyres

**Subtropical gyres** lie between the trade winds and the mid-latitude westerlies. There are five: North and South Atlantic, North and South Pacific, and Indian Ocean. They are *anticyclonic*, which means clockwise in the northern hemisphere and anticlockwise in the southern. Each has four limbs:

- a westward equatorial current;
- a narrow, strong, warm current towards the pole on the western side (Gulf Stream, Kuroshio);
- an eastward current at mid-latitudes;
- a broad, weak, cool current towards the equator on the eastern side (Canary and California Currents).

**Subpolar gyres** lie poleward of the strongest westerlies, around $60^\circ$, in the North Atlantic and the North Pacific. They are *cyclonic*, anticlockwise in the north. In the southern hemisphere the land needed to close such a circulation is missing at those latitudes, and the [Antarctic Circumpolar Current](antarctic-circumpolar-current.md) takes its place; smaller clockwise gyres, also cyclonic there, fill the Weddell and Ross Seas.

## From the wind to the hill of water

Axes point east ($x$), north ($y$) and up; $f$ is the Coriolis parameter, $\rho$ the density of sea water and $(\tau_x,\tau_y)$ the wind stress in $\mathrm{N/m^2}$.

**Convergence.** The [Ekman transport](ekman-transport.md) of the wind-stirred layer is to the right of the wind in the northern hemisphere. Trade winds from the east send water north, westerlies send water south. Between them it converges and is forced down at the speed

$$
w_\text{E}\approx\frac{1}{\rho f}\left(\frac{\partial\tau_y}{\partial x}-\frac{\partial\tau_x}{\partial y}\right)<0 ,
$$

where the change of $f$ across the region has been neglected. Poleward of the strongest westerlies the wind stress weakens again, the sign reverses, and water is drawn up. In the southern hemisphere the transport is to the left, and the same wind belts give the same result.

**The hill.** Pumping presses the warm layer down and raises the sea surface by a much smaller amount. Suction does the reverse: subpolar gyres surround a hollow in the sea surface, with cold, nutrient-rich water near the top.

**The flow around it.** The pressure force points away from the hill. In [geostrophic balance](geostrophic-currents.md) the current is perpendicular to it, with high water on the right in the northern hemisphere. This gives clockwise flow around a hill and anticlockwise flow around a hollow.

**The slow drift.** A column pressed from above must move towards the equator. The [Sverdrup balance](sverdrup-balance.md) gives the transport per unit width,

$$
\beta V_y=\frac1\rho\left(\frac{\partial\tau_y}{\partial x}-\frac{\partial\tau_x}{\partial y}\right),\qquad \beta=\frac{\dd f}{\dd y},
$$

equatorwards in the subtropical gyres and polewards in the subpolar ones.

**The return.** The Sverdrup drift has one direction over the whole width of the gyre, so something else has to bring the water back. It returns in a narrow [western boundary current](western-boundary-currents.md).

![Left: an idealised west-east wind stress. Centre: the vertical velocity it causes below the wind-stirred layer, down in the subtropical band (red) and up in the subpolar band (blue). Right: streamlines, one every 10 Sv, of the resulting gyres in a basin 6000 km wide. They are calculated from the Sverdrup balance and closed by a western current, drawn wider than in nature](../../../figures/oceanography/circulation/wind-to-gyres.svg)

## Worked example: how high is the hill?

Use the idealised subtropical wind of the page on the Sverdrup balance. At $30^\circ$ north, where $f=7.29\times10^{-5}\unit{s^{-1}}$ and $\tau_x=0$, it gives $V_y=-4.6\unit{m^2/s}$, and over a basin $6000\unit{km}$ wide a southward transport $T=28\times10^6\unit{m^3/s}$, or $28\unit{Sv}$.

Model the ocean as a warm layer of thickness $h(x)$, density $\rho$, over a deep layer at rest that is denser by $\Delta\rho$. The deep water can be at rest only if its pressure does not vary horizontally. With $\eta$ the height of the sea surface, this requires (for $\Delta\rho\ll\rho$)

$$
g\,\eta=g'h+\text{constant},\qquad g'=g\frac{\Delta\rho}{\rho}.
$$

The northward geostrophic velocity in the layer is $v=(g/f)\,\partial\eta/\partial x=(g'/f)\,\partial h/\partial x$. As $\tau_x=0$ here, there is no meridional Ekman transport, and the whole Sverdrup transport is geostrophic:

$$
V_y=hv=\frac{g'}{2f}\frac{\partial h^2}{\partial x}.
$$

Integrate from the western edge of the interior, thickness $h_\text{w}$, to the eastern coast, thickness $h_\text{e}$. The left side gives $-T$:

$$
h_\text{w}^2=h_\text{e}^2+\frac{2fT}{g'} .
$$

Choose $g'=0.020\unit{m/s^2}$ (a density difference of about $2\unit{kg/m^3}$) and $h_\text{e}=300\unit{m}$. Then $2fT/g'=2.04\times10^5\unit{m^2}$ and $h_\text{w}=542\unit{m}$. The warm layer deepens by $240\unit{m}$ from east to west, and the sea surface rises by

$$
\Delta\eta=\frac{g'}{g}(h_\text{w}-h_\text{e})=0.0020\times242\unit{m}\approx0.5\unit{m}.
$$

**Checks.** The units of $fT/g'$ are $\mathrm{s^{-1}\,m^3\,s^{-1}/(m\,s^{-2})=m^2}$. With no wind, $T=0$ and the layer is flat. The result, half a metre over $6000\unit{km}$, is of the same order as the rise of about a metre across the Gulf Stream found in [physical oceanography](../../geophysics/atmosphere-and-ocean/physical-oceanography.md): the steep western side of the hill must climb what the gentle side descends, within only $100\unit{km}$. Such heights are measured from space by [satellite altimetry](../observing-and-climate/satellite-altimetry.md).

## Convergence zones and the garbage patches

The water that converges in a subtropical gyre leaves downwards. Objects that float cannot follow, so they stay and accumulate. If the pumping speed $|w_\text{E}|$ removes water from a layer of thickness $H_\text{E}$, the amount of floating material per unit area grows at the rate $|w_\text{E}|/H_\text{E}$ as long as nothing spreads it. With $|w_\text{E}|=1.26\times10^{-6}\unit{m/s}$ (about $40\unit{m}$ per year) and an assumed $H_\text{E}=50\unit{m}$, this is $2.5\times10^{-8}\unit{s^{-1}}$, a growth by a factor $e$ in $1.3$ years. The process is slow, and [eddies](mesoscale-eddies.md) work against it by stirring the debris outwards. The result is a wide zone of raised concentration with no sharp edge.

The best-known example lies in the North Pacific, roughly between $135^\circ$ and $155^\circ$ west and $35^\circ$ and $42^\circ$ north. Surveys made in 2015 and 2016, published in 2018, estimated an area of $1.6\times10^6\unit{km^2}$, a mass of $80\,000$ tonnes and $1.8\times10^{12}$ pieces. Divide:

$$
\frac{8.0\times10^{7}\unit{kg}}{1.6\times10^{6}\unit{km^2}}=50\unit{kg/km^2}=50\unit{mg/m^2},
$$

about one piece per square metre, most of them tiny. This mean lies within the reported range of $10$ to $100\unit{kg/km^2}$. In the same estimate $92\%$ of the mass was in objects larger than half a centimetre. The area is uncertain, because it depends on the concentration chosen as the limit and on nets that sample very little of the sea.

## Common mistakes and where it leads

- **Imagining an island of rubbish.** At these concentrations the patch cannot be seen from a satellite and is hard to notice from a boat.
- **Thinking that the wind blows along the gyre everywhere.** In the example the interior drift is southwards at a latitude where the mean wind stress vanishes.
- **Expecting water to run down the hill.** The hill persists because the flow goes around it. Its height is set by the wind that maintains it.
- **Treating the gyre as a surface feature.** The currents reach hundreds of metres down, as far as the warm layer does. Its centre is poor in life because pumping keeps deep nutrients away from the light.
- **Reading a gyre as a closed loop.** Water leaks between gyres, sinks and rises, and part of the northward flow in the Atlantic belongs to the *overturning circulation*.

The same convergence and divergence near coasts and along the equator produce [upwelling](upwelling.md).
