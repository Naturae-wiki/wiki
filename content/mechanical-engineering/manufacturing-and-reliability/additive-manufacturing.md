---
id: mechanical-engineering/manufacturing-and-reliability/additive-manufacturing
title: "Additive manufacturing"
summary: "Building parts layer by layer from polymer or metal: processes, energy input, anisotropy and design rules."
prerequisites: [mechanical-engineering/manufacturing-and-reliability/welding, materials-engineering/ceramics-polymers-composites/engineering-polymers]
tags: [additive-manufacturing, 3d-printing, powder-bed-fusion, anisotropy, design-rules]
aliases: ["manifattura additiva", "stampa 3D", "fusione laser a letto di polvere"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Selective laser melting"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Selective_laser_melting
    license: CC-BY-SA-4.0
    note: "Checked: laser powers of 100-1000 W, layers of 20-100 micrometres, inert argon or nitrogen; keyhole and lack-of-fusion pores; internal stresses and cracking; large anisotropy of properties."
---

A sculptor removes stone; a bricklayer adds bricks. Machining works like the sculptor and **additive manufacturing** like the bricklayer. A computer slices a digital model into thin horizontal layers, and the machine makes them one on top of the other, joining each to the one below. No mould or special tool is needed, and inner channels or lattices are possible. The price is time, a stepped surface, and a part whose properties depend on how well thousands of layers have bonded.

## The main processes

The processes differ in the raw material and in the way it is joined.

| Process | Raw material | Joining |
|---|---|---|
| Material extrusion (FFF or FDM) | thermoplastic filament | a hot nozzle deposits a bead that welds to the layer below |
| Vat photopolymerisation (SLA) | liquid resin | light cures the resin where it falls |
| Polymer powder bed (SLS) | polymer powder | a laser fuses the grains |
| Metal powder bed (LPBF or SLM) | metal powder | a laser melts tracks completely, in inert gas |
| Directed energy deposition | metal powder or wire | material is fed into a pool melted by a laser, beam or arc |

Extrusion uses thermoplastics, which soften on heating, while vat processes generally use resins that crosslink and do not melt again. The difference is explained in [engineering polymers](../../materials-engineering/ceramics-polymers-composites/engineering-polymers.md). The rest of this page follows metal powder bed fusion, because it shows most clearly the role of energy. Each laser track is a very small [weld](welding.md).

## Energy input

A laser of power $P$ (in $\mathrm W$) scans at speed $v$ (in $\mathrm{mm/s}$) along parallel tracks a distance $h$ apart, the **hatch spacing**. The layer thickness is $t$. In one second it covers an area $vh$ and so builds the volume

$$
\dot V = v\,h\,t .
$$

Dividing the power by this rate gives the **volumetric energy density**, in $\mathrm{J/mm^3}$:

$$
E_V = \frac{P}{v\,h\,t} .
$$

The least energy that could melt the metal is $E_\text{min} = \varrho\,(c\,\Delta T + L_f)$, with $\varrho$ the density of the solid, $c$ its specific heat, $\Delta T$ the rise to the melting point and $L_f$ the [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md) of fusion.

**Numbers.** Take a stainless steel with $P = 200\unit{W}$, $v = 800\unit{mm/s}$, $h = 0.10\unit{mm}$ and $t = 0.040\unit{mm}$. Then $\dot V = 3.2\unit{mm^3/s}$, or $11.5\unit{cm^3/h}$, and $E_V = 62.5\unit{J/mm^3}$. With rounded properties $\varrho = 7.9\times10^{-3}\unit{g/mm^3}$, $c = 0.60\unit{J/(g\,K)}$, $\Delta T = 1400\unit{K}$ and $L_f = 270\unit{J/g}$,

$$
E_\text{min} = 7.9\times10^{-3}\,(840 + 270) = 8.8\unit{J/mm^3} .
$$

The laser supplies about seven times more. Part of the light is reflected, much heat is conducted into the metal below, and each track melts again some of its neighbours and of the layer beneath. This remelting is not waste: it is what bonds the layers.

## Do the tracks fuse together?

Energy density does not say *where* the melting happens. Geometry does. Suppose that each track melts a pool whose cross-section is half an ellipse, of full width $W$ at the surface and depth $D$. At a horizontal distance $x$ from its centre line the depth is

$$
d(x) = D\sqrt{1 - \left(\frac{2x}{W}\right)^2} .
$$

Two neighbouring pools cross halfway between their centres, at $x = h/2$. There the melted depth is least, $d = D\sqrt{1 - (h/W)^2}$. If it is smaller than the layer thickness, unmelted powder remains and becomes a pore. Requiring $d \ge t$, dividing by $D$ and squaring gives

$$
\left(\frac hW\right)^2 + \left(\frac tD\right)^2 \le 1 .
$$

![Left: melt pools seen along the scan direction, 140 µm wide and 100 µm deep, with layers of 40 µm. With a hatch spacing of 100 µm every point of the layer melts; with 138 µm small unmelted regions (black) remain between the tracks. Right: the steps left on two inclined faces by layers of the same thickness t. The face closer to horizontal has much longer steps.](../../../figures/mechanical-engineering/manufacturing-and-reliability/melt-pool-overlap-and-steps.svg)

With $W = 140\unit{\mu m}$ and $D = 100\unit{\mu m}$, the example gives $0.510 + 0.160 = 0.67$, so the layer fuses. The pools cross at a depth of $70\unit{\mu m}$, almost two layers. The largest hatch spacing allowed is $W\sqrt{1 - 0.4^2} = 128\unit{\mu m}$. At $138\unit{\mu m}$ the sum is $1.13$ and pores remain, although neighbouring pools still touch at the surface.

**Limiting cases.** For very thin layers, $t \to 0$, the condition becomes $h \le W$: the tracks need only touch. For $t \to D$ it requires $h \to 0$.

Pores also appear at the other extreme. With too much power at low speed the metal boils, and the vapour digs a deep, narrow cavity, the **keyhole**. When it collapses it traps gas. Good settings lie in a window between lack of fusion and keyholing, and they are found by tests for each alloy and machine.

## Build time

Each layer needs scanning and then a fixed time $t_r$ for spreading new powder. For a volume $V$ and a height $H$ in the build direction,

$$
t_\text{build} = \frac{V}{v\,h\,t} + \frac Ht\,t_r .
$$

A part of $30\unit{cm^3}$, $60\unit{mm}$ high, with $t_r = 10\unit{s}$, has $1500$ layers. Scanning takes $2.6\unit{h}$ and spreading $4.2\unit{h}$, in total $6.8\unit{h}$. Laid down so that it is $20\unit{mm}$ high, the same part needs $4.0\unit{h}$. Building four upright copies together takes $14.6\unit{h}$, or $3.6\unit{h}$ each, because they share the spreading time. The cost per part changes little with the number made, since there is no mould to pay for. This favours small series and complicated shapes, while large series usually favour [casting](metal-casting.md) or [forming](metal-forming.md).

## Anisotropy and design rules

A printed part is usually weaker when pulled across its layers than along them, because the bonds between layers carry the load and flat pores lie in those planes. Metal grains also tend to grow along the build direction. A simple model shows the effect. Pull with a stress $\sigma$ at an angle $\theta$ to the build direction. The tension normal to the layers is $\sigma\cos^2\theta$. If the bond fails at a normal stress $S_z$, then

$$
\sigma_\text{fail} = \frac{S_z}{\cos^2\theta} ,
$$

until the strength $S_{xy}$ of the layer itself is reached. For a polymer part with $S_z = 30\unit{MPa}$ and $S_{xy} = 50\unit{MPa}$, the stress at failure is $30\unit{MPa}$ at $\theta = 0$, $40\unit{MPa}$ at $30^\circ$ and $50\unit{MPa}$ from about $39^\circ$ onwards. The model ignores shear between layers, so it is optimistic at intermediate angles.

Some rules follow from the physics:

- **Orient the part** so that the main tension lies in the layers.
- **Expect steps.** On a face inclined at $\vartheta$ to the horizontal, each step has height $t$ and length $t/\tan\vartheta$, and rises $t\cos\vartheta$ above the ideal surface. With $t = 40\unit{\mu m}$ and $\vartheta = 10^\circ$, the steps are $227\unit{\mu m}$ long and $39\unit{\mu m}$ high. At $80^\circ$ the height is $7\unit{\mu m}$.
- **Limit overhangs.** A new layer needs something below it. Faces less than about $45^\circ$ from the horizontal often need supports, a rule of thumb that varies with process and material. In metal parts the supports also carry heat away and hold the part against distortion.
- **Leave exits** for powder or resin in closed cavities.
- **Plan the finishing.** Precise surfaces are still [machined](machining.md), so extra material must be left there.

## Common mistakes and limits

- **"Equal energy density means equal quality."** Doubling both $P$ and $v$ leaves $E_V$ unchanged, but the melt pool changes. The number compares nearby settings and cannot replace $W$ and $D$.
- **"Any shape is free."** Overhangs, supports, trapped powder and finishing all restrict the shape.
- **Using handbook strengths of the wrought alloy.** Strength may be similar or higher, thanks to fast cooling and fine structure, but pores and rough surfaces can lower [fatigue](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md) strength considerably.
- **Forgetting residual stress.** Each layer contracts on a colder one, as in a weld, and the top surface ends in tension. Metal parts are often heat treated before they are cut from the base plate, otherwise they may bend.

The pool model assumes identical, regular tracks, while real pools fluctuate and spatter. Critical parts are therefore inspected by [nondestructive testing](../../materials-engineering/mechanical-behaviour/nondestructive-testing.md), and lattices and optimised shapes are checked as any other structure.
