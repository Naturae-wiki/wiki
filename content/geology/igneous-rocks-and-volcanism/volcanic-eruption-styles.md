---
id: geology/igneous-rocks-and-volcanism/volcanic-eruption-styles
title: "Volcanic eruption styles"
summary: "Effusive and explosive eruptions, the role of dissolved gas and viscosity, fragmentation, and the volcanic explosivity index."
prerequisites: [geology/igneous-rocks-and-volcanism/magma-properties-and-viscosity]
tags: [volcanism, eruption, fragmentation, volcanic-gas, vei]
aliases: ["stili eruttivi", "eruzioni effusive ed esplosive", "indice di esplosività vulcanica"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Volcanic eruption"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Volcanic_eruption
    license: CC-BY-SA-4.0
    note: "Checked: the three mechanisms, the named styles with column heights and magma types, break-up near 75% bubbles, Etna fountain of 2013, Pinatubo 1991 figures."
  - title: "Volcanic explosivity index"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Volcanic_explosivity_index
    license: CC-BY-SA-4.0
    note: "Checked: authors and date, volume limits, plume heights, recurrence times, share of Holocene eruptions per class, limitations."
  - title: "Magma"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Magma
    license: CC-BY-SA-4.0
    note: "Checked: water contents of basalts, andesites and rhyolites, dependence of solubility on pressure and composition, viscosities of mafic and felsic magma."
  - title: "Plinian eruption"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Plinian_eruption
    license: CC-BY-SA-4.0
    note: "Checked: naming after Pliny and Vesuvius in AD 79, sustained columns, pumice, silica-rich magma, rare basaltic examples such as Tarawera 1886."
---

Open a bottle of sparkling water slowly and the gas hisses away; open it after shaking and the water leaves with the gas. A volcano works in the same way. Magma at depth holds dissolved water and carbon dioxide, and as it rises the pressure falls and bubbles form. If the bubbles can escape from the liquid, lava pours out quietly. If they cannot, they expand inside it until it is torn to pieces, and the volcano sends out a jet of gas and fragments. How much gas there is, and how easily it gets away, decides the style of the eruption.

## Effusive and explosive

An **effusive** eruption delivers magma as a coherent liquid: lava flows and domes. An **explosive** eruption delivers it as fragments, called **pyroclasts** or tephra, carried by gas. Three mechanisms can drive an explosion:

- **Magmatic**: gas that was dissolved in the magma expands as the pressure falls.
- **Phreatomagmatic**: magma meets water at shallow depth and both are thrown out. Whether steam expansion, stress waves or sudden contraction of the chilled magma does most of the breaking is still debated.
- **Phreatic**: hot rock turns groundwater into steam, which blasts out old rock. No new magma appears.

A single volcano, and even a single eruption, can pass from one style to another.

## Gas: from solution to foam

Water is usually the most abundant magmatic gas. Typical contents are $0.1$ to $0.2\%$ by mass in mid-ocean ridge basalt, $2$ to $4\%$ in arc basalt and up to $7\%$ in rhyolite. The amount that can stay dissolved grows with pressure. For rhyolite a common approximation is

$$
n_s = s\sqrt p,\qquad s = 4.1\times10^{-6}\unit{Pa^{-1/2}},
$$

with $n_s$ a mass fraction and $p$ the pressure in pascals. The square root appears because each water molecule reacts with the melt and forms two hydroxyl groups.

Take a rhyolite with $n_0 = 4\%$ of water, density $\rho_m = 2300\unit{kg/m^3}$ and temperature $1123\unit{K}$. Bubbles appear when $n_s = n_0$, at $p = (0.04/4.1\times10^{-6})^2 = 95\unit{MPa}$. With $p = \rho_m gz$ this is a depth of $4.2\unit{km}$. Higher up, a fraction $n = (n_0 - n_s)/(1 - n_s) \approx n_0 - n_s$ of the mass is gas. By the [ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md) its density is $p/(R_vT)$, with $R_v = 461.5\unit{J/(kg\,K)}$ for steam. The gas then fills the share of volume

$$
\varphi = \left[1 + \frac{1-n}{n}\,\frac{p}{\rho_mR_vT}\right]^{-1}.
$$

![Left: share of the volume taken by gas in rising silicic magma, calculated for three water contents; the vertical line marks 75 percent, where magma tends to break up. Note the logarithmic depth scale. Right: lower volume limit of each class of the volcanic explosivity index, on a logarithmic scale, with four eruptions](../../../figures/geology/igneous-rocks-and-volcanism/gas-fragmentation-and-vei.svg)

The curves are flat at depth and steep near the surface. With $4\%$ of water, gas reaches $75\%$ of the volume at $11\unit{MPa}$, about $480\unit{m}$ down. With $0.5\%$ it does so only $30\unit{m}$ from the surface. If all $4\%$ came out and reached atmospheric pressure ($10^5\unit{Pa}$), the gas would occupy some $500$ times the volume of the liquid. Pressure units matter here: a few per cent by mass is an enormous volume.

## Viscosity: can the gas escape?

A bubble of radius $a$ rises through a liquid of [viscosity](magma-properties-and-viscosity.md) $\eta$ at about the Stokes speed $2\rho_mga^2/(9\eta)$. For $a = 5\unit{cm}$ in basalt with $\eta = 50\unit{Pa\,s}$ and density $2600\unit{kg/m^3}$ this gives $0.3\unit{m/s}$. Large bubbles overtake the magma, merge and burst at the top. In a silicic magma with $\eta = 10^6\unit{Pa\,s}$ the same bubble would move at about $10^{-5}\unit{m/s}$. It is trapped, and magma and gas must rise together.

**Fragmentation** is the change from a liquid that contains bubbles to a gas that contains bits of liquid. It is commonly placed near $\varphi = 75\%$, when the walls between bubbles are thin. But foam does not break at a fixed bubble content. A silicate melt pulled faster than its structure can relax behaves like a solid and snaps. This happens when the strain rate exceeds roughly

$$
\dot\varepsilon_c \approx 0.01\,\frac{G}{\eta},
$$

where $G \approx 10^{10}\unit{Pa}$ is the elastic shear modulus. For degassed rhyolite with $\eta = 10^8\unit{Pa\,s}$, $\dot\varepsilon_c \approx 1\unit{s^{-1}}$, which an accelerating foam can reach. For basalt with $\eta = 50\unit{Pa\,s}$ it is $2\times10^6\unit{s^{-1}}$. Fluid basalt is thus torn into drops by the gas stream, like water from a spray, rather than shattered. Losing its water also makes magma more viscous, which favours break-up.

**How fast is the jet?** The work done by the expanding gas limits the speed. For isothermal expansion of a mass fraction $n_0$ of gas from the fragmentation pressure $p_f$ to atmospheric pressure $p_a$,

$$
\tfrac12v^2 \lesssim n_0R_vT\ln\frac{p_f}{p_a}.
$$

The rhyolite above gives $v \lesssim 440\unit{m/s}$. Basalt with $0.5\%$ of water at $1423\unit{K}$, treated in the same way, gives $p_f \approx 0.8\unit{MPa}$ and $v \lesssim 120\unit{m/s}$, enough to throw lava $v^2/2g \approx 700\unit{m}$ high. Fountains of hundreds of metres are indeed seen in Hawaii. In 2013 one at Etna stood at about $2500\unit{m}$, which points to much more gas. These are upper limits: friction and the work of lifting the magma reduce them.

Gas content alone is not enough. Water-rich rhyolite that climbs slowly can lose its gas through connected bubbles and cracks, and then oozes out as a dome. The same magma rising quickly explodes.

## The named styles

Styles are named after volcanoes or witnesses. They are points on a continuous range, not separate species.

| Style | Magma and behaviour | Typical column |
|---|---|---|
| Hawaiian | fluid basalt, lava fountains and long flows | below $1\unit{km}$ |
| Strombolian | large gas bubbles burst every few minutes, basalt a little more viscous | hundreds of metres |
| Vulcanian | a plug of andesite or dacite holds the gas, then fails in short blasts | $5$ to $10\unit{km}$ |
| Peléan | a lava dome collapses into glowing avalanches | variable |
| Plinian | sustained jet of pumice and ash, usually dacite or rhyolite | up to about $45\unit{km}$ |
| Surtseyan | magma erupts through shallow water, wet fine ash | variable |

**Plinian** eruptions recall Pliny the Younger, who described the cloud above Vesuvius in AD 79 as a pine tree with a tall trunk and spreading branches. The gas thrust lifts the jet only a few kilometres at most. Beyond that the column rises because it heats the air it draws in and becomes buoyant, until it spreads at the level where its density equals that of the air. If it draws in too little air it collapses, and feeds [pyroclastic flows](pyroclastic-deposits.md).

Silica-rich magma is the usual cause, not a necessary one. Basalt produced a Plinian eruption at Tarawera, New Zealand, in 1886.

## Measuring size: the volcanic explosivity index

Christopher Newhall and Stephen Self proposed the **volcanic explosivity index** (VEI) in 1982. It runs from $0$ to $8$ and rests mainly on the bulk volume $V$ of ejected tephra, helped by column height and descriptions. For $V \geq 0.001\unit{km^3}$,

$$
\mathrm{VEI} = \left\lfloor\log_{10}\frac{V}{1\unit{km^3}}\right\rfloor + 5 .
$$

Each step is thus a factor of ten in volume from VEI 2 upwards. VEI 1 starts at $10^4\unit{m^3}$, a hundred times below VEI 2.

**Example.** Pinatubo erupted about $5\unit{km^3}$ of dacite magma in 1991. If the magma had a density of $2400\unit{kg/m^3}$ and the loose deposit about $1000\unit{kg/m^3}$, the bulk volume was $5\times2.4 = 12\unit{km^3}$. Then $\log_{10}12 = 1.08$ and $\mathrm{VEI} = 1 + 5 = 6$, the accepted value. Using the magma volume by mistake would give $5$.

Large eruptions are rare. Those of VEI 4 or more come about every $18$ months, VEI 6 or more every $50$ to $100$ years. Of some $7700$ classified eruptions of the last $11\,700$ years, about $90\%$ are VEI 3 or lower, and none is VEI 8.

## Common mistakes and limits

- **VEI is not danger.** The 1985 eruption of Nevado del Ruiz was only VEI 3, but its mudflows destroyed the town of Armero.
- **VEI is not climate impact.** That depends mostly on the sulfur dioxide released.
- **VEI is not rate or energy.** A long outpouring of lava such as that of Mauna Loa in 1984 scores $0$, because it is not explosive, and the power of an eruption does not enter the scale.
- **"Explosive means burning."** Nothing burns. The energy is that of expanding gas and of hot rock.
- **Model limits.** The curves assume equilibrium, one gas and lithostatic pressure. Real bubbles lag behind, and carbon dioxide separates at greater depth.

## Connections

The page builds on [magma viscosity](magma-properties-and-viscosity.md) and on the way water enters [magma at its origin](origin-of-magma.md). Repeated eruptions of one style build characteristic [volcanoes](volcano-types-and-landforms.md). What explosive eruptions leave behind is described in [pyroclastic deposits](pyroclastic-deposits.md), and the dangers in [volcanic hazards and monitoring](volcanic-hazards-and-monitoring.md).
