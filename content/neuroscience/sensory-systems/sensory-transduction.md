---
id: neuroscience/sensory-systems/sensory-transduction
title: "Sensory transduction"
summary: "How receptor cells convert stimuli into receptor potentials and spikes, with receptive fields, adaptation and labelled lines."
prerequisites: [neuroscience/neurons-and-synapses/action-potential]
tags: [neuroscience, sensory-receptors, transduction, receptor-potential, adaptation, receptive-field, labelled-lines]
aliases: [trasduzione sensoriale, potenziale di recettore, recettori sensoriali]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Mechanoreceptor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Mechanoreceptor"
    license: "CC-BY-SA-4.0"
    note: "Four kinds of touch receptor, their adaptation, fields and preferred frequencies; graded generator potential and coding by impulse frequency."
  - title: "Peripheral Mechanobiology of Touch—Studies on Vertebrate Cutaneous Sensory Corpuscles"
    author: "R. Cobo, J. García-Piqueras, Y. García-Mesa, J. Feito, O. García-Suárez, J. A. Vega"
    url: "https://doi.org/10.3390/ijms21176221"
    license: "CC-BY-4.0"
    note: "Skin corpuscles and their fibres; Piezo2 as the channel with a proven role in touch; people with faults in the PIEZO2 gene."
  - title: "Mechanically Gated Ion Channels in Mammalian Hair Cells"
    author: "X. Qiu, U. Müller"
    url: "https://doi.org/10.3389/fncel.2018.00100"
    license: "CC-BY-4.0"
    note: "Direction of bundle deflection, tip links, opening within about 40 microseconds (bullfrog), potassium as main carrier, adaptation."
  - title: "Retinal Cyclic Nucleotide-Gated Channels: From Pathophysiology to Therapy"
    author: "S. Michalakis, E. Becirovic, M. Biel"
    url: "https://doi.org/10.3390/ijms19030749"
    license: "CC-BY-4.0"
    note: "Dark current through channels gated by cyclic GMP, the enzyme cascade started by light, hyperpolarisation and lower glutamate release."
---
Light, sound, pressure and odours have nothing in common, but the brain receives only one kind of message from all of them: impulses in nerve fibres. Somewhere at the edge of the body each form of energy must be translated. **Sensory transduction** is that translation, the conversion of a stimulus into a change of membrane voltage in a **sensory receptor cell**.

A microphone does the same for sound. It does not send sound down the wire; it sends a voltage that follows the sound. The useful questions about a microphone are also the useful questions here. What does it respond to? How large is its signal? What does it ignore?

(The word *receptor* has two meanings. In this page it is a cell or nerve ending that detects a stimulus, not the protein that binds a transmitter.)

## From stimulus to impulses

1. **The stimulus reaches the detector**, often through structures that filter it: the lens of the eye, the ear, the layers around a nerve ending in the skin.
2. **Channels open or close**, directly or through a chain of enzymes.
3. **The voltage changes.** This **receptor potential** is *graded*: a stronger stimulus gives a larger change. It spreads passively and fades within a short distance.
4. **Impulses are produced.** If the receptor is the ending of a neuron, as in the skin, a large enough receptor potential starts [action potentials](../neurons-and-synapses/action-potential.md) in its own axon. If the receptor is a separate cell, as in the eye and ear, its voltage controls the release of transmitter onto a neuron. In the ear that neuron fires; in the retina most cells in between also respond with graded potentials, and the ganglion cells fire.

The first signal is graded, the second all-or-none. Intensity, carried by *size* in the receptor potential, must be carried by *rate* in the axon.

### Three transducers

| Cell | What acts on the channel | Channels that carry the current | Result |
|---|---|---|---|
| Touch ending in skin | stretch of the membrane | *Piezo2* and probably others | depolarises |
| Hair cell of the inner ear | tension in fine links between hairs | opened mechanically; mainly $\text{K}^+$ enters | depolarises or hyperpolarises, by direction |
| Photoreceptor | fall in cyclic GMP after light | $\text{Na}^+$ and $\text{Ca}^{2+}$ channels *close* | hyperpolarises |

The three designs trade speed against amplification.

- In a **hair cell** the force pulls on the channel itself. In hair cells of the frog, channels open within about $40\unit{\mu s}$ of a deflection. Bending the bundle towards its tallest hairs opens them; bending it the other way closes them.
- In a **photoreceptor** light changes a pigment, which activates many G proteins. These activate an enzyme that destroys cyclic GMP, the molecule that keeps the channels open. Each stage can multiply the signal, at the price of time.
- The photoreceptor also shows that a receptor potential need not be a depolarisation. In darkness its channels are open and it releases glutamate steadily; light *reduces* the release.

People with inherited faults in the *PIEZO2* gene have a selective loss of touch perception and a poorer sense of the position of their limbs. This is strong evidence that the channel matters in humans.

## Intensity becomes rate

How does a steady receptor potential produce a rate? Let the place where impulses start have a time constant $\tau$. Measure voltages from rest. If the receptor potential holds the value $R$, the voltage there approaches it as

$$
\tau\frac{\dd V}{\dd t} = R - V, \qquad V(t) = R\,(1 - e^{-t/\tau}).
$$

When $V$ reaches the threshold $\theta$, an impulse occurs, $V$ is reset to zero, and after a refractory time $t_\text{r}$ the climb starts again. Setting $V(t) = \theta$ gives the climbing time $t = \tau\ln\dfrac{R}{R-\theta}$, so the rate is

$$
f = \frac{1}{t_\text{r} + \tau\ln\dfrac{R}{R - \theta}} \qquad (R > \theta).
$$

### Worked example

Take $\theta = 15\unit{mV}$, $\tau = 10\unit{ms}$ and $t_\text{r} = 1\unit{ms}$, for illustration.

| $R$ (mV) | $\ln\frac{R}{R-\theta}$ | interval (ms) | rate (per second) |
|---|---|---|---|
| $14$ | not reached | | $0$ |
| $20$ | $1.386$ | $14.9$ | $67$ |
| $30$ | $0.693$ | $7.9$ | $126$ |
| $60$ | $0.288$ | $3.9$ | $258$ |

**Checks.** If $R \le \theta$ the voltage never reaches threshold and the rate is zero, so a weak stimulus goes unreported. If $R$ is very large the logarithm tends to zero and $f \to 1/t_\text{r} = 1000$ per second: the refractory period sets the ceiling. Between the two limits, doubling $R$ from $30$ to $60\unit{mV}$ roughly doubles the rate. This model is a sketch, but the two limits do not depend on its details.

## Adaptation

Put on a watch: you feel it at once, and soon you do not. Part of the reason lies in the receptor. Under a constant stimulus the response declines, which is called **adaptation**.

- **Slowly adapting** (tonic) receptors keep firing, at a reduced rate, for as long as the stimulus lasts. They report *how much*.
- **Rapidly adapting** (phasic) receptors fire when the stimulus starts, and often again when it ends. They report *change*.

![Left, a computed response to a touch lasting 200 milliseconds: the receptor potential of a slowly adapting receptor falls from its peak to half but stays above threshold and gives 20 impulses, spaced ever more widely; that of a rapidly adapting receptor decays quickly and gives one impulse at the start and one at the end. Right, the computed impulse rate against a steady receptor potential: zero up to a threshold of 15 millivolts, then rising, to about 260 per second at 60 millivolts](../../../figures/neuroscience/sensory-systems/sensory-transduction.svg)

In the figure the slow receptor potential falls from $40$ to $20\unit{mV}$. The intervals between its impulses lengthen from about $6$ to $14\unit{ms}$, tending to the $14.9\unit{ms}$ of the table.

Why does a rapidly adapting receptor suit vibration? Describe it as a filter that slowly subtracts the average: the response is $s - y$, where $s$ is the stimulus and $y$ follows it with time constant $\tau_\text{a}$, so $\tau_\text{a}\,\dd y/\dd t = s - y$. For a sine wave of frequency $\nu$ the response is a fraction

$$
\frac{2\pi\nu\tau_\text{a}}{\sqrt{1 + (2\pi\nu\tau_\text{a})^2}}
$$

of the stimulus. With $\tau_\text{a} = 2\unit{ms}$ (assumed) this is $0.013$ at $1\unit{Hz}$ and $0.95$ at $250\unit{Hz}$. Slow pressure is discarded; rapid vibration passes. *Check:* at zero frequency, a constant push, the response is zero.

The skin uses both designs. **Merkel** endings adapt slowly and report form and roughness. **Meissner** corpuscles adapt rapidly and respond best to flutter near $50\unit{Hz}$. **Pacinian** corpuscles adapt very rapidly and are most sensitive near $250\unit{Hz}$. **Ruffini** endings are linked to slow responses to stretch, although which structure in human skin does this is less certain.

## Where, and what kind

**The receptive field** of a sensory neuron is the region in which a stimulus changes its firing: a patch of skin, or a small area of the visual field. Small, densely packed fields give fine detail, and they are found at the fingertips and lips. Merkel and Meissner units have small fields; Pacinian and Ruffini units have large ones. Suppose two points on the skin both fall within one large field and no other: the neuron fires, but nothing in its message says that there were two.

**The labelled line.** An impulse in the optic nerve is the same event as an impulse from the skin. The brain knows the difference by *which fibre* is active, since each fibre has its own origin and its own connections. Pressure on a closed eye can produce a patch of light: it excites the visual pathway, and the message is read as light. Kind and place are therefore carried mainly by the identity of the line, intensity by the rate of firing and the number of active fibres, and timing by the impulses themselves.

## Common mistakes and limits

- **"The receptor sends the stimulus to the brain."** It sends impulses. Only a selection of features survives.
- **"The receptor potential is a small action potential."** It is graded, has no refractory period and fades with distance.
- **"All receptors depolarise when stimulated."** Vertebrate rods and cones hyperpolarise.
- **"Adaptation is fatigue."** It is a useful feature that frees the range of the cell for changes. The brain adds adaptation of its own.
- **"Each line carries exactly one quality."** Labelled lines are a good first rule. Many sensations, such as texture, and most tastes and smells as we experience them, depend on the pattern across many kinds of fibre.
- The numbers in the model are illustrative; real receptors also have noise, and their channels do not act linearly.

## Place in the wiki

[Action potential](../neurons-and-synapses/action-potential.md) explains the threshold and refractory period used here, and [Ion channels](../../biophysics/biophysics/ion-channels.md) what it means for a channel to be gated. Each sense then has its own page: *Retina and phototransduction*, *Cochlea and auditory transduction*, *Somatosensation*, *Nociception and pain*, *Taste and smell*.
