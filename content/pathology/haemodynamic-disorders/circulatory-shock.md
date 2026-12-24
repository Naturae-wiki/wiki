---
id: pathology/haemodynamic-disorders/circulatory-shock
title: "Shock"
summary: "Systemic hypoperfusion from falling cardiac output or effective blood volume, its cardiogenic, hypovolaemic and distributive forms, and the progression from compensated to irreversible stages."
prerequisites: [physiology/cardiovascular-physiology/cardiac-cycle, pathology/cell-injury/ischaemic-and-reperfusion-injury]
tags: [pathology, shock, hypoperfusion, oxygen-delivery, haemorrhage, lactate]
aliases: [shock circolatorio, insufficienza circolatoria acuta, stato di shock]
references:
  - title: "The Pathophysiology and Management of Hemorrhagic Shock in the Polytrauma Patient"
    author: "A. Fecher, A. Stimpson, L. Ferrigno, T. H. Pohlman"
    url: "https://doi.org/10.3390/jcm10204793"
    license: "CC-BY-4.0"
    note: "Oxygen delivery, consumption and extraction; critical delivery and oxygen debt; compensated, decompensated and refractory shock; endothelial injury and clotting disorder."
  - title: "Shock (circulatory)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Shock_(circulatory)"
    license: "CC-BY-SA-4.0"
    note: "Types and causes, the four stages, reflex and hormonal responses, loss of adenosine from cells, frequency and mortality."
  - title: "Volume and its relationship to cardiac output and venous return"
    author: "S. Magder"
    url: "https://doi.org/10.1186/s13054-016-1438-7"
    license: "CC-BY-4.0"
    note: "Stressed volume as 25 to 30 % of the blood; recruitment of volume from the veins by sympathetic nerves."
  - title: "Sepsis-associated hyperlactatemia"
    author: "M. Garcia-Alvarez, P. Marik, R. Bellomo"
    url: "https://doi.org/10.1186/s13054-014-0503-3"
    license: "CC-BY-4.0"
    note: "In sepsis raised lactate is not due only to lack of oxygen; adrenergic stimulation speeds up aerobic glycolysis."
  - title: "Pathophysiology, echocardiographic evaluation, biomarker findings, and prognostic implications of septic cardiomyopathy: a review of the literature"
    author: "R. R. Ehrman, A. N. Sullivan, M. J. Favot, R. L. Sherwin, C. A. Reynolds, A. Abidov, P. D. Levy"
    url: "https://doi.org/10.1186/s13054-018-2043-8"
    license: "CC-BY-4.0"
    note: "Dysfunction of the heart muscle in sepsis is recognised but poorly understood."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A town's water supply can fail in three ways: the pump breaks, the reservoir runs dry, or so many taps are opened at once that the pressure collapses although pump and reservoir are intact. In each case the houses stay dry. The circulation fails in the same three ways, and the result is **shock**: blood flow is too small, or too badly distributed, to supply the tissues of the whole body with oxygen. Medical shock is not a fright or a strong emotion. It is a state in which cells everywhere begin to suffer what an infarct does to one organ.

*This page explains mechanisms. Shock is an emergency, and nothing here is guidance on what to do.*

## Definition: a matter of flow, not of pressure

Shock is acute circulatory failure in which the delivery of oxygen to the tissues no longer meets their needs, or the tissues can no longer use it. Low blood pressure is frequent but is neither the definition nor an early sign. The reason lies in one relation:

$$
\text{mean arterial pressure} = \text{cardiac output} \times \text{resistance} + \text{central venous pressure}.
$$

If output is halved while resistance rises by two thirds, the pressure falls much less than the flow. With output in L/min and resistance in mmHg·min/L, a normal set of values is $5 \times 18 + 3 = 93\unit{mmHg}$. After a severe loss of blood it might be $2.5 \times 30 + 0 = 75\unit{mmHg}$: the pressure has lost a fifth, the flow half.

## The types

| type | what fails first | output | resistance | filling pressure | examples |
|---|---|---|---|---|---|
| hypovolaemic | blood volume | low | high | low | bleeding, burns, severe diarrhoea |
| cardiogenic | the pump | low | high | high | large infarct, arrhythmia |
| distributive | tone of the vessels | often high at first, may fall | low | low or normal | sepsis, anaphylaxis, spinal cord injury |

Many authors list a fourth, **obstructive** type, in which the heart is healthy but cannot fill or empty: a large embolus in the lung arteries (see [thrombosis](thrombosis.md)), fluid compressing the heart in the pericardium, or air under pressure in the pleura. Its pattern resembles the cardiogenic one.

- In **hypovolaemic** shock too little blood returns to the heart, and stroke volume falls because the ventricle is poorly filled.
- In **cardiogenic** shock the ventricle is full but contracts too weakly. Blood is held up behind it, often in the lungs.
- In **distributive** shock vessels widen. In sepsis and anaphylaxis capillaries also leak, so that volume is lost into the tissues: the *effective* volume is low although nobody has bled. If the sympathetic pathways are cut (neurogenic shock), the skin is warm and the heart may be slow, the opposite of the usual picture.

Types often combine: sepsis widens vessels, leaks plasma and can weaken the heart. In intensive care units distributive shock, mostly septic, is the most common.

![Top, graph of oxygen used against oxygen delivered. From a delivery of 1000 down to a critical value of 385 millilitres per minute consumption stays at 250, with extraction rising from 25 percent at A to 38 at B and 62.5 at C. Below the critical value consumption falls along a straight line to zero; at D it is 182, and the gap to 250 is an oxygen debt with rising lactate. Bottom, bars of output, resistance, venous pressure and mean pressure. Normal 5, 18, 3, 93; hypovolaemic 2.5, 30, 0, 75; cardiogenic 2.5, 28, 12, 82; distributive 8, 7, 3, 59.](../../../figures/pathology/haemodynamic-disorders/shock.svg)

## Oxygen delivery and the critical point

Oxygen delivery is flow times content. One litre of arterial blood carries about $200\unit{mL}$ of oxygen, so with an output of $5\unit{L/min}$

$$
D = 5 \times 200 = 1000\unit{mL/min}.
$$

The resting body uses $U = 250\unit{mL/min}$. The **extraction ratio** is $U/D = 25\,\%$; three quarters of the oxygen returns unused, and this is the reserve. If delivery falls, tissues take a larger share and consumption stays the same. But extraction cannot rise beyond some 60 to 70 %. With 65 % as the limit, the **critical delivery** is

$$
D_\text{crit} = \frac{250}{0.65} \approx 385\unit{mL/min}
$$

(417 with 60 %, 357 with 70 %). Below it, consumption is dictated by delivery, cells turn to anaerobic glycolysis, lactate accumulates and an **oxygen debt** builds up.

**Worked example.** A person bleeds; clear fluid enters the vessels from the tissues and dilutes the blood, so oxygen content falls along with output. Illustrative values:

| state | output (L/min) | content (mL/L) | delivery (mL/min) | extraction |
|---|---|---|---|---|
| A, normal | 5.0 | 200 | 1000 | 25 % |
| B, compensated | 3.5 | 190 | 665 | 38 % |
| C, at the edge | 2.5 | 160 | 400 | 62.5 % |
| D, decompensated | 2.0 | 140 | 280 | 65 % |

In B a third of the delivery is gone and consumption is intact. In C there is no reserve left. In D the tissues get only $0.65 \times 280 = 182\unit{mL/min}$, $68\unit{mL/min}$ too little, which adds up to $68 \times 60 \approx 4100\unit{mL}$ of oxygen in an hour.

**Check.** The two parts of the curve meet: at $D_\text{crit}$ extraction of 65 % yields $0.65 \times 385 = 250$. The sharp corner belongs to the model. Organs differ in their reserve (at rest the heart already extracts about 60 %, the kidney only 15 %), so for the whole body the passage is gradual. In sepsis the scheme holds less well, because flow is badly distributed and lactate may rise at normal or high total delivery.

## Stage by stage

**Compensated.** Pressure sensors in the arteries report less stretch, and within seconds sympathetic activity rises. The heart beats faster and harder. Arterioles narrow in the skin, gut and kidneys, which saves flow for heart and brain. Veins narrow too and push blood towards the heart: only about 25 to 30 % of the blood stretches the vessel walls at rest, and part of the rest can be mobilised. Renin, angiotensin II, aldosterone and vasopressin constrict vessels and make the kidney hold back salt and water. The signs of this stage are signs of the *response*: a fast pulse, cold and pale skin, little urine. A loss of a fifth of the blood volume, and in some people of nearly 30 %, may be hidden behind a normal pressure in this way.

**Progressive, or decompensated.** The reserve is used up. Cells short of ATP can no longer drive their ion pumps; they take up sodium and water and swell, as described under [ischaemic and reperfusion injury](../cell-injury/ischaemic-and-reperfusion-injury.md). Several vicious circles start:

- acid and local metabolites relax arterioles, and blood stagnates in the capillaries;
- the injured endothelium sheds its surface layer and leaks, so more volume is lost;
- small clots form in slow blood and use up clotting factors, while bleeding becomes easier (see *Disseminated intravascular coagulation*);
- low pressure in the coronary arteries weakens the heart;
- the ischaemic gut loses its barrier, and bacterial products may enter the blood.

Now the pressure falls and consciousness becomes clouded.

**Irreversible, or refractory.** Organs have failed and the damage goes on even if flow is restored. One reason given is biochemical: ATP is broken down to adenosine, which leaks out of the cells and is converted to uric acid. The building blocks are gone, and making new ones is slow. Restored flow may even add reperfusion injury. No single measurement marks the start of this stage; it is recognised with certainty only afterwards.

The course is not inevitable. Its lesson is that time matters, because the debt grows with every minute below the critical point.

## Misconceptions and limits

- **"Normal blood pressure excludes shock."** Vasoconstriction can hold up the pressure while flow is halved.
- **"A person in shock is always cold and pale."** In early distributive shock the skin may be warm.
- **"High cardiac output means good supply."** In sepsis output may be high while many cells receive or use too little oxygen.
- **"Raised lactate proves lack of oxygen."** Adrenaline speeds up glycolysis even where oxygen is sufficient, and in sepsis this may explain much of the rise.
- The values of resistance, output and pressure are illustrations. Real ones vary with age, previous illness and drugs.

## Place in the wiki

Shock is the systemic version of [ischaemia](../cell-injury/ischaemic-and-reperfusion-injury.md) and shows how [feedback](../../physiology/homeostasis/homeostasis-and-feedback.md) that protects can be overwhelmed. *Cardiac output and its determinants* explains the first factor of the equation, *Regulation of blood pressure* the reflexes, *Pathophysiology of heart failure* the slower failure of the pump, and *Systemic effects of inflammation* the origin of septic shock.
