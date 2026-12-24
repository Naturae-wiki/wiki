---
id: physiology/cardiovascular-physiology/cardiac-conduction-and-pacemaking
title: "Cardiac pacemaking and conduction"
summary: "How pacemaker cells of the sinoatrial node fire spontaneously and how excitation spreads through the atria, the atrioventricular node and the ventricles."
prerequisites: [physiology/cell-physiology/resting-membrane-potential, anatomy/cardiorespiratory-system/heart-anatomy]
tags: [physiology, heart, sinoatrial-node, pacemaker, conduction-system, action-potential, heart-rate]
aliases: [sistema di conduzione del cuore, attività pacemaker cardiaca, automatismo cardiaco]
references:
  - title: "Dual Activation of Phosphodiesterase 3 and 4 Regulates Basal Cardiac Pacemaker Function and Beyond"
    author: "T. M. Vinogradova, E. G. Lakatta"
    url: "https://doi.org/10.3390/ijms22168414"
    license: "CC-BY-4.0"
    note: "Diastolic depolarisation, membrane and calcium clocks, cell capacitance 30 to 70 pF, absence of the inward rectifier current, role of cAMP."
  - title: "The Atrioventricular Conduction Axis Revisited for the 21st Century"
    author: "D. Sanchez-Quintana, A. C. Cook, Y. Macias, D. E. Spicer, R. H. Anderson"
    url: "https://doi.org/10.3390/jcdd10110471"
    license: "CC-BY-4.0"
    note: "Atrioventricular node and its slow and fast inputs, insulation of the axis, bundle branches, right bundle in the moderator band."
  - title: "The Anatomy, Development, and Evolution of the Atrioventricular Conduction Axis"
    author: "R. H. Anderson, S. Mori, D. E. Spicer, D. Sanchez-Quintana, B. Jensen"
    url: "https://doi.org/10.3390/jcdd5030044"
    license: "CC-BY-4.0"
    note: "Node at the apex of the triangle of Koch, passage through the membranous septum, three fascicles of the left branch, the single normal route."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Cut every nerve to a heart and it goes on beating. The beat is born inside the organ, in a patch of specialised muscle cells high in the right atrium, the **sinoatrial node** (also *sinuatrial* or *sinus node*). Each of its cells works like a slowly filling tank with a siphon: the level creeps up by itself, reaches a mark, empties at once, and the filling starts again. No one has to give a signal. Neighbouring cells of the heart, which would otherwise stay quiet, are set off by the node and set off their neighbours in turn, so that one spark becomes a wave through the whole heart.

Two questions follow. What fills the tank? And what route does the wave take, so that the atria contract first and the ventricles after them?

## A voltage that never rests

An ordinary muscle cell of the ventricle has a steady [resting potential](../cell-physiology/resting-membrane-potential.md), held close to the potassium equilibrium by channels that let potassium out. It waits there until a neighbour excites it.

Pacemaker cells largely lack that particular potassium current (the *inward rectifier*, $I_\text{K1}$). Nothing clamps their voltage, and after each beat it drifts upwards. This drift is the **diastolic depolarisation**. When it reaches the **threshold**, an action potential follows.

One cycle runs like this:

1. **After repolarisation** the voltage is at its lowest. The potassium channels that ended the last beat are closing, so the outward pull fades.
2. **Early drift.** The negative voltage itself opens **HCN channels**, which carry the "funny" current $I_\text{f}$, a mostly sodium inward leak. Most voltage-gated channels open on depolarisation; these open on hyperpolarisation, hence the name.
3. **Late drift.** Calcium channels of the T-type and L-type begin to open. At the same time the cell's internal store releases small puffs of calcium. An exchanger in the membrane expels each calcium ion in return for three sodium ions, which brings one net positive charge in and speeds the drift.
4. **Upstroke.** L-type calcium channels open in large numbers. The upstroke is carried mainly by calcium and is slower than the sodium upstroke of atrial and ventricular muscle.
5. **Repolarisation.** Calcium channels inactivate, delayed potassium channels open, and the voltage falls back to step 1.

Steps 2 and 3 are often described as two coupled clocks, one in the membrane and one in the calcium store. How much each contributes in humans, and how important $I_\text{f}$ is for changing the rate, is still debated.

![Left: schematic front section of the heart. Excitation starts at the sinoatrial node, 0 ms, spreads by dashed arrows through both atria, reaches the atrioventricular node at about 60 ms, leaves it by the atrioventricular bundle at about 140 ms, and runs down both sides of the septum to the Purkinje network at about 180 ms; a thick line marks the fibrous plate that does not conduct. Right: computed pacemaker voltages over two seconds. A steep drift gives 109 beats per minute, a medium one 75, a slower drift from a lower start 46.](../../../figures/physiology/cardiovascular-physiology/cardiac-pacemaking.svg)

## Rate from slope: a small model

Let the drift be a straight line from the lowest voltage $V_\text{min}$ to the threshold $V_\text{th}$ with slope $s$, and let the action potential itself take a time $T_\text{AP}$. One cycle lasts

$$
T = T_\text{AP} + \frac{V_\text{th} - V_\text{min}}{s}, \qquad \text{rate} = \frac{60\unit{s}}{T}\ \text{per minute}.
$$

Use round, illustrative values: $V_\text{min} = -60\unit{mV}$, $V_\text{th} = -40\unit{mV}$, $T_\text{AP} = 0.30\unit{s}$.

- **At rest**, with $s = 40\unit{mV/s}$, the drift lasts $20/40 = 0.50\unit{s}$. Then $T = 0.80\unit{s}$ and the rate is $75$ per minute.
- **More sympathetic drive.** Noradrenaline acts through Gs and cyclic AMP and makes the drift steeper. With $s = 80\unit{mV/s}$ the drift takes $0.25\unit{s}$, $T = 0.55\unit{s}$ and the rate is $109$.
- **More vagal drive.** Acetylcholine lowers cyclic AMP and also opens potassium channels. The drift flattens *and* starts lower. With $V_\text{min} = -65\unit{mV}$ and $s = 25\unit{mV/s}$ it takes $1.0\unit{s}$, $T = 1.3\unit{s}$ and the rate is $46$.

**Limits.** Doubling the slope did not double the rate, because $T_\text{AP}$ stayed fixed; however steep the drift, this model can never exceed $60/0.30 = 200$ per minute. (In a real cell the action potential also shortens at high rates.) If $s \to 0$, the cycle becomes infinitely long: the pacemaker stops.

## Worked example: how small is the pacemaker current?

To change the voltage of a membrane of capacitance $C$ at a rate $s$ takes a net current $I = Cs$. Sinoatrial cells have a capacitance of about 30 to $70\unit{pF}$. With $C = 50\unit{pF}$ and the resting slope of $0.040\unit{V/s}$,

$$
I = (50\times10^{-12}\unit{F})(0.040\unit{V/s}) = 2.0\times10^{-12}\unit{A} = 2\unit{pA}.
$$

One elementary charge is $1.6\times10^{-19}\unit{C}$, so this is about $12$ million ions a second, or $6$ million in one drift. The unit is right: farad times volt is coulomb, and coulomb per second is ampere. Two picoamperes are a tiny *difference* between larger inward and outward currents, so a slight change in either is enough to alter the heart rate.

## The route of the wave

Cardiac cells are joined by gap junctions at their [intercalated discs](../../anatomy/tissues/muscle-tissue.md). Current flows from an excited cell into the next, brings it to threshold, and so on. Speed depends on the cells: wide, well-coupled cells with many sodium channels conduct fast; thin, poorly coupled ones conduct slowly.

1. **Atria.** From the node the wave crosses the right atrium and, by muscular bridges, the left, at roughly $0.6$ to $1.2\unit{m/s}$. The atria contract.
2. **Atrioventricular (AV) node.** The [fibrous skeleton](../../anatomy/cardiorespiratory-system/heart-anatomy.md) between atria and ventricles does not conduct. In the normal heart one path crosses it, and it starts at this node, in the lower part of the atrial septum. Its small, weakly coupled cells conduct at only $0.02$ to $0.05\unit{m/s}$. The delay, about 60 to $80\unit{ms}$, gives the atria time to empty into the ventricles.
3. **AV bundle** (*of His*). It passes through the membranous part of the septum and splits into a **right bundle branch**, a thin cord that reaches the right ventricle's outer wall through the moderator band, and a **left bundle branch**, a sheet that fans out in three groups of fibres. Fibrous sheaths insulate the branches, so the wave leaves them mainly at their ends. The left side of the septum is reached first.
4. **Purkinje fibres.** The branches end in a net under the inner surface of both ventricles. Bundle, branches and network conduct at about 1.3 to $3\unit{m/s}$, which delivers the wave to most of the inner surface almost together.
5. **Ventricular muscle.** From there the wave passes outwards through the wall at about $0.6$ to $1\unit{m/s}$.

### A time budget

Assume plausible path lengths and divide by speeds inside the ranges above:

| stage | path | speed | time |
|---|---|---|---|
| right atrium to AV node | $50\unit{mm}$ | $0.80\unit{m/s}$ | $63\unit{ms}$ |
| through the AV node | $3\unit{mm}$ | $0.04\unit{m/s}$ | $75\unit{ms}$ |
| bundle, branches, network | $100\unit{mm}$ | $2.5\unit{m/s}$ | $40\unit{ms}$ |
| ventricular wall | $10\unit{mm}$ | $0.70\unit{m/s}$ | $14\unit{ms}$ |

The sum is $192\unit{ms}$. The shortest stretch takes the longest time, because it is by far the slowest. **Check on the design:** without the fast network, a wave creeping $150\unit{mm}$ from cell to cell at $0.70\unit{m/s}$ would need over $210\unit{ms}$ to reach the far side of the ventricles, instead of about $55$. Ventricular muscle would then contract in sequence and squeeze blood from one region to another.

The wave dies out because every cell it has crossed is **refractory**, unable to fire again for a while. Once all are refractory, there is nowhere to go, and the heart waits for the next impulse from the node.

## Who leads?

Other parts of the conduction system can also drift to threshold: the region of the AV node, and the Purkinje fibres, more slowly still. In health they never get the chance, because the wave from the faster sinoatrial node excites them first and resets them. If the node fails or the wave is blocked, one of these *subsidiary pacemakers* can take over at a lower rate. The leader is simply the fastest.

## Misconceptions and limits

- **"Nerves make the heart beat."** They change the rate. The rhythm is the heart's own.
- **"The conduction system is made of nerve fibres."** It is made of modified heart muscle cells.
- **"The AV node is a faulty, slow wire."** Its delay is useful. When the atria fire too fast it also lets only part of the impulses through, which protects the ventricles.
- Many details of the pacemaker currents come from mice and rabbits, whose hearts beat much faster. The straight-line drift is a simplification: the real curve steepens near threshold. The path lengths are estimates, and measured speeds vary with method and region.

## Place in the wiki

*Action potential* and *Ion channels* give the general theory behind the upstroke. *The electrocardiogram* records the wave described here from the skin. *Receptors and second messengers* explains cyclic AMP. *The cardiac cycle* follows the mechanical events that each excitation starts, and *Cardiac output and its determinants* shows what the heart rate is worth in blood pumped.
