---
id: physiology/cardiovascular-physiology/electrocardiogram-waves
title: "The electrocardiogram"
summary: "How the electrical activity of the heart produces the P wave, QRS complex and T wave recorded at the body surface."
prerequisites: [physiology/cardiovascular-physiology/cardiac-conduction-and-pacemaking]
tags: [physiology, heart, electrocardiogram, qrs-complex, einthoven, cardiac-vector, repolarisation]
aliases: [elettrocardiogramma, ECG, "onda P, complesso QRS e onda T"]
references:
  - title: "Electrocardiography"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Electrocardiography"
    license: "CC-BY-SA-4.0"
    note: "Electrodes and leads, paper scale, sign rules for waves of excitation and recovery, recovery starting in the epicardium, PR limits, axis range, history."
  - title: "The Effect of Obesity on Repolarization and Other ECG Parameters"
    author: "I. A. Dykiert, K. Kraik, L. Jurczenko, P. Gać, R. Poręba, M. Poręba"
    url: "https://doi.org/10.3390/jcm13123587"
    license: "CC-BY-4.0"
    note: "Mean P, PQ, QRS and QT durations, heart rate and QRS axis in the control group (69 adults, BMI up to 25; some had hypertension or other illness), Table 4."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Stand outside a stadium during a match. You see no player and no ball, but from the roar, its loudness and the side it comes from you can tell a good deal about the game. The **electrocardiogram** (ECG) listens to the heart in this way. Electrodes on the skin, centimetres from the nearest heart cell, pick up a signal of about a millivolt, and from its shape one can read when the atria are excited, when the ventricles are, how long the wave took to pass from one to the other, and in which direction it went.

## Why the skin has a voltage

An excited heart cell is positive inside, and the fluid just outside it is negative compared with the fluid around a cell still at rest. As long as *all* cells are at rest, or *all* are excited, the fluid outside has the same potential everywhere and there is nothing to record. A voltage appears only while a **boundary** exists between excited and resting muscle. Current then flows in the body fluids from the resting side to the excited side, and a little of it reaches the skin.

Each piece of the boundary acts as a small electric dipole. Added together, they form one arrow, the **cardiac vector**. It points from excited towards resting muscle, that is, in the direction in which the wave is travelling. Its length depends on how much muscle is changing state at that moment, which is why the thick ventricles give a tall signal and the thin atria a small one. Opposite parts of a wave that spreads both ways cancel, so the ECG shows only what is left over.

Two sign rules follow:

- a wave of *excitation* moving **towards** the positive electrode gives an **upward** deflection, and moving away, a downward one;
- a wave of *recovery* has its charges reversed, so it gives a **downward** deflection when it moves towards the electrode and an **upward** one when it moves away.

## The waves, one by one

![Top: one computed beat on ECG paper. A small P wave, a flat stretch, the sharp QRS complex with small Q, tall R and small S, a flat ST segment and a broad T wave; bars show PR 156, QRS 100 and QT 385 milliseconds. Bottom left: action potentials of an inner cell of the ventricular wall and of an outer one that starts later and ends earlier; their difference is a narrow upward R and a broad upward T. Bottom right: a triangle with right arm, left arm and left leg at its corners; one arrow pointing down and to the left side of the body projects onto the sides as lead I +0.6, lead II +0.9 and lead III +0.3 millivolt.](../../../figures/physiology/cardiovascular-physiology/ecg-waves.svg)

The route is the one described under [cardiac pacemaking and conduction](cardiac-conduction-and-pacemaking.md).

1. **P wave.** Excitation spreads from the sinoatrial node through both atria. The firing of the node itself is far too small to be seen.
2. **The flat part after P.** The atria are fully excited, and the wave creeps through the atrioventricular node and then runs down the bundle and its branches. So few cells are involved that the skin shows nothing.
3. **QRS complex.** Excitation spreads through the ventricles. The septum is excited first, from its left side, which often gives a small initial **Q** in leads that look from the left. Then the thick left wall dominates and gives the tall **R**. The parts near the base come last and may leave a small **S**. By definition Q is a downward wave *before* the first upward one, R any upward wave, and S a downward wave after an R. Many normal beats lack one of them.
4. **ST segment.** All ventricular cells are on the plateau of their action potential. No boundary, no voltage: the line is flat.
5. **T wave.** The ventricles recover.

The recovery of the atria makes a small wave too, but it is mostly buried under the QRS.

| interval | what it measures | mean in 69 adults |
|---|---|---|
| P | spread through the atria | $102\unit{ms}$ |
| PR (start of P to start of QRS) | from atria to ventricles | $156\unit{ms}$ |
| QRS | spread through the ventricles | $100\unit{ms}$ |
| QT (start of QRS to end of T) | excitation *and* recovery of the ventricles | $385\unit{ms}$ |

The means come from the control group of a Polish study, 56 women and 13 men with a mean age of 59 and a mean heart rate of 68 per minute. They were not all healthy: 39 % had high blood pressure. Individuals differ by tens of milliseconds, and limits differ between sources. A PR interval of 120 to $200\unit{ms}$ is usually called normal, and a QRS above $120\unit{ms}$ wide. QT shortens as the rate rises, so it has to be corrected for rate before it is compared.

## Why the T wave is upright

Recovery is the opposite of excitation. If the cells recovered in the same order in which they were excited, every charge would be reversed and T would point the other way from R. In most leads of a healthy heart, however, T and R point the *same* way.

The explanation is in the order. The outer (epicardial) cells of the wall are excited last, but their action potential is shorter, so they recover *first*. The wave of recovery runs backwards, from outside to inside. Reversed charge and reversed direction cancel: minus times minus is plus.

The lower left part of the figure shows this with two model cells. The inner one fires at $40\unit{ms}$ and recovers at $340$; the outer one fires at $75$ and recovers at $305$. Their difference is positive during both events. The model also shows why T is low and broad: cells switch on within a few milliseconds but switch off slowly. **Check.** Give both cells the same duration, $300\unit{ms}$. The outer one then recovers at $375$, after the inner one, and T turns upside down.

The real pattern also involves differences between the apex and the base of the heart, and how much each contributes in people is still discussed.

## Leads

A **lead** is a voltage between two points, taken with a fixed sign. The three classical limb leads use the right arm, the left arm and the left leg, whose potentials we call $V_R$, $V_L$ and $V_F$:

$$
\text{I} = V_L - V_R, \qquad \text{II} = V_F - V_R, \qquad \text{III} = V_F - V_L .
$$

Adding the first and the third makes $V_L$ disappear:

$$
\text{I} + \text{III} = (V_L - V_R) + (V_F - V_L) = V_F - V_R = \text{II} .
$$

This is **Einthoven's law**. It holds at every instant, whatever the heart does, so a recording that violates it has an error.

The standard ECG has **12 leads from 10 electrodes**. Three more leads (aVR, aVL, aVF) are combinations of the same limb electrodes and look in other directions within the frontal plane. Six electrodes on the chest (V1 to V6) look in the horizontal plane. One electrode serves only as electrical ground.

### Worked example: finding the direction

In Einthoven's approximation the three limb points form an equilateral triangle around the heart. Angles are measured clockwise from the direction of the left arm, so that lead I lies at $0^\circ$, II at $60^\circ$ and III at $120^\circ$. A vector of size $M$ at angle $\theta$ gives in each lead its projection:

$$
\text{I} = M\cos\theta, \qquad \text{III} = M\cos(120^\circ - \theta) = M\left(-\tfrac12\cos\theta + \tfrac{\sqrt3}{2}\sin\theta\right).
$$

Replace $M\cos\theta$ by I in the second equation and solve for $M\sin\theta$:

$$
M\sin\theta = \frac{\text{I} + 2\,\text{III}}{\sqrt 3}.
$$

Suppose that the net height of the QRS, upward minus downward parts, is $+0.6\unit{mV}$ in lead I and $+0.3\unit{mV}$ in lead III. Then $M\cos\theta = 0.6$ and $M\sin\theta = 1.2/1.732 = 0.693\unit{mV}$, so

$$
\tan\theta = 1.155, \qquad \theta = 49^\circ, \qquad M = \sqrt{0.6^2 + 0.693^2} = 0.92\unit{mV}.
$$

**Check with lead II.** The projection is $0.92\cos(60^\circ - 49^\circ) = 0.90\unit{mV}$, and Einthoven's law gives $0.6 + 0.3 = 0.9$. The mean direction, called the **electrical axis**, points down and to the left side of the body, as the position and the thicker wall of the left ventricle suggest. The usual normal range, about $-30^\circ$ to $+90^\circ$ or a little more, is wide.

## Reading the paper

At the common speed of $25\unit{mm/s}$, one small square ($1\unit{mm}$) lasts $0.04\unit{s}$ and one large square ($5\unit{mm}$) $0.2\unit{s}$. Vertically $10\unit{mm}$ stand for $1\unit{mV}$. If two R peaks are four large squares apart, one beat takes $0.8\unit{s}$ and the rate is $60/0.8 = 75$ per minute. In general, the rate is 300 divided by the number of large squares.

## Misconceptions and limits

- **"The ECG shows the heartbeat."** It shows the electrical command. In *pulseless electrical activity* the trace has complexes while the heart pumps no useful amount of blood.
- **"T is a second contraction"**, or **"QRS is the contraction."** Both are electrical. The ventricle contracts mainly between QRS and the end of T.
- **"A flat line between waves means that the cells are at rest."** During ST they are all excited. Flat means *no difference*.
- **"Each lead looks at a separate piece of the heart."** Every lead sees the whole heart, from its own angle, though chest leads weigh nearby muscle more.
- One arrow is a simplification. The heart is not a point, the body is neither uniform nor a triangle, and electrode position, breathing and body build change the trace. A normal ECG does not exclude disease, and a deviation from average values is not a diagnosis.

## Place in the wiki

The ECG makes visible the wave of [cardiac pacemaking and conduction](cardiac-conduction-and-pacemaking.md) and supplies time marks for *The cardiac cycle*: the atria contract after P, the ventricles after the start of QRS. *Action potential* and *Resting membrane potential* explain the voltages of single cells. *Cardiac output and its determinants* deals with what the ECG cannot show, the blood pumped.
