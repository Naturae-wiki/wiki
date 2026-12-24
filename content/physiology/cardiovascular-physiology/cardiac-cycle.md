---
id: physiology/cardiovascular-physiology/cardiac-cycle
title: "The cardiac cycle"
summary: "The sequence of pressure, volume and valve events in the heart during one beat, from filling through contraction and ejection to relaxation."
prerequisites: [anatomy/cardiorespiratory-system/heart-anatomy, physiology/cardiovascular-physiology/cardiac-conduction-and-pacemaking]
tags: [physiology, heart, cardiac-cycle, systole, diastole, pressure-volume-loop, ejection-fraction]
aliases: [ciclo cardiaco, sistole e diastole, ansa pressione-volume]
references:
  - title: "Cardiac cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cardiac_cycle"
    license: "CC-BY-SA-4.0"
    note: "Length of the cycle, the two isovolumic phases, inflow and ejection, role of atrial contraction."
  - title: "Cardiac Time Intervals by Tissue Doppler Imaging M-Mode: Normal Values and Association with Established Echocardiographic and Invasive Measures of Systolic and Diastolic Function"
    author: "T. Biering-Sørensen, R. Mogelvang, M. C. de Knegt, F. J. Olsen, S. Galatius, J. S. Jensen"
    url: "https://doi.org/10.1371/journal.pone.0153636"
    license: "CC-BY-4.0"
    note: "Mean duration of isovolumic contraction, ejection and isovolumic relaxation in 974 healthy adults, by sex and age."
  - title: "Closing the loop: modelling of heart failure progression from health to end-stage using a meta-analysis of left ventricular pressure-volume loops"
    author: "D. R. Warriner, A. G. Brown, S. Varma, P. J. Sheridan, P. Lawford, D. R. Hose, A. Al-Mohammad, Y. Shi"
    url: "https://doi.org/10.1371/journal.pone.0114153"
    license: "CC-BY-4.0"
    note: "Pooled left ventricular volumes, ejection fraction and maximal elastance of healthy people; a two-element model of the circulation."
  - title: "Left ventricular function: time-varying elastance and left ventricular aortic coupling"
    author: "K. R. Walley"
    url: "https://doi.org/10.1186/s13054-016-1439-6"
    license: "CC-BY-4.0"
    note: "Phases of the pressure-volume loop, elastance, loop area as stroke work."
  - title: "Echocardiographic Assessment of Atrial Function: From Basic Mechanics to Specific Cardiac Diseases"
    author: "K. Inoue, H. Kawakami, Y. Akazawa, H. Higashi, T. Higaki, O. Yamaguchi"
    url: "https://doi.org/10.3390/jcdd9030068"
    license: "CC-BY-4.0"
    note: "The atrium as reservoir, conduit and booster pump; loss of the pump function in atrial fibrillation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Imagine a rubber bulb with two flaps, one that lets liquid in and one that lets it out. Squeeze it: the inlet flap slams, the pressure climbs, and when it exceeds the pressure in the outlet pipe the second flap opens and liquid leaves. Let go: the outlet shuts, the pressure falls, the inlet opens and the bulb refills. The heart does this with each beat. Nothing has to operate the flaps. **Valves open and close because the pressure on one side becomes higher than on the other**, and the whole sequence can be worked out from that single rule.

At rest one beat lasts about $0.8\unit{s}$, with 70 to 75 beats a minute. The time during which the ventricles contract is called **systole**, the time during which they relax and fill **diastole**. This page follows the left side. The right side goes through the same steps, nearly together with the left, at much lower pressures.

## The five phases

The figure starts just before the ventricle contracts. Its curves come from a small computer model, adjusted so that volumes, arterial pressures and durations match typical measured ones.

![Left: computed curves for the left heart over one 0.8 second beat. Ventricular pressure stays under 10 mmHg while filling, shoots up in phase 2, follows aortic pressure between about 80 and 120 mmHg in phase 3, and collapses in phase 4; atrial pressure stays between 4 and 11. Ventricular volume falls from 139 to 48 mL during phase 3. Bars show the mitral valve open in phases 5 and 1, the aortic valve in phase 3, neither in phases 2 and 4. Right: the same beat as a pressure–volume loop, filling along the bottom, rising on the right, ejecting along the top, falling on the left.](../../../figures/physiology/cardiovascular-physiology/cardiac-cycle.svg)

1. **Atrial contraction.** The wave from the [sinoatrial node](cardiac-conduction-and-pacemaking.md) crosses the atria, and they contract. The mitral valve is already open and the ventricle mostly full; the atrium adds a last portion.
2. **Isovolumic contraction.** Excitation reaches the ventricle, and its wall tightens. As soon as ventricular pressure exceeds atrial pressure, the **mitral valve** shuts. The aortic valve is still shut too, because aortic pressure is far higher. With both doors closed the volume cannot change, so the pressure shoots up.
3. **Ejection.** When ventricular pressure passes aortic pressure, the **aortic valve** opens. Blood leaves quickly at first, then more slowly. The elastic aorta takes in blood faster than it can pass it on, so its pressure rises as well.
4. **Isovolumic relaxation.** The muscle relaxes, ventricular pressure falls below aortic pressure, and the aortic valve shuts. Again both valves are closed. The volume stays put while the pressure plunges.
5. **Passive filling.** Once ventricular pressure is lower than atrial pressure, the mitral valve opens. Blood that has collected in the atrium during systole rushes in, then the flow slows until the next atrial beat.

Closing valves set blood and walls vibrating. With a stethoscope one hears the closure of the mitral and tricuspid valves as the **first heart sound**, at the start of systole, and that of the aortic and pulmonary valves as the **second**, at its end.

## How long each phase takes

Ultrasound measurements in 974 healthy adults gave the following averages, with women and men close together:

| phase | average duration |
|---|---|
| isovolumic contraction | about $35\unit{ms}$ |
| ejection | about $290\unit{ms}$ |
| isovolumic relaxation | about $93\unit{ms}$ (78 below age 40, 107 from age 60) |

They add up to $418\unit{ms}$. In a cycle of $800\unit{ms}$ this leaves $382\unit{ms}$ for filling. (The people measured had a mean rate of about 65 per minute, so their own filling time was longer.)

Now let the heart rate rise to 120 per minute, a cycle of $500\unit{ms}$. If the other phases kept their length, only $82\unit{ms}$ would remain to fill the ventricle. In reality they shorten somewhat, but the conclusion holds: **a faster heart pays mainly with filling time**. This is where the atria earn their keep. When atrial contraction is lost, as in atrial fibrillation, a ventricle at rest still fills passively, but it loses its booster pump.

## From volumes to numbers

The ventricle holds the **end-diastolic volume** (EDV) when full and the **end-systolic volume** (ESV) after ejection. The difference is the **stroke volume**, and its share of the full volume is the **ejection fraction**:

$$
SV = EDV - ESV, \qquad EF = \frac{SV}{EDV} .
$$

**Worked example.** A pooled analysis of pressure–volume loops gives $EDV = 138\unit{mL}$ and $ESV = 48\unit{mL}$ for healthy people. So $SV = 90\unit{mL}$ and $EF = 90/138 = 0.65$. The [heart page](../../anatomy/cardiorespiratory-system/heart-anatomy.md) quotes $155$ and $55\unit{mL}$ for men, from magnetic resonance: different volumes, the same fraction. Notice that a third of the blood stays behind. The ventricle never empties.

## The loop and the work of a beat

Plot pressure against volume instead of time, and the beat becomes a closed loop, run anticlockwise. The two isovolumic phases are the vertical sides.

The area of this loop is the **work** the ventricle does on the blood. To see why, let the wall push outwards a small volume $\dd V$ against a pressure $P$. A piston of area $A$ moving a distance $\dd x$ does work $F\,\dd x = PA\,\dd x = P\,\dd V$. Adding up along the top of the loop gives the work done by the ventricle in ejection; along the bottom, the smaller work done *on* it by the filling blood. The net work is the difference, which is the enclosed area:

$$
W = \oint P\,\dd V .
$$

Estimate it as a rectangle with width $SV = 90\unit{mL}$ and mean height $100\unit{mmHg}$. Since $1\unit{mmHg} = 133.3\unit{Pa}$ and $1\unit{mL} = 10^{-6}\unit{m^3}$,

$$
W \approx (100 \times 133.3\unit{Pa})(90\times10^{-6}\unit{m^3}) = 1.2\unit{J} .
$$

At one beat every $0.8\unit{s}$ the power is $1.2/0.8 = 1.5\unit{W}$. **Checks.** Pascal times cubic metre is newton times metre, a joule. The model's loop, summed point by point, encloses $1.27\unit{J}$, about $6\,\%$ more than the rectangle. If the valve never opened, the volume would not change, the loop would shrink to a vertical line, and the work on the blood would be zero, although the muscle would strain and use energy all the same.

## Why ejection stops

The contracting ventricle can be described as a spring whose stiffness $E$, its **elastance**, rises and falls with each beat:

$$
P = E(t)\,(V - V_0),
$$

where $V_0$ is a small volume at which the chamber develops no pressure. During systole $E$ climbs towards a maximum $E_\text{max}$, on average $2.2\unit{mmHg/mL}$ in the few healthy hearts of the pooled analysis. As the ventricle empties, $V$ falls, and with it the pressure that the muscle can hold. Ejection ends near the point where the line of greatest stiffness (dashed in the figure) meets the pressure of the artery:

$$
ESV \approx V_0 + \frac{P_\text{end}}{E_\text{max}} .
$$

In the model $V_0 = 7.3\unit{mL}$, $E_\text{max} = 2.84\unit{mmHg/mL}$ (somewhat stiffer than that average) and the pressure at the end of ejection is $115\unit{mmHg}$, so $ESV \approx 7.3 + 40.5 = 48\unit{mL}$, as the curve shows. The formula also says what changes the residue: a higher arterial pressure leaves more blood behind, a stronger contraction less.

## Misconceptions and limits

- **"The atria fill the ventricles."** Most filling is passive. In the model, a resting heart, the atrial kick supplies about a quarter of the stroke volume; the share rises with age. In one ultrasound study of healthy people it was about a fifth around the age of 25 and over a third around 70.
- **"Muscles pull the valves open."** The leaflets move with the pressure. The papillary muscles only keep the closed mitral and tricuspid leaflets from turning inside out.
- **"Diastole is a pause."** Relaxation is quick and active work for the muscle cell, and during it the heart prepares the next stroke volume.
- **"Aortic pressure falls to zero between beats."** The ventricle's does, nearly. The stretched arteries keep pressing blood onwards.
- The model leaves out the inertia of blood, so it does not show the small notch, the **incisura**, that real aortic curves have when the valve closes. All values here are for rest and vary between people.

## Place in the wiki

This page gives the mechanical side of the wave described in [Cardiac pacemaking and conduction](cardiac-conduction-and-pacemaking.md). *The electrocardiogram* provides the electrical time marks. *Cardiac output and its determinants* multiplies stroke volume by rate and asks what controls each, *Haemodynamics* follows the blood into the arteries, and *Pathophysiology of heart failure* shows what happens to the loop when the ventricle weakens or stiffens.
