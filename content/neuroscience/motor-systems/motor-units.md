---
id: neuroscience/motor-systems/motor-units
title: "Motor units"
summary: "A motor neuron and the muscle fibres it controls, and how recruitment and firing rate grade muscle force."
prerequisites: [neuroscience/motor-systems/neuromuscular-junction]
tags: [neuroscience, motor-units, motor-neurons, recruitment, size-principle, rate-coding, muscle-force, innervation-ratio, tetanus]
aliases: [unità motorie, unità motoria, reclutamento delle unità motorie]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Effect of synchronization of firings of different motor unit types on the force variability in a model of the rat medial gastrocnemius muscle"
    author: "R. Raikova, V. Krasteva, P. Krutki, H. Drzymała-Celichowska, K. Kryściak, J. Celichowski"
    url: "https://doi.org/10.1371/journal.pcbi.1008282"
    license: "CC-BY-4.0"
    note: "Table 1: type, contraction time, twitch and tetanic force and firing rates of 57 rat motor units, used for the figure and the examples."
  - title: "Assessment of size ordered recruitment"
    author: "P. N. S. Bawa, K. E. Jones, R. B. Stein"
    url: "https://doi.org/10.3389/fnhum.2014.00532"
    license: "CC-BY-3.0"
    note: "The size principle, its confirmation in human voluntary contractions, and the lack of convincing evidence for selective recruitment."
  - title: "Age-dependent motor unit remodelling in human limb muscles"
    author: "M. Piasecki, A. Ireland, D. A. Jones, J. S. McPhee"
    url: "https://doi.org/10.1007/s10522-015-9627-3"
    license: "CC-BY-4.0"
    note: "Definition, innervation ratios in human muscles, loss of motor units with age and reinnervation by sprouting."
---
You can lift an egg or a suitcase with the same arm. The muscle fibres are the same, and each one only twitches or stays still when its nerve tells it to. How can parts that obey yes-or-no orders produce any force between a touch and a heave?

The answer lies in how the fibres are grouped. A **motor unit** is one motor neuron together with all the muscle fibres it controls. In a healthy adult muscle each fibre obeys a single motor neuron, while each neuron commands many fibres. At the [neuromuscular junction](neuromuscular-junction.md) nearly every impulse succeeds, so when the neuron fires, *all* its fibres twitch. The motor unit, not the fibre, is the smallest step of force that the nervous system can order.

The nervous system then has two controls: **recruitment**, how many units are active, and **rate coding**, how often each one fires.

## The structure of a unit

The number of fibres in a unit is its **innervation ratio**. It differs widely, between muscles and also within one muscle. Classic estimates in people give averages of about $340$ in the first dorsal interosseous, a small muscle of the hand, and about $1900$ in the medial head of the gastrocnemius in the calf. A small ratio suits fine control, a large one strength. The estimates are difficult to make and vary between studies.

The fibres of one unit are scattered among those of others, so even a small unit pulls over a wide region of the muscle. The fibres of a unit are essentially of one type.

| | Slow (S) | Fast, fatigue-resistant (FR) | Fast, fatigable (FF) |
|---|---|---|---|
| Twitch | slow | fast | fast |
| Force | small | medium | large |
| Fatigue | very slow | slow | quick |
| Share of the units, rat calf muscle | $8$ of $57$ | $23$ of $57$ | $26$ of $57$ |
| Share of the total force | $6\,\%$ | $30\,\%$ | $64\,\%$ |

The last two rows come from a set of $57$ units measured in the medial gastrocnemius of the rat. The types are regions of a continuum, not sealed boxes.

![Left, a small motor neuron connected to two shaded muscle fibres and a large one connected to six open fibres, the two sets being mixed. Middle, measured forces of 57 rat motor units added one after another: starting with the smallest, force rises slowly and then steeply, with half of the maximum reached only after about 45 units; starting with the largest, it rises steeply at once. Right, computed force of one unit: separate twitches at 5 impulses per second, a rippling plateau at 15, and a higher, nearly smooth force at 40](../../../figures/neuroscience/motor-systems/motor-units.svg)

## Recruitment: small units first

In 1957 Elwood Henneman, working on cats, found that motor neurons join a contraction in a nearly fixed order, from small to large. This **size principle** was later confirmed in voluntary contractions in people. As force falls, units generally drop out in the reverse order.

The main reason is Ohm's law. Let a neuron have surface area $A$ and a membrane resistance $R_\text{m}$ for unit area (in $\Omega\,\text{m}^2$). Its input resistance is

$$
R = \frac{R_\text{m}}{A},
$$

since a larger surface offers more parallel paths for the leak. A steady synaptic current $I$ depolarises it by $IR$. It fires when this reaches the distance $\theta$ from rest to threshold, so the current needed is

$$
I_\text{th} = \frac{\theta}{R} = \frac{\theta A}{R_\text{m}} .
$$

*Units:* $\text{V}\,\text{m}^2/(\Omega\,\text{m}^2) = \text{A}$. If $R$ is $4\unit{M\Omega}$ in a small neuron and $1\unit{M\Omega}$ in one with four times the area, and $\theta = 15\unit{mV}$, the thresholds are $3.75\unit{nA}$ and $15\unit{nA}$ (illustrative values). When the same input to both slowly grows, the small neuron fires first. No supervisor needs to choose.

The model is simplified. Neurons also differ in membrane properties other than area, and unequal inputs can shift the order. Exceptions, including reversed order, have been reported.

## Worked example: why this order is useful

Small neurons generally control few and weak fibres. The rat data show what follows. Tetanic forces range from $18$ to $511\unit{mN}$, and all $57$ units add up to $7226\unit{mN}$.

- **Smallest first** (in order of twitch force). The first $10$ units give only $7\,\%$ of the total, the first $20$ give $14\,\%$ and the first $40$ give $41\,\%$. Half of the maximum needs $45$ units.
- **Largest first** (the same order reversed). The first unit alone would give $382\unit{mN}$, $5\,\%$ of the maximum, and ten would give $44\,\%$. Delicate forces would be out of reach: the first step available would already be about twenty times the force of the weakest unit.

Compare each step with the force already present. The eleventh unit adds $67\unit{mN}$ to $490$, which is $14\,\%$. Later the units are larger, but so is the force: from the twelfth on, each adds between $3$ and $10\,\%$ of what is there. (A few steps depend on the exact order.) Control is therefore fine when force is small and coarse when it is large, and the *relative* precision stays similar.

There is a second benefit. Weak forces, needed for long periods as in standing, use mainly units that hardly tire. Fatigable units are saved for brief strong efforts.

## Rate coding: from twitches to a steady pull

One impulse gives one **twitch**, which outlasts the impulse by far. Take the simple shape

$$
f(t) = P\,\frac{t}{\tau}\,e^{1 - t/\tau},
$$

where $P$ is the peak force. Setting $f' = 0$ gives $t = \tau$ and $f(\tau) = P$, so $\tau$ is the **contraction time**. One of the rat's slow units has $\tau = 28\unit{ms}$.

If impulses come at a rate $\nu$ and the twitches simply add, the mean force is the area of a twitch times the number per second. The area is $\dfrac{Pe}{\tau}\displaystyle\int_0^\infty t\,e^{-t/\tau}\,\dd t = \dfrac{Pe}{\tau}\,\tau^2 = e\,P\tau$, so

$$
\bar F = e\,P\,\tau\,\nu .
$$

*Units:* $\text{N}\cdot\text{s}\cdot\text{s}^{-1} = \text{N}$. With $\tau = 28\unit{ms}$:

| Rate (per second) | mean force | ripple, peak to trough |
|---|---|---|
| $5$ | $0.38\,P$ | $0.99\,P$, separate twitches |
| $15$ | $1.14\,P$ | $0.68\,P$ |
| $40$ | $3.04\,P$ | $0.30\,P$, a tenth of the mean |

**Limits.** At low rates the twitches stand apart. At high rates they fuse into a smooth contraction, a **tetanus**. The formula then fails, because it would let force grow for ever. In reality the contractile filaments become fully activated and force saturates. Below that point real twitches do not simply add either: this unit's twitch is $3.8\unit{mN}$ and its largest rate in the data is $38$ per second, for which the formula gives $11\unit{mN}$, while its full tetanus is $32\unit{mN}$.

In an ordinary contraction most units do not fuse. The whole force is smooth because different units fire at different moments, and their ripples average out. If they all fired together, the muscle would shake.

The two controls work side by side. As effort rises, new units join while those already active speed up. How much each contributes differs between muscles.

## When motor units are lost

If a motor neuron dies, its fibres lose their nerve supply. Nearby axons can grow *sprouts* to some of them and adopt them. The muscle then has fewer but larger units. This happens in healthy ageing: electrical estimates in people over $75$ found fewer than half the units of young adults in some muscles, though numbers vary with the muscle and the method. It also happens after nerve injury and in motor neuron diseases. Larger units mean coarser steps, and reinnervation cannot rescue every fibre.

## Common mistakes and limits

- **"A stronger signal makes a fibre twitch harder."** The impulse is all-or-none. Force is graded by the number of units and by their rates.
- **"Fine control means small muscles."** What counts is the number of fibres per neuron and the order of recruitment.
- **"Slow units stop when fast ones join."** They keep firing; the fast ones are added.
- **"Fast movements call up fast units alone."** Claims that people can skip the small units have not found convincing support.
- **"Tetanus" here is a fused contraction, not the disease.** The infection of the same name causes sustained contractions, hence the shared word.
- Rat values are not human values, and force also depends on muscle length and speed of shortening.

## Place in the wiki

The [neuromuscular junction](neuromuscular-junction.md) is the link inside each unit, and the [action potential](../neurons-and-synapses/action-potential.md) its all-or-none signal. *Muscle tissue* describes the fibres. *Spinal reflexes* and *Motor cortex and descending pathways* explain what drives the motor neurons, which are the last common path of every movement.
