---
id: neuroscience/motor-systems/cerebellum
title: "Cerebellum"
summary: "The structure that coordinates movement and balance by comparing intended with actual motion and learning from the errors."
prerequisites: [neuroscience/motor-systems/motor-cortex-and-descending-pathways]
tags: [neuroscience, cerebellum, motor-learning, coordination, balance, purkinje-cells, ataxia, internal-model, climbing-fibres, adaptation]
aliases: [cervelletto, corteccia cerebellare, atassia cerebellare]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Cerebellum"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cerebellum"
    license: "CC-BY-SA-4.0"
    note: "Divisions, peduncles, nuclei, cell numbers, firing rates, side of the signs, history, eyeblink conditioning."
  - title: "New roles for the cerebellum in health and disease"
    author: "S. L. Reeber, T. S. Otis, R. V. Sillitoe"
    url: "https://doi.org/10.3389/fnsys.2013.00083"
    license: "CC-BY-3.0"
    note: "Circuit, numbers of mossy fibres and granule cells, signs of cerebellar damage and causes of ataxia."
  - title: "Cerebellum, Predictions and Errors"
    author: "L. S. Popa, T. J. Ebner"
    url: "https://doi.org/10.3389/fncel.2018.00524"
    license: "CC-BY-4.0"
    note: "Forward internal model, sensory prediction error, implicit and explicit adaptation, aftereffect."
  - title: "The cerebellum for jocks and nerds alike"
    author: "L. S. Popa, A. L. Hewitt, T. J. Ebner"
    url: "https://doi.org/10.3389/fnsys.2014.00113"
    license: "CC-BY-3.0"
    note: "Number of parallel fibre synapses on a Purkinje cell; what simple and complex spikes encode."
---
Reach for a glass and your hand slows down just in time. A person whose cerebellum is damaged can still reach, with nearly normal strength, but the hand may overshoot, come back too far and swing from side to side. The command is there. What is missing is its fine timing and size.

The **cerebellum**, the "little brain" at the back of the skull, does not usually start a movement. It adjusts movements prepared elsewhere, so that they are accurate, smooth and well timed. The leading idea is that it *predicts* what a command will do, compares the prediction with what happens, and uses the difference to do better next time.

It makes up about a tenth of the brain's volume, yet it holds more neurons than all the rest: about $69$ of the $86$ billion.

## Why prediction is needed

Signals from muscles, skin and eyes arrive late. Suppose the hand moves at $2\unit{m/s}$ and the brain's picture of it is $100\unit{ms}$ old (illustrative values). The hand is then

$$
2\unit{m/s} \times 0.1\unit{s} = 0.2\unit{m}
$$

away from where the senses place it. A correction based on that picture would come too late, and might push the wrong way.

A solution is a **forward model**: a circuit that receives a copy of the motor command and computes the expected movement ahead of the feedback. When the real signals arrive, the brain can form the

$$
\text{sensory prediction error} = \text{what was sensed} - \text{what was predicted}.
$$

A small error confirms the model. A large one calls for a correction now and for a change of the model. Much evidence suggests that the cerebellum contributes such predictions, though how its cells do it is still being worked out.

## Three parts, three partners

The parts of the cerebellum have a similar structure. They differ in where their signals come from and go to.

| Part | Exchanges signals mainly with | Role |
|---|---|---|
| **Flocculonodular lobe** (vestibulocerebellum) | inner ear, vestibular nuclei | balance, eye movements |
| **Midline and the zones beside it** (spinocerebellum) | spinal cord | trunk and limbs during movement |
| **Lateral hemispheres** (cerebrocerebellum) | cerebral cortex, through the pons and back through the thalamus | planning and timing of skilled movement; also some non-motor functions |

In people the lateral hemispheres are the largest part. Three pairs of stalks, the *peduncles*, carry the traffic. The middle one, the largest, brings signals from the cerebral cortex relayed in the pons. The superior one is the main way out.

**Same side.** The left cerebellum serves the *left* side of the body. Its output crosses on the way to the right cerebral cortex, whose [descending pathway](motor-cortex-and-descending-pathways.md) crosses back to the left. Two crossings cancel. Damage to one cerebellar hemisphere therefore disturbs the limbs on the same side, unlike damage to the motor cortex.

## One circuit, repeated

The cortex of the cerebellum repeats nearly the same circuit throughout.

1. **Mossy fibres** bring the context: the command, the position of the limbs, signals from the skin. They excite the cerebellar nuclei and the granule cells.
2. **Granule cells**, tiny and about $50$ billion in number, send axons to the surface. There these split and run as **parallel fibres**.
3. Each **Purkinje cell** spreads a flat tree of dendrites across them and receives very many contacts, some $175\,000$ in the rat by one count, and by estimates up to $200\,000$ in people. They make it fire *simple spikes*, tens of times per second.
4. Each adult Purkinje cell also receives a single **climbing fibre** from the *inferior olive* in the medulla. It winds round the dendrites and makes hundreds of contacts. One impulse triggers a large *complex spike*. These are rare, about one per second.
5. Purkinje axons are the only output of the cerebellar cortex, and they are **inhibitory**. They act on the deep **cerebellar nuclei** (dentate, interposed and fastigial) and on the vestibular nuclei. The nuclei excite the thalamus and brainstem.

The cortex thus sculpts the output by holding it back. When Purkinje cells pause, the nuclei are released.

![Left, the circuit. A mossy fibre excites a cerebellar nucleus and a granule cell; the parallel fibre of the granule cell crosses the dendrites of a Purkinje cell, which also receives a climbing fibre from the inferior olive; the Purkinje cell inhibits the nucleus, whose output goes to thalamus and brainstem. Right, a model of learning: when a rotation is switched on after trial 10 the error jumps to 30 degrees and shrinks by a tenth at each trial; when it is switched off after trial 50 the error jumps to almost minus 30 and shrinks again](../../../figures/neuroscience/motor-systems/cerebellum.svg)

Why so many granule cells? With $50$ billion of them and $25$ million mossy fibres, there are $2000$ granule cells for each fibre. Another source gives $200$ million mossy fibres, hence $250$. Either way, a limited input is recoded into a huge number of combinations. In 1969 David Marr proposed that this makes similar situations easier to tell apart, so that a Purkinje cell can learn a different response to each.

## Where the learning might happen

Marr, and James Albus in 1971, suggested that the climbing fibre acts as a *teacher*. Its impulse would mark the parallel fibre contacts active just before, and change their strength. Albus predicted a weakening. Such a **long-term depression** was later found. The appeal is clear: contacts that took part in a mistake lose influence.

The simple version is now disputed. Some animals with impaired depression still learn. Simple spikes, too, carry information about errors. Other synapses, including those in the nuclei, change as well. "Climbing fibres teach" is a useful first model, not a settled fact.

## Worked example: adapting to a rotated view

A person aims at a target on a screen, but the cursor is turned by $30^\circ$ from the true direction of the hand. Let $c_n$ be the compensation learnt before trial $n$. The error is $e_n = 30^\circ - c_n$. Let a fixed share $k$ of each error be learnt:

$$
c_{n+1} = c_n + k\,e_n \quad\Longrightarrow\quad e_{n+1} = 30^\circ - c_n - k\,e_n = (1-k)\,e_n .
$$

So after $m$ trials the error is $(1-k)^m \times 30^\circ$. With $k = 0.1$ (illustrative):

| Trials done | 0 | 10 | 20 | 40 |
|---|---|---|---|---|
| Error | $30^\circ$ | $10.5^\circ$ | $3.6^\circ$ | $0.4^\circ$ |

**Check: remove the rotation.** After $40$ trials $c = 30^\circ - 0.4^\circ = 29.6^\circ$. The view is normal again, but the compensation is still there, so the next error is $0 - 29.6^\circ$: the hand misses by nearly as much in the *opposite* direction. This **aftereffect** is seen in experiments. It shows that the person has changed the mapping from aim to command, not merely decided to aim elsewhere.

*Limits of the model:* real learning mixes this automatic process with deliberate strategies, and it is partly forgotten between trials. Setting $k=0$ removes learning: the error stays at $30^\circ$. Studies of people with cerebellar degeneration find weaker adaptation, above all when the disturbance comes suddenly.

## When the cerebellum is damaged

The main sign is **ataxia**, uncoordinated movement. It includes:

- **dysmetria**: overshooting or undershooting a target,
- **tremor** that appears during a movement,
- slurred, irregular **speech**,
- reduced muscle tone.

The place matters. Damage near the midline disturbs mainly stance and gait; damage to a hemisphere disturbs mainly the limbs of that side. Causes include stroke, multiple sclerosis, tumours, long-term heavy use of alcohol, vitamin deficiencies and many inherited conditions.

## Common mistakes and limits

- **"The cerebellum gives the orders."** Without it, movements are clumsy rather than absent.
- **"Its damage causes paralysis."** Weakness is not the leading sign.
- **"It only concerns movement."** Imaging and clinical studies point to roles in language and other mental functions. Their extent is debated.
- **"Its signs appear on the opposite side."** They are on the same side for the limbs.
- Cell numbers are estimates, and sources differ, for mossy fibres by a factor of eight.

## Place in the wiki

[Motor cortex and descending pathways](motor-cortex-and-descending-pathways.md) carries the corrected command, and [Spinal reflexes](spinal-reflexes.md) gives the simplest case of feedback. The *Basal ganglia* form the other great loop with the cortex. *Associative learning* and *Synaptic plasticity* take up the question of how errors change synapses.
