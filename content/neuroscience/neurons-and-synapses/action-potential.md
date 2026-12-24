---
id: neuroscience/neurons-and-synapses/action-potential
title: "Action potential"
summary: "The all-or-none electrical impulse of excitable cells, produced by voltage-gated sodium and potassium channels, with threshold and refractory periods."
prerequisites: [physiology/cell-physiology/resting-membrane-potential, biophysics/biophysics/ion-channels]
tags: [neuroscience, action-potential, threshold, refractory-period, voltage-gated-channels, sodium-channels, excitability]
aliases: [potenziale d'azione, impulso nervoso, periodo refrattario]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Action potential"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Action_potential"
    license: "CC-BY-SA-4.0"
    note: "Rest near -70 mV and threshold near -55 mV, phases, three states of the sodium channel, refractory periods, durations in nerve, skeletal and heart muscle, toxins, history."
  - title: "Contribution of Axon Initial Segment Structure and Channels to Brain Pathology"
    author: "J. J. Garrido"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC10137252/"
    license: "CC-BY-4.0"
    note: "Axon initial segment as the usual starting point, its length and dense sodium channels, SCN1A and Dravet syndrome, KCNQ2 and KCNQ3 in neonatal epilepsy."
  - title: "Distinctive Properties and Powerful Neuromodulation of Nav1.6 Sodium Channels Regulates Neuronal Excitability"
    author: "A. Zybura, A. Hudmon, T. R. Cummins"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8307729/"
    license: "CC-BY-4.0"
    note: "Resting, open and inactivated states of the sodium channel; the inactivation particle on the loop between domains III and IV."
  - title: "Trafficking mechanisms underlying Nav channel subcellular localization in neurons"
    author: "L. Solé, M. M. Tamkun"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC7039628/"
    license: "CC-BY-4.0"
    note: "30 to 50 times more Nav1.6 channels at the axon initial segment than in the cell body, and the lower threshold there."
---
A nerve cell can send a signal over a metre of axon without its fading. Ordinary voltage changes cannot do this: they leak away over a distance of millimetres at most. The **action potential**, or nerve impulse, solves the problem by being rebuilt at every point along the way. It is a brief reversal of the membrane voltage, from about $-70\unit{mV}$ to a positive value and back, lasting about a millisecond in a neuron.

The picture to keep in mind is a fuse, or a row of falling dominoes. A small push does nothing lasting. A push beyond a certain point sets off a process that finishes by itself, always in the same way, and then needs a moment to be set up again. These are the three features to explain: **threshold**, **all-or-none** size and the **refractory period**.

## The sequence

The cell starts at its [resting potential](../../physiology/cell-physiology/resting-membrane-potential.md), where potassium channels dominate. The membrane also holds voltage-gated [ion channels](../../biophysics/biophysics/ion-channels.md) for sodium and potassium, nearly all shut.

1. **Stimulus.** Synaptic currents, or an electrode, make the voltage less negative (*depolarisation*).
2. **Rising phase.** Sodium channels open. Sodium enters and depolarises the membrane, which opens more sodium channels. This is positive feedback, and near $-55\unit{mV}$ in many neurons it becomes unstoppable.
3. **Peak.** The voltage approaches the sodium equilibrium potential but does not reach it. Sodium channels begin to shut by a second mechanism, **inactivation**.
4. **Falling phase.** Voltage-gated potassium channels, which respond more slowly, are now open. Potassium leaves, and the inside becomes negative again.
5. **Undershoot.** Potassium channels take time to close. For a while the membrane is more permeable to potassium than at rest, so it can lie closer to $E_\text{K}$ than usual (*after-hyperpolarisation*).

The key is the sodium channel, which has three kinds of state: **resting** (shut, able to open), **open**, and **inactivated** (blocked by a small part of the protein, which swings into the inner mouth of the pore like a plug on a string). An inactivated channel cannot reopen until the membrane has returned to a negative voltage for some time.

### The peak from the Goldman equation

Let $\alpha = P_\text{Na}/P_\text{K}$. At rest $\alpha \approx 0.05$. Suppose that at the peak it rises to $20$ (an illustrative value). With sodium $145\unit{mmol/L}$ outside and $12$ inside, potassium $4$ and $140$,

$$
V = (26.7\unit{mV})\ln\frac{4 + 20\times145}{140 + 20\times12} = +54\unit{mV}.
$$

The voltage swings by about $120\unit{mV}$, although no concentration has changed noticeably. Only the permeabilities have. *Limit:* however large $\alpha$ becomes, $V$ cannot pass $E_\text{Na} = +67\unit{mV}$. The height is set by the ion gradients and by how far the cell's own channels open, not by the stimulus; that is why the impulse is all-or-none.

## Why there is a threshold

Take a small patch of membrane with two conductances. One is constant, with conductance $g$ and a reversal potential of $-70\unit{mV}$, and stands for everything open at rest. The other is sodium, with maximum conductance $10g$ and an open fraction given by the two-state formula of *Ion channels*, $p(V) = 1/(1 + e^{-(V-V_{1/2})/k})$ with $V_{1/2} = -28\unit{mV}$ and $k = 6\unit{mV}$. For the first fraction of a millisecond potassium channels and inactivation can be ignored. These numbers are chosen for illustration. The outward current is

$$
\frac{I(V)}{g} = (V + 70\unit{mV}) + 10\,p(V)\,(V - 67\unit{mV}) .
$$

The charge on the membrane changes as $C\,\dd V/\dd t = -I$, so a *positive* $I$ lowers $V$ and a *negative* one raises it.

| $V$ (mV) | leak term | sodium term | $I/g$ (mV) | voltage then |
|---|---|---|---|---|
| $-60$ | $+10$ | $-6.1$ | $+3.9$ | falls back |
| $-55$ | $+15$ | $-13.4$ | $+1.6$ | falls back |
| $-50$ | $+20$ | $-29.2$ | $-9.2$ | runs upwards |

The current is zero at three voltages: $-68.4$, $-53.8$ and $+54.5\unit{mV}$. The first and last are stable: after a small displacement the voltage returns. The middle one is unstable, and it is the threshold. A push that ends below $-53.8\unit{mV}$ dies away; one that ends above it is carried to the upper state. **The threshold is therefore not the voltage at which channels open.** Some are open below it. It is the voltage at which the inward sodium current overtakes the outward current. *Check:* with no sodium channels the only zero is $-70\unit{mV}$, and no threshold exists.

In a real membrane the upper state does not last, because inactivation and potassium channels remove it. The threshold also shifts with circumstances. After a slow or long depolarisation many sodium channels are already inactivated, and a larger push is needed.

![Left, voltage computed from the Hodgkin-Huxley equations for a squid axon: a pulse of 0.9 times threshold gives a small bump that dies away, pulses of 1.5 and 3 times threshold give impulses of the same height, the stronger one earlier; below, the sodium conductance rises fast and falls by itself while the potassium conductance rises later and falls slowly. Right, computed strength needed to evoke a second impulse against the interval between pulses: none works below about 5.5 milliseconds, then the required strength falls from many times normal to normal at about 16 milliseconds](../../../figures/neuroscience/neurons-and-synapses/action-potential.svg)

## Refractory periods

Just after an impulse most sodium channels are inactivated. No stimulus, however strong, can start another: this is the **absolute refractory period**. Next comes the **relative refractory period**, in which enough channels have recovered for a second impulse, but some are still inactivated and the extra potassium conductance opposes the push. A stronger stimulus than normal is needed.

The right-hand graph shows both, computed for the squid axon at $6.3\unit{^\circ C}$. In warm-blooded animals the channels work much faster. Two consequences follow.

- **A maximum rate.** With an absolute refractory period of about $1\unit{ms}$, a neuron cannot fire more than about $1000$ impulses per second, and most fire far more slowly.
- **One-way travel.** The stretch of axon just passed cannot be excited again at once, so an impulse started at one end does not turn back.

Because every impulse has the same height, a stronger stimulus is reported mainly by *more frequent* impulses.

## Worked example: how many ions does it cost?

The membrane has a capacitance of $0.01\unit{F/m^2}$. A swing of $110\unit{mV}$ needs a charge per unit area

$$
q = C\,\Delta V = (0.01)(0.110) = 1.1\times10^{-3}\unit{C/m^2},
$$

which is $q/F = 1.14\times10^{-8}\unit{mol/m^2}$, or about $6900$ sodium ions per square micrometre.

In an axon of diameter $d$, a length $L$ has surface $\pi dL$ and volume $\pi d^2L/4$, so the concentration inside rises by

$$
\Delta[\text{Na}] = \frac{q}{F}\cdot\frac{\pi dL}{\pi d^2L/4} = \frac{4C\,\Delta V}{Fd} .
$$

For $d = 1\unit{\mu m}$ this is $0.046\unit{mol/m^3} = 0.046\unit{mmol/L}$, or $0.4\,\%$ of the $12\unit{mmol/L}$ already present. One impulse changes nothing that matters. In a squid giant axon of $500\unit{\mu m}$ the change is $500$ times smaller. *Limit:* the effect grows as $1/d$, so the thinnest axons need their pumps most.

This is a minimum. While sodium enters, potassium is already leaving, so more sodium must enter than the bare capacitance requires. The pump later uses one ATP for every three sodium ions: at least $2300$ per square micrometre for each impulse.

## Where impulses start, and how they differ

In most neurons the impulse begins in the **axon initial segment**, the first $20$ to $60\unit{\mu m}$ of the axon. Its main type of sodium channel ($\text{Na}_\text{v}1.6$) has been estimated to be 30 to 50 times more abundant there than in the cell body, which lowers the threshold there.

The shape depends on the channels a cell possesses. A neuron's impulse lasts about $1\unit{ms}$, that of a skeletal muscle fibre some $2$ to $4\unit{ms}$, and that of a ventricular heart cell a few hundred milliseconds, because calcium channels hold up a plateau.

Channel faults and blockers show which part does what. **Tetrodotoxin**, from puffer fish, blocks many sodium channels and abolishes the impulse. Many people with **Dravet syndrome**, a severe epilepsy of infancy, carry a fault in the sodium channel gene *SCN1A*, and faults in the potassium channel genes *KCNQ2* and *KCNQ3* cause epilepsies of the newborn.

## Common mistakes and limits

- **"The sodium pump repolarises the cell."** Potassium leaving through channels does. The pump repairs the concentrations later, and slowly.
- **"Sodium rushes in until concentrations are equal."** It enters until the voltage opposes it. The concentrations hardly move.
- **"A stronger stimulus gives a bigger impulse."** It gives an earlier one, or more of them.
- **"All-or-none applies to all signals."** Synaptic potentials are graded, and add up.
- **The model above is a patch.** It ignores current that spreads along the axon, which in a real cell raises the charge needed.
- The figure uses equations fitted to squid; other cells have more kinds of channel and other timing.

## Place in the wiki

This page builds on [Resting membrane potential](../../physiology/cell-physiology/resting-membrane-potential.md) and [Ion channels](../../biophysics/biophysics/ion-channels.md). The *Hodgkin–Huxley model* gives the full equations used for the figure. *Axonal conduction and myelination* explains how fast the impulse travels, *Synaptic transmission* what it does at the terminal, and *Synaptic integration* how inputs combine to reach threshold.
