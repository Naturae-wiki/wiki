---
id: neuroscience/circuits-and-plasticity/neural-coding
title: "Neural coding"
summary: "How information is carried by spike trains, through firing rate, spike timing and the activity of populations of neurons."
prerequisites: [neuroscience/circuits-and-plasticity/neural-circuits]
tags: [neuroscience, neural-coding, firing-rate, spike-timing, population-coding, population-vector, noise-correlation, tuning-curve]
aliases: [codifica neurale, codice neurale, codifica nervosa]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Philosophy of the Spike: Rate-Based vs. Spike-Based Theories of the Brain"
    author: "R. Brette"
    url: "https://doi.org/10.3389/fnsys.2015.00151"
    license: "CC-BY-4.0"
    note: "Early recordings of rate, the three meanings of firing rate, irregular spike trains, reproducible spike times, the unsettled debate."
  - title: "The Temporal Winner-Take-All Readout"
    author: "M. Shamir"
    url: "https://doi.org/10.1371/journal.pcbi.1000286"
    license: "CC-BY-4.0"
    note: "Response latency depends on the stimulus, so the first spikes can support a fast decision."
  - title: "Commentary: Cortical activity in the null space: permitting preparation without movement"
    author: "M. A. Lebedev"
    url: "https://doi.org/10.3389/fnins.2017.00502"
    license: "CC-BY-4.0"
    note: "Definition of the population vector introduced by Georgopoulos for motor cortex."
  - title: "Population coding in mouse visual cortex: response reliability and dissociability of stimulus tuning and noise correlation"
    author: "J. S. Montijn, M. Vinck, C. M. A. Pennartz"
    url: "https://doi.org/10.3389/fncom.2014.00058"
    license: "CC-BY-3.0"
    note: "Meaning of noise correlation, its effect on decoding, and comparison of the population vector with other decoders."
---
The spikes of one neuron look almost the same whatever caused them. A bright light, a loud note and a stretched muscle all end up as trains of nearly identical impulses. So the message cannot lie in the shape of a spike. It must lie in *how many* spikes there are, *when* they come and *which cells* fire them. **Neural coding** is the study of that relation between spike trains and what they stand for.

Two questions run in opposite directions. **Encoding** asks: given a stimulus, what spikes will follow? **Decoding** asks: given the spikes, what was the stimulus? An experimenter can do both. The brain itself sees only spikes, so for its next stage of cells everything depends on decoding.

![Top left, simulated spike trains for two stimuli: about 10 spikes in half a second for one and about 20 for the other, with irregular times and counts that vary from trial to trial. Bottom left, two stimuli that both give four spikes, but the first spike comes at about 40 milliseconds for one and at about 160 for the other. Right, eight cells drawn as arrows along their preferred directions, with lengths given by firing rates between 6 and 34 spikes per second; their vector sum points at 60 degrees, the true direction](../../../figures/neuroscience/circuits-and-plasticity/neural-coding.svg)

## Rate code

In 1926 Edgar Adrian and Yngve Zotterman recorded single sensory fibres from a frog muscle and found that a stronger stretch gave more spikes per second. In a **rate code** the message is the firing rate, and the exact times of the spikes do not matter.

*Firing rate* has three meanings that should be kept apart:

- the number of spikes of one cell in a window, divided by the length of the window: $r = n/T$;
- the average over many trials with the same stimulus, at each moment;
- the average over many similar cells at the same moment.

Only the first and the third are available to an animal that has to act on a single event.

A plot of the mean rate against a property of the stimulus is a **tuning curve**. A cell in the visual cortex may fire most for lines at one angle and less for others.

## Noise, and why a rate takes time to read

Repeat the same stimulus and the count changes. Many cortical trains are irregular, and a useful first model is a *Poisson* process, in which spikes occur independently of each other. Its count has a [variance equal to its mean](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md).

Suppose that a cell fires at $r_1$ for one stimulus and $r_2$ for another. In a window $T$ the mean counts are $r_1T$ and $r_2T$, so they differ by $\Delta r\,T$. Their variances are also $r_1T$ and $r_2T$, with average $\bar rT$. The ease of telling the stimuli apart is the difference measured in standard deviations,

$$
d' = \frac{\Delta r\,T}{\sqrt{\bar r\,T}} = \Delta r\,\sqrt{\frac{T}{\bar r}} .
$$

*Units:* $\text{s}^{-1}\sqrt{\text{s}/\text{s}^{-1}} = 1$. *Limits:* with $T \to 0$ nothing can be told. With long windows $d'$ grows, but only as $\sqrt T$.

**Example.** Let $r_1 = 20$ and $r_2 = 30$ spikes per second, so $\Delta r = 10$ and $\bar r = 25$.

- In $0.1\unit{s}$ the mean counts are $2$ and $3$, and $d' = 10\sqrt{0.1/25} = 0.63$. Guessing "the second" whenever at least three spikes appear is right in only $63\,\%$ of trials (chance is $50\,\%$).
- In $1\unit{s}$ the counts are $20$ and $30$, $d' = 2$, and the best guess is right in $84\,\%$.

A second is a long time for an animal that must jump. One noisy cell read by its rate is therefore too slow. There are two ways out: use the timing of the spikes, or use many cells.

## Timing code

In a **temporal code** the times of the spikes carry information that the count does not.

A count of "one spike in $10\unit{ms}$" is a single message. If the receiver can also tell in which of the ten milliseconds the spike came, ten different messages are possible, worth $\log_2 10 = 3.3$ bits. This is an upper bound: it is reached only if all ten are equally likely and the timing is reliable to a millisecond.

Is it that reliable? A neuron given the same rapidly fluctuating current again and again can place its spikes at the same times to within milliseconds. Given a constant current, its spike times drift from trial to trial. The precision is there when the input varies quickly.

Several forms have been proposed.

- **Latency:** a better stimulus often makes a cell fire *sooner*. The first spikes across a group of cells can then support a decision before any rate could be counted.
- **Synchrony:** cells that fire together have a stronger effect on a common target, as the coincidence argument in [Neural circuits](neural-circuits.md) shows.
- **Phase:** the spike time relative to an ongoing rhythm.

A temporal code needs a reference. The brain is not told when the stimulus began, so it must compare cells with each other or with its own rhythms.

## Population code

In a **population code** the message is spread over many cells. Pool $N$ cells with the same tuning and independent noise. The counts add, exactly as if one cell had been watched $N$ times longer, so $d'$ grows by $\sqrt N$. Ten cells reach in $0.1\unit{s}$ the $d' = 2$ that took one cell a whole second.

**When the noise is shared.** Cells that receive common inputs tend to vary together. Let each count have variance $\sigma^2$, and let each pair have a correlation $\rho$. The sum has $N$ variances and $N(N-1)$ covariances $\rho\sigma^2$, so

$$
\text{variance of the mean} = \frac{\sigma^2}{N}\bigl[1 + (N - 1)\rho\bigr] \;\longrightarrow\; \rho\,\sigma^2 \quad (N \to \infty).
$$

Check: $\rho = 0$ gives back $\sigma^2/N$, and $\rho = 1$ gives $\sigma^2$, no gain at all. With $\rho = 0.1$ and the rates above, ten cells give $d' = 1.45$, a hundred give $1.92$, and no number of cells can pass $0.63/\sqrt{0.1} = 2.0$. Shared noise can waste a large population. This holds for cells with the *same* tuning. When tuning differs, correlations may do harm, little, or even good.

**Worked example: the population vector.** In motor cortex many cells fire most for arm movements in one *preferred* direction and progressively less for others. Apostolos Georgopoulos proposed to read them by letting each cell vote for its own direction, with a weight given by its rate, and adding the votes as vectors.

Let cell $i$ prefer the direction $\theta_i$ and fire at $r_i = b + m\cos(\theta - \theta_i)$ for a movement in direction $\theta$. Take $b = 20$, $m = 15$, four cells preferring $0°$, $90°$, $180°$ and $270°$, and $\theta = 60°$. The rates are

$$
27.5, \quad 33.0, \quad 12.5, \quad 7.0 .
$$

Opposite cells subtract: the horizontal part is $27.5 - 12.5 = 15.0$ and the vertical part $33.0 - 7.0 = 26.0$. The angle is $\arctan(26.0/15.0) = 60°$, as it should be. The baseline $b$ has cancelled. No cell prefers $60°$, yet the group reports it.

**Why it works in general.** With $N \ge 3$ equally spaced directions, the horizontal part of the sum is $\sum_i r_i\cos\theta_i$. The baseline term vanishes. The rest is $\tfrac m2\sum_i[\cos\theta + \cos(\theta - 2\theta_i)] = \tfrac{Nm}{2}\cos\theta$, because the second terms cancel around the circle. The vertical part gives $\tfrac{Nm}{2}\sin\theta$. The vector has length $Nm/2$ and points along $\theta$. For the four cells it is $30$, and indeed $\sqrt{15.0^2 + 26.0^2} = 30$.

**Limit.** If preferred directions are unevenly spread or tuning is not a cosine, the vector is biased, and decoders that use the variability of each cell do better.

## Common mistakes and limits

- **"The code is either rate or timing."** The question is over what time a spike count must be taken to keep the message. The answer can differ between areas and tasks, and the general debate is not settled.
- **"If we can decode it, the brain uses it."** Decoding shows that information is present, not that any cell reads it.
- **"Variable means random."** Part of the variation reflects inputs that the experimenter does not control, such as attention or movement.
- **"One cell, one object."** Most cells respond to many things, and most things engage many cells.
- Real trains are not exactly Poisson. The refractory period makes high rates more regular, and shared changes in excitability make counts more variable.

## Place in the wiki

[Action potential](../neurons-and-synapses/action-potential.md) explains why spikes are all alike, and [Neural circuits](neural-circuits.md) what a receiving network can do with them. *Sensory transduction* shows the first encoding, with labelled lines, and *Motor cortex and descending pathways* the area where the population vector was found.
