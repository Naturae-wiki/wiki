---
id: geology/tectonics-and-mountain-building/supercontinent-cycle
title: "The supercontinent cycle"
summary: "Repeated assembly and breakup of supercontinents such as Rodinia and Pangaea, and the Wilson cycle of opening and closing oceans."
prerequisites: [geology/tectonics-and-mountain-building/continental-collision, geology/tectonics-and-mountain-building/continental-rifting]
tags: [plate-tectonics, supercontinents, wilson-cycle, pangaea, rodinia]
aliases: [ciclo dei supercontinenti, ciclo di Wilson]
references:
  - title: "Supercontinent cycle"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Supercontinent_cycle
    license: CC-BY-SA-4.0
    note: "Checked: 300 to 500 million year estimate, diamond evidence near 3 Ga, difference from the Wilson cycle, sea level and climate links, the single-supercontinent view and its criticism."
  - title: "Supercontinent"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Supercontinent
    license: CC-BY-SA-4.0
    note: "Checked: the two definitions, the 75 percent limit, the table of ages used in the figure, passive margins through time, slab avalanches and plumes, the next supercontinent."
  - title: "Rodinia"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Rodinia
    license: CC-BY-SA-4.0
    note: "Checked: origin of the name, assembly and break-up dates, rival reconstructions, the four stages of break-up, opening of the Iapetus, doubts about Pannotia."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Continents float too high to be subducted, so they stay at the surface while the ocean floors between them are made and destroyed. Moved about for billions of years on a closed sphere, they are bound to meet. Several times in Earth's history most of them have gathered into one mass, a **supercontinent**, stayed together for a while and split again. The last was Pangaea; before it came Rodinia, and before that Columbia. This repeated gathering and scattering is the **supercontinent cycle**. It is a pattern found in the record, not a clockwork, and how regular it really is remains an open question.

## Two cycles, not one

The word *supercontinent* has a strict and a loose meaning. In the strict one it is a landmass holding most of the continental crust of its time; a limit of about 75% has been proposed. In the loose one it is any grouping of formerly dispersed continents, which is easier to apply to very old rocks. Today's largest landmass, Africa with Eurasia, has about 57% of the land area and does not qualify. Gondwana qualifies only under the loose definition.

The **Wilson cycle**, named after John Tuzo Wilson, is the life of *one ocean*:

1. A continent stretches and a [rift](continental-rifting.md) forms.
2. The rift becomes a narrow sea with a spreading ridge.
3. The ocean widens between two **passive margins**, edges of continents that are not plate boundaries.
4. The old, cold floor starts to sink in a [subduction zone](subduction-zones.md) at one or both sides.
5. The ocean shrinks, and island arcs and then the ridge reach the trench.
6. The continents meet. A [collision](continental-collision.md) leaves a mountain belt with a **suture** along which scraps of ocean floor mark the vanished sea.

![The Wilson cycle in six schematic sections, not to scale. Continents are light brown, ocean floor is grey, black arrows show the relative motion of the continents and red arrows rising mantle. The new rift often opens near an old suture, but not always](../../../figures/geology/tectonics-and-mountain-building/wilson-cycle-stages.svg)

The supercontinent cycle concerns *all* the continents. It is made of many Wilson cycles, which overlap and need not keep step with each other. While the Atlantic was opening, the Tethys was closing.

## The list, and how regular it is

| Supercontinent | Approximate age (Ma) | Status |
|---|---|---|
| Kenorland | 2720 to 2114 | perhaps two separate groups |
| Columbia (Nuna) | 1820 to 1350 | widely accepted |
| Rodinia | 1130 to 750 | widely accepted |
| Pannotia | 633 to 573 | doubtful |
| Pangaea | 336 to 175 | certain |

These dates come from one compilation, and others differ by a hundred million years or more. The article on Rodinia gives 1260 to 900 Ma for its assembly alone. Assembly and break-up are long processes, and a single date hides that.

![Life spans of five proposed supercontinents, to scale, with ages in Ma. Hatched bars are disputed. Red arrows measure the time from the start of one to the start of the next, from Columbia on, if Pannotia is left out](../../../figures/geology/tectonics-and-mountain-building/supercontinent-timeline.svg)

One full turn is often said to take 300 to 500 million years. Test this on the table by measuring from the start of one supercontinent to the start of the next:

- Kenorland to Columbia: $2720 - 1820 = 900$ million years;
- Columbia to Rodinia: $1820 - 1130 = 690$ million years;
- Rodinia to Pannotia: $1130 - 633 = 497$ million years;
- Pannotia to Pangaea: $633 - 336 = 297$ million years.

The last two fit, but only because they include Pannotia. Without it, Rodinia to Pangaea takes $794$ million years. With three or four intervals, whose values depend on what is counted, no period can be established. "Quasi-periodic" is the most that the data allow.

**Is the time scale at least reasonable?** Let an ocean open at a full rate $u$ to a width $W$ and close at the same rate. It lives for

$$
t = \frac{2W}{u}.
$$

For $W = 5000\unit{km}$ and $u = 25\unit{mm/yr} = 25\unit{km}$ per million years, about the present rate of the North Atlantic, $t = 400$ million years. At $50\unit{mm/yr}$ it is $200$ million years. A few hundred million years is thus the natural time for plates at ordinary speeds to cross an ocean and return. The estimate explains the order of magnitude, not a rhythm.

## Why assemble, why break?

**Assembly.** Subduction draws plates together. Continents drift towards regions where slabs sink, and since they cannot follow the slabs down, they pile up there. In one model slabs collect for a time near a depth of $660\unit{km}$ and then fall into the lower mantle in a *slab avalanche*, which strengthens the downward pull at the surface.

**Break-up.** Two ideas are usually combined. First, after assembly the subduction zones lie around the edge of the supercontinent, and their retreat stretches it outwards. Second, no slabs cool the mantle beneath the interior, and the continent acts as a lid. Heat builds up, and [plumes](../igneous-rocks-and-volcanism/hotspots-and-large-igneous-provinces.md) may rise and weaken the plate.

How large could the lid effect be? Suppose that the mantle under the supercontinent loses $q = 0.05\unit{W/m^2}$ less than it would otherwise, for $100$ million years ($3.16\times10^{15}\unit{s}$). The heat retained is $1.6\times10^{14}\unit{J/m^2}$. Spread over a depth $d = 1000\unit{km}$ of rock with density $\rho = 3300\unit{kg/m^3}$ and specific heat $c = 1200\unit{J/(kg\,K)}$, it gives

$$
\Delta T = \frac{q\,t}{\rho\,c\,d} \approx 40\unit{K}.
$$

If the rock can expand only upwards, with expansion coefficient $\alpha = 3\times10^{-5}\unit{K^{-1}}$, the surface rises by $\alpha\,\Delta T\,d \approx 1.2\unit{km}$. A broad swell of that height would tend to slide apart. The values of $q$ and $d$ are assumptions, chosen as plausible, so this shows only that the effect is not negligible. Whether plumes start the break-up or merely help a rift driven by distant plate forces is not settled. Flood basalts often coincide with break-up, which fits both views.

For Rodinia the process has been resolved into stages: magmatism and doming from about 825 Ma, rifting that spread from 800 to 700 Ma, and the final separation between 650 and 550 Ma, while Gondwana was already coming together from some of the pieces.

## How we know

- **Mountain belts.** Belts of the same age that end abruptly at today's coasts can be joined. Belts of Grenville age, on many continents, led geologists in the 1970s to propose what is now called Rodinia, from the Russian for motherland.
- **[Palaeomagnetism](../../geophysics/solid-earth/geomagnetism.md).** Magnetised rocks give latitude and orientation, but not longitude. This is why several maps of Rodinia compete: Australia has been placed next to the western United States, next to Mexico, or separated from North America by South China.
- **Passive margins.** They are born when continents split and destroyed when they collide. Their number fell sharply between 500 and 350 Ma as Pangaea assembled, stayed low while it lasted, and rose with break-up.
- **Diamonds.** Inclusions of eclogite, a rock made from subducted crust, become common in diamonds after about 3.0 Ga. This has been read as the start of the cycle.

Before the last 180 million years or so there is almost no ocean floor left to retrace the motions, so the uncertainty grows quickly with age. One author has argued from magnetic data that a single supercontinent lasted from 2.7 Ga to about 0.6 Ga. The idea has been widely criticised as a misuse of the data.

## Consequences

**Sea level.** Dispersal brings new ridges and young, hot, shallow sea floor, which pushes water onto the land. During a supercontinent the average floor is older and deeper and the sea is low. [The Mesozoic era](../earth-history/mesozoic-era.md) works out the size of the effect.

**Climate.** A large landmass has a dry interior with extreme seasons. Rifting releases carbon dioxide, while exposed fresh basalt and new rainfall on formerly dry land remove it. The break-up of Rodinia is one proposed cause of [Snowball Earth](../earth-history/snowball-earth.md).

**Life.** Joined continents and a single shelf favour widespread species; separate ones favour isolation and diversity. Many other factors affect diversity, so the link is a tendency.

## Common mistakes and limits

- **Treating the Wilson cycle and the supercontinent cycle as the same thing.** One is an ocean, the other the whole globe.
- **"The next supercontinent is due on a known date."** Forecasts of one within about 250 million years are extrapolations of today's motions.
- **Assuming that a supercontinent is static.** It gains blocks on one side while rifting on another.
- **Trusting old maps equally.** Pangaea is secure, Rodinia is a good hypothesis with an uncertain layout, and Kenorland is more doubtful.

## Connections

The most recent assembly is told in [the assembly of Pangaea](../earth-history/assembly-of-pangaea.md), and the earlier ones in [the Proterozoic eon](../earth-history/proterozoic-eon.md). The forces behind it all belong to [mantle convection and plate driving forces](mantle-convection-and-plate-driving-forces.md).
