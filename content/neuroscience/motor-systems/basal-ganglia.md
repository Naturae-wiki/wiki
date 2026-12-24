---
id: neuroscience/motor-systems/basal-ganglia
title: "Basal ganglia"
summary: "Subcortical nuclei in loops with the cortex and thalamus that select and initiate actions, with direct and indirect pathways shaped by dopamine."
prerequisites: [neuroscience/motor-systems/motor-cortex-and-descending-pathways, neuroscience/circuits-and-plasticity/neuromodulation]
tags: [neuroscience, basal-ganglia, striatum, dopamine, action-selection, direct-pathway, indirect-pathway, subthalamic-nucleus, substantia-nigra]
aliases: [gangli della base, nuclei della base]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Alterations in neuronal activity in basal ganglia-thalamocortical circuits in the parkinsonian state"
    author: "A. Galvan, A. Devergnas, T. Wichmann"
    url: "https://doi.org/10.3389/fnana.2015.00005"
    license: "CC-BY-4.0"
    note: "Nuclei, transmitters, parallel loops, effects of dopamine on both pathways, the rate model and its limits in parkinsonism."
  - title: "Anatomo-Functional Origins of the Cortical Silent Period: Spotlight on the Basal Ganglia"
    author: "D. Zeugin, S. Ionta"
    url: "https://doi.org/10.3390/brainsci11060705"
    license: "CC-BY-4.0"
    note: "Direct, indirect and hyperdirect pathways, their signs and the early action of the hyperdirect pathway."
  - title: "Morphological elucidation of basal ganglia circuits contributing reward prediction"
    author: "F. Fujiyama, S. Takahashi, F. Karube"
    url: "https://doi.org/10.3389/fnins.2015.00006"
    license: "CC-BY-4.0"
    note: "Response of dopamine neurons in monkeys to the reward prediction error and its supposed role in the striatum."
---
Your hand can reach for the cup or for the pen, but not for both at once. At any moment many actions are possible, and the brain must let one through and keep the rest waiting. A group of nuclei deep in the brain is thought to help with this choice.

The **basal ganglia** receive signals from almost the whole cerebral cortex and send their answer back, mainly through the thalamus. Their output is *inhibitory* and is active even at rest. A useful picture is a set of brakes that are on by default. To allow an action is to release one brake; to prevent the others is to keep theirs pressed.

## The parts

| Structure | Role in the circuit | Main transmitter |
|---|---|---|
| **Striatum** (caudate, putamen, nucleus accumbens) | main input, from cortex and thalamus | GABA |
| **Globus pallidus, external part** (GPe) | relay inside the circuit | GABA |
| **Subthalamic nucleus** (STN) | second input, directly from the cortex | glutamate |
| **Globus pallidus, internal part** (GPi) and **substantia nigra, pars reticulata** (SNr) | output, to thalamus and brainstem | GABA |
| **Substantia nigra, pars compacta** (SNc) | adjusts the striatum | dopamine |

Note the pattern: of these neurons, only the subthalamic ones *excite* their targets with glutamate. Most striatal cells are *medium spiny neurons*. They are nearly silent until many cortical inputs arrive together.

The circuit forms several loops side by side. A motor loop runs through the putamen; others serve planning, or motivation and emotion. The basal ganglia are therefore not purely motor. They have no major direct connection to the motor neurons of the cord. They act through the [motor cortex](motor-cortex-and-descending-pathways.md) and through centres in the brainstem.

## Three pathways and how to find their signs

Follow a signal from cortex to thalamus. Write $+$ for an excitatory link and $-$ for an inhibitory one, and multiply. An odd number of inhibitory links gives a minus.

1. **Direct pathway:** cortex $\to$ striatum $\to$ GPi/SNr $\to$ thalamus. The signs are $(+)(-)(-) = +$. The striatum inhibits the inhibitor, so the thalamus is *released*. This is **disinhibition**: the brake is lifted, but the thalamus still needs its own excitation in order to fire.
2. **Indirect pathway:** cortex $\to$ striatum $\to$ GPe $\to$ STN $\to$ GPi/SNr $\to$ thalamus. The signs are $(+)(-)(-)(+)(-) = -$. The brake is pressed harder.
3. **Hyperdirect pathway:** cortex $\to$ STN $\to$ GPi/SNr $\to$ thalamus. The signs are $(+)(+)(-) = -$. It skips the striatum and has fewer links, so it is thought to act first.

One proposal for a voluntary movement joins them in time. First a quick, broad "hold everything" arrives by the hyperdirect route. Then the direct pathway opens a gap for the chosen action. The indirect pathway keeps competitors down or ends the action.

![Left, circuit with signs. The cortex excites the striatum and the subthalamic nucleus. The striatum inhibits the output nuclei directly, and inhibits the external pallidum, which inhibits the subthalamic nucleus, which excites the output nuclei. These inhibit the thalamus, which excites the cortex. Dopamine from the substantia nigra acts on the striatum. Right, toy model: the output activity for a strongly driven action A and a weakly driven action B falls as the dopamine level rises. Below level 0.4 neither passes the threshold, between 0.4 and 0.75 only A does, above 0.75 both do](../../../figures/neuroscience/motor-systems/basal-ganglia.svg)

## What dopamine does

[Dopamine](../circuits-and-plasticity/neuromodulation.md) has opposite effects on the two striatal pathways because their cells carry different receptors.

- Cells of the **direct** pathway carry mainly **D1** receptors. Dopamine makes them *more* excitable.
- Cells of the **indirect** pathway carry mainly **D2** receptors. Dopamine makes them *less* excitable.

Both changes push the same way. More drive in the direct pathway lowers the output of GPi and SNr; less drive in the indirect pathway lowers it too. The thalamus is less inhibited, and movement becomes easier.

Dopamine also guides **learning**. In monkeys, many dopamine neurons respond to the *reward prediction error*: they fire more when a reward is better than expected and less when it is worse. The signal is thought to strengthen or weaken the cortical synapses that were just active in the striatum. An action that turned out well becomes easier to select next time.

## Worked example: selecting one action

Here is a toy model with invented numbers. Two actions compete, with cortical drives $c_A = 40$ and $c_B = 20$. Each has its own output channel, which fires at $60$ when nothing happens. Let $d$, between $0$ and $1$, be the dopamine level.

- The direct pathway lowers only the *own* channel, by $(1+d)\,c_i$.
- The indirect pathway raises *all* channels, by $(1-d)(c_A + c_B)$.

$$
O_i = 60 - (1+d)\,c_i + (1-d)(c_A + c_B)
$$

An action is released when its channel falls below $40$. A negative result counts as $0$.

| $d$ | $O_A$ | $O_B$ | Released |
|---|---|---|---|
| $0.1$ | $60 - 44 + 54 = 70$ | $60 - 22 + 54 = 92$ | none |
| $0.5$ | $60 - 60 + 30 = 30$ | $60 - 30 + 30 = 60$ | A only |
| $0.9$ | $60 - 76 + 6 = -10 \to 0$ | $60 - 38 + 6 = 28$ | both |

**Where are the limits?** Inserting the numbers gives $O_A = 80 - 100d$ and $O_B = 100 - 80d$. A passes when $d > 0.4$, B when $d > 0.75$. Selection works only in between. Too little dopamine and nothing gets through; too much and unwanted actions slip out as well.

**Check: no cortical drive.** With $c_A = c_B = 0$ both channels stay at $60$, whatever $d$ is. In this model dopamine alone starts nothing. It changes how easily a request succeeds.

## When the balance is lost

The model suggests how damage at different points can cause opposite disorders.

- **Too little movement.** In *Parkinson's disease* the dopamine neurons of the substantia nigra degenerate. The loss hits the motor part of the striatum hardest. In animal models GPe slows down while STN and GPi speed up, as expected if the brakes are on too hard. Movements become slow, small and difficult to start.
- **Too much movement.** Early in *Huntington's disease* striatal cells of the indirect pathway are especially affected. Damage to one subthalamic nucleus can cause *hemiballismus*, large flinging movements of the opposite side. In both, an influence that keeps the output nuclei active is reduced.

The rate model leaves much unexplained. In parkinsonism the *pattern* of firing changes too: neurons fire in bursts and in step with one another, often in the beta range of $13$ to $30\unit{Hz}$. That pattern is not the whole cause either: in rats, blocking dopamine transmission quickly impaired movement without raising beta activity in the STN.

## Common mistakes and limits

- **"Direct means go, indirect means stop."** In mice, both groups of striatal cells become active together when a movement begins. The indirect pathway may restrain competitors while the direct one supports the choice.
- **"The basal ganglia command the muscles."** They influence whether and how vigorously commands prepared elsewhere are carried out.
- **"Inhibiting an inhibitor is the same as exciting."** It permits firing. Without another input to the target, permission has little effect.
- **"Dopamine is excitatory."** Its effect depends on the receptor.
- The drawing omits many real links, such as those from GPe directly to GPi and from the thalamus back to the striatum.

## Place in the wiki

The *Cerebellum* forms the other large loop with the cortex: roughly, it refines a movement, while the basal ganglia help to choose and energise it. [Neuromodulation](../circuits-and-plasticity/neuromodulation.md) explains how one molecule can have opposite effects. *Parkinson's disease* follows the loss of dopamine in detail, and *Associative learning* the prediction error.
