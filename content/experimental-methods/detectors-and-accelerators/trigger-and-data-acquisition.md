---
id: experimental-methods/detectors-and-accelerators/trigger-and-data-acquisition
title: Trigger and data acquisition
summary: "Systems that select interesting events in real time and record detector data."
prerequisites: []
tags: [detectors, trigger, data-acquisition, dead-time, coincidence, particle-physics]
aliases: [trigger e acquisizione dati, sistema di acquisizione dati]
references:
  - title: "Trigger and data acquisition"
    author: "N. Ellis"
    url: "https://arxiv.org/abs/1010.2942"
    license: "CC-BY-3.0"
    note: "Checked: scintillator coincidence against noise, latency, multi-level triggers, rejected events lost for ever, LHC 25 ns and 40 MHz, pipelined readout, derandomizing buffers."
  - title: "Dead time"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dead_time"
    license: "CC-BY-SA-4.0"
    note: "Checked in words, not formulas: non-extending and extending dead time, saturation at the inverse of the dead time, paralysis at high rate, trigger and readout as causes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A photographer at a race cannot film everything at full resolution all day, so the camera is set to fire when a runner crosses a light beam. A particle detector faces the same problem in extreme form. Something happens in it all the time, almost all of it uninteresting, and every recording costs time and storage. The **trigger** is the light beam: a fast decision, taken while the event is still in the electronics, on whether to keep it. The **data acquisition** system (DAQ) is the camera: it digitizes the signals, collects the pieces belonging to one event, and writes them out.

Two facts dominate the design. While the system is busy it may be blind. And an event the trigger rejects is lost for ever: no later analysis can recover it. So we need to know exactly how much is lost, and why.

## The vocabulary of a trigger

- The **trigger rate** is the number of accepted events per second, in hertz.
- The **efficiency** $\varepsilon$ is the probability that an interesting event is accepted. In the language of *hypothesis testing* it is the power of the test.
- The **rejection factor** is the number of background events offered for each one accepted.
- The **latency** is the time between the event and the decision. The data must be held somewhere for that long.
- The **dead time** $\tau$ is the time after an accepted event during which no other can be taken.

A trigger condition is usually a threshold on a quantity that can be formed quickly: a pulse height, an energy sum in a calorimeter, or signals in several detectors at once.

## Coincidences

The simplest clever trigger demands that two detectors fire together. A cosmic-ray muon crossing two stacked scintillators gives a pulse in both, while noise fires them independently.

Unrelated pulses can still overlap by accident. Suppose the detectors fire at random with rates $r_1$ and $r_2$, and each pulse is shaped to a width $w$. A pulse from the first, starting at time $t$, overlaps a pulse from the second if that one starts between $t-w$ and $t+w$, a window of length $2w$. The expected number of second pulses in it is $2wr_2$. If this is much smaller than 1 it is also the probability of an overlap, and the **accidental rate** is

$$
r_\text{acc} = 2w\,r_1r_2 .
$$

With $r_1=r_2=1000\unit{Hz}$ and $w=50\unit{ns}$ this is $0.1\unit{Hz}$. A coincidence turns a noise of a thousand per second into one per ten seconds. A third detector in the coincidence reduces it further.

## Dead time

Let events arrive at random with true rate $n$, and let the system record them at rate $m$. Two idealized behaviours bracket most real ones.

**Non-extending dead time.** After each *recorded* event the system is blind for a fixed time $\tau$, and events arriving meanwhile have no effect. In one second it is blind for a time $m\tau$, so a fraction $m\tau$ of the $n$ events is lost:

$$
n-m = n\,m\tau\quad\Longrightarrow\quad m = \frac{n}{1+n\tau},\qquad n = \frac{m}{1-m\tau} .
$$

The second form corrects a measured rate.

**Extending dead time.** Every event, recorded or not, starts a new blind period $\tau$. An event is recorded only if no other occurred in the time $\tau$ before it. For random ([Poisson](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md)) arrivals the probability of none is $e^{-n\tau}$, so

$$
m = n\,e^{-n\tau} .
$$

At $n\tau\ll1$ both give $m\approx n(1-n\tau)$. At high rate they differ completely. The first saturates at $1/\tau$; the second reaches a maximum at $n=1/\tau$ and then *falls*, until the system is paralysed. A low reading may then mean a very high rate.

## Buffers

Dead time wastes events because arrivals are irregular: two come close together, then there is a long pause. A buffer smooths this out. The front-end stores up to $K$ events and the slow readout works through them.

How many events are lost? Take random arrivals at rate $n$, and a readout that completes events at an average rate $1/\tau$, with random (exponentially distributed) processing times. Let $P_k$ be the probability of finding $k$ events in the system, including the one being read out. In the steady state, transitions from $k$ to $k+1$, at rate $nP_k$, are as frequent as the reverse, at rate $P_{k+1}/\tau$. With $\rho = n\tau$, called the **load**,

$$
P_{k+1} = \rho P_k\quad\Longrightarrow\quad P_k = \rho^kP_0 .
$$

The probabilities for $k=0,\dots,K$ add up to 1. For $\rho\ne1$ the geometric sum gives $P_0 = (1-\rho)/(1-\rho^{K+1})$. An event is lost if it arrives when the system is full, so the lost fraction is

$$
P_K = \frac{(1-\rho)\,\rho^K}{1-\rho^{K+1}} .
$$

With a single place, $K=1$, this is $\rho/(1+\rho)$, the same as the non-extending dead time. At $\rho=0.5$ the loss is $33\%$ for $K=1$, $3.2\%$ for $K=4$ and $0.2\%$ for $K=8$. A few buffers remove nearly all the dead time without making the readout faster. But if $\rho>1$ no buffer, however large, brings the loss below $1-1/\rho$: then the average rate itself exceeds what the readout can digest.

## Several levels

A complicated decision takes long, and a quick one is crude. Large experiments therefore decide in stages.

At the Large Hadron Collider, bunches of protons cross every $25\unit{ns}$, a rate of up to $40\unit{MHz}$. The figure uses round numbers typical of the two general-purpose experiments, ATLAS and CMS, before their upgrade for higher luminosity.

1. **Pipeline.** All signals are stored for a few microseconds in memories on or near the detector. With a latency of $2.5\unit{\mu s}$ the pipeline holds $2.5\unit{\mu s}/25\unit{ns} = 100$ crossings. It works without a pause, so waiting for the decision causes no dead time.
2. **Level 1.** Custom electronics looks at coarse data from calorimeters and muon chambers for signs of energetic particles, and accepts about $100\unit{kHz}$.
3. **High-level trigger.** For accepted crossings the full data are read out. A computer farm collects the fragments (**event building**), reconstructs the event with programs close to those of the final analysis, and keeps about $1\unit{kHz}$.

![Left: a two-level system with round numbers for a large collider experiment. At each stage the event rate and, for one megabyte per event, the data rate it implies. Right: the fraction of events lost against the load, the mean arrival rate times the mean readout time, for a system holding at most 1, 2, 4 or 8 events. The circles mark the values quoted in the text](../../../figures/experimental-methods/detectors-and-accelerators/trigger-levels-and-buffer-loss.svg)

## Worked example: the data budget

Take $1\unit{MB}$ per event, a round figure. Recording every crossing would produce

$$
4\times10^7\unit{s^{-1}}\times10^6\unit{B} = 4\times10^{13}\unit{B/s} = 40\unit{TB/s} .
$$

After level 1 the flow is $100\unit{GB/s}$, and after the high-level trigger $1\unit{GB/s}$, which can be stored. The rejection factors are $400$ and $100$, together $4\times10^4$.

**Computing power.** If the high-level trigger spends on average $0.3\unit{s}$ of processor time per event, the number of events being processed at once is $10^5\unit{s^{-1}}\times0.3\unit{s} = 3\times10^4$. That many processor cores are needed.

**Is the signal safe?** With a [cross section](../../particle-physics/overview/cross-sections.md) of $50\unit{pb} = 5\times10^{-35}\unit{cm^2}$ and an instantaneous luminosity of $10^{34}\unit{cm^{-2}\,s^{-1}}$, a process occurs $0.5$ times per second. That is one in $8\times10^7$ crossings. The available $1\unit{kHz}$ is ample for such a signal, provided the trigger can recognize it.

## Worked example: correcting a counter

A counter with non-extending dead time $\tau = 100\unit{\mu s}$ records $m = 2000\unit{s^{-1}}$. The blind fraction is $m\tau = 0.20$, and the true rate is $n = 2000/0.80 = 2500\unit{s^{-1}}$. Using $n\approx m(1+m\tau)=2400\unit{s^{-1}}$ would be $4\%$ too low.

## Measuring what was thrown away

A measured cross section is $\sigma = (N-B)/(\varepsilon L)$, where $N$ is the number of selected events, $B$ the background, $L$ the integrated luminosity and $\varepsilon$ the total efficiency, including that of the trigger and the fraction of time the system was live. An error in the trigger efficiency goes straight into the result.

A threshold on a quantity measured with finite resolution does not cut sharply. The efficiency against the true energy is a smooth **turn-on curve**, reaching $50\%$ near the threshold and a **plateau** above it. Analyses normally use only events well on the plateau.

The efficiency is measured with events recorded for another reason: by an independent trigger, or by a looser one. Loose triggers fire too often, so they are **prescaled**, which means that only one in $f$ of their accepts is recorded. Each such event then counts $f$ times.

## Checks

- **Dimensions.** $2wr_1r_2$ is $\mathrm{s\cdot s^{-1}\cdot s^{-1}} = \mathrm{s^{-1}}$. The products $n\tau$, $m\tau$ and $\rho$ are pure numbers.
- **No dead time.** For $\tau\to0$ both models give $m=n$.
- **High rate.** For non-extending dead time and $n\to\infty$, $m\to1/\tau$: a new event is recorded as soon as the last has been read.
- **Full load.** As $\rho\to1$ the lost fraction tends to $1/(K+1)$, because all $K+1$ occupation numbers become equally likely.

## Common mistakes and limits

- **Comparing the average rate with $1/\tau$ and feeling safe.** At $n\tau=0.5$ an unbuffered system loses a third of the events.
- **Applying the random-arrival formulas to a bunched beam.** The derivations assume a constant rate. At a pulsed machine the rate within the pulse counts, not the average.
- **Assuming that a trigger only reduces the sample.** It also distorts it. A threshold on energy favours events that fluctuated upwards.
- **Triggering only on what is expected.** A new phenomenon that satisfies no trigger condition leaves no trace. Experiments keep a small sample of randomly chosen crossings as a safeguard.
- **Forgetting that thresholds drift.** If a detector's gain changes, so does the trigger rate, before anyone looks at the data.

## Connections

The pulses that feed a trigger come from *gaseous*, *scintillation* and *semiconductor detectors*, and the energy sums from *calorimeters*. Choosing a threshold is a problem of *hypothesis testing*: false alarms against efficiency. The digitizing step, with its sampling rate and number of bits, is described in *signals and signal processing*.
