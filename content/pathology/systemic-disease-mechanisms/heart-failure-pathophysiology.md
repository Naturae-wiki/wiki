---
id: pathology/systemic-disease-mechanisms/heart-failure-pathophysiology
title: "Pathophysiology of heart failure"
summary: "How a heart that cannot pump enough blood triggers sympathetic and renin-angiotensin-aldosterone activation and ventricular remodelling, which first compensate and then worsen the failure."
prerequisites: [physiology/cardiovascular-physiology/cardiac-cycle, pathology/cell-injury/cellular-adaptations-to-stress]
tags: [pathology, heart-failure, ejection-fraction, remodelling, renin-angiotensin-aldosterone-system, natriuretic-peptides]
aliases: [insufficienza cardiaca, scompenso cardiaco, fisiopatologia dello scompenso cardiaco]
references:
  - title: "Heart Failure Biomarkers—Pathophysiology, Diagnosis, Prognosis and Clinical Relevance"
    author: "B.-Ș. Profire, F. G. Lupașcu, C. Stătescu, V. Șorodoc, R.-A. Sascău, L. Profire, L. Șorodoc"
    url: "https://doi.org/10.3390/ijms26199740"
    license: "CC-BY-4.0"
    note: "Definition, ejection fraction classes, causes, survival, neurohormonal activation, fibrosis and natriuretic peptides."
  - title: "Left ventricular function: time-varying elastance and left ventricular aortic coupling"
    author: "K. R. Walley"
    url: "https://doi.org/10.1186/s13054-016-1439-6"
    license: "CC-BY-4.0"
    note: "Failing ventricle as a low end-systolic elastance; larger effect of afterload on a weak heart."
  - title: "Volume and its relationship to cardiac output and venous return"
    author: "S. Magder"
    url: "https://doi.org/10.1186/s13054-016-1438-7"
    license: "CC-BY-4.0"
    note: "Blood collects in the lungs when the left ventricle is weaker than the right; filling pressure and capillary filtration."
  - title: "Optimal Pharmacologic Treatment of Heart Failure With Preserved and Mildly Reduced Ejection Fraction: A Meta-analysis"
    author: "B. Xiang, R. Zhang, X. Wu, X. Zhou"
    url: "https://doi.org/10.1001/jamanetworkopen.2022.31963"
    license: "CC-BY-4.0"
    note: "19 randomised trials in people with ejection fraction of 40 percent or more: fewer hospital admissions with some classes, no lower mortality."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Think of a pump in a cellar that has lost part of its strength. The water in the cellar rises, the higher water pushes harder into the pump, and the outflow recovers. The house is supplied again, but the cellar is now flooded. A weak heart does something similar. The body reads the fall in output as a loss of blood, holds back salt and water, and tightens its arteries. For a time this restores the output. The price is congestion, more work for a sick muscle, and slow changes in its structure that weaken it further. Most of heart failure is the story of these responses and not only of the first injury.

*This page explains mechanisms. It gives no advice on diagnosis or treatment for any person.*

## What heart failure is

**Heart failure** is a syndrome in which the heart cannot deliver enough blood for the needs of the body, or can do so only at the price of raised filling pressures. The second half of the definition matters: a person may have a normal output at rest and still have heart failure.

Heart failure is the end result of many diseases. Common causes are ischaemic heart disease, long-standing high blood pressure, diseases of the valves and diseases of the heart muscle.

Cases are grouped by the left ventricular **ejection fraction**, $EF = SV/EDV$, the share of the end-diastolic volume that is expelled in one beat (see [the cardiac cycle](../../physiology/cardiovascular-physiology/cardiac-cycle.md)):

| group | ejection fraction | leading problem |
|---|---|---|
| reduced (HFrEF) | $40\,\%$ or less | weak contraction, large ventricle |
| mildly reduced (HFmrEF) | $41$ to $49\,\%$ | intermediate |
| preserved (HFpEF) | $50\,\%$ or more | stiff ventricle that fills only at high pressure |

It is a serious disease: one review gives survival of about 87 % at one year and 57 % at five years after diagnosis. Such averages hide large differences between people.

## Two ways to fail

The pressure–volume loop shows both. At the end of contraction the ventricle lies on the line $P = E(V - V_0)$, whose slope $E$ measures the strength of contraction. While it fills, it moves along the curve of the relaxed wall.

- **Systolic failure** lowers the slope $E$. The ventricle stops contracting at a larger volume, so it ejects less.
- **Diastolic failure** makes the relaxed curve steeper. In a model with a normal curve, filling to $138\unit{mL}$ needs about $7\unit{mmHg}$; if the stiffness constant is $30\,\%$ larger, the same volume needs $16\unit{mmHg}$. The ejection fraction may be quite normal, because the ventricle empties well; it is the filling that costs too much.

![Left, three computed pressure-volume loops. The normal one runs from 138 to 48 millilitres and reaches about 120 mmHg. The weak one starts from the same 138 millilitres and stops at 84, with a much lower pressure. The weak and overfilled one runs from 190 to 115 millilitres and starts from a filling pressure of 20 mmHg. Right, a circle of boxes: the ventricle pumps less, arteries are underfilled, sympathetic nerves and the renin-angiotensin-aldosterone system act, the beat is faster and salt and water are retained, the wall dilates and scars, and the ventricle pumps still less. A dashed arrow shows that the response helps at first.](../../../figures/pathology/systemic-disease-mechanisms/heart-failure.svg)

## The body's response

Pressure sensors in the large arteries and the kidney react to poor filling of the arteries. They cannot tell whether blood has been lost or the pump is weak.

1. **Sympathetic nerves** fire more. Noradrenaline and adrenaline raise the heart rate and the force of contraction, and narrow arterioles and veins.
2. **Renin** is released by the kidney, because of its poor perfusion and its sympathetic nerves. Renin cuts angiotensin I from a plasma protein, and angiotensin-converting enzyme turns this into **angiotensin II**, which constricts arterioles and stimulates the adrenal gland to secrete **aldosterone**. The kidney retains sodium, and water with it.
3. **The ventricle stretches.** More volume means a larger EDV, and a stretched muscle contracts more forcefully (Frank–Starling mechanism).

There is also a brake. Stretched heart muscle releases **natriuretic peptides** (ANP and BNP), which widen vessels, promote the excretion of sodium and restrain both systems above. They are partly broken down by the enzyme neprilysin. In heart failure their level in the blood rises, which is why it is used as a marker, but their effect does not outweigh that of the other systems.

## Worked example: a normal output at a high price

Let the arteries be described by the ratio $E_a$ of end-systolic pressure to stroke volume. At the end of ejection $E(EDV - SV - V_0) = E_a\,SV$, and solving for the stroke volume gives

$$
SV = \frac{E}{E + E_a}\,(EDV - V_0).
$$

Take $V_0 = 7\unit{mL}$ and $E_a = 1.3\unit{mmHg/mL}$.

**Normal heart**, $E = 2.8\unit{mmHg/mL}$, $EDV = 138\unit{mL}$:

$$
SV = \frac{2.8}{4.1} \times 131 = 89.5\unit{mL}, \qquad EF = 0.65, \qquad 75 \times 89.5\unit{mL} = 6.7\unit{L/min}.
$$

**The heart loses strength**, $E = 0.9$, before any response: $SV = (0.9/2.2) \times 131 = 53.6\unit{mL}$, and at the same rate the output falls to $4.0\unit{L/min}$.

**After retention of fluid** the ventricle fills to $190\unit{mL}$, and the rate rises to 90 per minute:

$$
SV = \frac{0.9}{2.2} \times 183 = 74.9\unit{mL}, \qquad EF = 0.39, \qquad 90 \times 74.9\unit{mL} = 6.7\unit{L/min}.
$$

The output at rest is back to normal. But the filling pressure, read from the relaxed curve of the model, has gone from $7$ to about $20\unit{mmHg}$, and there is little reserve left for exercise.

**Vasoconstriction** supports the pressure but has a cost. With $E_a = 1.6$ the weak heart ejects $(0.9/2.5) \times 183 = 65.9\unit{mL}$, 12 % less. For the normal heart the same change would cost only 7 %: a weak ventricle is more sensitive to afterload.

**Check.** If $E$ is very large, $SV \to EDV - V_0$, the ventricle empties whatever the load. If $E \to 0$, $SV \to 0$, and no amount of filling helps.

## Why compensation turns into harm

- **Congestion.** The high filling pressure is passed back to the vessels that feed the ventricle. Behind the left ventricle these are the lung capillaries: fluid filters into the lung and causes breathlessness. Behind the right ventricle they are the systemic veins: the neck veins fill and the legs swell. The two are linked: pressure that builds up in the lungs is a load for the right ventricle, so failure of the left side can lead to failure of the right.
- **Wall stress.** By Laplace's law the stress in the wall grows with pressure times radius, divided by thickness. In the example the radius at the end of diastole grows by about 11 % (the cube root of $190/138$) and the pressure 2.7 times, so diastolic wall stress triples if thickness is unchanged. Oxygen need rises with stress and with heart rate, while a fast beat shortens diastole and with it the time for filling.
- **Direct toxicity.** Prolonged exposure to catecholamines damages heart muscle cells and favours arrhythmias. Angiotensin II promotes growth of the cells, deposition of collagen and, in advanced stages, apoptosis.

## Remodelling

**Remodelling** is the slow change in size, shape and composition of the ventricle under sustained load. Its first step is the [hypertrophy](../cell-injury/cellular-adaptations-to-stress.md) of cells that cannot divide in useful numbers.

- *Pressure load* (high blood pressure, narrow aortic valve) adds contractile units side by side. The wall thickens and stress falls, but the ventricle becomes stiffer.
- *Volume load* (leaking valve, fluid retention) adds units end to end. The chamber widens.
- *Fibrosis* replaces dead muscle with scar, for instance after an infarct, or spreads between living cells. Scar does not contract, stiffens the wall and disturbs electrical conduction.

In the long run these changes tend to lower $E$, to stiffen the wall or to enlarge the chamber and so raise its wall stress, and the circle begins again.

## What the mechanism predicts for treatment

If the responses did only good, blocking them would do harm. In fact blockers of beta receptors, of angiotensin II and of aldosterone are among the basic drugs for heart failure with reduced ejection fraction. The case of preserved ejection fraction shows that the circle is not the same in everyone. A meta-analysis of 19 randomised trials in people with ejection fraction of 40 % or more found that no drug class clearly lowered mortality; SGLT2 inhibitors gave the largest reduction in admissions to hospital for heart failure (hazard ratio $0.71$ against placebo, 95 % credible interval $0.60$ to $0.83$).

## Misconceptions and limits

- **"The heart has stopped."** That is cardiac arrest. A failing heart beats, but with less output or at higher pressure.
- **"A normal ejection fraction excludes heart failure."** EF is a ratio. A small, stiff ventricle can eject $60\,\%$ of too little.
- **"Swelling means too much blood in the arteries."** Total extracellular fluid is raised, yet the arteries are sensed as underfilled.
- **"Retained fluid always helps."** In a ventricle that is already full, on the steep part of its filling curve, extra volume raises the filling pressure a great deal and the output little.
- The model leaves out the right ventricle, the pericardium and valve leaks, and the numbers are chosen for illustration. Failure that begins suddenly, as after a large infarct, leaves no time for retention or remodelling.

## Place in the wiki

The page joins [the cardiac cycle](../../physiology/cardiovascular-physiology/cardiac-cycle.md) to [cellular adaptations](../cell-injury/cellular-adaptations-to-stress.md), and is an example of a regulating loop that sustains a disturbance instead of ending it (see [homeostasis and feedback](../../physiology/homeostasis/homeostasis-and-feedback.md)). *Cardiac output and its determinants* derives the formula used here, *Oedema* treats the leakage of fluid, and *Shock* the extreme in which output collapses.
