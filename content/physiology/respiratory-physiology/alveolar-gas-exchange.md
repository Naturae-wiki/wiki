---
id: physiology/respiratory-physiology/alveolar-gas-exchange
title: "Alveolar ventilation and gas exchange"
summary: "How alveolar ventilation sets the partial pressures of oxygen and carbon dioxide in the alveoli and how these gases diffuse across the alveolar wall."
prerequisites: [physiology/respiratory-physiology/mechanics-of-breathing, physiology/cell-physiology/membrane-transport]
tags: [physiology, gas-exchange, alveolar-ventilation, dead-space, alveolar-gas-equation, diffusion, partial-pressure]
aliases: [ventilazione alveolare, scambi gassosi alveolari, equazione dei gas alveolari]
references:
  - title: "Gas exchange"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gas_exchange"
    license: "CC-BY-SA-4.0"
    note: "Alveolar, arterial and venous gas pressures, tidal volume and dead space, volume left in the lungs, share renewed per breath, thickness and area of the exchange surface."
  - title: "Pathophysiology and Clinical Meaning of Ventilation-Perfusion Mismatch in the Acute Respiratory Distress Syndrome"
    author: "A. Slobod, F. Damia, M. Leali, E. Spinelli, T. Mauri"
    url: "https://doi.org/10.3390/biology12010067"
    license: "CC-BY-4.0"
    note: "Dead space as ventilation without blood flow, and its effect: carbon dioxide is cleared less well and more ventilation is needed."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Think of a basin with the tap running and the plug half open. The level settles where the outflow equals the inflow, and it stays there although no drop of water does. The gas in the alveoli is such a level. Blood pours carbon dioxide in and breathing carries it off; breathing brings oxygen in and blood carries it off. If you breathe more, carbon dioxide settles lower and oxygen higher.

This page asks two questions. What fixes the two levels? And how do the gases cross the wall between air and blood quickly enough? The first is book-keeping, the second is [diffusion](../cell-physiology/membrane-transport.md).

## Partial pressures, and why they are used

In a gas mixture each component behaves as if it were alone. Its **partial pressure** is its share of the molecules multiplied by the total [pressure](../../fluid-dynamics/fluid-statics/pressure.md). Dry air is 21% oxygen, so at sea level, $760\unit{mmHg}$, oxygen has a partial pressure of $0.21\times760 = 160\unit{mmHg}$.

For a gas dissolved in a liquid, the partial pressure is that of the gas mixture with which the liquid would be in balance. This is why physiologists prefer it to concentration: whatever the medium, a gas moves by diffusion from higher to lower partial pressure, and stops when the two are equal.

On its way in, air is warmed to $37\unit{°C}$ and saturated with water vapour, whose pressure at that temperature is $47\unit{mmHg}$. The dry gases share the rest, so the inspired oxygen pressure is

$$
P_{\text{I}\mathrm{O_2}} = F(P_B - 47) = 0.21\times(760-47) = 150\unit{mmHg},
$$

where $F$ is the oxygen fraction and $P_B$ the barometric pressure.

## Only part of each breath counts

The last air breathed in never reaches the alveoli: it fills the conducting airways and is breathed straight out again. This volume is the **anatomical dead space**, about $150\unit{mL}$ of a quiet breath of $500\unit{mL}$. **Alveolar ventilation** counts only the fresh air that arrives where exchange happens:

$$
\dot V_A = (V_T - V_D)\,f,
$$

with $V_T$ the tidal volume, $V_D$ the dead space and $f$ the number of breaths per minute. With 12 breaths a minute, $\dot V_A = 0.350\times12 = 4.2\unit{L/min}$, although $6.0\unit{L/min}$ passes the lips.

Those $350\unit{mL}$ mix with the 2.5 to 3 litres still in the lungs, so a single breath renews only about an eighth of the alveolar gas. The levels therefore ripple by a few mmHg instead of swinging with each breath. Alveoli that receive air but no blood add an *alveolar* dead space; together the two form the *physiological* dead space.

## Carbon dioxide follows ventilation

In a steady state, the carbon dioxide breathed out each minute equals the amount the body makes, $\dot V_{\mathrm{CO_2}}$. Fresh air contains practically none, so all of it leaves in the alveolar gas, where it is a fraction $P_{A\mathrm{CO_2}}/P_B$:

$$
\dot V_{\mathrm{CO_2}} \propto \dot V_A\, P_{A\mathrm{CO_2}} .
$$

One nuisance remains. By custom, $\dot V_{\mathrm{CO_2}}$ is given for dry gas at $0\unit{°C}$ and $760\unit{mmHg}$, and $\dot V_A$ for gas at $37\unit{°C}$ in the lung. Gas expands with absolute temperature, which gives the constant $760\times310/273 = 863\unit{mmHg}$:

$$
P_{A\mathrm{CO_2}} = \frac{863\,\dot V_{\mathrm{CO_2}}}{\dot V_A}.
$$

An adult at rest makes roughly $200\unit{mL/min}$, a rounded value taken here as an assumption. Then $P_{A\mathrm{CO_2}} = 863\times0.200/4.2 = 41\unit{mmHg}$, close to the usual $40$. The relation is a hyperbola: halve the alveolar ventilation and the pressure doubles.

## The alveolar gas equation

Oxygen can be found by counting nitrogen, which is neither used nor made. Let $P = P_B-47$, and let $\dot V_I$ and $\dot V_A$ be the alveolar gas flowing in and out. They differ slightly, because less carbon dioxide is usually added than oxygen removed.

1. Nitrogen in equals nitrogen out: $\dot V_I\,P(1-F) = \dot V_A\,(P - P_{A\mathrm{O_2}} - P_{A\mathrm{CO_2}})$.
2. Oxygen taken up is oxygen in minus oxygen out: $\dot V_{\mathrm{O_2}} \propto \dot V_I\,FP - \dot V_A P_{A\mathrm{O_2}}$.
3. Carbon dioxide given off: $\dot V_{\mathrm{CO_2}} \propto \dot V_A P_{A\mathrm{CO_2}}$, with the same constant as in step 2.
4. The **respiratory exchange ratio** is $R = \dot V_{\mathrm{CO_2}}/\dot V_{\mathrm{O_2}}$. Dividing step 2 by $\dot V_A$, and using step 3, gives $(\dot V_I/\dot V_A)FP - P_{A\mathrm{O_2}} = P_{A\mathrm{CO_2}}/R$.
5. Take $\dot V_I/\dot V_A$ from step 1, multiply by $1-F$ and collect the terms:

$$
P_{A\mathrm{O_2}} = P_{\text{I}\mathrm{O_2}} - P_{A\mathrm{CO_2}}\left[F + \frac{1-F}{R}\right].
$$

On a mixed diet $R$ is about $0.8$. For room air, the bracket is then $1.20$, close to $1/R = 1.25$, which gives the short form used at the bedside, $P_{A\mathrm{O_2}} \approx P_{\text{I}\mathrm{O_2}} - P_{A\mathrm{CO_2}}/R$. With $P_{A\mathrm{CO_2}} = 40$, the full equation gives $102\unit{mmHg}$ and the short one $100\unit{mmHg}$.

**Limiting case.** If $R=1$, one molecule comes in for each that leaves, the flows are equal, and both forms reduce to $P_{A\mathrm{O_2}} = P_{\text{I}\mathrm{O_2}} - P_{A\mathrm{CO_2}}$, as they must.

![Two graphs. Left, alveolar pressures against alveolar ventilation: the oxygen curve, solid, climbs steeply and then flattens towards 150 mmHg, while the carbon dioxide curve, dashed, falls as a hyperbola; dots mark rest at 4.2 litres per minute, near 100 and 41 mmHg. Right, oxygen pressure in blood against time along a lung capillary lasting 0.9 seconds: with a normal wall it reaches 100 mmHg after about a third of the way, with slowed diffusion it is still short of 100 at the end, and in thin air it creeps towards 50 without quite arriving.](../../../figures/physiology/respiratory-physiology/alveolar-pressures-and-diffusion.svg)

*Both panels are calculated from the equations of this page. The right one also uses the oxygen-carrying curve of haemoglobin and rounded, assumed values for the wall and the capillary volume.*

## Worked example: slow and deep, or fast and shallow

Two people each move $6.0\unit{L/min}$ and make $200\unit{mL/min}$ of carbon dioxide; both have a dead space of $150\unit{mL}$ and $R=0.8$.

| | Deep | Shallow |
| --- | --- | --- |
| tidal volume and rate | $500\unit{mL}$, 12/min | $250\unit{mL}$, 24/min |
| alveolar ventilation | $350\times12 = 4.2\unit{L/min}$ | $100\times24 = 2.4\unit{L/min}$ |
| $P_{A\mathrm{CO_2}}$ | $41\unit{mmHg}$ | $72\unit{mmHg}$ |
| $P_{A\mathrm{O_2}}$ | $150-1.20\times41 = 101\unit{mmHg}$ | $150-1.20\times72 = 64\unit{mmHg}$ |

The same total ventilation gives very different alveolar gas. Taken to the limit of this simple model, breaths of $150\unit{mL}$ would ventilate nothing but the dead space, however fast they came. The shallow column is a steady state calculated for unchanged production. Real people sense rising carbon dioxide and breathe more, which is the subject of *Control of breathing*.

## Crossing the wall

The [barrier between air and blood](../../anatomy/cardiorespiratory-system/lower-respiratory-tract.md) is a thin cell of the alveolar wall, a layer of basement membrane and a thin capillary cell. Fick's law, written with partial pressures, says that the flow of gas through it is

$$
\dot V_{\text{gas}} = \frac{A}{T}\,D\alpha\,(P_A - P_c) = D_L\,(P_A - P_c),
$$

where $A$ is the area, $T$ the thickness, $D$ the diffusion coefficient, $\alpha$ the solubility and $P_c$ the pressure in capillary blood. The lung excels in the first factor: an area of the order of $100\unit{m^2}$ over a thickness of the order of a micrometre (published averages vary with the method). All the lung-dependent factors are lumped into the **diffusing capacity** $D_L$.

Carbon dioxide is a slightly heavier molecule than oxygen but, in watery tissue, more than twenty times as soluble, so for equal pressure differences it crosses about twenty times faster. This is why a small step, from about $45$ to $40\unit{mmHg}$, is enough to clear it, while oxygen has a step of about $100-40 = 60\unit{mmHg}$ at the start of the capillary. It is also why a thickened wall hinders oxygen first.

## Is there enough time?

Blood entering the lung capillaries takes up oxygen until its pressure matches that of the alveoli. Suppose the capillaries hold $75\unit{mL}$ and receive $5\unit{L/min}$. Each portion of blood then stays for $0.075/5\unit{min} = 0.9\unit{s}$. With $D_L = 25\unit{mL/(min.mmHg)}$, a round value for rest, the calculation in the figure comes within $1\unit{mmHg}$ of alveolar pressure in about $0.3\unit{s}$. Two thirds of the capillary is reserve.

As a check, the uptake must equal $D_L$ times the mean pressure difference. For $250\unit{mL/min}$ that mean is $250/25 = 10\unit{mmHg}$: much less than the initial $60$, as expected if the difference is nearly zero for most of the journey.

When blood reaches balance before it leaves, uptake is **perfusion-limited**: only more blood flow can raise it. When it does not, uptake is **diffusion-limited**. Three things push towards the second case: a diseased, thicker or smaller surface; heavy exercise, which shortens the stay; and thin air. At altitude the driving difference is small, and at low pressure blood has to load more oxygen for each mmHg gained, so it fills more slowly. The three can add up.

## Common misconceptions

- **"Oxygen is pumped into the blood."** No transporter is involved. If the alveolar pressure fell below that of the blood, oxygen would flow back into the lung.
- **"Breathing harder greatly enriches the blood."** Doubling alveolar ventilation at rest raises $P_{A\mathrm{O_2}}$ from about $101$ to $125\unit{mmHg}$ and halves $P_{A\mathrm{CO_2}}$. Blood leaving a healthy lung was already almost full of oxygen, so the main effect is on carbon dioxide.
- **"Hyperventilation means breathing fast."** It means more alveolar ventilation than carbon dioxide production requires, and is recognised by a low $P_{\mathrm{CO_2}}$. Fast shallow breathing can be the opposite.
- **"Arterial blood has exactly the alveolar pressure."** It is a little lower for oxygen even in health, because not all blood meets well-ventilated alveoli.

## Limits, and where this leads

The equations treat the lung as one well-mixed compartment in a steady state. They fail for the first minutes after a change in breathing, when the body's stores of carbon dioxide are still adjusting, and they ignore differences between regions. The pressures quoted are typical for adults at sea level; laboratories give ranges, and these vary with age and altitude. None of the figures here is a tool for diagnosis.

*Oxygen transport by haemoglobin* explains what the blood does with the oxygen, *Carbon dioxide transport in blood* follows the other gas, and *Ventilation–perfusion matching* drops the assumption that all alveoli are alike.
