---
id: neuroscience/neurons-and-synapses/axonal-conduction-and-myelination
title: "Axonal conduction and myelination"
summary: "How action potentials propagate along axons, and how myelin and nodes of Ranvier make conduction faster through saltatory conduction."
prerequisites: [neuroscience/neurons-and-synapses/action-potential, neuroscience/neurons-and-synapses/glial-cells]
tags: [neuroscience, conduction-velocity, myelin, nodes-of-ranvier, saltatory-conduction, demyelination, cable-theory]
aliases: [conduzione assonale, conduzione saltatoria, velocità di conduzione nervosa]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Node of Ranvier length as a potential regulator of myelinated axon conduction speed"
    author: "I. L. Arancibia-Cárcamo, M. C. Ford, L. Cossell, K. Ishida, K. Tohyama, D. Attwell"
    url: "https://doi.org/10.7554/eLife.23329"
    license: "CC-BY-4.0"
    note: "Node and internode lengths, wraps, capacitance and resistivity of rat optic nerve axons; modelled speed 2.95 m/s; the effect of internode length and of one wrap less."
  - title: "Action potential propagation and synchronisation in myelinated axons"
    author: "H. Schmidt, T. R. Knösche"
    url: "https://doi.org/10.1371/journal.pcbi.1007004"
    license: "CC-BY-4.0"
    note: "Speed roughly linear in diameter with myelin and as its square root without; g-ratio 0.6 to 0.7 in humans; many nodes contribute to one impulse."
  - title: "Nerve conduction velocity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nerve_conduction_velocity"
    license: "CC-BY-SA-4.0"
    note: "Table of fibre types with diameter and speed, effect of temperature, slowing in Guillain-Barré syndrome."
---
An impulse that has started at one end of an axon must reach the other. Nothing carries it there. Each stretch of membrane that fires pushes current into the stretch ahead, and that stretch fires in turn. The impulse is a wave, like a flame along a fuse, and its speed depends on how quickly each stretch can light the next.

An axon can win speed in two ways. It can grow thicker, so that current runs more easily along its core. Or it can be wrapped in **myelin**, so that less current is wasted on the way. Vertebrates use both, and the second is the reason why a nerve can hold thousands of fast fibres instead of a few.

## How the impulse moves along a bare axon

1. At the active patch, sodium channels are open and positive charge enters, as described in [Action potential](action-potential.md).
2. Inside the axon this charge spreads to both sides. This is the **local current**. Part of it leaves through the membrane nearby, and the circuit closes through the fluid outside.
3. On its way out, the current discharges the membrane ahead, which acts as a capacitor. When the voltage there passes threshold, its own sodium channels take over.
4. Behind the active patch the current meets membrane that is still refractory. It cannot fire again, so the wave runs one way.

The delay lies in step 3: **the membrane ahead must be charged before it can fire.** Speed is a matter of capacitance and resistance.

## How speed depends on diameter

Let $d$ be the diameter, $C$ the capacitance per unit area of membrane and $R_\text{i}$ the resistivity of the axon's interior. One metre of axon has a capacitance $c = \pi d\,C$ and a resistance along the core $r = R_\text{i}/(\pi d^2/4)$. The current along the core is $-(1/r)\,\partial V/\partial x$. Where it decreases with distance, the difference charges the membrane:

$$
c\,\frac{\partial V}{\partial t} = \frac{1}{r}\,\frac{\partial^2 V}{\partial x^2}
\quad\Rightarrow\quad
\frac{\partial V}{\partial t} = D\,\frac{\partial^2 V}{\partial x^2},
\qquad D = \frac{1}{rc} = \frac{d}{4R_\text{i}C}.
$$

Leakage and channel currents are left out here. This is a diffusion equation. In a time $T$ a voltage spreads over a distance of about $\sqrt{DT}$. If the channels need a time of order $T$ to regenerate the impulse, the wave advances $\sqrt{DT}$ in each interval $T$, and

$$
v \approx \frac{\sqrt{DT}}{T} = \sqrt{\frac{D}{T}} = \sqrt{\frac{d}{4R_\text{i}C\,T}} .
$$

So in a bare axon $v \propto \sqrt d$. *Units:* $D$ is in $\mathrm{m^2/s}$, so $\sqrt{D/T}$ is in $\mathrm{m/s}$.

**Numbers.** Take $d = 1\unit{\mu m}$, $R_\text{i} = 0.7\unit{\Omega\,m}$, $C = 0.01\unit{F/m^2}$ and, as an illustrative value, $T = 0.1\unit{ms}$. Then $D = 3.6\times10^{-5}\unit{m^2/s}$ and $v \approx 0.6\unit{m/s}$. Thin human fibres without myelin conduct at $0.5$ to $2\unit{m/s}$.

To reach $100\unit{m/s}$ in this way, $d$ would have to grow by $(100/0.6)^2 \approx 28\,000$ times, to nearly $3\unit{cm}$. The squid went part of the way, with axons half a millimetre wide. A human spinal cord could not.

## What myelin changes

[Oligodendrocytes and Schwann cells](glial-cells.md) wrap long stretches of axon, the **internodes**, in many layers of membrane. Between them lie short gaps, the **nodes of Ranvier**, where sodium channels are packed densely. Under the sheath there are few.

Layers of membrane are capacitors in series, and also resistors in series. With $N$ wraps there are $2N$ myelin membranes plus the axon's own. Ignoring the growth in circumference,

$$
C_\text{eff} \approx \frac{C}{2N+1}, \qquad R_\text{eff} \approx (2N+1)\,R .
$$

An internode therefore needs little charge and leaks little. Nearly all the current that enters at one node travels on to the next, and only there must the membrane be charged fully. As the impulse seems to leap from node to node, the process is called **saltatory conduction**, from the Latin *saltare*, to leap.

![Above, in a bare axon the current that enters at the active patch leaves through the membrane just ahead; in a myelinated axon it runs under the sheath to the next node and partly to the one after. Below, computed arrival time against distance for axons of 1 micrometre: the bare axon conducts at 0.6 metres per second and the myelinated one at 2.6. With four internodes bared the impulse arrives 1.5 milliseconds late but goes on; with seven bared it stops near the start of the damaged stretch](../../../figures/neuroscience/neurons-and-synapses/axonal-conduction-and-myelination.svg)

## Worked example: an axon of the optic nerve

Typical values measured in rats are $N = 7$ wraps, internodes of $139\unit{\mu m}$ and nodes of $1\unit{\mu m}$.

**Charge.** The seven wraps make $15$ membranes in series, so an internode has the capacitance of only $139/15 = 9.3\unit{\mu m}$ of bare axon. With the node, one repeat of $140\unit{\mu m}$ counts as $10.3\unit{\mu m}$. The average capacitance has fallen by a factor $140/10.3 = 13.6$, and so has the least number of sodium ions that must enter, and later be pumped out.

**Speed.** Since $v \propto 1/\sqrt C$, the gain is $\sqrt{13.6} = 3.7$, and the $1\unit{\mu m}$ axon goes from $0.6$ to about $2.2\unit{m/s}$.

**Check.** The cable model in the figure, which uses squid channels and includes everything left out above, gives $2.6\unit{m/s}$. A detailed model of the rat axon, $0.8\unit{\mu m}$ thick, gave about $3\unit{m/s}$, and the speeds measured in that nerve start at $2.5$. *Limiting case:* with $N = 0$ the factor is $1$ and the bare axon returns.

**Thicker fibres gain more.** The sheath grows in proportion to the axon, so $2N+1 \propto d$ and $C_\text{eff} \propto 1/d$. Then $D \propto d^2$, and $v \propto d$ instead of $\sqrt d$. That is why myelin pays most in large fibres.

## How thick should the sheath be?

The **g-ratio** is the diameter of the axon divided by that of the whole fibre. For a given axon more myelin always helps, in proportion to $\sqrt{\ln(1/g)}$ in the classical theory. But space is limited. If the *whole fibre* has a fixed diameter, the axon inside is proportional to $g$, and

$$
v \propto g\sqrt{\ln(1/g)} .
$$

Maximise $v^2 \propto g^2\ln(1/g)$. Its derivative is $2g\ln(1/g) - g$, which vanishes when $\ln(1/g) = \tfrac12$, that is $g = e^{-1/2} \approx 0.61$. Human fibres typically have $0.6$ to $0.7$. Too much myelin squeezes the axon; too little lets the charge escape.

## Fast and slow fibres

| Fibre | Diameter (µm) | Myelin | Speed (m/s) | Time for 1 m |
|---|---|---|---|---|
| Ia, muscle spindle | 13–20 | thick | 80–120 | about 10 ms |
| A$\beta$, touch | 6–12 | yes | 33–75 | about 20 ms |
| A$\delta$, some pain and cold | 1–5 | thin | 3–30 | 30–330 ms |
| C, some pain, warmth | 0.2–1.5 | none | 0.5–2 | 0.5–2 s |

The last two rows can be felt. A blow to the toe brings a sharp first pain at once and a dull second pain perhaps a second later. Speeds also rise with temperature, because the channels work faster.

## When myelin is lost

A bared internode has some fifteen times its former capacitance and few sodium channels of its own. The node before it must charge it unaided. If the current suffices, the impulse arrives late. If not, conduction stops: a **conduction block**, although the axon is unbroken. The figure shows both.

This happens in *multiple sclerosis*, in the central nervous system, and in the demyelinating forms of Guillain–Barré syndrome, in peripheral nerves, where speeds can fall below $20\unit{m/s}$. Slowing and block have different effects: a late impulse blurs timing, a blocked one is a lost signal.

## Common mistakes and limits

- **"The impulse jumps, so only one node is active at a time."** An impulse lasts about $1\unit{ms}$. At $2.6\unit{m/s}$ it covers $2.6\unit{mm}$, some $19$ internodes, all of them somewhere in its course. The current from many nodes adds up.
- **"Myelin conducts the impulse."** It insulates. The current runs in the axon.
- **"The ions travel along the axon."** They move a tiny distance. The disturbance travels.
- **"Longer internodes are always faster."** Up to a point. Beyond it the next node is charged too weakly.
- **"Without myelin an axon is defective."** Many normal fibres have none.
- **Limits.** The formula with $T$ gives orders of magnitude and scaling laws. The figure uses channels of the squid and a node density chosen for the model; bared stretches were given no voltage-gated channels, and the number of internodes at which block begins depends on these choices.

## Place in the wiki

This page joins [Action potential](action-potential.md), which explains the event at one place, to [Glial cells](glial-cells.md), which make the sheath. *Synaptic transmission* begins where the impulse arrives. *Multiple sclerosis* follows the loss of myelin, *Nociception and pain* uses the difference between A$\delta$ and C fibres, and *Spinal reflexes* depends on the fastest fibres of all.
