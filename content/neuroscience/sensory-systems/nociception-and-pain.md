---
id: neuroscience/sensory-systems/nociception-and-pain
title: "Nociception and pain"
summary: "How nociceptors signal tissue damage, the spinothalamic pathway, sensitisation and the descending modulation of pain."
prerequisites: [neuroscience/sensory-systems/somatosensation]
tags: [neuroscience, pain, nociception, nociceptors, spinothalamic-tract, sensitisation, hyperalgesia, allodynia, trpv1, descending-control]
aliases: [nocicezione e dolore, via spinotalamica, sensibilizzazione al dolore]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Nociceptor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nociceptor"
    license: "CC-BY-SA-4.0"
    note: "Fibre types and speeds, first and second pain, channels, endings in the dorsal horn, crossing, targets in the brain."
  - title: "Slow Temporal Summation of Pain for Assessment of Central Pain Sensitivity and Clinical Pain of Fibromyalgia Patients"
    author: "R. Staud, E. E. Weyl, J. L. Riley, R. B. Fillingim"
    url: "https://doi.org/10.1371/journal.pone.0089086"
    license: "CC-BY-4.0"
    note: "Growth of pain during repeated heat pulses, its minimum frequency, its central origin, steeper growth in fibromyalgia."
  - title: "Opioid-induced hyperalgesia in chronic pain patients and the mitigating effects of gabapentin"
    author: "N. Stoicea, D. Russell, G. Weidner, M. Durda, N. C. Joseph, J. Yu, S. D. Bergese"
    url: "https://doi.org/10.3389/fphar.2015.00104"
    license: "CC-BY-4.0"
    note: "Definition of allodynia, role of NMDA receptors in central sensitisation."
---
Stub your toe. First comes a sharp, clear sting. Then, about a second later, a dull burning wells up and lasts. One blow, two pains. The delay between them can be explained with a ruler and two speeds.

It helps to separate two words. **Nociception** is the detection and signalling of stimuli that damage tissue or threaten to. **Pain** is an unpleasant experience, with a sensory side (where, how strong) and an emotional side (how bad). They usually go together, but not always. An injury may go unnoticed for a while in an emergency, and pain can persist when no damage is found. Nociception can be recorded from a nerve; pain can only be reported, or inferred from behaviour.

## The detectors

A **nociceptor** is a sensory neuron with a high threshold. Its cell body lies in a ganglion beside the spinal cord or, for the face, in the trigeminal ganglion. Its endings in skin, muscle, joints and organs are bare branches without a capsule, unlike the endings for [touch](somatosensation.md).

Many are *polymodal*: strong pressure, heat and irritant chemicals all excite them. Channels in the ending do the detecting.

- **TRPV1** opens above about $43\unit{^\circ C}$, in acid, and with *capsaicin*, the pungent substance of chilli peppers. That is why chilli feels hot.
- **TRPA1** responds to irritants such as those in mustard and garlic.
- **Acid-sensing channels** and **P2X** channels respond to protons and to ATP. ATP is abundant inside cells, so ATP outside them is a sign of damage.

If the depolarisation is large enough, sodium channels start an [impulse](../neurons-and-synapses/action-potential.md). One of them, Na$_\text{v}$1.7, is so important that people born without a working copy feel no pain. This is no blessing: they suffer repeated injuries that go unnoticed.

Some nociceptors are normally *silent*. They begin to respond only when the tissue is inflamed.

## Worked example: first and second pain

Two kinds of fibre carry the message.

| | Aδ fibres | C fibres |
|---|---|---|
| Myelin | thin sheath | none |
| Speed | $5$ to $30\unit{m/s}$ | $0.4$ to $2\unit{m/s}$ |
| Sensation | first: sharp, well localised | second: dull, burning, spread out |

Take $L = 1.0\unit{m}$ from the foot to the spinal cord, and typical speeds of $15$ and $1.0\unit{m/s}$ (chosen within the ranges):

$$
t_{\text{A}\delta} = \frac{1.0\unit{m}}{15\unit{m/s}} = 0.07\unit{s}, \qquad
t_{\text{C}} = \frac{1.0\unit{m}}{1.0\unit{m/s}} = 1.0\unit{s}.
$$

The gap is about $0.93\unit{s}$. Using the full ranges, the times are $0.03$ to $0.2\unit{s}$ and $0.5$ to $2.5\unit{s}$. They do not overlap, so over this distance the two messages should arrive separately.

**Check.** The gap is $L\,(1/v_\text{C} - 1/v_{\text{A}\delta})$, proportional to distance. For a point on the thigh, $0.3\unit{m}$ from the cord, it falls to $0.28\unit{s}$. The two pains should be easiest to tell apart in the foot and hand, and hard to separate close to the spine.

## Up to the brain

1. The **first neuron** enters the cord and ends in the *dorsal horn*, largely in its outermost layers. It releases glutamate, and many C fibres also release peptides such as *substance P*.
2. The **second neuron** crosses the midline *within the cord*, near the level of entry. It climbs in the front and side of the opposite half as the **spinothalamic tract** and ends in the thalamus.
3. The **third neuron** runs to the cortex.

The crossing differs from that of fine touch, which crosses in the medulla. Below a one-sided injury of the cord, therefore, touch is disturbed mainly on the same side of the body, and pain and temperature on the other.

No single area of cortex is "the pain centre". Somatosensory cortex is linked with location and intensity, the *insula* and *anterior cingulate cortex* more with the unpleasantness. Other tracts run in parallel to the brainstem, some of them towards areas for emotion and arousal. This helps to explain why cutting the spinothalamic tract, long used against severe pain, often does not abolish it permanently.

![Left, the route seen from behind. A nociceptor from the left skin, with its cell body beside the cord, reaches neuron 2 in the left dorsal horn. The axon of neuron 2 crosses in the cord and climbs on the right to neuron 3 in the thalamus, which projects to the cortex. A dashed line descends from the periaqueductal grey of the midbrain through the ventromedial medulla to the dorsal horn. Right, schematic response against skin temperature: the normal line rises from 43 degrees, the sensitised line from 39 degrees and more steeply. The area where only the sensitised system responds is allodynia, the area between the lines above 43 degrees is hyperalgesia](../../../figures/neuroscience/sensory-systems/nociception-and-pain.svg)

## Sensitisation: turning up the gain

After a sunburn a warm shower hurts. The system has become more sensitive.

- **Hyperalgesia:** a painful stimulus hurts *more* than before.
- **Allodynia:** a stimulus that is normally painless *hurts*.

In the figure, sensitisation lowers the threshold from $43$ to $39\unit{^\circ C}$ and raises the slope from $8$ to $12$ units per degree (illustrative values). At $41\unit{^\circ C}$ the response goes from $0$ to $12\times2 = 24$: allodynia. At $48\unit{^\circ C}$ it goes from $8\times5 = 40$ to $12\times9 = 108$: hyperalgesia. Both follow from one change of the curve.

**Peripheral sensitisation** happens at the endings. Injured and inflamed tissue contains prostaglandins, bradykinin, protons and *nerve growth factor*. These modify channels such as TRPV1, whose threshold can fall so far that body temperature is enough to open it. The endings themselves release peptides that widen blood vessels and add to the redness.

**Central sensitisation** happens in the spinal cord and above. Repeated C fibre input makes dorsal horn neurons respond more strongly, partly through NMDA receptors. A related effect can be shown in healthy people: if equal, brief heat pulses are repeated at least about once every three seconds, the pain often grows from pulse to pulse, although the message from the skin does not. In a study of $38$ people with *fibromyalgia*, this growth increased more steeply with temperature than in $33$ people without it.

Sensitisation is useful while it protects a healing part. It becomes a problem when it outlasts the injury.

## Down from the brain

The brain also regulates what enters. The **periaqueductal grey** in the midbrain acts on the **rostral ventromedial medulla**, whose axons descend to the dorsal horn. In rodents two cell types have been described there. Activity of *OFF cells* suppresses nociceptive signals; activity of *ON cells* favours them. The control can thus work in both directions. The body's own opioid peptides act at several points of this route, and morphine raises the activity of OFF cells and lowers that of ON cells.

This is one way in which attention, expectation and stress can alter pain. Changed pain is not imagined pain: the signals themselves are altered.

## Kinds of pain

- **Nociceptive** pain arises from the stimulation of nociceptors by actual or threatened damage, including inflammation.
- **Neuropathic** pain arises from damage to the nervous system itself, for instance in nerves affected by diabetes or after shingles. It often burns or feels like electric shocks, and may occur in an area that is otherwise numb.

The two can coexist, and some chronic pain fits neither well.

## Common mistakes and limits

- **"Pain is strong touch."** It has its own detectors and its own route, although touch fibres can cause pain once the cord is sensitised.
- **"The amount of pain measures the amount of damage."** The gain is variable at every level.
- **"The withdrawal reflex is caused by pain."** The reflex runs through the cord and can precede the sensation.
- **"No visible damage, no real pain."** Changes in nerves and cord do not show on inspection.
- Much of the detail comes from rodents, in which responses, not experiences, are measured.

## Place in the wiki

[Somatosensation](somatosensation.md) describes the neighbouring route for touch, and [Sensory transduction](sensory-transduction.md) the channels in general. *Spinal reflexes* covers the fast withdrawal, and *Synaptic plasticity* the strengthening of synapses.
