---
id: neuroscience/motor-systems/neuromuscular-junction
title: "Neuromuscular junction"
summary: "The cholinergic synapse between a motor neuron and a skeletal muscle fibre, and how it triggers muscle contraction."
prerequisites: [neuroscience/neurons-and-synapses/synaptic-transmission]
tags: [neuroscience, neuromuscular-junction, acetylcholine, endplate-potential, safety-factor, acetylcholinesterase, motor-neurons]
aliases: [giunzione neuromuscolare, placca motrice, sinapsi neuromuscolare]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "The Structure of Human Neuromuscular Junctions: Some Unanswered Molecular Questions"
    author: "C. R. Slater"
    url: "https://doi.org/10.3390/ijms18102183"
    license: "CC-BY-4.0"
    note: "Vesicle, cleft and fold sizes, receptor density, quantal content and safety factor in people and mice, endplate potential, disorders of the junction."
  - title: "Neuromuscular junction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Neuromuscular_junction"
    license: "CC-BY-SA-4.0"
    note: "Acetylcholine per vesicle, receptors per quantum, subunits, delay, link to calcium release in the fibre, toxins, myasthenia gravis and Lambert-Eaton syndrome."
---
Every voluntary movement passes through one kind of synapse. The **neuromuscular junction** is the place where the axon of a motor neuron meets a skeletal muscle fibre and tells it to contract. Most synapses in the brain are unreliable: they whisper, and the receiving cell weighs many whispers. This one shouts. In health, nearly every impulse in the nerve produces one impulse in the fibre, and one twitch.

That difference makes sense. The decision to move has already been taken in the brain and spinal cord, by [synaptic transmission](../neurons-and-synapses/synaptic-transmission.md) among many neurons. The last step should carry out the order, not reconsider it.

## The structure

- **The nerve terminal.** Near the muscle the axon loses its myelin and ends in swellings, *boutons*, $1$ to $5\unit{\mu m}$ across. They contain vesicles about $50\unit{nm}$ wide, each with roughly $7000$ to $10\,000$ molecules of **acetylcholine**.
- **The cleft.** Published widths range from about $30$ to $100\unit{nm}$, wider than at most synapses in the brain. It contains a *basal lamina*, a thin mat of proteins that holds the enzyme **acetylcholinesterase**.
- **The endplate.** The membrane of the fibre under the terminal is thrown into **folds** up to $1\unit{\mu m}$ deep. The crests carry **nicotinic acetylcholine receptors** at about $10\,000$ per square micrometre. The depths carry voltage-gated sodium channels.

The division of labour within the folds matters: receptors sit where the transmitter arrives, and sodium channels where the current must pass on its way into the cell. This helps a given current to start an impulse. Folding increases the membrane area about eightfold in people, more than in most animals studied.

## From nerve impulse to contraction

1. An [action potential](../neurons-and-synapses/action-potential.md) reaches the terminal and opens voltage-gated calcium channels.
2. Calcium enters, and some tens of vesicles fuse with the membrane.
3. Acetylcholine crosses the cleft. Each receptor is an ion channel made of five subunits, and it opens when **two** molecules have bound.
4. Sodium enters through the receptor channels, more than potassium leaves. The local depolarisation is the **endplate potential** (EPP). The channels stay open for about $1\unit{ms}$.
5. The EPP carries the nearby membrane past threshold, and a muscle action potential runs along the fibre in both directions.
6. The impulse dives into the fibre along the **transverse tubules**. Calcium channels there are mechanically coupled to release channels in the *sarcoplasmic reticulum*, which let calcium into the cytoplasm. Calcium switches on the contractile filaments. This step has its own page, *Excitation–contraction coupling*.
7. Acetylcholinesterase splits acetylcholine into acetate and choline within the cleft. The channels close, and the terminal takes the choline back to make new transmitter.

The delay from nerve to muscle is about $0.5$ to $0.8\unit{ms}$.

![Left, a motor nerve terminal full of acetylcholine vesicles above a muscle fibre whose membrane has deep folds: acetylcholinesterase lies in the cleft, receptors on the crests of the folds and sodium channels in their depths, and a transverse tubule carries the impulse down between two sacs of sarcoplasmic reticulum. Right, bars of quanta released against quanta needed per impulse: 25 against 12.5 in health, with 0.3 per cent of impulses computed to fail; 25 against 25 with half the receptors, 47 per cent failing; 17.5 against 25 after repeated use, 95 per cent failing](../../../figures/neuroscience/motor-systems/neuromuscular-junction.svg)

## Counting one quantum

A muscle fibre at rest shows small spontaneous depolarisations, **miniature endplate potentials**, about once a second and roughly $0.5$ to $1\unit{mV}$ in size. Each is the effect of a single vesicle. The known numbers can be checked against each other.

**Enough molecules?** One quantum opens about $2000$ channels. At two molecules each, that takes $4000$ of the $7000$ to $10\,000$ released. The numbers fit; the rest is lost to the enzyme and to diffusion.

**How large an area?** At $10\,000$ receptors per square micrometre, $2000$ receptors occupy $0.2\unit{\mu m^2}$, a disc of radius $\sqrt{0.2/\pi} = 0.25\unit{\mu m}$. Each quantum acts on its own small spot, so quanta released at different places hardly compete for receptors, and their effects add.

**What concentration?** Spread $10\,000$ molecules over that disc in a cleft $50\unit{nm}$ wide. The volume is $0.2\times0.05 = 0.01\unit{\mu m^3} = 10^{-17}\unit{L}$, and the amount is $10^4/(6.02\times10^{23}) = 1.7\times10^{-20}\unit{mol}$. The concentration is about $1.7\unit{mmol/L}$. For a moment the receptors meet a very concentrated solution, which is why they respond so fast.

## The safety factor

The **quantal content** $m$ is the number of quanta released by one impulse. In people it is about $20$ to $30$; in mice $50$ to $100$. The **safety factor** is the number released divided by the number needed to reach threshold. For people it is about $2$, for rodents about $4$. Estimates depend on the method: another review gives $3$ to $5$ for adult mammals in general.

### Worked example: spending the margin

Take $m = 25$ and a safety factor of $2$, so $12.5$ quanta are needed. Release varies by chance. If $k$ follows a Poisson distribution with mean $25$ (standard deviation $5$), the probability that $12$ or fewer are released is only $0.3\,\%$.

Now suppose half the receptors are lost, and that each quantum therefore has half its effect. The need doubles to $25$. The mean still equals the need, but the probability of falling short has risen to $47\,\%$.

Finally let the muscle work. During repeated impulses each one releases fewer quanta. With a fall of $30\,\%$, an assumed value, $m = 17.5$, and $95\,\%$ of impulses fail.

The margin hides the damage until it is spent. With a larger safety factor the same loss would pass unnoticed; with this one, transmission is uncertain at rest and collapses with use. **A disorder that eats into the safety factor shows itself as weakness that grows with activity.** *Check:* in the healthy case the same $30\,\%$ fall leaves $17.5$ released against $12.5$ needed. The mean is still above the need, although this simple model already gives $11\,\%$ failures, which shows how much the outcome depends on the size of the margin.

### Does the voltage agree?

Rest is near $-75\unit{mV}$. Take the threshold as $-50\unit{mV}$, a round value, so $25\unit{mV}$ are needed; the measured EPP is about $35\unit{mV}$. That ratio is $1.4$, not $2$. The reason is that quanta do not add in proportion. As the membrane depolarises towards the reversal potential of the receptors, near $0\unit{mV}$, each opens a channel with less driving force. As a rough steady-state estimate,

$$
V(n) = (75\unit{mV})\,\frac{n}{n + n_0} .
$$

An EPP of $35\unit{mV}$ at $n = 25$ gives $n_0 = 28.6$. Then $25\unit{mV}$ requires $n = 14.3$, and the safety factor is $25/14.3 = 1.75$, close to the quoted value. **Limits:** for few quanta the formula is linear, and for very many it approaches $75\unit{mV}$ and no more.

## When the junction fails

Each step has its own failure, and they illustrate the mechanism.

- **Myasthenia gravis.** Antibodies, in most people directed at the acetylcholine receptor, reduce the number of working receptors. The result is weakness that worsens with use, as computed above.
- **Lambert–Eaton syndrome.** Antibodies against calcium channels of the terminal reduce release. In about half of the people affected it accompanies a tumour.
- **Congenital myasthenic syndromes.** Inherited faults in more than $30$ genes affect the terminal, the cleft or the endplate.
- **Botulinum toxin** cuts the SNARE proteins needed for vesicle fusion, and causes flaccid paralysis.
- **Curare-like substances** block the receptor. **Inhibitors of acetylcholinesterase** let acetylcholine act for longer; the nerve agents do this so strongly that transmission breaks down.

This page explains mechanisms. It does not help to interpret symptoms.

## Common mistakes and limits

- **"The nerve impulse passes into the muscle."** It ends at the terminal. The fibre makes its own.
- **"The endplate potential is an action potential."** It is graded and local. Normally it is hidden because the impulse it causes is much larger.
- **"Acetylcholine makes the muscle contract."** It opens channels. Calcium from inside the fibre causes contraction.
- **"There are inhibitory junctions on skeletal muscle."** In vertebrates a fibre relaxes when its motor neuron stops firing; inhibition acts on the motor neuron, in the cord.
- **"Acetylcholine always excites."** Here it does, through nicotinic receptors. In the heart it acts on muscarinic receptors and slows the beat.
- **Limits.** Real release is less variable than the Poisson model, the values differ between muscles and species, and human data come from few samples.

## Place in the wiki

[Synaptic transmission](../neurons-and-synapses/synaptic-transmission.md) introduces quanta and release probability, for which this synapse was the first model. *Neurotransmitters and their receptors* compares nicotinic with other receptors. *Motor units* describes how one neuron commands many fibres, *Excitation–contraction coupling* continues inside the fibre, and *Structure of skeletal muscle* shows its architecture.
