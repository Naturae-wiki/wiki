---
id: neuroscience/higher-functions/sleep-stages
title: "Sleep stages and their regulation"
summary: "Non-REM and REM sleep, their brain activity patterns, and how circadian and homeostatic processes control the sleep-wake cycle."
prerequisites: [neuroscience/higher-functions/circadian-rhythms, neuroscience/nervous-system-organisation/cerebral-cortex]
tags: [neuroscience, sleep, rem-sleep, non-rem-sleep, electroencephalogram, two-process-model, orexin]
aliases: [fasi del sonno, sonno REM e non-REM, regolazione del sonno]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Gating and the Need for Sleep: Dissociable Effects of Adenosine A1 and A2A Receptors"
    author: "M. Lazarus, Y. Oishi, T. E. Bjorness, R. W. Greene"
    url: "https://doi.org/10.3389/fnins.2019.00740"
    license: "CC-BY-4.0"
    note: "Slow-wave activity as a marker of sleep need, two-process model, preoptic sleep neurons, adenosine and its receptors, caffeine."
  - title: "Brain neural patterns and the memory function of sleep"
    author: "G. Girardeau, V. Lopes-dos-Santos"
    url: "https://doi.org/10.1126/science.abi8370"
    license: "CC-BY-4.0"
    note: "Up and down states of the slow oscillation, thalamic spindles, hippocampal ripples, waking-like activity of REM sleep, synaptic homeostasis."
  - title: "Can the Brain's Thermostatic Mechanism Generate Sleep-Wake and NREM-REM Sleep Cycles? A Nested Doll Model of Sleep-Regulating Processes"
    author: "A. A. Putilov"
    url: "https://doi.org/10.3390/clockssleep6010008"
    license: "CC-BY-4.0"
    note: "Cycles of about 90 min, four to six in a night; exponential rise and fall of the homeostatic process; fitted time constants that differ from those assumed here."
  - title: "Non-rapid eye movement sleep"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Non-rapid_eye_movement_sleep"
    license: "CC-BY-SA-4.0"
    note: "Stages N1 to N3 since 2007, their signs, spindles and K-complexes, waking threshold, sleep inertia, parasomnias, dream reports on waking."
---
Sleep looks like absence, but the brain is far from switched off. Through the night it passes, in a regular order, through several states that differ from one another as clearly as sleep differs from waking. One of them resembles waking so closely, seen in the electrical activity of the brain, that it was called *paradoxical* sleep.

Two questions organise this page. What are these states? And what decides when we fall asleep and when we wake?

## How sleep is measured

A sleep recording combines three signals: the **electroencephalogram** (EEG), the voltages on the scalp produced by the currents of many cortical neurons at once; the movements of the eyes; and the tension of a muscle, usually at the chin. It is cut into pieces of $30\unit{s}$, and each piece is given a stage.

The size of an EEG wave tells above all how much the neurons act *together*. In alert waking they work on different things, their currents largely cancel, and the trace is small and fast. When they fall into step, the trace becomes large and slow.

## The stages

**Non-REM sleep** has three stages of increasing depth.

- **N1** is the drift into sleep. The alpha rhythm of relaxed waking fades, and the eyes roll slowly.
- **N2** shows **sleep spindles**, short bursts at about $11$ to $15\unit{Hz}$ that arise in the thalamus, and **K-complexes**, single large waves lasting about a second. In young adults it makes up about half of the night.
- **N3**, or **slow-wave sleep**, has large slow waves of about $0.5$ to $4.5\unit{Hz}$. Cortical cells alternate together between an active *up state* and a silent *down state*. It is hardest to wake someone from N3, and a person who is woken may be confused for some minutes. Sleepwalking usually starts here.

**REM sleep** is named after its rapid eye movements. The EEG is again small and fast, much as in waking, while most muscles are actively relaxed. Cells in the pons excite others in the medulla, which inhibit the motor neurons; the diaphragm and the muscles that move the eyes are largely spared. In *REM sleep behaviour disorder* this block fails, and people move and shout as they act out their dreams.

People woken from REM sleep usually report a dream. But dreams are not confined to it: thoughts and shorter dreams are often reported from non-REM sleep too.

![Left, a schematic night with five cycles, slow-wave sleep N3 concentrated in the first hours and REM periods growing longer towards morning. Right, model sleep need rising to 0.62 on a normal day and to 0.90 after a missed night, then falling between two wavy thresholds during 8 and 8.8 hours of sleep](../../../figures/neuroscience/higher-functions/sleep-stages.svg)

*Left: a schematic night, not a recording. Right: the two-process model worked out below, with assumed constants.*

## The shape of a night

Non-REM and REM sleep alternate in cycles of about $90\unit{min}$, four to six in a night. The figure is an average: cycles from $70$ to $150\unit{min}$ have been described. The mixture changes as the night goes on. N3 dominates the first cycles, and REM periods lengthen towards morning. Someone who sleeps only the first half of the night therefore keeps most of their N3 and loses most of their REM sleep.

Age changes the mixture as well. Across adult life, total sleep and the shares of N3 and REM sleep decrease on average, while the shares of N1 and N2 and the time awake after falling asleep increase.

## The two processes

The timing of sleep is well described by two influences.

**Process S**, the *homeostatic* one, is the need for sleep. It grows with time awake and falls during sleep. Its best visible sign is the strength of the slow waves, greatest after long waking and fading through the night. Being awake leaves a chemical trace: in cats kept awake for six hours, extracellular **adenosine** in the basal forebrain about doubled. Adenosine acts on receptors in the brain, and caffeine blocks two of them, A1 and A2A. In mice, the waking effect of caffeine requires A2A receptors.

**Process C** is the signal of the [circadian clock](circadian-rhythms.md). It does not depend on how long we have been awake. It makes sleep easy at some hours and hard at others.

The two can be separated. In animals whose suprachiasmatic nucleus has been destroyed, sleep loses its daily pattern, but sleep loss is still followed by deeper sleep. Conversely, someone who stays up all night often feels *less* tired late the next morning than at four o'clock. S has gone on rising, but C has turned.

## Worked example: the night after a missed night

Let $S$ run from $0$ to $1$. While awake it rises towards $1$; asleep it falls towards $0$:

$$
\text{awake: } 1 - S(t) = (1 - S_0)\,e^{-t/\tau_\text{r}}, \qquad \text{asleep: } S(t) = S_1\,e^{-t/\tau_\text{d}} .
$$

Take $\tau_\text{r} = 18\unit{h}$ and $\tau_\text{d} = 4\unit{h}$, round values assumed for this example. In a regular life of $16\unit{h}$ awake and $8\unit{h}$ asleep, the values at waking, $S_0$, and at bedtime, $S_1$, must repeat every day:

$$
S_1 = 1 - (1 - S_0)\,e^{-16/18}, \qquad S_0 = S_1\,e^{-8/4} .
$$

With $e^{-16/18} = 0.411$ and $e^{-2} = 0.135$ the solution is $S_1 = 0.62$ and $S_0 = 0.084$.

Now skip a night. After $40\unit{h}$ awake, $S = 1 - 0.916\,e^{-40/18} = 0.90$. To return to $0.084$ takes

$$
t = 4\ln\frac{0.90}{0.084} = 9.5\unit{h}.
$$

Eight hours were lost, yet only an hour and a half more is needed. If waking is also made easier by a daily wave of C, as in the figure, sleep ends after $8.8\unit{h}$. The debt is paid mainly in *depth*, since S starts higher and falls faster, and only partly in time.

**Check.** In an [experiment](https://doi.org/10.2147/NSS.S392038) with $17$ healthy young adults given $12\unit{h}$ in bed, sleep lasted $9.3\unit{h}$ on average after $12\unit{h}$ awake and $11.0\unit{h}$ after $36\unit{h}$ awake. That is longer, but by far less than the night that was missed. *Limiting case:* however long one stays awake, S cannot exceed $1$, and the model never asks for more than $4\ln(1/0.084) = 9.9\unit{h}$. Real sleep after very long waking can be longer, partly because REM sleep, which this S leaves out, is also recovered.

## The switch

Need and clock act on a set of competing cell groups.

- **Waking** is supported by neurons that send noradrenaline, serotonin, histamine and acetylcholine widely through the brain.
- **Sleep** is promoted by neurons of the preoptic area, in and near the hypothalamus, which release GABA and inhibit cells of the waking systems, such as those with histamine. Damage there causes lasting insomnia in animals.

Waking and sleep systems inhibit each other. Such an arrangement works like a light switch: it rests in one position or the other and passes quickly between them. **Orexin** neurons of the lateral hypothalamus excite the waking groups and steady the switch. In *narcolepsy type 1*, up to $95\%$ of these neurons are lost. People with it fall asleep repeatedly by day, and signs of REM sleep, such as sudden loss of muscle tone, intrude into waking.

## Misconceptions and limits

- **"The brain rests in sleep."** Many cells fire vigorously, above all in REM sleep, and hippocampal cells replay patterns from the day (see *Memory systems*).
- **"REM sleep is the deepest."** The threshold for waking is highest in N3.
- **"One centre makes us sleep."** Many regions take part, and removing one seldom abolishes sleep.
- **"Eight hours is the rule."** It is only the figure used in the example. Need differs between people and changes with age.
- The two-process model describes *when* and *how deeply*, not what sleep is for. Fitted time constants differ between studies and between people, and S is not the amount of any one substance.

## Place in the wiki

This page adds the second process announced in [Circadian rhythms](circadian-rhythms.md) and shows the [cerebral cortex](../nervous-system-organisation/cerebral-cortex.md) acting in unison. *Memory systems* explains what replay in sleep may do, *Neuromodulation* describes the waking systems, and *Epilepsy* shows synchrony of a harmful kind.
