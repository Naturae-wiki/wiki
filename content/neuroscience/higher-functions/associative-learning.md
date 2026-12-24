---
id: neuroscience/higher-functions/associative-learning
title: "Associative learning"
summary: "Classical and operant conditioning, and how dopamine signals a reward prediction error that drives learning."
prerequisites: [neuroscience/circuits-and-plasticity/synaptic-plasticity, neuroscience/circuits-and-plasticity/neuromodulation]
tags: [neuroscience, associative-learning, classical-conditioning, operant-conditioning, prediction-error, dopamine, rescorla-wagner]
aliases: [apprendimento associativo, condizionamento classico e operante, errore di predizione della ricompensa]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Application of a Prediction Error Theory to Pavlovian Conditioning in an Insect"
    author: "M. Mizunami, K. Terao, B. Alvarez"
    url: "https://doi.org/10.3389/fpsyg.2018.01272"
    license: "CC-BY-4.0"
    note: "Definition of Pavlovian conditioning, Rescorla-Wagner equation, blocking and doubts about its replication, rival theories, limits of the model, crickets."
  - title: "Morphological elucidation of basal ganglia circuits contributing reward prediction"
    author: "F. Fujiyama, S. Takahashi, F. Karube"
    url: "https://doi.org/10.3389/fnins.2015.00006"
    license: "CC-BY-4.0"
    note: "Dopamine neurons and the prediction error, dopamine-dependent plasticity in the striatum, actor and critic, direct and indirect pathways in reinforcement in mice."
---
A dog hears the rattle of its bowl and runs to the kitchen. A child finds that a certain button makes a toy sing, and presses it again. Both have learned that one thing goes with another. In the first case the link is between two events in the world; in the second, between an act and its result. This is **associative learning**, one of the most widespread forms of learning: it has been shown in mammals, but also in snails and insects.

The central idea of this page is that such learning is driven by *surprise*. A brain that predicts the world well has nothing to correct. When something turns out better or worse than expected, the difference is a **prediction error**, and that error is what teaches.

## Two kinds of conditioning

**Classical** (or *Pavlovian*) conditioning joins two stimuli.

- The **unconditioned stimulus** (US) matters by itself: food, water, pain. It evokes a response without training.
- The **conditioned stimulus** (CS) means little at first: a tone, a light, a smell.
- After the CS has reliably come before the US, the CS alone evokes a **conditioned response**, such as salivating or approaching.

**Operant** (or *instrumental*) conditioning joins an action to its consequence. Here the outcome depends on what the animal does. Two questions sort the possibilities: does the action become more or less frequent, and is something added or taken away?

| | Something is added | Something is removed |
|---|---|---|
| Action becomes **more** frequent | positive reinforcement: food after a lever press | negative reinforcement: a noise stops after a lever press |
| Action becomes **less** frequent | positive punishment: a shock after a lever press | negative punishment: food is withdrawn after a lever press |

*Positive* and *negative* mean added and removed, not good and bad. Negative reinforcement is therefore not punishment.

If the CS is repeated without the US, or the action no longer pays, the response fades: this is **extinction**.

## Coincidence is not enough

One might think that it suffices for two stimuli to occur together. An experiment by Leon Kamin, published in 1969, says otherwise. Train an animal that stimulus A announces the US. Then present A together with a new stimulus B, followed by the same US. Finally test B alone. Typically the animal hardly responds to B, although B was paired with the US many times. This is **blocking**. A already predicted everything, so B brought no news.

Robert Rescorla and Allan Wagner put this into an equation in 1972. Let $V$ be the *associative strength* of a stimulus, that is, how much US it predicts, and $\lambda$ the strength of the US that arrives. After each trial, every stimulus present changes by

$$
\Delta V = \alpha\,\bigl(\lambda - V_\text{total}\bigr),
$$

where $V_\text{total}$ is the sum of the strengths of *all* the stimuli present, and $\alpha$, between $0$ and $1$, is a **learning rate**. The bracket is the prediction error. $V$ and $\lambda$ are measured on the same scale and $\alpha$ is a pure number, so the units agree.

## Worked example: learning, extinction and blocking

Take $\lambda = 1$ and $\alpha = 0.3$, values chosen for illustration.

**Acquisition.** With one stimulus, the error before trial $n+1$ is $e_n = \lambda - V_n$. After the trial,

$$
e_{n+1} = \lambda - V_n - \alpha(\lambda - V_n) = (1-\alpha)\,e_n .
$$

The error shrinks by the same factor each time. Starting from $V_0 = 0$,

$$
V_n = \lambda\left[1 - (1-\alpha)^n\right].
$$

The first trial adds $0.30$, the second $0.21$, the third $0.147$. After $5$ trials $V = 1 - 0.7^5 = 0.83$, after $10$ trials $0.97$. Learning is fast at first and then levels off, because surprise runs out.

**Extinction.** Now the US is withheld, so $\lambda = 0$ and the error is negative. $V$ falls by the factor $0.7$ on each trial: after $5$ of them it is $0.97\times0.168 = 0.16$.

**Blocking.** Begin again with A trained for $10$ trials, $V_A = 0.972$, and add B. The error on the first joint trial is only $0.028$, and *both* stimuli gain $0.3$ of it. The error now shrinks by the factor $1 - 2\times0.3 = 0.4$ per trial, and all but a trace of it is soon used up. Since the two gain equally, each ends with half of what was left: $V_B = 0.014$. In a control group that sees A and B together from the start, each ends at $0.50$. The same number of pairings of B with the US gives a result some $35$ times smaller.

**Limiting cases.** With $\alpha = 0$ nothing is ever learned. With $\alpha = 1$ and one stimulus, a single trial teaches everything, but a single accident also erases it.

![Three panels. Left, computed associative strength against trial: it rises steeply and then levels off, reaching 0.97 after ten trials with the reward, and falls to 0.03 after ten trials without it. Middle, bars for the strength of stimulus B after ten joint trials: 0.50 in the control group and 0.01 if stimulus A had been trained first. Right, computed prediction error in time for a cue followed by a reward: before learning a peak at the reward; after learning a peak at the cue and none at the reward; if the reward is then omitted, a peak at the cue and a dip at the time when the reward was due](../../../figures/neuroscience/higher-functions/associative-learning.svg)

## Dopamine carries the error

Recordings from [dopamine](../circuits-and-plasticity/neuromodulation.md) neurons in the midbrain of awake monkeys, later also of rats and mice, [show](https://doi.org/10.1007/s00702-016-1510-0) brief changes in firing that look like the bracket in the equation.

- **An unexpected reward** makes the cells fire a burst: the error is positive.
- **A fully predicted reward** leaves their firing unchanged. The burst now follows the *cue* that predicts it.
- **A predicted reward that fails to come** makes them pause at the moment when it was due: the error is negative.

The burst at the cue goes beyond the equation of Rescorla and Wagner, which treats a trial as a single step. A refinement called **temporal-difference learning** compares predictions from moment to moment:

$$
\delta_t = r_t + V_t - V_{t-1} .
$$

Here $r_t$ is the reward received at moment $t$, and $V_t$ the reward still expected from then on. (A factor that discounts distant rewards is left out.) A cue that appears without warning raises $V$ from $0$ to $1$, so $\delta = +1$ although nothing has been eaten yet. At the time of an expected reward, $r = 1$ and $V$ falls from $1$ to $0$, so $\delta = 1 + 0 - 1 = 0$. If the reward is missing, $\delta = 0 + 0 - 1 = -1$. These are the three cases above.

Is the signal a cause or only a companion? In animals, electrical stimulation of dopamine neurons, or their activation by light after genetic modification, can reinforce behaviour. This supports a causal role.

## From error to synapse

How could one number, broadcast widely, change the right connections? The usual hypothesis has three factors, and its main site is the **striatum**, the input station of the *basal ganglia*.

1. Cortical cells that represent the situation release glutamate onto a striatal cell.
2. The striatal cell fires, contributing to an action.
3. Dopamine arrives. It strengthens or weakens the synapses that were just active, not all synapses.

Factors 1 and 2 are the coincidence of [Hebbian plasticity](../circuits-and-plasticity/synaptic-plasticity.md). The third says whether the result was better or worse than expected. In experiments, strengthening of the synapses from cortex to striatum does depend on dopamine input from the substantia nigra.

In one influential model, part of the striatum works as a *critic*, which learns to predict reward, and another part as an *actor*, which learns what to do. The same error teaches both. This would join the two kinds of conditioning: classical learning trains the critic, operant learning the actor. The assignment of these roles to particular compartments of the striatum has not been confirmed.

Different routes may teach different lessons. In mice, activating striatal cells of the *direct* pathway reinforced behaviour for a long time, while activating those of the *indirect* pathway acted like a brief punishment.

## Common mistakes and limits

- **"Dopamine is the pleasure molecule."** An enjoyable reward that was fully predicted causes no burst. The brief signal resembles a teaching message more than a feeling.
- **"All dopamine signals are prediction errors."** The first part of the response, within about a tenth of a second, also follows intense or novel stimuli without reward value. Slower changes in dopamine accompany movement, stress and effort. The movement problems of *Parkinson's disease* are thought to reflect the loss of the steady background level more than the loss of the bursts.
- **"Extinction erases the memory."** In the equation it does. In reality an extinguished response can return, so something is kept. This is a failure of the model.
- **"The equation explains all conditioning."** It has trouble with *second-order conditioning*, in which a trained CS serves as the US for another. Rival theories explain blocking by loss of *attention* to B, or by competition when memories are *recalled*. Some laboratories have also had difficulty in reproducing blocking in rats.
- **"Dopamine always plays this part."** In crickets, experiments with blocking drugs suggest that *octopamine* carries the error for rewards, and dopamine that for punishment. The computation may be more general than the molecule.
- **"Behaviour that was rewarded is always aimed at the reward."** With long practice an action may become a *habit*, triggered by the situation and less sensitive to the present value of the outcome.
- $V$ is not observed directly. An experiment measures behaviour, which also depends on hunger, attention and competing actions.

## Place in the wiki

[Synaptic plasticity](../circuits-and-plasticity/synaptic-plasticity.md) supplies the changing connections and [Neuromodulation](../circuits-and-plasticity/neuromodulation.md) the broadcast signal that gates them. *Memory systems* sets conditioning among the other kinds of memory, and *Basal ganglia* describes the circuit in which reward shapes the choice of action.
