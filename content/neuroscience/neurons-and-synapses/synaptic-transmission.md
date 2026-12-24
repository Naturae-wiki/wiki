---
id: neuroscience/neurons-and-synapses/synaptic-transmission
title: "Synaptic transmission"
summary: "Communication at chemical synapses: calcium-triggered vesicle release, neurotransmitter binding to postsynaptic receptors and signal termination."
prerequisites: [neuroscience/neurons-and-synapses/action-potential]
tags: [neuroscience, synapse, neurotransmitter-release, synaptic-vesicles, calcium, quantal-release, postsynaptic-potential]
aliases: [trasmissione sinaptica, sinapsi chimica, neurotrasmissione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Chemical synapse"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Chemical_synapse"
    license: "CC-BY-SA-4.0"
    note: "Cleft widths, order of events, uncertain release at small central synapses, strength as n, p and q, removal of transmitter, electrical synapses, history."
  - title: "Stable and Flexible Synaptic Transmission Controlled by the Active Zone Protein Interactions"
    author: "S. Mochida"
    url: "https://doi.org/10.3390/ijms222111775"
    license: "CC-BY-4.0"
    note: "Active zone, SNARE proteins and synaptotagmin, delay below 1 ms, vesicle fusion caught at 5 to 14 ms by rapid freezing, short-term facilitation and depression."
---
An [action potential](action-potential.md) cannot usually jump from one neuron to the next, because a gap separates the two membranes. At a **chemical synapse** the impulse is turned into a chemical message and back again. The electrical signal releases a small packet of molecules, the molecules cross the gap, and receptors on the other side turn their arrival into a new electrical signal.

Two translations seem wasteful. What they buy is control. The second signal can be larger or smaller than the first, it can excite or inhibit, and its size can change with use.

## The parts

- The **presynaptic terminal**, a swelling of the axon, holds **synaptic vesicles** filled with **neurotransmitter**. Release happens at the **active zone**, a patch of membrane where vesicles wait beside voltage-gated calcium channels.
- The **synaptic cleft** is about $20$ to $40\unit{nm}$ wide.
- The **postsynaptic membrane** carries **receptors** opposite the active zone.

At an **electrical synapse** channels called *gap junctions* join the two cells directly, across a gap of only about $3.5\unit{nm}$. The signal passes with almost no delay, but it generally cannot change sign.

## The sequence

The numbers match the figure.

1. **The impulse arrives** and depolarises the terminal.
2. **Calcium enters.** Voltage-gated calcium channels open. Free calcium is about $1.2\unit{mmol/L}$ outside and $100\unit{nmol/L}$ inside, a ratio of $12\,000$, and the inside is negative, so calcium flows in. Much of it enters as the impulse is falling: the channels are then still open, and the inward pull on calcium is growing.
3. **A vesicle fuses.** Calcium binds a sensor protein on the vesicle, *synaptotagmin*. Proteins of the **SNARE** family, on the vesicle and on the cell membrane, zip together and draw the two membranes into one. The vesicle opens and empties its contents outwards (*exocytosis*).
4. **Transmitter diffuses** across the cleft.
5. **Receptors bind it.** If the receptor is itself an ion channel, it opens and a current flows. The resulting voltage change is a **postsynaptic potential**: *excitatory* (EPSP) if it makes firing more likely, *inhibitory* (IPSP) if less.
6. **The signal ends.** Transmitter leaves the cleft in one of three ways: it diffuses away, an enzyme breaks it down, or transporters carry it back into the terminal or into nearby glia. The terminal retrieves the vesicle membrane by *endocytosis* and refills it.

Calcium is the link between voltage and release. Without calcium outside, the impulse still arrives, but it releases almost nothing.

![Left, a synapse that is not to scale, with six numbered steps: an impulse comes down the axon, calcium enters the terminal through a channel, a vesicle fuses with the membrane, transmitter crosses a cleft about 20 nanometres wide, receptor channels open in the postsynaptic membrane, and transmitter is taken back while vesicle membrane is recycled. Right, computed probabilities of releasing 0 to 5 quanta from five sites: with release probability 0.3 the commonest number is 1 and nothing is released 17 per cent of the time; with probability 0.6 the commonest number is 3 and failures fall to 1 per cent](../../../figures/neuroscience/neurons-and-synapses/synaptic-transmission.svg)

### How fast is it?

The delay between the impulse and the start of the postsynaptic response is below $1\unit{ms}$, and a few hundred microseconds at the fastest synapses. Is diffusion the slow part? A molecule with diffusion coefficient $D$ covers a distance $L$ in one direction in a time of about

$$
t \approx \frac{L^2}{2D} .
$$

Take $L = 20\unit{nm}$ and, as an assumed value for a small transmitter in the crowded cleft, $D = 3\times10^{-10}\unit{m^2/s}$. Then

$$
t \approx \frac{(2\times10^{-8})^2}{2\,(3\times10^{-10})} = 7\times10^{-7}\unit{s},
$$

less than a microsecond. *Check of units:* $\text{m}^2/(\text{m}^2/\text{s}) = \text{s}$. Even if $D$ were ten times smaller, the crossing would take under $10\unit{\mu s}$. The delay is spent mainly on opening calcium channels, on fusion and on opening receptors. The square matters: over $20\unit{\mu m}$, a thousand times further, the same formula gives $0.7\unit{s}$. Chemical signalling is fast here only because the gap is tiny.

Fast freezing shows fusion in progress. In cultured mouse hippocampal neurons frozen $5\unit{ms}$ after a stimulus, pits left by fusing vesicles were seen in $18\,\%$ of synaptic profiles, against $2\,\%$ without stimulation.

## Release comes in packets

In the 1950s Bernard Katz and Paul Fatt recorded from muscle fibres at rest and saw tiny, spontaneous depolarisations of similar size. The response to a nerve impulse turned out to be built from whole numbers of such units. Each unit, a **quantum**, corresponds to the contents of one vesicle.

Suppose a connection has $n$ release sites, each releasing one vesicle with probability $p$ when an impulse arrives, independently of the others. Each quantum adds a voltage $q$. The number released, $k$, then follows the binomial distribution

$$
P(k) = \binom{n}{k}\,p^k (1-p)^{n-k},
$$

with mean $m = np$, called the **quantal content**. The mean postsynaptic potential is

$$
\bar V = n\,p\,q .
$$

The three letters are three separate places where strength can be set. More sites raise $n$. More calcium raises $p$. More receptors opposite each site raise $q$.

### Worked example

Let $n = 5$, $p = 0.3$ and $q = 0.2\unit{mV}$, values chosen for illustration.

- Quantal content: $m = 5\times0.3 = 1.5$.
- Mean response: $1.5\times0.2\unit{mV} = 0.3\unit{mV}$.
- Probability that an impulse releases nothing: $P(0) = 0.7^5 = 0.168$. One impulse in six fails.
- Spread: the standard deviation is $q\sqrt{np(1-p)} = 0.2\sqrt{1.05} = 0.20\unit{mV}$, two thirds of the mean.

If calcium entry doubles $p$ to $0.6$, the mean doubles to $0.6\unit{mV}$, but failures fall sixteenfold, to $0.4^5 = 0.010$.

**Checks.** With $p = 0$ the formula gives $P(0) = 1$: no release. With $p = 1$ it gives $P(n) = 1$, a perfectly reliable synapse. When $n$ is large and $p$ small, $P(0) = (1-p)^n \to e^{-m}$. Counting failures then gives $m = -\ln P(0)$ without measuring any voltage. For our five sites this shortcut gives $-\ln 0.168 = 1.78$ rather than $1.5$, a reminder that five sites are not many.

Small synapses in the brain do behave like this: a single impulse often releases nothing. The synapse between nerve and muscle is the opposite case, with so many quanta that it practically never fails in health; see *Neuromuscular junction*.

## Strength changes with use

When impulses follow closely, two effects compete.

- **Facilitation.** Calcium left from the first impulse adds to that of the second, so $p$ rises.
- **Depression.** Vesicles ready for release are used up faster than they are replaced, so fewer remain.

A synapse with low initial $p$ tends to facilitate, and one with high $p$ tends to depress. Receptors on the terminal itself can also adjust release. Noradrenaline, for example, acts on presynaptic $\alpha_2$ receptors and reduces its own further release. Changes that last for hours or longer belong to *Synaptic plasticity*.

## Common mistakes and limits

- **"The impulse crosses the synapse."** It stops at the terminal. The next cell makes a new signal, which need not lead to an impulse.
- **"The transmitter enters the postsynaptic cell."** It binds outside and lets go. What enters is ions.
- **"A transmitter is excitatory or inhibitory by nature."** The receptor and its ions decide.
- **"One impulse, one response."** At many central synapses release is a matter of chance.
- **"Transmission ends when the transmitter runs out."** It ends because transmitter is removed from the cleft, or because the receptors stop responding.
- **Limits of the model.** Real sites differ in $p$, quanta vary in size, and large responses add less than in proportion, because the driving force falls (see *Synaptic integration*). Some transmitters, the gases and many peptides, do not follow the scheme of small vesicles at an active zone.

## Place in the wiki

This page starts where [Action potential](action-potential.md) ends, and uses the [ion channels](../../biophysics/biophysics/ion-channels.md) that link voltage to calcium and transmitter to current. *Neurotransmitters and their receptors* says which molecules are used. *Synaptic integration* adds many inputs together. *Synaptic plasticity* follows lasting changes in $n$, $p$ and $q$.
