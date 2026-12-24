---
id: neuroscience/neurons-and-synapses/neurotransmitters-and-receptors
title: "Neurotransmitters and their receptors"
summary: "The main neurotransmitter families, such as glutamate, GABA, acetylcholine and monoamines, and their ionotropic and metabotropic receptors."
prerequisites: [neuroscience/neurons-and-synapses/synaptic-transmission]
tags: [neuroscience, neurotransmitters, receptors, glutamate, gaba, acetylcholine, monoamines, reversal-potential]
aliases: [neurotrasmettitori, recettori dei neurotrasmettitori, recettori ionotropici e metabotropici]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Neurotransmitter"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Neurotransmitter"
    license: "CC-BY-SA-4.0"
    note: "Criteria, chemical classes, receptors of each transmitter, precursors, nuclei of origin, removal, examples of drug actions, Loewi's experiment."
  - title: "Glutamate as a Therapeutic Substrate in Migraine"
    author: "N. Karsan, L. B. Alves, P. J. Goadsby"
    url: "https://doi.org/10.3390/ijms26073023"
    license: "CC-BY-4.0"
    note: "Its section on receptors: AMPA, NMDA and kainate channels, magnesium block of NMDA receptors, the three groups of metabotropic glutamate receptors."
  - title: "Ionic Plasticity: Common Mechanistic Underpinnings of Pathology in Spinal Cord Injury and the Brain"
    author: "K. E. Hudson, J. W. Grau"
    url: "https://doi.org/10.3390/cells11182910"
    license: "CC-BY-4.0"
    note: "GABA-A chloride channel and GABA-B coupled receptor, chloride transporters KCC2 and NKCC1, depolarising GABA early in development, benzodiazepines."
---
A **neurotransmitter** is a molecule that a neuron releases to act on another cell. It is tempting to learn the list as a code in which glutamate means "go", GABA means "stop" and dopamine means "pleasure". The code is false. A transmitter is only a key. What happens when the key turns depends on the lock, the **receptor**, and on the state of the cell that owns it.

So two questions organise the subject. Which molecules are released, and from where? And what does each receptor do when its transmitter binds?

## What counts as a neurotransmitter

By the classical criteria a substance qualifies if

1. it is made in the neuron, or present there;
2. it is released when the neuron is active, and produces a response in the target;
3. applying it artificially gives the same response;
4. a mechanism exists to remove it.

Otto Loewi's experiment of 1921 shows the logic. He stimulated the vagus nerve of a frog heart, which slowed it, then bathed a second heart in the fluid from the first. The second heart slowed too. A chemical had carried the message. It was acetylcholine, the first neurotransmitter identified.

Some accepted messengers bend the rules. Nitric oxide is a gas: it cannot be stored in vesicles and does not need a receptor on the surface of its target.

## Two kinds of receptor

**Ionotropic** receptors are [ion channels](../../biophysics/biophysics/ion-channels.md). The transmitter binds, the pore opens, and current flows within a millisecond or so. The effect is brief and local.

**Metabotropic** receptors have no pore. They activate a **G protein** inside the membrane, which acts on channels directly or through enzymes and second messengers (see *Cell receptors and second messengers*). The response is slower, lasts longer, and can change many targets at once, including the cell's metabolism and its genes.

Several of the major transmitters use both kinds.

| Transmitter | Ionotropic receptors | Metabotropic receptors | Typical role |
|---|---|---|---|
| **Glutamate** | AMPA, NMDA, kainate | mGlu, three groups | most fast excitation in brain and cord |
| **GABA** | $\text{GABA}_\text{A}$ | $\text{GABA}_\text{B}$ | most fast inhibition in the brain |
| **Glycine** | glycine receptor | none in this scheme | much of the inhibition in the cord |
| **Acetylcholine** | nicotinic | muscarinic | nerve to muscle; autonomic system; modulation in the brain |
| **Dopamine** | none | dopamine receptors | modulation: movement, motivation |
| **Noradrenaline** | none | $\alpha$ and $\beta$ | modulation: arousal; sympathetic nerves |
| **Serotonin** | $\text{5-HT}_3$ | all other families | modulation: sleep, mood, gut |
| **Histamine** | none | histamine receptors | modulation: wakefulness |

Dopamine, noradrenaline, adrenaline, serotonin and histamine are the **monoamines**. The first three are *catecholamines*, made from the amino acid tyrosine; serotonin is made from tryptophan. In the brain they come from small clusters of cells with widely spreading axons: noradrenaline from the *locus coeruleus*, serotonin from the *raphe nuclei*, dopamine largely from the *substantia nigra* and *ventral tegmental area*, histamine from the *tuberomammillary nucleus*.

Other families are the **neuropeptides**, short chains of amino acids such as the opioid peptides, and the **purines**, such as ATP and adenosine.

### Glutamate: three channels with different jobs

- **AMPA receptors** open and close quickly and pass mainly sodium and potassium. They carry most of the fast EPSP.
- **NMDA receptors** also let calcium through, but at rest a magnesium ion plugs the pore. Depolarisation drives the plug out. The channel therefore passes current only when glutamate is present *and* the membrane is already depolarised. This detector of coincidence is central to *Synaptic plasticity*.
- **Kainate receptors** are similar channels with a more modulatory role.

The **mGlu receptors** act through G proteins. Those of group I (mGlu1 and 5) lie mostly on the postsynaptic side. Those of groups II and III are often presynaptic and reduce further release.

![Left, two diagrams: in an ionotropic receptor transmitter binds to the channel itself and ions flow in one step, within milliseconds; in a metabotropic receptor transmitter activates a G protein that acts on a separate channel directly or through enzymes and second messengers, over tens of milliseconds to seconds or longer. Right, a voltage scale with computed reversal potentials: about -1 millivolt for a channel equally permeable to sodium and potassium, -48 for chloride with 20 millimoles per litre inside, -76 for chloride with 7 inside, and -95 for potassium, compared with a rest of -70 and a threshold of -55](../../../figures/neuroscience/neurons-and-synapses/neurotransmitters-and-receptors.svg)

## Why the same current can excite or inhibit

An open channel pulls the membrane towards its **reversal potential** $E_\text{rev}$, the voltage at which its net current is zero. The current through a conductance $g$ is $I = g(V - E_\text{rev})$, inward when $V < E_\text{rev}$. To a first approximation the sign of a synapse follows from one comparison:

- if $E_\text{rev}$ lies above threshold, the synapse excites;
- if $E_\text{rev}$ lies below threshold, it holds the cell back from threshold, *even if it depolarises a little*.

### Worked example

Use $37\unit{^\circ C}$, where $RT/F = 26.7\unit{mV}$, a rest of $-70\unit{mV}$ and a threshold of $-55\unit{mV}$.

**A channel for sodium and potassium** (AMPA or nicotinic), taken as equally permeable to both. With $145$ and $4\unit{mmol/L}$ outside, $12$ and $140$ inside,

$$
E_\text{rev} = (26.7\unit{mV})\ln\frac{145 + 4}{12 + 140} = -0.5\unit{mV} .
$$

This is far above threshold: excitatory.

**A chloride channel** ($\text{GABA}_\text{A}$ or glycine receptor). Chloride is negative, so the ratio is inverted. With $120\unit{mmol/L}$ outside and $7$ inside, typical illustrative values for a mature neuron,

$$
E_\text{Cl} = (26.7\unit{mV})\ln\frac{7}{120} = -76\unit{mV} .
$$

This is below rest: the channel hyperpolarises, and inhibits.

**The same channel with more chloride inside.** At $10\unit{mmol/L}$, $E_\text{Cl} = -66\unit{mV}$. GABA now depolarises the cell slightly, from $-70$ towards $-66$, yet usually still inhibits, since the open channels oppose any move beyond $-66$ and shunt the current of excitatory synapses. At $20\unit{mmol/L}$, $E_\text{Cl} = -48\unit{mV}$, above threshold: GABA can now excite. The rule holds for steady conductances; the timing and place of the GABA synapse relative to excitatory ones can shift the switch.

*Check.* With equal concentrations on both sides the logarithm is zero and so is $E_\text{Cl}$. Where does the sign change? Set $E_\text{Cl} = -55\unit{mV}$: the inside concentration is $120\,e^{-55/26.7} = 15\unit{mmol/L}$. Doubling a small internal concentration is enough to bring an inhibitory synapse to the turning point.

This is not only an exercise. Two transporters set internal chloride: *NKCC1* brings it in and *KCC2* moves it out. Immature neurons have little KCC2 and more chloride, and GABA often depolarises them. How far it excites them in the living animal is debated.

## Ending the signal, and drugs that change it

Acetylcholine is split in the cleft by the enzyme **acetylcholinesterase**. Glutamate is taken up mainly by astrocytes. Monoamines are carried back into the terminal by **reuptake transporters**.

Every step is a point where a substance can act. Knowing the step tells you the direction of the effect:

- **on the receptor, directly:** morphine activates the $\mu$ opioid receptor; caffeine blocks adenosine receptors;
- **on the receptor, as a helper:** benzodiazepines bind to a separate site on many $\text{GABA}_\text{A}$ receptors and strengthen the effect of GABA, without opening the channel by themselves;
- **on removal:** fluoxetine blocks the reuptake of serotonin, and cocaine that of dopamine and other monoamines.

These examples show mechanisms. They do not explain by themselves why a drug helps in an illness, and nothing here is advice about treatment.

## Common mistakes and limits

- **"GABA is always inhibitory."** The chloride gradient decides, as computed above.
- **"Acetylcholine excites."** It excites skeletal muscle through nicotinic receptors and slows the heart through muscarinic ones.
- **"One neuron, one transmitter."** Many neurons release more than one, for instance a small molecule and a peptide.
- **"Dopamine is the pleasure molecule"; "depression is a lack of serotonin."** One molecule does not map onto one feeling. Reviews have found no consistent evidence for the simple account that low serotonin causes depression.
- **"Serotonin is a brain chemical."** Some $90\,\%$ of the body's serotonin is in the intestine.
- **Limits.** The table is a summary: each name covers several subtypes with different locations and effects. The Goldman and Nernst values assume ideal selectivity, and real internal chloride varies between cells and even within one.

## Place in the wiki

[Synaptic transmission](synaptic-transmission.md) gives the general sequence into which these molecules fit. The reversal potentials rest on the [Resting membrane potential](../../physiology/cell-physiology/resting-membrane-potential.md). *Synaptic integration* turns them into a calculation of whether the cell fires. *Neuromodulation* follows the monoamines, and *Neuromuscular junction* studies one cholinergic synapse in detail.
