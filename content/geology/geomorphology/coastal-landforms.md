---
id: geology/geomorphology/coastal-landforms
title: Coastal landforms
summary: Cliffs, wave-cut platforms, beaches, spits, barrier islands and the effect of sea-level change on coasts.
prerequisites: [geology/weathering-and-sedimentary-rocks/erosion-and-sediment-transport]
tags: [geomorphology, coasts, waves, longshore-drift, sea-level]
aliases: [forme costiere, morfologia costiera]
references:
  - title: Coastal erosion
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Coastal_erosion
    license: CC-BY-SA-4.0
    note: Checked hydraulic action, abrasion, attrition and solution, the controls on cliff erosion, Holderness, and the retreat rate at North Cove, Washington.
  - title: Wave-cut platform
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Wave-cut_platform
    license: CC-BY-SA-4.0
    note: Checked the notch, collapse and retreat sequence, raised platforms as records of sea level and uplift, and the objection to the term wave-cut.
  - title: Longshore drift
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Longshore_drift
    license: CC-BY-SA-4.0
    note: Checked swash and backwash, the dependence on wave angle, spits and their hooked ends, sediment budgets and groynes.
  - title: Barrier island
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Barrier_island
    license: CC-BY-SA-4.0
    note: Checked tidal range classes, length of Padre Island, overwash and migration, the share of coastlines, and the three theories of origin with their dates.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A coast is where energy gathered over a whole ocean is spent in a strip a few hundred metres wide. Wind far out at sea makes waves; the waves carry the energy across the water almost without loss and release it when they break. Part of it breaks rock and part moves sand. So a coast has two kinds of landform. Some are carved, such as cliffs and rock platforms. Others are built, such as beaches, spits and barrier islands, from sediment that is always on its way somewhere else. Over all of this the sea itself rises and falls through geological time, moving the workplace up and down the edge of the land.

## The energy that arrives

Per unit area of sea, a wave of height $H$ (crest to trough) carries the energy $\frac18\rho gH^2$, which travels at the [group velocity](../../fluid-dynamics/ideal-fluids/gravity-waves.md) $c_\text{g}$. The power reaching each metre of coast is

$$
P = \frac18\rho gH^2c_\text{g}.
$$

In deep water $c_\text{g} = gT/4\pi$ for period $T$. A swell with $H = 2\unit{m}$ and $T = 10\unit{s}$, in sea water of density $1025\unit{kg/m^3}$, brings $5.0\unit{kJ/m^2}$ at $7.8\unit{m/s}$, or $39\unit{kW}$ per metre of coast. Doubling the height quadruples the power, so storms count for much more than their short duration suggests.

Waves slow down in shallow water. A crest approaching at an angle is slowed first at its inshore end and swings towards the line of the shore, a [refraction](../../oceanography/waves-and-tides/wave-shoaling-refraction-and-breaking.md) governed by $\sin\alpha/c = \text{constant}$, where $\alpha$ is the angle between crest and shore. The swell above has $c = 15.6\unit{m/s}$ in deep water and $\sqrt{gh} = 4.4\unit{m/s}$ in a depth $h$ of $2\unit{m}$; if it sets out at 45°, it arrives at about 12°. Refraction also concentrates energy on headlands, where the shallows bend waves inwards, and spreads it out in bays. Headlands therefore tend to be worn back and bays to fill with sand, which slowly straightens a coast.

## Carving: cliffs and platforms

Waves attack rock in several ways. **Hydraulic action** compresses air in cracks and wedges them open. **Abrasion** hurls sand and boulders against the cliff foot. **Solution** dissolves limestone and chalk. Fallen blocks are themselves ground down by **attrition**.

Attack is concentrated near high-water level, where it cuts a **notch**. The overhanging rock loses its support and collapses, the debris shields the cliff for a while until waves carry it away, and the cycle begins again. The cliff retreats and leaves its base behind as a gently sloping **shore platform**, exposed at low tide. Where joints or soft beds let the sea cut faster, caves form. Two caves meeting through a headland make an arch, and when its roof falls a **stack** is left standing.

The older name *wave-cut platform* is still common, but several specialists avoid it: weathering by wetting, drying, salt and frost can weaken the rock, leaving waves mainly to remove the debris. Their relative importance differs from place to place.

![Left: section through a retreating cliff; the dashed lines are earlier positions, and the platform is what the retreat leaves behind. Right: plan of a coast where oblique waves drive sand in a zigzag along the beach and on into a spit across a bay. Sketches, not to scale](../../../figures/geology/geomorphology/cliff-platform-and-spit.svg)

**Example.** Retreat rates span a huge range. Loose sediment at North Cove, Washington, was lost at over $30\unit{m}$ a year before protection works slowed it. Hard rock may retreat by only millimetres a year. Sea level has stood within a few metres of its present position for about 6000 years. A cliff that retreats by $1\unit{cm}$ a year would have cut a platform $60\unit{m}$ wide in that time. A platform several times wider in equally resistant rock may be partly inherited from an earlier high stand of the sea. There is also a brake: as the platform widens, waves lose more energy crossing it.

## Building: beaches and longshore drift

A **beach** is sediment kept in motion by waves. Gentle waves tend to push sand up the beach and storms drag it to bars offshore, so many beaches are wider in summer than in winter.

Waves breaking at an angle also push water and sand along the shore. In the surf zone they drive a **longshore current**. On the beach face, water rushes up obliquely (**swash**) and drains straight back down the slope (**backwash**), so grains advance in a zigzag. Together these make **longshore drift**. An empirical rule widely used by engineers relates the volume moved per unit time, pores included, to the wave power $P_\text{b}$ and crest angle $\alpha_\text{b}$ at breaking:

$$
Q \approx \frac{K\,P_\text{b}\sin\alpha_\text{b}\cos\alpha_\text{b}}{(\rho_s - \rho)\,g\,(1 - n)},
$$

where $\rho_s = 2650\unit{kg/m^3}$ is the density of the grains, $n \approx 0.4$ the porosity and $K \approx 0.8$ when $H$ is the root-mean-square height. Waves $1\unit{m}$ high break in about $1.3\unit{m}$ of water, where $c_\text{g} \approx \sqrt{gh} = 3.5\unit{m/s}$ and $P_\text{b} = 4.5\unit{kW/m}$. With $\alpha_\text{b} = 5°$, $Q \approx 0.03\unit{m^3/s}$, or about a million cubic metres in a year of such waves. Real net drift is usually less, because waves are often smaller and come from both sides; $K$ is also uncertain by at least a factor of two.

Because drift is so large, a beach is best seen as a **sediment budget**: rivers and cliffs supply sand, while deep water, dunes and lagoons take it. A groyne that traps sand on one side starves the beach on the other. On the soft clay coast of Holderness, in eastern England, defences in one place have speeded up erosion farther along.

## Spits and barrier islands

Where the coast turns away, at a bay or river mouth, drift carries on in its old direction and builds a **spit**, a sand ridge attached at one end. Waves from other directions often curve its free end into a hook. A spit that closes a bay encloses a lagoon.

**Barrier islands** are long sand islands parallel to the coast, with a lagoon behind and tidal inlets between them. They line some 13 to 15% of the world's coasts; Padre Island, Texas, is about $182\unit{km}$ long. They need abundant sand, a gentle shelf and waves that dominate over tides: they are best developed where the tidal range is below $2\unit{m}$ and very rare where it exceeds $4\unit{m}$. Three origins have been proposed: growth of offshore bars (Élie de Beaumont, 1845), breaching of spits (Gilbert, 1885) and drowning of coastal ridges (McGee, 1890). No single one explains every case. In storms, **overwash** carries sand from the sea side to the lagoon side, and the island can roll landwards while surviving as a landform.

## When the sea level changes

What counts for a coast is **relative sea level**, the sea surface measured against the local land. It changes when ice sheets grow or melt, and when the land rises or sinks through tectonics or [isostasy](../tectonics-and-mountain-building/isostasy.md).

- **Submergence** drowns river valleys, as in Chesapeake and Delaware bays, and glacial troughs, which become [fjords](glacial-landforms.md). At the last glacial maximum the sea stood roughly $120\unit{m}$ lower. On a shelf sloping at 1 in 1000 this moves the shoreline by $120\unit{km}$.
- **Emergence** leaves beaches and platforms high and dry. If a platform of age $t$ now lies at height $z$ and formed when the sea stood at $s$ relative to today, the mean uplift rate is $(z - s)/t$. For a platform at $40\unit{m}$ cut 125 ka ago, when the sea was about $6\unit{m}$ higher than now, it is $34\unit{m}/125\,000\unit{yr} = 0.27\unit{mm/yr}$.

On a beach sloping at 1 in 100, a rise of $0.3\unit{m}$ floods a strip $30\unit{m}$ wide by geometry alone. Actual retreat can be larger or smaller, because waves reshape the profile and sand is gained or lost.

## Common mistakes

- **Treating a beach as a fixed object.** It is a flow of sand that looks steady when supply and loss balance.
- **Ignoring the tide and the land.** A raised platform does not by itself show that the ocean was higher; the land may have risen.
- **"Drift goes the way the wind blows today."** The net direction reflects wave energy and angle over years.

## Connections

Cliff falls are a form of [mass wasting](mass-wasting.md). River mouths are treated in [deltas and alluvial fans](deltas-and-alluvial-fans.md), the physics of the surf in [beach dynamics and longshore drift](../../oceanography/coasts-and-sea-ice/beach-dynamics-and-longshore-drift.md), and the present rise of the sea in [sea-level rise](../../climate-science/carbon-ocean-and-cryosphere/sea-level-rise.md).
