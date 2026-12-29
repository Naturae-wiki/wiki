---
id: geology/stratigraphy-and-dating/uranium-lead-dating
title: "Uranium-lead dating"
summary: "The two uranium decay chains, zircon geochronology, the concordia diagram and why U-Pb gives the most precise ancient ages."
prerequisites: [geology/stratigraphy-and-dating/radiometric-dating-principles]
tags: [geochronology, uranium-lead, zircon, concordia]
aliases: ["datazione uranio-piombo", "metodo uranio-piombo", "diagramma concordia"]
references:
  - title: "Uranium–lead dating"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Uranium%E2%80%93lead_dating
    license: CC-BY-SA-4.0
    note: "Checked: age range and precision, numbers of alpha and beta decays, age equations, discordia intercepts, lead retention to about 900 C, inherited cores, common lead corrections."
  - title: "Zircon"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Zircon
    license: CC-BY-SA-4.0
    note: "Checked: hardness 7.5, grain size in granites, uranium and thorium contents, radiation damage, cathodoluminescence imaging, 4.404 billion year ages from Jack Hills."
  - title: "Lead–lead dating"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lead%E2%80%93lead_dating
    license: CC-BY-SA-4.0
    note: "Checked: lead-204 as the non-radiogenic isotope and the present uranium-238 to uranium-235 ratio of 137.88 used in the lead-lead equation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Imagine a room with two clocks that were started together and run at different speeds. If both show the same elapsed time, you can trust them. If they disagree, something has disturbed the room, and the size of the disagreement may even tell you when. A crystal containing uranium is such a room. Natural uranium has two long-lived isotopes, and each turns into its own isotope of lead at its own rate. Other dating methods usually give one number and ask you to believe that the crystal stayed closed. Uranium-lead dating gives two, and so it can test itself.

## Two clocks in one element

The [principles of radiometric dating](radiometric-dating-principles.md) lead to one age equation for each parent isotope. Here the parents reach lead through a [chain of decays](../../nuclear-physics/decays/decay-chains.md):

| Parent | Stable end product | Decays in the chain | Half-life of the parent |
|---|---|---|---|
| $\mathrm{^{238}U}$ | $\mathrm{^{206}Pb}$ | 8 alpha, 6 beta | $4468$ million years |
| $\mathrm{^{235}U}$ | $\mathrm{^{207}Pb}$ | 7 alpha, 4 beta | $704$ million years |

The intermediate nuclides live for a very short time compared with the parent. After a chain has settled into equilibrium, lead appears as fast as uranium decays, and the whole chain can be treated as a single step. For very young crystals this approximation needs a correction.

Let $\lambda = \ln2/t_{1/2}$ be the decay constant. If no lead was present at the start and nothing has entered or left since, then

$$
\frac{\mathrm{^{206}Pb}}{\mathrm{^{238}U}} = e^{\lambda_{238}t} - 1,\qquad
\frac{\mathrm{^{207}Pb}}{\mathrm{^{235}U}} = e^{\lambda_{235}t} - 1,
$$

where the ratios count atoms, $\lambda_{238} = 1.551\times10^{-4}$ and $\lambda_{235} = 9.846\times10^{-4}$ per million years. In $4500$ million years about half of the $\mathrm{^{238}U}$ decays, but only $1.2\%$ of the $\mathrm{^{235}U}$ survives. That is why $\mathrm{^{235}U}$ is now rare: the present ratio $\mathrm{^{238}U/^{235}U}$ is about $137.88$.

Dividing the two equations gives a third age that needs lead isotopes alone:

$$
\frac{\mathrm{^{207}Pb}}{\mathrm{^{206}Pb}} = \frac{1}{137.88}\,\frac{e^{\lambda_{235}t} - 1}{e^{\lambda_{238}t} - 1}.
$$

A recent loss of lead removes both isotopes in the same proportion, so it leaves this ratio unchanged.

## Why zircon

Zircon, $\mathrm{ZrSiO_4}$, crystallises in small amounts in many igneous rocks, especially granites, where grains are typically $0.1$ to $0.3\unit{mm}$ long. Four properties make it the favourite mineral of the method.

1. **It takes in uranium.** Uranium can replace zirconium in the lattice. Uranium and thorium contents range from about $10$ parts per million to $1\%$ by mass.
2. **It strongly rejects lead** while it grows. Nearly all the lead found later was made by decay.
3. **It holds on to lead.** An undamaged crystal keeps its lead up to about $900\unit{^\circ C}$, a very high *closure temperature*.
4. **It survives.** It is hard ($7.5$ on the [Mohs scale](../minerals/physical-properties-of-minerals.md)) and chemically inert, so it outlasts weathering, transport and even the melting of its rock.

The amounts of lead are tiny. Take a grain equivalent to a cube of side $0.1\unit{mm}$, with density $4650\unit{kg/m^3}$ and $200$ parts per million of uranium. It holds $9.3\times10^{-13}\unit{kg}$ of uranium. After $500$ million years it contains about $6.4\times10^{-14}\unit{kg}$ of $\mathrm{^{206}Pb}$: some $1.9\times10^{11}$ atoms, enough for a mass spectrometer but easily swamped by dirt. Clean laboratories are therefore essential.

Monazite, titanite and baddeleyite are also dated in this way, and so, usually less precisely, are carbonates such as calcite.

## The concordia diagram

Plot $\mathrm{^{206}Pb/^{238}U}$ against $\mathrm{^{207}Pb/^{235}U}$. Every age $t$ gives one point, and together these points form a curve, the **concordia**. It bends because the two clocks run at different rates. A crystal that has stayed closed lies on the curve, and is called *concordant*.

The usual disturbance is **lead loss**. Each alpha decay damages the lattice around it. In uranium-rich zones the damaged spots join up and, with cracks and fission tracks, make paths along which fluids can remove lead. What does this do to the plot? Let the crystal form a time $T$ ago, and let one event a time $t_1$ ago remove a fraction $f$ of the lead then present. Write $X(t) = e^{\lambda t} - 1$ for either clock.

- Without loss, the ratio today would be $X(T)$.
- The part made since the event is $X(t_1)$, so the part made before it is $X(T) - X(t_1)$.
- Only a fraction $1 - f$ of that older part remains.

Hence, for both ratios,

$$
X_\text{meas} = X(t_1) + (1 - f)\,[X(T) - X(t_1)].
$$

As $f$ goes from 0 to 1, the point moves along a straight line from $X(T)$ to $X(t_1)$, both on the concordia. Chemistry does not distinguish the two lead isotopes appreciably, so $f$ is the same on both axes. Crystals that lost different fractions define this line, the **discordia**. Its upper intercept is the age of crystallisation, and its lower intercept the age of the disturbance.

![Left: concordia curve with ages in millions of years. Computed crystals that formed 2700 million years ago and lost 30 and 60 percent of their lead 500 million years ago (squares) fall on a straight dashed line between those two ages. Right: error in the age, in millions of years, caused by an error of 0.1 percent in the measured ratio, for the ratio of lead-206 to uranium-238 (solid) and of lead-207 to lead-206 (dashed)](../../../figures/geology/stratigraphy-and-dating/concordia-and-lead-loss.svg)

## A worked example

Two zircons from one granite give these ratios (computed for illustration, not measured).

| Grain | $\mathrm{^{207}Pb/^{235}U}$ | $\mathrm{^{206}Pb/^{238}U}$ | Age from 207/235 | Age from 206/238 |
|---|---|---|---|---|
| A | $9.48$ | $0.3884$ | $2386\unit{Ma}$ | $2115\unit{Ma}$ |
| B | $5.69$ | $0.2565$ | $1930\unit{Ma}$ | $1472\unit{Ma}$ |

The two clocks disagree in both grains, so none of the four ages dates the granite. The line through the points has slope $(0.3884 - 0.2565)/(9.48 - 5.69) = 0.0348$ and intercept $0.0585$. Solving numerically

$$
e^{\lambda_{238}t} - 1 = 0.0585 + 0.0348\,(e^{\lambda_{235}t} - 1)
$$

gives two roots, about $2700$ and $500\unit{Ma}$. The granite crystallised at $2700\unit{Ma}$ and was disturbed at $500\unit{Ma}$. Two points always define a line, of course. A real study needs several grains, and checks that they fit one line within their errors.

## Where the precision comes from

Differentiate the first age equation, with $R = \mathrm{^{206}Pb/^{238}U}$:

$$
\delta t = \frac{\delta R}{\lambda_{238}(1 + R)}.
$$

An error of $0.1\%$ in $R$ becomes $0.10$ million years at $100\unit{Ma}$ and $0.25$ at $250\unit{Ma}$. The lead-lead age behaves in the opposite way: the same relative error gives $2.4$ million years at $100\unit{Ma}$ but only $1.7$ at $2500\unit{Ma}$, because by then $\mathrm{^{235}U}$ has decayed so much that the ratio changes quickly with age. In this comparison the lines cross near $2060\unit{Ma}$. Together the two clocks cover Earth history from about one million years ago to its beginning, with routine precisions of $0.1$ to $1\%$. Averaging many crystals does better: the [end-Permian extinction](../earth-history/end-permian-extinction.md) is dated to $\pm0.037$ million years at $252\unit{Ma}$.

## How it is done

Grains are separated from the crushed rock and imaged with electrons. The images show growth zones, cracks and altered patches. An ion microprobe or a laser coupled to a mass spectrometer can then date a single zone. This matters because zircon can keep an old core inside a young rim, each with its own age. Dissolving a whole grain is slower and more precise, but mixes its zones.

Any lead that did not come from decay in the crystal, called **common lead**, must be subtracted. Its presence is betrayed by $\mathrm{^{204}Pb}$, which no uranium or thorium chain produces.

The oldest known minerals are zircons from Jack Hills in Australia, up to $4.404$ billion years old, found in a much younger sediment. They are the main witnesses of the [Hadean](../earth-history/formation-of-the-earth-and-the-hadean.md).

## Common mistakes and limits

- **Taking the zircon's age for the rock's age.** Grains can be inherited from an older rock. In a sandstone, the youngest reliable grain gives a *maximum* age of deposition.
- **Reading every lower intercept as an event.** If lead leaked slowly, the lower intercept may date nothing. Its meaning is debated case by case.
- **Thinking that discordant means useless.** A good discordia can recover the original age.
- **Expecting concordance to prove everything.** In young crystals the line of recent lead loss runs almost along the concordia, and modest loss is hard to see. A crystal formed $300\unit{Ma}$ ago that has just lost $5\%$ of its lead gives $285$ and $287\unit{Ma}$: two clocks that nearly agree, and both wrong.
- **Dating fossils directly.** Zircon dates volcanic ash; the fossil's age is bracketed by the ash beds around it, as in the [geological time scale](../../evolutionary-biology/history-of-life/geological-time-scale.md).

## Connections

The [decay law](../../nuclear-physics/decays/radioactive-decay-law.md) supplies the equations. The lead-lead variant, applied to meteorites, gave the [age of the Earth](age-of-the-earth.md). [Potassium-argon dating](potassium-argon-and-argon-argon-dating.md) covers volcanic rocks without zircon, and closes at lower temperature. [Radiocarbon](radiocarbon-dating.md) covers the last fifty thousand years, where too little lead has formed to measure well.
