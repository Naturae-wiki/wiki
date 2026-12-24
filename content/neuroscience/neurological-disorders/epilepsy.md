---
id: neuroscience/neurological-disorders/epilepsy
title: "Epilepsy"
summary: "Seizures as abnormal, synchronised neuronal firing caused by an imbalance between excitation and inhibition in brain circuits."
prerequisites: [neuroscience/circuits-and-plasticity/neural-circuits]
tags: [neuroscience, epilepsy, seizure, excitation-inhibition-balance, gaba, interneurons, neurological-disorder]
aliases: [epilessia, crisi epilettiche]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Pediatric Epilepsy Mechanisms: Expanding the Paradigm of Excitation/Inhibition Imbalance"
    author: "L.-R. Shao, C. W. Habela, C. E. Stafstrom"
    url: "https://doi.org/10.3390/children6020023"
    license: "CC-BY-4.0"
    note: "Hyperexcitability and synchrony, limits of the balance idea, SCN1A and KCNT1 variants, chloride transporters and depolarising GABA, drug mechanisms."
  - title: "The Paroxysmal Depolarization Shift: Reconsidering Its Role in Epilepsy, Epileptogenesis and Beyond"
    author: "H. Kubista, S. Boehm, M. Hotka"
    url: "https://doi.org/10.3390/ijms20030577"
    license: "CC-BY-4.0"
    note: "Size, duration and currents of the depolarisation shift, its link with interictal spikes, silent period after an injury, mossy fibre sprouting."
  - title: "Epilepsy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Epilepsy"
    license: "CC-BY-SA-4.0"
    note: "Definition, seizure classes, number of people affected, causes and their shares, recurrence after a first seizure, status epilepticus, normal EEG between seizures."
---
Neurons normally do different things at the same time. A **seizure** is a spell in which very many of them do the same thing at once, too strongly, and for too long. What the person feels or does depends on where this happens: a twitching hand, a strange smell, a few seconds of blankness, or a fall with stiffening and jerking of the whole body.

**Epilepsy** is a lasting tendency of the brain to produce such seizures. About $50$ million people live with it, nearly $80\%$ of them in low- and middle-income countries. It is not one disease. Many different causes lead to the same event, and this page is about what they share.

## A seizure is not yet epilepsy

Any brain can have a seizure if pushed hard enough. Very low blood glucose, some poisons, an infection of the brain, or alcohol withdrawal can do it. These are *provoked* seizures.

Epilepsy is diagnosed when at least one of these holds:

- two unprovoked seizures more than $24$ hours apart;
- one unprovoked seizure, with a risk of another of at least $60\%$ over the next ten years, for example because a scan shows a scar in the cortex;
- features of a recognised epilepsy syndrome.

Seizures are grouped by how they begin. **Focal** seizures start in a network within one hemisphere. They may leave the person aware or not, and they can spread to both sides. **Generalised** seizures engage networks of both hemispheres from the start. Among them are the *tonic–clonic* seizure, with stiffening and then rhythmic jerks, and the *absence* seizure, a short loss of contact with the surroundings, often in a child. For some seizures the beginning remains unknown.

## Two ingredients

**Each cell becomes too excitable.** In tissue prone to seizures, single neurons can show a **paroxysmal depolarisation shift**. The membrane jumps by about $20$ to $50\unit{mV}$ and stays there for tens to hundreds of milliseconds, with a burst of impulses that shrink as sodium channels inactivate. It begins as a giant excitatory synaptic potential through AMPA receptors, and is prolonged by NMDA receptors and calcium channels. When many cells do this together, the EEG shows a sharp **interictal spike**, a brief sign between seizures.

**The cells act together.** One wild neuron does not make a seizure. Excitatory cells of the cortex and hippocampus are connected with one another, and this *recurrent excitation*, described in [Neural circuits](../circuits-and-plasticity/neural-circuits.md), can pass activity round and round. In healthy tissue, inhibitory interneurons, which release GABA, answer each burst quickly and keep it small and local. A seizure spreads when this answer fails or comes too late.

## Where the balance can tip

![Left, two excitatory cells that excite each other and an interneuron that inhibits both, with five numbered points at which the balance can fail. Right, a model of spreading activity: with inhibition of 0.60 it dies out, with 0.50 it lingers near one per cent of cells, with 0.35 it climbs to 23 per cent](../../../figures/neuroscience/neurological-disorders/epilepsy.svg)

*Left: weak points of a circuit. Right: the model of the worked example, with assumed values.*

- **Excitatory links.** After some injuries, axons sprout and form new connections among excitatory cells, as seen in the hippocampus of animal models.
- **Ion channels.** Inherited changes in sodium, potassium or calcium channels can alter how readily a cell fires.
- **Inhibition.** Interneurons may be lost, or may work poorly. In *Dravet syndrome* a sodium channel, encoded by SCN1A, loses function. A weaker sodium channel ought to *calm* the brain. But interneurons depend on this channel especially, so inhibition fails first and seizures follow.
- **Surroundings.** Potassium and glutamate that are not cleared from the space between cells excite the neighbours.

**The direction of GABA** can change too. Its receptor opens a chloride channel, and the effect depends on the chloride gradient. The equilibrium potential at body temperature is

$$
E_\text{Cl} = -61.5\unit{mV}\;\log_{10}\frac{[\mathrm{Cl}^-]_\text{out}}{[\mathrm{Cl}^-]_\text{in}} .
$$

With $120\unit{mmol/L}$ outside and $6\unit{mmol/L}$ inside, values typical in kind for a mature neuron, $E_\text{Cl} = -80\unit{mV}$: opening the channels pulls the cell away from threshold. If chloride inside rises to $20\unit{mmol/L}$, $E_\text{Cl} = -48\unit{mV}$, and GABA depolarises. This is the usual state early in brain development, before the carrier KCC2 lowers chloride inside the cell. It can return in injured tissue, and during a seizure itself as chloride floods in. Even then GABA may still hold a cell back, because the open channels short-circuit other inputs.

## Worked example: why a small change is enough

Suppose that in each round of transmission one active cell would activate two others if nothing opposed it, and that inhibition prevents a fraction $h$ of this. Then each active cell recruits on average

$$
m = 2\,(1 - h)
$$

others. Start with $1\%$ of the cells. As long as few are active, the number after $n$ rounds is multiplied by $m^n$.

- **$h = 0.60$, $m = 0.8$.** The activity shrinks. After ten rounds $0.8^{10} = 0.11$ of it is left. Adding up all rounds, each first cell accounts for $1/(1 - 0.8) = 5$ activations in total, its own included, and then silence.
- **$h = 0.50$, $m = 1$.** Each cell replaces itself. The activity lingers.
- **$h = 0.35$, $m = 1.3$.** The activity would grow $1.3^{10} = 14$ times in ten rounds if there were always enough resting cells.

Growth cannot go on for ever, since a cell that is already firing cannot be recruited again. Letting only the inactive fraction respond, $x_{n+1} = m\,x_n(1 - x_n)$, gives a steady level at which $m(1 - x) = 1$, so $x = 1 - 1/1.3 = 23\%$. This is the red curve, which has reached $9.5\%$ rather than $14\%$ after ten rounds.

**What the example teaches.** Between $h = 0.60$ and $h = 0.35$ nothing dramatic happens to any single cell. But at $m = 1$ the *behaviour* of the network changes from fading to spreading. A circuit close to this border can work normally most of the time and be carried over it now and then by poor sleep, a fever or a flickering light in a sensitive person. That is one way to understand why seizures come and go although the cause is always present.

**Limits of the model.** It leaves out space, time delays and the restraint that builds up as a seizure proceeds. Nor does it stop: at $m = 1.3$ the activity stays at $23\%$ for ever. Most real seizures end by themselves within a few minutes. One that lasts more than five minutes, *status epilepticus*, is a medical emergency.

## Causes and the silent period

In about half of people no clear cause is found. Known causes include stroke, head injury, brain tumours, infections, faults in the formation of the cortex, and genetic variants. A single gene is responsible in only $1$ to $2\%$; more often many genes contribute a little each.

After an injury, epilepsy may appear only months or years later. During this silent period, called **epileptogenesis**, cells die, axons sprout, astrocytes change and inflammation persists. In animal models interictal spikes appear well before the first spontaneous seizure. Whether they drive the process, merely accompany it, or even restrain seizures is debated.

## What treatment acts on

Most **antiseizure medicines** push the balance back at one of the points above. Carbamazepine and phenytoin limit repeated firing by blocking sodium channels. Benzodiazepines increase the effect of GABA at its receptor. Ethosuximide blocks a calcium channel of low threshold. Perampanel blocks AMPA receptors. Levetiracetam binds a protein of synaptic vesicles, SV2A, and does not fit the scheme neatly.

A Cochrane review puts the share of people who reach a lasting remission of seizures at about $60$ to $70\%$. These medicines suppress seizures; they have not been shown to remove the underlying tendency. When they fail, removing the region where seizures begin helps some people. The operation on H. M., told in *Memory systems*, shows why the function of that region must be known first.

## Misconceptions and limits

- **"A seizure means convulsions."** Many seizures show only a stare, a strange sensation or a pause.
- **"Epilepsy is just too much excitation."** The balance is a useful first idea, but it is incomplete. In absence seizures, strong *inhibition* takes part in the rhythm between thalamus and cortex. Some variants that cause epilepsy increase the function of a potassium channel, which should quieten cells.
- **"All cells fire in step from the first moment."** Recordings show that firing near the starting point can be disorderly at first and become more synchronous as the seizure goes on.
- **"A normal EEG rules it out."** Between seizures the recording is often normal.
- Much of the cellular evidence comes from rodents and brain slices, where seizures are provoked with chemicals.

## Place in the wiki

This page shows what happens when the restraint described in [Neural circuits](../circuits-and-plasticity/neural-circuits.md) gives way. *Glial cells* explains the clearing of potassium, *Neurotransmitters and their receptors* the action of GABA, and *Sleep stages and their regulation* a healthy form of synchrony. *Stroke and cerebral ischaemia* is one of the causes.
