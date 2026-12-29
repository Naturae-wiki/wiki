---
id: meteorology/weather-systems/lightning-and-thunder
title: "Lightning and thunder"
summary: "Charge separation in clouds, leaders and return strokes, cloud-to-ground and intracloud flashes, and the origin of thunder."
prerequisites: [meteorology/weather-systems/thunderstorms]
tags: [meteorology, lightning, thunder, atmospheric-electricity, thunderstorms]
aliases: ["fulmini e tuoni", "scariche atmosferiche", "elettricità atmosferica"]
references:
  - title: "Lightning"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lightning
    license: CC-BY-SA-4.0
    note: "Checked: charging by ice and graupel, tripole, leaders, return stroke, typical current, charge and energy, polarity, global rate, record lengths, detection."
  - title: "Thunder"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Thunder
    license: CC-BY-SA-4.0
    note: "Checked: channel temperatures over about 50 microseconds, shock wave, sound levels near the source, three seconds per kilometre, inversion thunder."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Shuffle across a carpet, touch a door handle, and a spark jumps a few millimetres. A [thunderstorm](thunderstorms.md) does something similar over kilometres. Colliding ice particles take the place of the shoes, and the updraught pulls the charges apart. When the charges have built up enough, a thin channel of air turns into a conductor and lets them flow. The flash is that channel glowing. The thunder is the air around it being pushed away by the sudden heat.

## How a cloud becomes charged

The main charging region lies in the strong updraught, where the temperature is about $-15$ to $-25\unit{^\circ C}$. Three kinds of particle meet there: supercooled droplets, small ice crystals, and **graupel**, soft pellets that grow as droplets freeze onto them (see [cloud physics](../../geophysics/atmosphere-and-ocean/cloud-physics.md)). Charging takes two steps:

1. **Collision.** Light crystals rise and hit the heavier graupel. Some charge passes between them. In this temperature range the crystal usually leaves positive and the graupel negative. No external electric field is needed, so this is called *non-inductive* charging.
2. **Sorting by weight.** The updraught carries crystals to the top of the cloud and into the anvil. Graupel hangs in the middle or falls.

The upper cloud therefore becomes positive and the middle to lower cloud negative, and a smaller positive region often forms near the base. This arrangement is the **tripole**. The negative charge attracts positive charge to the ground below. Collisions of ice are widely accepted as the main process, but the details of charge transfer, and the contribution of other mechanisms, are still studied.

![Left: sketch of the three charge regions of a thundercloud, with an intracloud flash and a flash to ground. Right: computed delay between flash and thunder for a straight vertical channel 5 km tall, for sound from its foot (solid) and its top (dashed); the shaded gap is how long the thunder lasts](../../../figures/meteorology/weather-systems/thundercloud-charges-and-thunder.svg)

## Fields, and the puzzle of the first spark

Suppose a flash removes a charge $Q = 15\unit{C}$ from a height $h = 6\unit{km}$. The ground behaves as a [conductor](../../electromagnetism/electrostatics-in-vacuum/conductors-in-electrostatics.md). Its induced charge has the same effect above ground as an opposite "image" charge at depth $h$, so the vertical field at horizontal distance $D$ changes by

$$
\Delta E = \frac{1}{4\pi\varepsilon_0}\,\frac{2Qh}{(h^2 + D^2)^{3/2}} .
$$

Directly below, this gives $7.5\unit{kV/m}$. At $10\unit{km}$ it is $1.0\unit{kV/m}$, and at $20\unit{km}$ about $0.18\unit{kV/m}$. Field meters on the ground record such jumps, and several meters together reveal how much charge was removed and from where.

A typical negative flash to ground moves about $15\unit{C}$ and releases about $1\unit{GJ}$. The potential difference is then of order $1\unit{GJ}/15\unit{C} \approx 70\unit{MV}$. Spread over a $5\unit{km}$ channel, this is an average field of $13\unit{kV/m}$. But air near sea level breaks down only at about $3\unit{MV/m}$, over 200 times more. Breakdown is easier in the thinner air inside the cloud, but not by nearly enough.

So the whole path does not break down at once. The discharge must start in a small place and create its own strong field at its tips. How it starts is not settled. Proposals include local strengthening of the field around elongated drops or ice crystals, and avalanches of fast electrons seeded by cosmic rays.

## A flash to ground, step by step

1. **Leader.** A conducting channel begins inside the cloud and grows at both ends, one positive and one negative. The negative end moves down in jumps of roughly $45\unit{m}$, branching as it goes: the **stepped leader**. At an observed average speed of $4.4\times10^5\unit{m/s}$, it needs about $11\unit{ms}$ to descend $5\unit{km}$.
2. **Attachment.** As the leader nears the ground, the field at the tops of trees and buildings becomes so strong that positive channels rise from them. One meets the leader.
3. **Return stroke.** The channel is now connected to ground, and its charge drains away. The bright front travels *upwards* at up to a third of the speed of light, about $10^8\unit{m/s}$, and covers $5\unit{km}$ in $50\unit{\mu s}$. The current averages $30\unit{kA}$.
4. **Later strokes.** Most negative flashes contain three or four strokes, usually $40$ to $50\unit{ms}$ apart, in much the same channel. A fast **dart leader** opens each one. This makes lightning flicker.

Electrons move down in such a flash, but the brightening moves up. The two statements agree: the electrons nearest the ground start to drain first, and the region of strong current then spreads upwards, as when cars at the front of a queue move off first.

## Kinds of lightning

**Intracloud** flashes join regions of one cloud and are the most common. Discharges also occur between clouds. **Cloud-to-ground** flashes are about a quarter of the world total. The share is roughly 10% in the tropics and 50% near $60^\circ$ N.

Most ground flashes are *negative*: they lower negative charge. **Positive** flashes make up less than 5% of strikes. They are often stronger: their peak current is on average about twice that of negative ones, and large ones carry $120\unit{kA}$ and $350\unit{C}$. Long-lasting currents often follow, which makes them good at starting fires.

Global monitoring gives about $44 \pm 5$ flashes per second over the whole Earth, or 1.4 billion per year. About 70% occur over tropical land, where [deep convection](../clouds-and-precipitation/atmospheric-stability-and-convection.md) is most vigorous. In large [mesoscale convective systems](mesoscale-convective-systems.md) single flashes can spread very far. One in October 2017 over Texas and Kansas measured $829\unit{km}$.

## Thunder

The return stroke heats the channel to about $30\,000\unit{K}$ within microseconds, before the air can move away. At constant volume, pressure rises at least in proportion to temperature. Going from $300$ to $30\,000\unit{K}$ thus means a hundredfold rise, and in fact more, because molecules split into atoms and ions. The channel expands faster than sound and drives a [shock wave](../../fluid-dynamics/compressible-flow/shock-waves.md), which soon weakens into an ordinary [sound wave](../../fluid-dynamics/ideal-fluids/sound-waves.md).

At $20\unit{^\circ C}$ sound travels at $343\unit{m/s}$, so each kilometre takes $2.9\unit{s}$. **To find the distance in kilometres, divide the delay in seconds by three.**

**Why it rumbles.** All parts of the channel flash almost together, but their sound arrives at different times. Take a vertical channel $5\unit{km}$ tall whose foot is $1\unit{km}$ away. The first sound comes after $2.9\unit{s}$. The top is $\sqrt{1^2+5^2} = 5.1\unit{km}$ away, and its sound comes after $14.9\unit{s}$. The thunder lasts $12\unit{s}$, although the stroke took microseconds. If the foot is $10\unit{km}$ away, this difference falls to $3.4\unit{s}$. Real channels are bent and run sideways through the cloud, which gives claps and longer rolls. Echoes add to them.

**Why distant lightning is silent.** Sound is slower in the colder air above, so its rays bend upwards. If temperature falls by $\gamma = 6.5\unit{K/km}$, a nearly horizontal ray curves with radius $R = 2T/\gamma \approx 89\unit{km}$. Sound from height $h$ can then reach the ground directly only within about $\sqrt{2Rh}$: $19\unit{km}$ for $h = 2\unit{km}$ and $30\unit{km}$ for $5\unit{km}$. Wind changes these figures, and noise usually hides thunder sooner. "Heat lightning" is ordinary lightning too far away to hear.

## Observing lightning

Each stroke is also a radio transmitter. Networks of receivers compare arrival times and directions of the pulses. Low-frequency pulses are guided between the ground and the ionosphere, and can be located up to $10\,000\unit{km}$ away. Optical sensors on satellites see flashes inside clouds as well, by day and night. High-speed cameras show the leaders.

## Common mistakes

- **"Lightning never strikes twice."** Most negative flashes strike several times within a second, and tall structures are hit repeatedly.
- **"If it is not raining here, I am safe."** Flashes can leave the side of a cloud and land well away from the rain. Anyone who can hear thunder is close enough to be struck.
- **"Thunder is clouds colliding"**, or air rushing into a vacuum. It begins with outward expansion.
- **Treating the numbers as fixed.** Charge, current and energy vary widely between flashes. The values used here are typical, not limits.

## Connections

The storm that supplies the updraught is described in [thunderstorms](thunderstorms.md), and the ice processes in [precipitation processes](../clouds-and-precipitation/precipitation-processes.md). The [electric potential](../../electromagnetism/electrostatics-in-vacuum/electric-potential.md) page gives the tools for the energy estimate. Lightning also makes nitrogen oxides, which feed ozone chemistry and the nitrogen cycle.
