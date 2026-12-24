---
id: physiology/cardiovascular-physiology/cardiac-output
title: "Cardiac output and its determinants"
summary: "Cardiac output as heart rate times stroke volume, and how preload, afterload and contractility, including the Frank–Starling relation, set stroke volume."
prerequisites: [physiology/cardiovascular-physiology/cardiac-cycle]
tags: [physiology, heart, cardiac-output, stroke-volume, preload, afterload, contractility, frank-starling]
aliases: [gittata cardiaca, legge di Frank-Starling, "precarico, postcarico e contrattilità"]
references:
  - title: "Left ventricular function: time-varying elastance and left ventricular aortic coupling"
    author: "K. R. Walley"
    url: "https://doi.org/10.1186/s13054-016-1439-6"
    license: "CC-BY-4.0"
    note: "End-systolic line, ventricular function curves, effects of preload, afterload, contractility and diastolic stiffness, coupling to the arteries, healthy against failing heart."
  - title: "Volume and its relationship to cardiac output and venous return"
    author: "S. Magder"
    url: "https://doi.org/10.1186/s13054-016-1438-7"
    license: "CC-BY-4.0"
    note: "Venous return equation, gradient of 4 to 8 mmHg, stressed volume, small part of Frank-Starling in exercise, up to fivefold rise of output."
  - title: "The Frank–Starling Law: a jigsaw of titin proportions"
    author: "V. Sequeira, J. van der Velden"
    url: "https://doi.org/10.1007/s12551-017-0272-8"
    license: "CC-BY-4.0"
    note: "Stretch raises the calcium sensitivity of the filaments; role of titin; filament spacing now seen as secondary."
  - title: "The Pathophysiology and Management of Hemorrhagic Shock in the Polytrauma Patient"
    author: "A. Fecher, A. Stimpson, L. Ferrigno, T. H. Pohlman"
    url: "https://doi.org/10.3390/jcm10204793"
    license: "CC-BY-4.0"
    note: "Resting cardiac output of 5 to 6 L/min, oxygen consumption about 250 mL/min, oxygen content of arterial blood."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A bus line can carry more people in two ways: send more buses, or put more passengers on each. The heart has the same two choices. The volume of blood that one ventricle pumps in a minute, the **cardiac output**, is the number of beats per minute multiplied by the volume of each. Behind this simple product lies a subtler question. How does a muscular bag, even without instructions from the nerves, "decide" how much to eject at each beat? The answer depends on how full it is, how hard it is to empty, and how strongly it contracts.

## Definition

$$
CO = HR \times SV,
$$

where $HR$ is the **heart rate** (beats per minute) and $SV$ the **stroke volume** (litres per beat), so $CO$ is in litres per minute. The left and right ventricles are in series, so over any period longer than a few beats their outputs are practically equal; "cardiac output" means the output of *one* of them, not the sum.

With 75 beats a minute and $90\unit{mL}$ per beat, as in [the cardiac cycle](cardiac-cycle.md),

$$
CO = 75\unit{min^{-1}} \times 0.090\unit{L} = 6.8\unit{L/min}.
$$

Typical resting values are quoted as about $5$ to $6\unit{L/min}$. They vary with body size, age and the way of measuring, and clinicians often divide by body surface area to get the **cardiac index**.

### Measuring it with oxygen

Nobody can count litres in the aorta directly, but blood carries a tracer: oxygen. If the body uses $\dot V_{\mathrm{O_2}}$ of oxygen each minute, and each litre of blood gives up the difference between its arterial content $C_a$ and its mixed venous content $C_v$, conservation of oxygen requires

$$
\dot V_{\mathrm{O_2}} = CO\,(C_a - C_v) \quad\Longrightarrow\quad CO = \frac{\dot V_{\mathrm{O_2}}}{C_a - C_v}.
$$

This is **Fick's principle**. With $250\unit{mL/min}$ used, $C_a = 200$ and $C_v = 150\unit{mL}$ of oxygen per litre of blood, $CO = 250/50 = 5\unit{L/min}$.

## Three things that set stroke volume

**Preload** is the stretch of the heart muscle just before it contracts. In practice it is described by the end-diastolic volume, or by the filling pressure. A heart that has filled more ejects more. This is the **Frank–Starling relation**. It happens within the muscle itself, without nerves or hormones: when the filaments are stretched, they respond more strongly to the same amount of calcium, and more cross-bridges form. The giant protein titin, a spring that runs along the filaments, seems to pass on the stretch. Older explanations gave the main role to filaments moving closer together; this is now thought to be secondary, and the details are still debated.

**Afterload** is what the muscle must work against while it shortens. It is usually represented by the arterial pressure during ejection. The higher it is, the sooner the shortening stops, and the more blood stays behind.

**Contractility** is the strength of the contraction at a *given* stretch and a *given* load. Noradrenaline and adrenaline raise it by making more calcium available in each beat.

## Deriving stroke volume

The cardiac cycle page describes the contracting ventricle as a spring. At the end of ejection its pressure lies on the line of greatest stiffness,

$$
P_\text{es} = E\,(ESV - V_0),
$$

where $ESV$ is the end-systolic volume, $V_0$ the volume at which no pressure is developed, and the **elastance** $E$ measures contractility. The arteries can be summarised in the same way. The more blood is ejected into them, the higher their pressure at the end of ejection:

$$
P_\text{es} = E_a\,SV .
$$

$E_a$, the *effective arterial elastance*, grows when the vessels are constricted or stiff, and so measures afterload. Now insert $ESV = EDV - SV$ and equate the two pressures:

$$
E\,(EDV - SV - V_0) = E_a\,SV
\;\;\Longrightarrow\;\;
E\,(EDV - V_0) = (E + E_a)\,SV ,
$$

$$
\boxed{SV = \frac{E}{E + E_a}\,(EDV - V_0)}
$$

All three determinants appear, one symbol each. *Dimensions:* the two elastances, in $\mathrm{mmHg/mL}$, cancel, and a volume remains.

### Worked example

Take $EDV = 138\unit{mL}$, $V_0 = 7\unit{mL}$, $E = 2.8$ and $E_a = 1.3\unit{mmHg/mL}$, round values close to those of a healthy resting adult. Then

$$
SV = \frac{2.8}{4.1} \times 131 = 89\unit{mL}, \qquad P_\text{es} = 1.3 \times 89 = 116\unit{mmHg}.
$$

Change one thing at a time:

| change | $SV$ | effect | pressure $P_\text{es}$ |
|---|---|---|---|
| preload: $EDV$ up by $20\unit{mL}$ | $103\unit{mL}$ | $+15\,\%$ | $134\unit{mmHg}$ |
| afterload: $E_a$ up by $30\,\%$ | $82\unit{mL}$ | $-9\,\%$ | $138\unit{mmHg}$ |
| contractility: $E$ up by $50\,\%$ | $100\unit{mL}$ | $+12\,\%$ | $130\unit{mmHg}$ |

![Top, three computed pressure–volume loops, each compared with the dashed resting beat. More preload: the loop is wider to the right, stroke volume rises from 89 to 103 millilitres. More afterload: taller and narrower, 82 millilitres. Stronger contraction: the line on which loops end is steeper and the loop extends to the left, 100 millilitres. Bottom, computed stroke volume against filling pressure: all curves rise steeply, then flatten; that of a stronger heart lies above the normal curve and that of a weak heart well below.](../../../figures/physiology/cardiovascular-physiology/cardiac-output.svg)

Of the extra $20\unit{mL}$ of filling, only $14$ are ejected here, because the larger stroke also raises the pressure. If arterial pressure stayed fixed, $ESV$ would not change and all $20\unit{mL}$ would leave: a beat returns what it receives.

**Limits of the formula.** If $E \to \infty$, the ventricle empties down to $V_0$. If $E_a \to \infty$, a closed artery, nothing leaves. If $E \gg E_a$, contractility hardly matters any more. This last case is roughly why strengthening an already healthy heart adds little output, while in a weak heart both a stronger contraction and a lower afterload help a lot.

## The function curve

Clinicians know the filling pressure more often than the volume. A relaxed ventricle is easy to fill at first and then becomes stiff, limited also by the pericardium. Plotted against filling pressure, stroke volume therefore rises steeply and then flattens (lower part of the figure). Two consequences follow. On the flat part, more filling adds pressure but little flow. And a stiff ventricle, which holds less blood at the same pressure, ejects less even if its contraction is normal.

## The heart pumps what comes back

A heart cannot pump more than it receives. In the steady state cardiac output equals **venous return**, which is driven by a small pressure difference:

$$
VR = \frac{P_\text{ms} - P_\text{ra}}{R_v}.
$$

Here $P_\text{ra}$ is the pressure in the right atrium and $R_v$ the resistance to venous return. $P_\text{ms}$, the *mean systemic filling pressure*, is the pressure that blood exerts by stretching the small veins, which hold most of it. The difference is only about 4 to $8\unit{mmHg}$. With $6\unit{mmHg}$ and $R_v = 1\unit{mmHg\,min/L}$, the flow is $6\unit{L/min}$.

Haemorrhage lowers $P_\text{ms}$ and hence the output of a perfectly healthy heart. Constriction of the veins raises it. The Frank–Starling relation is what matches the two sides. If the right ventricle pumps a little more for some beats, the left receives more, is stretched, and pumps more as well. Without this match, an imbalance of $1\unit{mL}$ per beat would move $75\unit{mL}$ of blood into the lungs every minute.

## Exercise

During hard exercise healthy young men can increase cardiac output about fivefold. As an illustration, let the rate go from 75 to 180 and the stroke volume from 90 to $110\unit{mL}$: the output becomes $180 \times 0.110 = 19.8\unit{L/min}$, nearly three times $6.8$. Of this factor of $2.9$, the rate supplies $2.4$ and the stroke volume $1.2$. Meanwhile the pressure in the right atrium hardly changes, so stretch is not the main cause. Higher rate, stronger contraction and vessels that open in working muscles, so that blood returns more easily, act together.

## Misconceptions and limits

- **"A faster heart always pumps more."** A higher rate shortens filling. If venous return does not rise as well, each beat becomes smaller and the output changes little.
- **"Cardiac output is set by the heart."** In health it is set largely by the circulation, through venous return. The heart becomes the limit when it is weak or cannot fill.
- **"Frank–Starling means greater contractility."** A stretched heart moves *along* its curve. A change of contractility moves it to *another* curve.
- **"High blood pressure means high output."** Pressure depends on output *and* resistance. A constricted circulation can have normal pressure and poor flow.
- **"Overstretching makes the normal heart fall off the curve."** In the intact heart the curve flattens, since filling is limited by stiffness.
- The end-systolic line is only approximately straight, and the arterial elastance is a summary of resistance, stiffness and heart rate, not a property of the aorta alone.

## Place in the wiki

This page completes [the cardiac cycle](cardiac-cycle.md). [Cardiac pacemaking and conduction](cardiac-conduction-and-pacemaking.md) explains how nerves change the rate. *Haemodynamics* treats the resistance of the vessels, and *Regulation of arterial blood pressure* the reflexes that adjust rate, contractility and veins together. *Pathophysiology of heart failure* and *Shock* describe what happens when output no longer meets the need.
