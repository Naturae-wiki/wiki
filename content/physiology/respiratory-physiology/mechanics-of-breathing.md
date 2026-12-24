---
id: physiology/respiratory-physiology/mechanics-of-breathing
title: "Mechanics of breathing"
summary: "How the respiratory muscles change thoracic volume, how lung compliance and surfactant shape that change, and the pressure differences that move air in and out."
prerequisites: [anatomy/cardiorespiratory-system/respiratory-muscles-and-thoracic-wall]
tags: [physiology, breathing, compliance, airway-resistance, surfactant, pleural-pressure, work-of-breathing]
aliases: [meccanica respiratoria, meccanica della ventilazione, compliance polmonare]
references:
  - title: "The micromechanics of lung alveoli: structure and function of surfactant and tissue components"
    author: "L. Knudsen, M. Ochs"
    url: "https://doi.org/10.1007/s00418-018-1747-9"
    license: "CC-BY-4.0"
    note: "Composition of surfactant, trans-alveolar pressure, share of surface tension and fibres in recoil at low and high volume, mutual support of alveoli."
  - title: "Channels and Transporters of the Pulmonary Lamellar Body in Health and Disease"
    author: "P. Dietl, M. Frick"
    url: "https://doi.org/10.3390/cells11010045"
    license: "CC-BY-4.0"
    note: "History of surface tension in the lung, function of surfactant, respiratory distress syndrome when it is lacking."
  - title: "Peep titration based on the open lung approach during one lung ventilation in thoracic surgery: a physiological study"
    author: "M. Rauseo, L. Mirabella, S. Grasso, A. Cotoia, S. Spadaro, D. D'Antini, F. Valentino, L. Tullo, D. Loizzi, F. Sollitto, G. Cinnella"
    url: "https://doi.org/10.1186/s12871-018-0624-3"
    license: "CC-BY-4.0"
    note: "Definition and measurement of separate lung and chest wall compliance, with oesophageal pressure standing in for pleural pressure."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Pull the plunger of an empty syringe and air flows in. You did not push the air; you made room, the pressure inside dropped a little, and the atmosphere did the rest. Breathing in works in the same way. The muscles enlarge the chest, the lungs are stretched with it, the pressure in the alveoli falls slightly below that of the atmosphere, and air enters until the two are equal again. To breathe out quietly it is enough to let go: the stretched lungs recoil, the pressure in the alveoli rises above atmospheric, and air leaves.

Two obstacles make this cost effort. The lungs and the chest wall are **elastic**, so stretching them needs a pressure that depends on *volume*. The airways are narrow, so driving air through them needs a pressure that depends on *flow*. Nearly everything below follows from adding these two together.

## Three pressures

Pressures in breathing are small and are given in centimetres of water, $1\unit{cmH_2O} = 98\unit{Pa}$, relative to the [atmosphere](../../fluid-dynamics/fluid-statics/pressure.md), which counts as zero.

- **Alveolar pressure**, $P_\text{alv}$, inside the alveoli. It is zero whenever no air flows and the airway is open.
- **Pleural pressure**, $P_\text{pl}$, in the thin film between lung and chest wall. It is usually negative, because the lung pulls inwards and the wall outwards.
- **Lung recoil pressure** (*transpulmonary pressure*), the difference across the lung, $P_L = P_\text{alv} - P_\text{pl}$. This alone decides how far the lung is stretched.

At the end of a quiet breath out, take the typical textbook value $P_\text{pl} = -5\unit{cmH_2O}$. Then $P_L = 0 - (-5) = 5\unit{cmH_2O}$: the lung is held open although the air inside is at atmospheric pressure. If air enters the pleural space, $P_\text{pl}$ rises to zero, $P_L$ vanishes and the lung collapses.

![Left: one computed quiet breath in three stacked graphs. Volume rises by 0.5 litres in 1.6 seconds and falls again; flow is inwards while breathing in, up to 0.5 litres per second, and outwards afterwards; alveolar pressure dips to about minus 1 and then rises to plus 1.6 cmH₂O; pleural pressure falls from minus 5 to about minus 8 and returns. Right: recoil pressure against lung volume. The lung curve lies at positive pressures, the dashed chest wall curve is negative below 3.7 litres, and their sum crosses zero at the resting volume of 2.7 litres.](../../../figures/physiology/respiratory-physiology/breathing-mechanics.svg)

## Compliance: two springs

**Compliance** is the change of volume per change of recoil pressure, $C = \Delta V/\Delta P$. A soft structure has a large compliance. For a healthy adult near resting volume, round textbook values are $C_L = 0.2\unit{L/cmH_2O}$ for the lungs and about the same, $C_w = 0.2$, for the chest wall.

The two are stretched together by the same volume, and their pressures add:

$$
\Delta P = \frac{\Delta V}{C_L} + \frac{\Delta V}{C_w}
\quad\Longrightarrow\quad
\frac{1}{C_{rs}} = \frac{1}{C_L} + \frac{1}{C_w} .
$$

So the whole **respiratory system** has $C_{rs} = 0.1\unit{L/cmH_2O}$, less than either part. *Limit:* if the wall were perfectly soft, $C_w \to \infty$, only the lung would count.

**Why the lungs rest half open.** Left alone, a lung would shrink almost to nothing, and an empty chest wall would spring outwards. Coupled by the pleura, they settle where the inward pull equals the outward one. That volume is the **functional residual capacity** (FRC), here $2.7\unit{L}$, and no muscle is needed to hold it. If the lung loses elastic recoil, as in emphysema, the balance moves to a larger volume; if it stiffens, as in fibrosis, to a smaller one.

## The equation of a breath

Let $V$ be the volume above FRC, $\dot V$ the flow inwards, and $R$ the **airway resistance**, the pressure needed per unit of flow.

1. Air flows from the mouth, at pressure zero, to the alveoli: $\dot V = (0 - P_\text{alv})/R$, so $P_\text{alv} = -R\dot V$.
2. Lung recoil is $P_L = 5 + V/C_L$ (in $\unit{cmH_2O}$), so $P_\text{pl} = P_\text{alv} - P_L = -R\dot V - 5 - V/C_L$.
3. The relaxed wall would give $P_\text{pl} = -5 + V/C_w$. Active muscles lower it by their own pressure $P_\text{mus}$: $P_\text{pl} = -5 + V/C_w - P_\text{mus}$.
4. Set the two expressions equal. The fives cancel, and

$$
P_\text{mus} = \frac{V}{C_{rs}} + R\,\dot V .
$$

This is the **equation of motion** of the respiratory system: one elastic term, one resistive.

**Worked example.** Take $R = 2\unit{cmH_2O\,s/L}$, an assumed round value for a healthy adult, and a breath of $0.5\unit{L}$.

- *Half-way*, with $V = 0.25\unit{L}$ and $\dot V = 0.5\unit{L/s}$: $P_\text{alv} = -1\unit{cmH_2O}$, $P_\text{pl} = -1 - 5 - 1.25 = -7.25\unit{cmH_2O}$, and $P_\text{mus} = 2.5 + 1 = 3.5\unit{cmH_2O}$.
- *At the top*, flow has stopped: $P_\text{alv} = 0$, $P_\text{pl} = -5 - 2.5 = -7.5\unit{cmH_2O}$, and $P_\text{mus} = 5\unit{cmH_2O}$.

One centimetre of water is a thousandth of an atmosphere. That is all it takes to drive air through healthy airways.

## Breathing out: a time constant

Relax the muscles, $P_\text{mus} = 0$, and the equation becomes $\dot V = -V/(R C_{rs})$. The volume falls exponentially:

$$
V(t) = V_0\, e^{-t/\tau}, \qquad \tau = R\,C_{rs} .
$$

Here $\tau = 2 \times 0.1 = 0.2\unit{s}$. *Check of units:* $(\unit{cmH_2O\,s/L})(\unit{L/cmH_2O}) = \unit{s}$. After $3\tau = 0.6\unit{s}$ only $5\,\%$ of the breath is left. The real start is gentler, because the diaphragm lets go gradually, as in the figure.

Narrow the airways so that $R$ is five times greater, and $\tau$ becomes $1\unit{s}$. After $2.4\unit{s}$ of breathing out, $9\,\%$ of the breath is still inside when the next one starts. This is how narrowed airways trap air. The formula treats $R$ as constant. In a *forced* breath out it is not: high pleural pressure squeezes the airways, and beyond a point more effort gives no more flow.

## Surface tension and surfactant

Part of the recoil of the lung comes from elastic fibres, part from the liquid film that lines the alveoli. A liquid surface pulls itself together. Consider a spherical air space of radius $r$ lined by liquid with surface tension $\gamma$ (force per length), and cut it in two in the mind. The excess pressure pushes the halves apart with the force $\Delta P\,\pi r^2$. The film holds them along the rim with the force $\gamma\, 2\pi r$. Balance gives the **law of Laplace**:

$$
\Delta P = \frac{2\gamma}{r} .
$$

An alveolus is about $0.2\unit{mm}$ wide, so $r = 1.0\times10^{-4}\unit{m}$. If its film were plain water at body temperature, with $\gamma = 0.070\unit{N/m}$,

$$
\Delta P = \frac{2 \times 0.070}{1.0\times10^{-4}} = 1400\unit{Pa} \approx 14\unit{cmH_2O} .
$$

That is nearly three times the *total* recoil of $5\unit{cmH_2O}$ at rest. The real film must therefore have a much lower tension: even if the fibres contributed nothing, it could not exceed $\gamma = \Delta P\,r/2 \approx 0.025\unit{N/m}$.

The substance responsible is **surfactant**, about $90\,\%$ lipids and $10\,\%$ proteins, made by [type II cells](../../anatomy/cardiorespiratory-system/lower-respiratory-tract.md). It does two things:

- **It lowers the tension**, so the lung is easier to stretch.
- **It adapts.** With constant $\gamma$, a smaller bubble would have a higher pressure and would empty into a larger one. When an alveolus shrinks, its surfactant molecules crowd together and $\gamma$ falls further, which counters the rise of $1/r$. This matters most at low volumes; at high volumes the fibres carry most of the load.

Babies born before their lungs make enough surfactant may develop **respiratory distress syndrome**: stiff lungs whose alveoli collapse at the end of each breath.

## The work of a breath

Work is pressure times volume. The elastic part is the area of a triangle, $V^2/(2C_{rs}) = 0.5^2/0.2 = 1.25\unit{cmH_2O\,L}$. For a smooth breath in of $1.6\unit{s}$ the resistive part comes to about $0.39$. Since $1\unit{cmH_2O\,L} = 0.098\unit{J}$, the total is $1.64 \times 0.098 = 0.16\unit{J}$. At 15 breaths a minute this is $2.4\unit{J}$ per minute, or $0.04\unit{W}$: at rest, breathing is cheap. Halve $C_{rs}$ and the elastic work doubles. People with stiff lungs tend to take small, quick breaths, and those with narrow airways slow ones; each pattern spares the term that costs more.

## Misconceptions and limits

- **"Air entering expands the lungs."** The other way round: expansion draws the air.
- **"Alveoli are separate soap bubbles."** They share walls, so a shrinking alveolus is held open by its neighbours. Laplace's law gives the size of the effect, not the exact pressure in a real lung.
- **"High compliance is always good."** A lung that has lost its recoil is easy to fill and hard to empty.
- Compliance is a slope, not a constant: the curves in the figure flatten at high volume. Posture, body size and age change it, and in an upright person pleural pressure is more negative at the top of the lung than at the base. A ventilator reverses the signs, because it pushes from the mouth instead of pulling from the chest.

## Place in the wiki

The movements come from [the respiratory muscles and the thoracic wall](../../anatomy/cardiorespiratory-system/respiratory-muscles-and-thoracic-wall.md). *Alveolar ventilation and gas exchange* asks how much of each breath reaches the alveoli, *Control of breathing* what sets its depth and rate, and *Surface tension* treats Laplace's law in general.
