---
id: neuroscience/circuits-and-plasticity/synaptic-plasticity
title: "Synaptic plasticity"
summary: "Activity-dependent changes in synaptic strength, such as NMDA receptor-dependent long-term potentiation and depression, and the Hebbian principle."
prerequisites: [neuroscience/neurons-and-synapses/neurotransmitters-and-receptors]
tags: [neuroscience, synaptic-plasticity, long-term-potentiation, long-term-depression, hebbian-learning, nmda-receptor, spike-timing-dependent-plasticity, synaptic-scaling]
aliases: [plasticità sinaptica, potenziamento a lungo termine, depressione a lungo termine]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "AMPA Receptor Trafficking for Postsynaptic Potentiation"
    author: "M. Park"
    url: "https://doi.org/10.3389/fncel.2018.00361"
    license: "CC-BY-4.0"
    note: "Discovery and phases of LTP, calcium and CaMKII, insertion of AMPA receptors, presynaptic LTP at mossy fibres, LTD by receptor removal."
  - title: "Synaptic Plasticity Shapes Brain Connectivity: Implications for Network Topology"
    author: "M. Stampanoni Bassi, E. Iezzi, L. Gilio, D. Centonze, F. Buttari"
    url: "https://doi.org/10.3390/ijms20246193"
    license: "CC-BY-4.0"
    note: "LTP as input-specific, cooperative and associative; high and low frequency of stimulation; synaptic scaling as negative feedback."
  - title: "Modulation of Spike-Timing Dependent Plasticity: Towards the Inclusion of a Third Factor in Computational Models"
    author: "A. Foncelle, A. Mendes, J. Jędrzejewska-Szmek, S. Valtcheva, H. Berry, K. T. Blackwell, L. Venance"
    url: "https://doi.org/10.3389/fncom.2018.00049"
    license: "CC-BY-4.0"
    note: "Order and window of spike timing, anti-Hebbian synapses, action of dopamine and acetylcholine on the outcome."
  - title: "The Emergence of NMDA Receptor Metabotropic Function: Insights from Imaging"
    author: "K. Dore, J. Aow, R. Malinow"
    url: "https://doi.org/10.3389/fnsyn.2016.00020"
    license: "CC-BY-4.0"
    note: "Conditions for calcium entry through NMDA receptors, the calcium hypothesis, and the dispute over LTD without ion flow."
  - title: "The Effects of NMDA Subunit Composition on Calcium Influx and Spike Timing-Dependent Plasticity in Striatal Medium Spiny Neurons"
    author: "R. C. Evans, T. Morera-Herreras, Y. Cui, K. Du, T. Sheehan, J. H. Kotaleski, L. Venance, K. T. Blackwell"
    url: "https://doi.org/10.1371/journal.pcbi.1002493"
    license: "CC-BY-4.0"
    note: "Constants of the magnesium block for receptors with GluN2A or GluN2B subunits (3.57 and 1/62 V)."
  - title: "Intrinsic Stability of Temporally Shifted Spike-Timing Dependent Plasticity"
    author: "B. Babadi, L. F. Abbott"
    url: "https://doi.org/10.1371/journal.pcbi.1000961"
    license: "CC-BY-4.0"
    note: "Why Hebbian rules tend to be unstable: strong synapses grow stronger and weak ones weaker."
---
Experience changes the brain, yet in an adult most neurons are already in place. What changes readily is how strongly they speak to each other. **Synaptic plasticity** is the change in the strength of a synapse caused by activity, the synapse's own or its neighbours'.

Some changes fade within seconds or minutes. Others last for hours, days or longer: a lasting increase is **long-term potentiation** (LTP) and a lasting decrease **long-term depression** (LTD). They are the leading candidates for the way a brain stores what it learns.

The guiding idea is due to Donald Hebb, in 1949: if one cell repeatedly takes part in firing another, the connection from the first to the second should grow stronger. The popular version, *cells that fire together wire together*, leaves out the direction. The first cell must *help cause* the firing of the second.

## What the experiments found

LTP was described in 1973 by Tim Bliss and Terje Lømo in the hippocampus of anaesthetised rabbits. A brief burst of high-frequency stimulation made the responses to later single stimuli larger, and they stayed larger. In living animals the effect can last days or weeks. Low-frequency stimulation tends to do the opposite and gives LTD.

Three properties make LTP a plausible memory mechanism.

- **Input specificity.** Only the synapses that were active change, not all those on the cell.
- **Cooperativity.** Many synapses must be active together.
- **Associativity.** A weak input, too weak to strengthen itself, is strengthened if a strong input to the same cell is active at the same time.

At many synapses a single molecule accounts for all three.

## The coincidence detector

The [NMDA receptor](../neurons-and-synapses/neurotransmitters-and-receptors.md) passes calcium only when two conditions hold at once.

1. **Glutamate is bound**, so the presynaptic cell has just been active. (Glycine or a similar co-agonist must be bound too.)
2. **The membrane is depolarised**, so the postsynaptic cell is strongly excited. At rest a magnesium ion is drawn into the pore and plugs it. Depolarisation relieves the block.

The fraction of pores that are *not* plugged is commonly described by a formula fitted to recordings,

$$
B(V) = \frac{1}{1 + \dfrac{[\text{Mg}^{2+}]}{3.57\unit{mmol/L}}\,e^{-V/V_0}}, \qquad V_0 = \tfrac{1}{62}\unit{V} = 16.1\unit{mV}.
$$

*Dimensions:* both the concentration ratio and the exponent are pure numbers. *Limits:* for large positive $V$, or without magnesium, $B \to 1$ and the receptor behaves like an ordinary channel. For very negative $V$, $B \to 0$.

**Numbers.** With $1\unit{mmol/L}$ of magnesium, $B = 0.04$ at $-70\unit{mV}$ and $0.51$ at $-20\unit{mV}$. The total current is proportional to $B$ times the distance from the reversal potential, near $0\unit{mV}$. At $-70\unit{mV}$ this is $0.044\times70 = 3.1$, and at $-20\unit{mV}$ it is $0.51\times20 = 10.2$, in the same arbitrary units. The driving force has become $3.5$ times smaller, yet the current is more than three times *larger*. At an AMPA receptor, without such a plug, the current would simply shrink.

Now the three properties follow. *Specificity:* glutamate is present only at the active synapses. *Cooperativity:* it takes many inputs to depolarise the dendrite. *Associativity:* depolarisation produced by a strong input removes the plug at the weak one.

![Left, an NMDA receptor with glutamate bound: at minus 70 millivolts a magnesium ion plugs the pore, at minus 20 millivolts the ion has left and calcium enters. Middle, computed fraction of pores not plugged against membrane voltage, rising from 0.04 at minus 70 through 0.51 at minus 20 to 0.78 at 0 millivolts. Right, change in strength after 60 pairings against the time from the presynaptic to the postsynaptic spike: an increase that decays from 100 per cent when the presynaptic spike comes first, a decrease that decays from 50 per cent when it comes second](../../../figures/neuroscience/circuits-and-plasticity/synaptic-plasticity.svg)

## From calcium to a stronger synapse

At the well-studied synapses on CA1 pyramidal cells of the hippocampus, the sequence is as follows.

1. Calcium enters the dendritic spine through NMDA receptors and binds *calmodulin*.
2. A large, brief rise activates the enzyme **CaMKII**, a kinase, which adds phosphate groups to other proteins.
3. More **AMPA receptors** reach the synapse. Some are inserted into the membrane from stores inside the spine. Others drift in along the surface and are trapped by scaffold proteins.
4. The same packet of glutamate now opens more AMPA receptors, and the response is larger.
5. The early phase, about an hour, needs no new proteins. The *late phase* depends on gene transcription and protein synthesis.

LTD runs the other way. In the classical account a more moderate rise in calcium leads to the *removal* of AMPA receptors by endocytosis. One messenger, calcium, thus gives opposite results according to its size. This account is not settled: in some experiments LTD appeared although no ions flowed through the NMDA receptors.

## Worked example: timing decides the sign

If causation matters, order should matter. In **spike-timing-dependent plasticity** (STDP) a presynaptic spike shortly *before* a postsynaptic one strengthens many synapses, and the reverse order weakens them. The window is short, within about $80\unit{ms}$ on either side.

Let $\Delta t$ be the time from the presynaptic to the postsynaptic spike. Suppose, as an illustration of a typical size, that $60$ pairings at very short intervals double the strength $w$, or halve it in the reverse order. If each pairing multiplies $w$ by the same factor, the factors are $2^{1/60} = 1.0116$ and $0.5^{1/60} = 0.9885$: about one per cent per pairing. Let the effect, measured on $\ln w$, fade as $e^{-|\Delta t|/\tau}$ with $\tau = 20\unit{ms}$ (assumed). Then after $60$ pairings

$$
\frac{w}{w_0} = 2^{\,e^{-\Delta t/\tau}} \ (\Delta t > 0), \qquad \frac{w}{w_0} = \left(\tfrac12\right)^{e^{-|\Delta t|/\tau}} \ (\Delta t < 0).
$$

- At $\Delta t = +10\unit{ms}$: $e^{-0.5} = 0.607$ and $2^{0.607} = 1.52$, a gain of $52\,\%$.
- At $\Delta t = -10\unit{ms}$: $0.5^{0.607} = 0.66$, a loss of $34\,\%$.
- At $\Delta t = \pm40\unit{ms}$: only $+10\,\%$ and $-9\,\%$.

**Check.** Apply $60$ pairings at $+10\unit{ms}$ and then $60$ at $-10\unit{ms}$: $1.52\times0.66 = 1.00$. With these symmetrical numbers, spikes in random order leave the synapse where it was on average, while a reliable order moves it.

## Why Hebb needs a brake

Write Hebb's rule as $\dd w/\dd t = \eta\,x\,y$, with input rate $x$, output rate $y$ and a learning rate $\eta$. If the output is $y = wx$, then

$$
\frac{\dd w}{\dd t} = \eta x^2 w \quad\Longrightarrow\quad w(t) = w(0)\,e^{\eta x^2 t}.
$$

The synapse grows without limit: a stronger synapse gives more output, which strengthens it further. This is positive feedback. Simple Hebbian rules in general have this tendency, and something must oppose it.

One answer is **synaptic scaling**. When a neuron's activity stays too high or too low for a long time, *all* its synapses are turned down or up. This is negative feedback, as in [homeostasis](../../physiology/homeostasis/homeostasis-and-feedback.md). If the change is by a common factor, memory survives. Take two synapses of strength $10$ each. Learning doubles the first, and the total rises from $20$ to $30$. Scaling both by $20/30$ gives $13.3$ and $6.7$. The total is back at $20$, and the ratio of $2$ to $1$ that learning created is kept.

## Common mistakes and limits

- **"LTP is memory."** LTP is a change at synapses. Learning has been shown to produce LTP in the hippocampus of animals, but a memory involves many cells and also changes in excitability and structure.
- **"All LTP needs NMDA receptors."** At mossy fibre synapses in the hippocampus it does not, and the change is mainly presynaptic: more transmitter is released.
- **"LTD is damage or forgetting."** It is a regulated process in its own right, which weakens selected synapses.
- **"There is one timing curve."** It varies with the cell type and the pattern of spikes, and at some synapses it is reversed. In the hippocampus dopamine and acetylcholine can change the sign of the result.
- Most of this evidence comes from rodents, often from slices of tissue. In people, plasticity is mostly inferred indirectly.

## Place in the wiki

[Synaptic transmission](../neurons-and-synapses/synaptic-transmission.md) covers the short-lived facilitation and depression of release. *Neural circuits* describes the networks that plasticity shapes, and *Neuromodulation* the signals that permit or prevent it. *Associative learning* and *Memory systems* build on this page.
