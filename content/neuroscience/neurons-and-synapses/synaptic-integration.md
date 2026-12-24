---
id: neuroscience/neurons-and-synapses/synaptic-integration
title: "Synaptic integration"
summary: "How excitatory and inhibitory postsynaptic potentials sum in space and time to decide whether a neuron fires."
prerequisites: [neuroscience/neurons-and-synapses/synaptic-transmission]
tags: [neuroscience, synaptic-integration, temporal-summation, spatial-summation, shunting-inhibition, length-constant, dendrites]
aliases: [integrazione sinaptica, sommazione spaziale e temporale, sommazione sinaptica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Bilinearity in Spatiotemporal Integration of Synaptic Inputs"
    author: "S. Li, N. Liu, X.-H. Zhang, D. Zhou, D. Cai"
    url: "https://doi.org/10.1371/journal.pcbi.1004014"
    license: "CC-BY-4.0"
    note: "Cable theory, neuron model and rat hippocampal recordings: EPSP and IPSP together differ from their linear sum by a term close to their product, dependent on place and time."
  - title: "Dendritic Spikes in Sensory Perception"
    author: "S. Manita, H. Miyakawa, K. Kitamura, M. Murayama"
    url: "https://doi.org/10.3389/fncel.2017.00029"
    license: "CC-BY-4.0"
    note: "Sodium, calcium and NMDA spikes in dendrites, which make them more than passive cables."
  - title: "Chemical synapse"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Chemical_synapse"
    license: "CC-BY-SA-4.0"
    note: "Size range of single postsynaptic potentials, thousands of synapses on a typical neuron, Eccles and the study of integration."
---
A typical neuron receives thousands of synapses. Each active one nudges the membrane voltage by a small amount, often less than a millivolt, while the threshold for an [action potential](action-potential.md) lies some $15\unit{mV}$ above rest. No single input decides. The neuron adds them up, and the sum, at the place where impulses start, settles whether it fires. This adding is **synaptic integration**.

Picture a leaking bucket filled by many taps. Water poured in at the same moment adds up. Water poured in too slowly leaks away before the next cupful arrives. Inhibition can take water out, or simply widen the leak. All three effects follow from one circuit.

- **Spatial summation:** inputs from *different synapses*, active together, add.
- **Temporal summation:** inputs that follow each other *before the first has decayed* add.

## The circuit

Treat the cell as one compartment at a single voltage $V$. It has a capacitance $C$ and three conductances in parallel: a constant leak $g_\text{L}$ with reversal potential $E_\text{L}$, the resting voltage; an excitatory conductance $g_\text{e}$ with reversal potential $E_\text{e}$; and an inhibitory one $g_\text{i}$ with $E_\text{i}$. Each passes a current $g(V - E)$. The currents discharge the capacitance:

$$
C\frac{\dd V}{\dd t} = -g_\text{L}(V - E_\text{L}) - g_\text{e}(V - E_\text{e}) - g_\text{i}(V - E_\text{i}).
$$

If the conductances stay constant, the voltage settles where the right side is zero. Collecting the terms in $V$ gives

$$
V_\infty = \frac{g_\text{L}E_\text{L} + g_\text{e}E_\text{e} + g_\text{i}E_\text{i}}{g_\text{L} + g_\text{e} + g_\text{i}} .
$$

The voltage is an *average of the reversal potentials, weighted by conductance*. Synapses do not add voltages; they compete for this average.

**Limits.** With no input, $V_\infty = E_\text{L}$. With $g_\text{e}$ far larger than the rest, $V_\infty \to E_\text{e}$: however many excitatory synapses open, the voltage cannot pass their reversal potential.

## Worked example 1: adding and shunting

Take $g_\text{L} = 10\unit{nS}$, $E_\text{L} = -70\unit{mV}$, $E_\text{e} = 0$ and a threshold of $-55\unit{mV}$. The numbers are illustrative. Measured from rest, the depolarisation $\Delta V = V_\infty - E_\text{L}$ for excitation alone is

$$
\Delta V = \frac{g_\text{e}\,(E_\text{e} - E_\text{L})}{g_\text{L} + g_\text{e}} = \frac{g_\text{e}\,(70\unit{mV})}{10\unit{nS} + g_\text{e}} .
$$

- One group of synapses with $g_\text{e} = 2\unit{nS}$: $\Delta V = 140/12 = 11.7\unit{mV}$. Below threshold.
- Two such groups, $4\unit{nS}$: $\Delta V = 280/14 = 20.0\unit{mV}$. Above threshold, but less than $2\times11.7 = 23.3$. The sum is **sublinear**, because depolarisation reduces the driving force and open channels add to the leak.

Now add inhibition whose reversal potential equals rest, $E_\text{i} = E_\text{L}$, with $g_\text{i} = 10\unit{nS}$. On its own it changes the voltage by exactly zero. With the two excitatory groups,

$$
\Delta V = \frac{4\times70}{10 + 4 + 10}\unit{mV} = 11.7\unit{mV},
$$

and the cell no longer reaches threshold. This is **shunting inhibition**: it is silent alone, yet divides the effect of excitation. If instead $E_\text{i} = -76\unit{mV}$, the result falls further, to $9.2\unit{mV}$, since a small hyperpolarising pull is added to the shunt.

**What does threshold cost?** Setting $\Delta V = 15\unit{mV}$ gives $g_\text{e} = \tfrac{15}{55}(g_\text{L} + g_\text{i})$: $2.7\unit{nS}$ without inhibition and $5.5\unit{nS}$ with $10\unit{nS}$ of shunt. Doubling the total leak doubles the excitation needed.

The prediction that excitation and inhibition together give less than the sum of their separate effects has been tested. In a detailed computer model of a hippocampal neuron the combined response to simultaneous inputs was always smaller than the linear sum, by an amount close to a constant times the *product* of the two responses. The constant depends on where and when the inputs arrive. Recordings from rat neurons confirmed the rule.

![Left, computed depolarisation against time for equal inputs of 4 millivolts: five inputs 20 milliseconds apart level off near 6 millivolts, while nine inputs 5 milliseconds apart climb in steps and first pass the 15 millivolt threshold at the eighth, then the voltage decays. Right, computed steady depolarisation against excitatory conductance: a straight dashed line for simple addition, a curve below it without inhibition that crosses threshold at 2.7 nanosiemens, and a lower curve with 10 nanosiemens of shunting inhibition that crosses at 5.5](../../../figures/neuroscience/neurons-and-synapses/synaptic-integration.svg)

## Summation in time

When a brief synaptic current ends, only the leak remains, and $\Delta V$ obeys $C\,\dd\Delta V/\dd t = -g_\text{L}\Delta V$. Its solution is

$$
\Delta V(t) = \Delta V(0)\,e^{-t/\tau}, \qquad \tau = \frac{C}{g_\text{L}} .
$$

The **membrane time constant** $\tau$ is the cell's memory. *Units:* $\text{F}/\text{S} = (\text{C}/\text{V})/(\text{A}/\text{V}) = \text{C}/\text{A} = \text{s}$. With $C = 200\unit{pF}$ and $g_\text{L} = 10\unit{nS}$, $\tau = 20\unit{ms}$.

Let identical small inputs, each adding $a$, arrive at intervals $T$, and neglect the sublinearity. Just after the $n$th input the first has shrunk by $r^{n-1}$, with $r = e^{-T/\tau}$, the second by $r^{n-2}$, and so on. The geometric series gives

$$
\Delta V_n = a\,(1 + r + \dots + r^{n-1}) = a\,\frac{1 - r^n}{1 - r} \;\longrightarrow\; \frac{a}{1 - e^{-T/\tau}} .
$$

### Worked example 2

Let $a = 4\unit{mV}$ (a volley from several synapses at once) and $\tau = 20\unit{ms}$.

- $T = 20\unit{ms}$: the peaks approach $4/(1 - e^{-1}) = 6.3\unit{mV}$. The cell never fires, however long the train.
- $T = 5\unit{ms}$: the limit is $18.1\unit{mV}$. The seventh peak reaches $14.9\unit{mV}$ and the eighth $15.6\unit{mV}$, so the eighth input fires the cell.

The longest interval that can ever reach $15\unit{mV}$ solves $4/(1 - e^{-T/\tau}) = 15$:

$$
T = -\tau\ln\!\left(1 - \tfrac{4}{15}\right) = 6.2\unit{ms},
$$

about $160$ inputs per second from one source. Four sources firing together would do it at once, since $4\times4 = 16\unit{mV}$. **Limits:** for $T \gg \tau$ the peak is just $a$, with no summation. For $T \ll \tau$ it approaches $a\tau/T$, proportional to the input rate.

A cell with a short $\tau$ needs its inputs to coincide; one with a long $\tau$ collects them over time.

## Where the synapse sits

Dendrites are thin and leaky, so a distant input arrives weakened. Consider a long cylinder of diameter $d$, with a membrane resistance $R_\text{m}$ (for unit area, in $\Omega\,\text{m}^2$) and an internal resistivity $R_\text{i}$ (in $\Omega\,\text{m}$).

The current along the inside is $I = -\dfrac{\pi d^2}{4R_\text{i}}\dfrac{\dd \Delta V}{\dd x}$, by Ohm's law. In the steady state it falls only because current leaks through the wall, whose area per unit length is $\pi d$: $\dfrac{\dd I}{\dd x} = -\dfrac{\pi d}{R_\text{m}}\Delta V$. Substituting the first into the second,

$$
\lambda^2\frac{\dd^2\Delta V}{\dd x^2} = \Delta V, \qquad \lambda = \sqrt{\frac{d\,R_\text{m}}{4R_\text{i}}} .
$$

In a very long cable the solution that does not grow without limit is $\Delta V(x) = \Delta V(0)\,e^{-x/\lambda}$. The **length constant** $\lambda$ is the distance over which a steady voltage falls to $37\,\%$. *Units:* $\sqrt{\text{m}\cdot\Omega\,\text{m}^2/(\Omega\,\text{m})} = \text{m}$.

With $d = 2\unit{\mu m}$, $R_\text{m} = 2\unit{\Omega\,m^2}$ and $R_\text{i} = 1.5\unit{\Omega\,m}$ (illustrative values; $R_\text{m}$ with $0.01\unit{F/m^2}$ gives the same $\tau = 20\unit{ms}$), $\lambda = 0.82\unit{mm}$. A steady depolarisation $0.3\unit{mm}$ away arrives at $e^{-0.37} = 69\,\%$ of its size. Brief EPSPs lose more, because part of their charge goes into the membrane capacitance on the way. The square root means that a dendrite four times thicker carries signals only twice as far.

Position matters for inhibition too. In a passive tree, a shunt between an excitatory synapse and the cell body intercepts its current, while a shunt on another branch affects it much less. Where dendrites generate local spikes the rule can change: models suggest that inhibition placed beyond the excitable spot, farther from the cell body, can then be the more effective. Synapses on or near the cell body act on everything that arrives.

## Common mistakes and limits

- **"The neuron counts votes."** Votes are weighted by size, distance and timing, and they interact.
- **"Inhibition always hyperpolarises."** A shunt may produce no voltage change at all.
- **"EPSPs are all-or-none."** They are graded; only the impulse is all-or-none.
- **"The sum is taken in the dendrites."** The decisive voltage is the one at the axon initial segment, where threshold is normally lowest.
- **Dendrites are not passive cables.** Many have voltage-gated sodium and calcium channels and NMDA receptors, and clustered inputs can set off local dendritic spikes. Summation then exceeds the linear sum. The equations here are the passive baseline from which such effects are measured.
- One compartment is a strong simplification, and the resting conductance itself changes when the network is active.

## Place in the wiki

[Synaptic transmission](synaptic-transmission.md) explains where each conductance comes from, and *Neurotransmitters and their receptors* its reversal potential. [Action potential](action-potential.md) explains why there is a threshold. The formula for $V_\infty$ has the same form as the one that sets the [resting potential](../../physiology/cell-physiology/resting-membrane-potential.md). *Neural circuits* connects many integrating cells together.
