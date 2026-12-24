---
id: neuroscience/circuits-and-plasticity/neural-circuits
title: "Neural circuits"
summary: "Recurring wiring patterns such as convergence, divergence, feedforward and feedback inhibition, and lateral inhibition."
prerequisites: [neuroscience/neurons-and-synapses/synaptic-integration]
tags: [neuroscience, neural-circuits, convergence, divergence, feedforward-inhibition, feedback-inhibition, lateral-inhibition, interneurons]
aliases: [circuiti neurali, circuiti neuronali, inibizione laterale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Parvalbumin Interneuron Dysfunction in Neurological Disorders: Focus on Epilepsy and Alzheimer's Disease"
    author: "B. Leitch"
    url: "https://doi.org/10.3390/ijms25105549"
    license: "CC-BY-4.0"
    note: "Fast-spiking interneurons, feedforward and feedback inhibition in cortex and thalamus, and seizures in mice when feedforward inhibition is silenced."
  - title: "Pannexin 1 Is Critically Involved in Feedback from Horizontal Cells to Cones"
    author: "V. Cenedese, W. de Graaff, T. Csikós, M. Poovayya, G. Zoidl, M. Kamermans"
    url: "https://doi.org/10.3389/fnmol.2017.00403"
    license: "CC-BY-4.0"
    note: "Horizontal cells pool many cones and feed back negatively to them: lateral inhibition, contrast and redundancy in the retina."
  - title: "Mach bands explained by response normalization"
    author: "F. A. A. Kingdom"
    url: "https://doi.org/10.3389/fnhum.2014.00843"
    license: "CC-BY-4.0"
    note: "Why simple lateral inhibition does not explain Mach bands: it predicts them at sharp edges, where they are not seen."
---
One neuron adds up its inputs and fires or stays silent. What a nervous system can do depends on how such cells are connected. A **neural circuit** is a set of neurons whose connections let them carry out a job together: sharpen an edge, keep activity within bounds, hold a signal for a while.

There are very many circuits, but a few wiring patterns, or *motifs*, recur in the spinal cord, the retina and the cortex. Knowing them is like knowing the amplifier, the filter and the feedback loop before opening a radio. Each can be understood with two ingredients from [Synaptic integration](../neurons-and-synapses/synaptic-integration.md): excitation pushes a cell towards threshold, and inhibition holds it back.

| Motif | Wiring | What it can do |
|---|---|---|
| Divergence | one cell to many | distribute a signal |
| Convergence | many cells to one | pool signals, average out noise |
| Feedforward inhibition | the input excites a cell and also its inhibitor | shorten and time the response |
| Feedback inhibition | a cell excites its own inhibitor | limit and stabilise activity |
| Lateral inhibition | neighbours inhibit each other | emphasise differences |
| Disinhibition | an inhibitor is itself inhibited | open a gate |
| Recurrent excitation | cells excite each other | prolong or amplify activity |

![Left, wiring diagrams: one cell spreading to three that converge on one; an input that excites a cell directly and inhibits it through an interneuron; a cell that excites an interneuron which inhibits it in return; three parallel channels that each inhibit their neighbours. Right, computed lateral inhibition on twelve channels: the input steps from 10 to 20, and the output goes from 6 down to 4 just before the step, up to 14 just after it, then settles at 12](../../../figures/neuroscience/circuits-and-plasticity/neural-circuits.svg)

## Convergence and divergence

In **divergence** the axon of one neuron branches to reach many targets. In **convergence** many axons meet on one neuron. Most neurons take part in both.

Convergence pays off when inputs are noisy. Let $N$ cells report the same quantity $m$, each with an independent error of standard deviation $\sigma$. If the target takes their average, the variances of independent errors add, and dividing by $N$ divides the variance by $N^2$:

$$
\text{variance of the mean} = \frac{N\sigma^2}{N^2} = \frac{\sigma^2}{N}, \qquad \text{standard deviation} = \frac{\sigma}{\sqrt N}.
$$

Pooling $25$ inputs makes the estimate five times steadier. The price is detail: the target no longer knows *which* input was active. Errors that the inputs share do not average out at all.

## Feedforward inhibition: a gate that closes quickly

In **feedforward inhibition** the incoming fibre excites the principal cell and also an inhibitory interneuron, which inhibits the same cell. The inhibition has one more synapse to cross, so it arrives slightly later. The cell receives a push and then a brake.

Excitation from the thalamus reaches the cortex in this way. Thalamic axons drive fast-spiking interneurons that contain the protein *parvalbumin* and that contact the cell bodies and nearby dendrites of pyramidal cells, a good place to control firing.

**What the brake does to timing.** Suppose that two inputs each depolarise the cell by $A = 10\unit{mV}$, that threshold is $\theta = 15\unit{mV}$ above rest, and that a depolarisation decays with the time constant $\tau = 20\unit{ms}$. The first alone does not fire the cell. If the second comes a time $T$ later, the peak is $A e^{-T/\tau} + A$. The condition for firing is

$$
A e^{-T/\tau} + A \ge \theta \quad\Longrightarrow\quad T \le \tau\ln\frac{A}{\theta - A} = 20\ln 2 = 13.9\unit{ms}.
$$

Without inhibition, inputs almost $14\unit{ms}$ apart still add up. Now let the first input also trigger strong inhibition that arrives $2\unit{ms}$ later (an illustrative delay) and cancels what remains of the depolarisation. Only a second input within those $2\unit{ms}$ can use it. The same cell has changed from a collector of inputs into a detector of coincidences.

**Limits.** If $A \ge \theta$ one input is enough and no window is needed. If $A < \theta/2$ the formula gives a negative time: two such inputs never suffice.

## Feedback inhibition: a circuit that restrains itself

In **feedback inhibition** the principal cell drives the interneuron that inhibits it. More output brings more inhibition. This is negative feedback, as in [homeostasis](../../physiology/homeostasis/homeostasis-and-feedback.md).

Describe activity by firing rates. Let the principal cell fire at $E = g(I - wR)$, where $I$ is the input, $g$ the gain and $R$ the rate of the interneuron, weighted by $w$. Let the interneuron follow with $R = cE$. Substituting,

$$
E = gI - gwc\,E \quad\Longrightarrow\quad E = \frac{gI}{1 + G}, \qquad G = gwc .
$$

The dimensionless **loop gain** $G$ measures the strength of the feedback. With $G = 0$ the output is $gI$. With $G$ much larger than $1$ it approaches $I/(wc)$, in which $g$ has disappeared: the output no longer depends on how excitable the principal cell is. For $wc = 1$ and $I = 20$ spikes per second, doubling $g$ from $4$ to $8$ raises $E$ only from $16.0$ to $17.8$.

**Delay matters.** The interneuron responds to what the cell did a moment ago. In the crudest description, one step per trip round the loop, $E_{n+1} = gI - G E_n$. Subtracting the steady value shows that every trip multiplies the deviation by $-G$. With $gI = 30$ and $G = 0.5$ the sequence is $30, 15, 22.5, 18.8, 20.6\dots$, closing on $30/1.5 = 20$. With $G > 1$ the deviations grow until something else limits them, and the cell alternates between firing and silence. Membrane time constants smooth the real process, so this threshold is not exact, but the lesson holds: strong, delayed inhibition can make rhythms. Parvalbumin interneurons are important for the *gamma* oscillations of the cortex.

## Worked example: lateral inhibition at an edge

In **lateral inhibition** each channel is inhibited by the activity of its neighbours. In the retina, *horizontal cells* collect signals from many cones and send negative feedback to them, so light around a cone reduces the effect of light on it.

Let channel $i$ receive $I_i$ and lose a fraction $k$ of each neighbour's input:

$$
r_i = I_i - k\,(I_{i-1} + I_{i+1}).
$$

Take $k = 0.2$ and an input that steps from $10$ to $20$.

- Far to the left, all three inputs are $10$: $r = 10 - 0.2\times20 = 6$.
- Just before the step the neighbours are $10$ and $20$: $r = 10 - 0.2\times30 = 4$.
- Just after it, $r = 20 - 0.2\times30 = 14$.
- Far to the right, $r = 20 - 0.2\times40 = 12$.

The plateaus differ by $6$, but the two channels at the edge differ by $10$. The circuit stresses the *place where something changes*. It also saves effort, since uniform regions, where neighbours repeat each other, are reported weakly.

**Check.** For uniform input $I$ the formula gives $r = (1 - 2k)I$. With $k = 0$ the input is copied. With $k = \tfrac12$ uniform input gives no output and only changes are reported. This model is feedforward; if the *outputs* inhibit each other, as in the retinal loop, edges are again enhanced, but the numbers differ.

## Disinhibition and recurrent excitation

If one inhibitory cell inhibits another, exciting the first *releases* the target of the second. In signs, $(-)\times(-) = +$. **Disinhibition** does not itself drive the target. It opens a gate for excitation that comes from elsewhere.

In **recurrent excitation** neurons excite each other, so activity can outlast its cause. This is positive feedback: with weak coupling it amplifies, with strong coupling it runs away unless inhibition keeps up. The balance is not a detail. In mice without epilepsy, silencing the parvalbumin interneurons that provide feedforward inhibition in one region of the circuits between cortex and thalamus was enough to produce seizures like those of absence epilepsy.

## Common mistakes and limits

- **"Inhibition just turns things off."** It sets timing, gain, contrast and rhythm.
- **"An inhibitory neuron always lowers activity."** Through disinhibition it can raise it.
- **"Each neuron belongs to one motif."** The same interneuron can provide feedforward and feedback inhibition, depending on which fibres excite it.
- **"Lateral inhibition explains Mach bands."** These are illusory light and dark bands seen where a ramp of brightness meets a plateau. The simple model predicts the strongest bands at a sharp step, where people do not see them. Edge enhancement in the retina is real; the illusion needs more.
- **A wiring diagram is not yet a function.** Synaptic strengths, time constants and the state of the animal decide what a circuit does.
- The rate equations above are straight lines. Real rates cannot be negative and they saturate.

## Place in the wiki

This page builds networks from [synaptic integration](../neurons-and-synapses/synaptic-integration.md). *Neural coding* asks what the activity of such networks says about the world, *Synaptic plasticity* how their connections change, and *Neuromodulation* how one wiring diagram can work in several modes. *Retina and phototransduction* and *Spinal reflexes* show the motifs at work, and *Epilepsy* what happens when restraint fails.
