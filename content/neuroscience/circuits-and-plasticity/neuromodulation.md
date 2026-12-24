---
id: neuroscience/circuits-and-plasticity/neuromodulation
title: "Neuromodulation"
summary: "Diffuse systems using dopamine, serotonin, noradrenaline and acetylcholine that change the state and gain of whole circuits."
prerequisites: [neuroscience/neurons-and-synapses/neurotransmitters-and-receptors, neuroscience/circuits-and-plasticity/neural-circuits]
tags: [neuroscience, neuromodulation, dopamine, serotonin, noradrenaline, acetylcholine, neural-gain, volume-transmission, arousal]
aliases: [neuromodulazione, sistemi neuromodulatori diffusi, neuromodulatori]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Monoaminergic Neuromodulation of Sensory Processing"
    author: "S. N. Jacob, H. Nienborg"
    url: "https://doi.org/10.3389/fncir.2018.00051"
    license: "CC-BY-4.0"
    note: "Nuclei and projections of the serotonin, noradrenaline and dopamine systems, volume transmission, effects on gain in sensory cortex, dependence on state."
  - title: "Modulation of Spike-Timing Dependent Plasticity: Towards the Inclusion of a Third Factor in Computational Models"
    author: "A. Foncelle, A. Mendes, J. Jędrzejewska-Szmek, S. Valtcheva, H. Berry, K. T. Blackwell, L. Venance"
    url: "https://doi.org/10.3389/fncom.2018.00049"
    license: "CC-BY-4.0"
    note: "Dopamine and acetylcholine change the sign of plasticity in the hippocampus; eligibility traces."
---
A wiring diagram of the brain would not tell you whether its owner is asleep. The same neurons, joined by the same synapses, behave differently in deep sleep, in quiet waking and in alarm. Something sets the mode in which circuits work. A large part of that something is **neuromodulation**: signals that do not carry the message themselves but change how neurons and synapses respond to it.

Think of a concert hall. The musicians carry the melody, as fast glutamate and GABA synapses do. The person at the sound desk plays no notes, but a hand on the sliders changes how everything is heard.

Neuromodulators differ from fast transmitters in three ways.

- **Reach.** A small group of cells sends branching axons to very large parts of the brain.
- **Mechanism.** They act mainly through [metabotropic receptors](../neurons-and-synapses/neurotransmitters-and-receptors.md), which change excitability, release or gene expression rather than simply driving the cell.
- **Time.** Their effects often build up and fade over seconds or longer, not milliseconds.

These are tendencies, not a strict border. Nicotinic receptors for acetylcholine and $\text{5-HT}_3$ receptors for serotonin are fast ion channels.

## The main systems

| Modulator | Where the cells are | Where the axons go |
|---|---|---|
| **Noradrenaline** | mainly the locus coeruleus, in the brainstem | most of the brain except the basal ganglia; the locus coeruleus is the only source for the cortex |
| **Serotonin** | raphe nuclei, in the brainstem | almost everywhere |
| **Dopamine** | mainly the substantia nigra and ventral tegmental area, in the midbrain | striatum, prefrontal cortex and other areas |
| **Acetylcholine** | basal forebrain; groups in the brainstem | cortex; thalamus and other areas |

*Histamine*, from the tuberomammillary nucleus of the hypothalamus, forms a fifth system.

How much reach? Mice have about $28\,000$ serotonin neurons, and people have some hundreds of thousands. Take $3\times10^5$ as a round figure and compare it with the roughly $8.6\times10^{10}$ neurons of a human brain. There is one serotonin neuron for about $290\,000$ others. Such a system cannot send a private message to each target. It can broadcast.

The transmitter is often broadcast in a literal sense. Much of it leaves from swellings along the axon, *varicosities*, that do not face a particular postsynaptic site. It then spreads through the fluid between cells to receptors some distance away. This is **volume transmission**. For serotonin in the cortex it seems to be the main mode, though its share is still debated. The time that diffusion needs grows as the square of the distance, so even here "broadcast" means a neighbourhood around each swelling. The wide reach comes from the branching of the axons.

![Left, two ways of signalling: three separate cells each contact one target at a synapse, while one modulatory cell sends a branched axon whose swellings release transmitter that spreads around them to many targets. Right, computed firing rate against input for three gains; at inputs of 4 and 6 the rates are 38 and 62 with low gain, 27 and 73 with medium gain, and 5 and 95 with high gain, and all curves cross at an input of 5 and level off at 100](../../../figures/neuroscience/circuits-and-plasticity/neuromodulation.svg)

## One molecule, many effects

What a modulator does depends on the receptor and on the cell.

- **Different receptors, opposite signals.** Dopamine receptors form two families. The D1 family generally raises the second messenger *cyclic AMP* in the cell, and the D2 family lowers it.
- **Different cells, different roles.** In a circuit, a modulator that excites an inhibitory interneuron quiets the cells downstream; one that quiets it releases them. This is the disinhibition of [Neural circuits](neural-circuits.md).
- **Different states, different results.** Studies that applied the same substance to the sensory cortex have disagreed, probably in part because some animals were awake and others were under various anaesthetics.

So "dopamine excites" or "serotonin inhibits" are not statements about a molecule. They are, at best, statements about one receptor on one cell in one state.

## Gain

A useful idea is **gain**: how steeply a neuron's output rises with its input. Describe the firing rate $r$ by an S-shaped curve,

$$
r(x) = \frac{r_\text{max}}{1 + e^{-g(x - \theta)}},
$$

where $x$ is the input, $\theta$ the input at which the rate is half of its maximum $r_\text{max}$, and $g$ the gain. Differentiating,

$$
\frac{\dd r}{\dd x} = \frac{g\,r_\text{max}\,e^{-g(x-\theta)}}{\bigl(1 + e^{-g(x-\theta)}\bigr)^2} = g\,r\left(1 - \frac{r}{r_\text{max}}\right).
$$

The slope is greatest where $r = r_\text{max}/2$, and there it equals $g\,r_\text{max}/4$. A modulator can act in two ways. An **additive** effect shifts $\theta$: all inputs become more, or less, effective. A **multiplicative** effect changes $g$ or $r_\text{max}$: responses are scaled.

Both have been seen. In the visual cortex of awake monkeys, serotonin mostly reduced responses to images by a constant factor. In the prefrontal cortex, dopamine has been found to increase the gain of some neurons and to make their signals clearer.

### Worked example: contrast at a price

Let $r_\text{max} = 100$ spikes per second and $\theta = 5$ (arbitrary units), and present two inputs, $x = 4$ and $x = 6$.

| Gain $g$ | $r(4)$ | $r(6)$ | difference |
|---|---|---|---|
| $0.5$ | $38$ | $62$ | $24$ |
| $1$ | $27$ | $73$ | $46$ |
| $3$ | $5$ | $95$ | $91$ |

High gain turns a modest difference into nearly a switch. Now use the inputs $7$ and $9$. The differences are $15$, $10$ and only $0.2$. With high gain both responses are already at the ceiling, and the cell can no longer tell them apart. *High gain gives contrast near the threshold and blindness far from it.* No setting is best for every task, which is a good reason for making gain adjustable.

**Limits.** As $g \to 0$ the rate is $r_\text{max}/2$ whatever the input: the cell ignores the world. As $g \to \infty$ it becomes a step at $\theta$.

### Does gain improve the signal?

Only partly. Let two inputs differ by $\Delta$ and carry noise of standard deviation $\sigma_\text{in}$. Let the cell multiply everything by $g$ and add noise of its own, $\sigma_\text{out}$. Independent variances add, so the difference in units of the noise is

$$
d' = \frac{g\Delta}{\sqrt{g^2\sigma_\text{in}^2 + \sigma_\text{out}^2}} .
$$

With $\Delta = \sigma_\text{in} = 1$ and $\sigma_\text{out} = 2$, raising $g$ from $1$ to $3$ lifts $d'$ from $0.45$ to $0.83$. But it can never pass $\Delta/\sigma_\text{in} = 1$. Gain lifts a signal above noise added *later*. It amplifies noise that is already there just as faithfully as the signal.

## Permission to learn

Modulators also act on [synapses](../neurons-and-synapses/synaptic-transmission.md) themselves. They can change the release of other transmitters, and they can decide whether a synapse is altered by its activity. In slices of hippocampus, dopamine present during or just after paired activity can turn a weakening into a strengthening, and acetylcholine during the pairing can do the reverse.

This solves a problem. A synapse knows only what happens locally. Whether the result was *good* becomes known later and elsewhere. If active synapses keep a short-lived mark, an *eligibility trace*, then a broadcast signal arriving soon afterwards can strengthen just the marked ones. The signal reaches every synapse, yet the change is specific. *Associative learning* and *Synaptic plasticity* continue the story.

## Common mistakes and limits

- **"Each modulator has one job: dopamine for pleasure, serotonin for mood."** Each reaches many areas and acts through many receptors, and most functions involve several modulators.
- **"More is better."** The gain model shows why a larger effect can improve one task and spoil another.
- **"Diffuse means uniform."** Release, receptors and reuptake differ from region to region, and subgroups of cells in one nucleus can have different targets.
- **"A drug that changes a modulator reveals what the modulator does."** A drug acts on all its targets at once, for longer and at other levels than natural release, and the brain adapts.
- A single gain is a model, not a measured property of a whole brain. Many modulatory cells also release a second transmitter, so the systems are not pure.

## Place in the wiki

This page adds a control layer to [Neural circuits](neural-circuits.md). *Sleep stages and their regulation* describes the largest change of mode, and *Basal ganglia* the circuit most dependent on dopamine. Two of the same molecules, noradrenaline and acetylcholine, serve in the body as transmitters of the *Autonomic nervous system*.
