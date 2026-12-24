---
id: neuroscience/motor-systems/spinal-reflexes
title: "Spinal reflexes"
summary: "Automatic responses organised in the spinal cord, such as the stretch reflex driven by muscle spindles and the withdrawal reflex."
prerequisites: [neuroscience/motor-systems/motor-units, neuroscience/circuits-and-plasticity/neural-circuits]
tags: [neuroscience, spinal-cord, reflex, stretch-reflex, muscle-spindle, withdrawal-reflex, reciprocal-inhibition, motor-neurons, interneurons]
aliases: [riflessi spinali, riflesso da stiramento, riflesso di retrazione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Spinal Control of Locomotion: Individual Neurons, Their Circuits and Functions"
    author: "M.-P. Côté, L. M. Murray, M. Knikou"
    url: "https://doi.org/10.3389/fphys.2018.00784"
    license: "CC-BY-4.0"
    note: "Ia, Ib and Renshaw circuits, reciprocal and presynaptic inhibition, commissural interneurons, change of Ib action during locomotion."
  - title: "Muscle spindle function in healthy and diseased muscle"
    author: "S. Kröger, B. Watkins"
    url: "https://doi.org/10.1186/s13395-020-00258-x"
    license: "CC-BY-4.0"
    note: "Structure of spindles, Ia and II fibres, role and number of gamma motor neurons."
  - title: "The peripheral origin of tap-induced muscle contraction revealed by multi-electrode surface electromyography in human vastus medialis"
    author: "A. Botter, T. M. Vieira, T. Geri, S. Roatta"
    url: "https://doi.org/10.1038/s41598-020-59122-z"
    license: "CC-BY-4.0"
    note: "Delay of the patellar tendon reflex (28.2 ms) and of the direct response to a tap on the muscle (3.6 ms) in five men."
  - title: "Experimental nerve block study on painful withdrawal reflex responses in humans"
    author: "O. Thorell, D. Mahns, J. Otto, J. Liljencrantz, M. Svantesson, H. Olausson, S. Nagi"
    url: "https://doi.org/10.1371/journal.pone.0309048"
    license: "CC-BY-4.0"
    note: "Delays of the withdrawal reflex and of a voluntary reaction, thresholds for pain and reflex, effect of a nerve block."
  - title: "Operant conditioning of spinal reflexes: from basic science to clinical therapy"
    author: "A. K. Thompson, J. R. Wolpaw"
    url: "https://doi.org/10.3389/fnint.2014.00025"
    license: "CC-BY-3.0"
    note: "Early and late responses to stretch, and training of a spinal reflex in animals and people."
  - title: "Pathophysiology of Spasticity: Implications for Neurorehabilitation"
    author: "C. Trompetto, L. Marinelli, L. Mori, E. Pelosin, A. Currà, L. Molfetta, G. Abbruzzese"
    url: "https://doi.org/10.1155/2014/354906"
    license: "CC-BY-3.0"
    note: "Tendon reflexes after damage to the descending pathways; definition of spasticity."
---
Sit with your legs hanging and let someone tap the tendon below your kneecap. The foot kicks forward, and you feel it happen rather than do it. The order did not come from your brain. It came from a small circuit in the spinal cord.

A **reflex** is a fairly stereotyped response to a particular stimulus, produced without a decision. In a **spinal reflex** the shortest path from sensor to muscle runs through the spinal cord. That path, the *reflex arc*, has five parts: a receptor, a sensory neuron, one or more synapses in the cord, a motor neuron and the muscle fibres of its [motor unit](motor-units.md).

Spinal reflexes are useful in two ways. They act fast, because the path is short. And they are building blocks: the same interneurons that shape them also take part in walking and in voluntary movement.

## The stretch reflex

The sensor is the **muscle spindle**, a small capsule that lies *alongside* the ordinary muscle fibres. It contains a few thin fibres of its own, in people about $8$ to $20$, up to $8\unit{mm}$ long. When the muscle is lengthened, the spindle is lengthened too. A knee tap does this briefly: the tendon is pushed in and the quadriceps, on the front of the thigh, is pulled longer by a small amount.

1. The stretch opens channels in the sensory endings, and the thick **Ia fibre** fires. It signals length and, very strongly, the speed of lengthening. (Thinner group II fibres signal mainly length.)
2. The Ia fibre enters the back of the cord and makes excitatory synapses directly on motor neurons *of the same muscle*. This is a **monosynaptic** connection: nothing stands between sensory and motor neuron.
3. The motor neurons that reach threshold fire, and the quadriceps contracts.
4. A branch of the same Ia fibre excites an inhibitory **interneuron**, which releases glycine on the motor neurons of the opposing muscles, the hamstrings. Their activity is reduced. This is **reciprocal inhibition**, described by Charles Sherrington in the cat.

One stretch therefore does two things: it drives the stretched muscle and holds back its opponent. A single interneuron is enough to turn excitation into inhibition, as in other [neural circuits](../circuits-and-plasticity/neural-circuits.md).

![Left, the circuit in the left half of the spinal cord. A spindle in the quadriceps sends an Ia fibre into the back of the cord. It excites the motor neuron of the quadriceps and, through a branch, an inhibitory interneuron, which inhibits the motor neuron of the hamstrings. Right, delays on a time axis from 0 to 300 milliseconds: tendon tap to thigh muscle 28, withdrawal in a shin muscle 91 on average with a range of 65 to 137, button pressed on feeling pain 259](../../../figures/neuroscience/motor-systems/spinal-reflexes.svg)

## Negative feedback on length

The response opposes its cause: lengthening leads to shortening. This is [negative feedback](../../physiology/homeostasis/homeostasis-and-feedback.md). Suppose a load would lengthen a passive muscle by $D$, and that the reflex pulls it back by $G$ times the lengthening $x$ that remains. Then

$$
x = D - Gx \quad\Longrightarrow\quad x = \frac{D}{1+G}.
$$

With $G = 1$ the disturbance is halved; with $G = 0$ there is no reflex and $x = D$. The disturbance is reduced, not removed. The model leaves out the delay, and a delayed correction that is too strong can overshoot. This is one reason why the gain should not simply be as large as possible.

**Keeping the sensor taut.** If a muscle shortened by itself, its spindles would go slack and fall silent. They have their own supply, the **gamma motor neurons**, about $30\,\%$ of the motor neurons in the ventral horn. These contract the two ends of the thin fibres and keep the sensitive middle under tension. They add no significant force to the muscle, but they set how sensitive the sensor is.

## Worked example: is there time for the brain?

In five healthy men, about $1.8\unit{m}$ tall, the electrical response of a thigh muscle began $28.2 \pm 1.7\unit{ms}$ after a tap on the tendon. Assume a path of $0.65\unit{m}$ from the thigh to the cord and as much back, with both fibres conducting at $60\unit{m/s}$ (assumed round values):

$$
t = \frac{2\times 0.65\unit{m}}{60\unit{m/s}} \approx 22\unit{ms}.
$$

About $6\unit{ms}$ remain for the spindle, the synapse in the cord and the neuromuscular junction. That is room for a few steps, not many.

Now send the signal to the brain instead. From the lower cord to the cortex is roughly another $0.65\unit{m}$. Up and down at the same speed adds a further $22\unit{ms}$, so the answer could not begin before about $28 + 22 = 50\unit{ms}$. The observed response is too early to have passed through the cortex.

**A useful control.** When the same researchers tapped the *muscle* rather than the tendon, it responded after only $3.6\unit{ms}$. Twice the way to the cord cannot be covered in that time, so this was no reflex: the blow had excited the muscle fibres directly.

After a sudden, maintained stretch, later waves of activity follow the first one. They pass through more synapses, and some probably travel through the cortex. The later the response, the more it depends on what the person has been told to do.

## The withdrawal reflex

Step on something sharp and the leg is pulled up. The **withdrawal reflex** differs from the stretch reflex in almost every part.

- The stimulus is strong and usually painful, and the main receptors are in the skin.
- The path is **polysynaptic**: it has several interneurons in series.
- Many muscles act together, chosen so that the limb moves away.
- In a standing animal or person the other leg must take the weight. Interneurons whose axons cross the midline can excite the extensors there. This is the *crossed extensor reflex*.

In one study of $22$ people, short trains of electrical pulses to the sole made a shin muscle contract after $65$ to $137\unit{ms}$, with a mean of $91\unit{ms}$. That is about three times the delay of the knee jerk. The path is longer, but the difference also reflects additional synapses and the need to add up several pulses. Pressing a button on feeling the pain of a weaker pulse train took $259\unit{ms}$ on average in the six people tested, almost three times as long as the reflex. So the muscle is active before the person can act on the pain.

The reflex is not simply a measure of pain. The current that evoked it was several times the current at which pain began. When a pressure block had silenced mainly the thick, fast touch fibres, the reflex vanished although most people still felt pain at the same current. Which fibres matter most is still debated.

## A reflex is adjustable

The arc in a textbook diagram looks like a fixed wire. In the living cord its strength changes from moment to moment.

- **Tendon organs** report force through Ib fibres. At rest they inhibit the motor neurons of their own muscle through an interneuron. In cat preparations producing the rhythm of walking, the effect on extensor muscles turns into *excitation*. In walking people this reversal was found in only some of those tested.
- **Presynaptic inhibition** reduces the transmitter released by the Ia ending, so the same stretch has less effect.
- **Renshaw cells** are excited by branches of motor axons and inhibit the motor neurons in return.
- **The brain** acts on all these interneurons through descending pathways.

Even training leaves a trace. People rewarded over many sessions for a larger or smaller version of the reflex, evoked by an electrical pulse to the nerve, could change its size; about $80\,\%$ succeeded.

## What a tendon tap reveals

A clinician who taps a tendon tests the whole arc at one level of the cord. A missing response can point to a fault in the spindle fibres, the nerve, the cord at that level or the muscle. If the descending pathways are damaged, tendon reflexes may be weak at first and become exaggerated later. The size of the response varies widely among healthy people, so a difference between the two sides tells more than the size alone.

## Common mistakes and limits

- **"The tendon is the sensor."** Tapping it stretches the muscle, and the spindles inside the muscle respond.
- **"The hamstrings relax because they are told to by the brain."** Reciprocal inhibition is wired within the cord, though the brain can change it.
- **"All reflexes have one synapse."** The Ia connection is the well-known exception; most spinal paths contain interneurons.
- **"Reflexes cannot be influenced."** Attention, posture, task and training alter them.
- **"The brain is not informed."** Branches of the same sensory fibres send the news upwards. It arrives while the response is under way or after it.
- Much of the detailed wiring comes from cats, often without a working cortex. In people it has to be inferred from indirect tests.

## Place in the wiki

The output stage is described in [Motor units](motor-units.md) and the reasoning about excitation and inhibition in [Neural circuits](../circuits-and-plasticity/neural-circuits.md). *Motor cortex and descending pathways* shows how the brain uses and controls these circuits, and *Nociception and pain* follows the message of the sharp object to the brain.
