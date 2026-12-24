---
id: physiology/respiratory-physiology/ventilation-perfusion-matching
title: "Ventilation–perfusion matching"
summary: "How the ratio of air flow to blood flow varies across the lung and how mismatch between them affects blood gases."
prerequisites: [physiology/respiratory-physiology/alveolar-gas-exchange, anatomy/cardiorespiratory-system/systemic-and-pulmonary-circulation]
tags: [physiology, ventilation-perfusion-ratio, shunt, dead-space, hypoxaemia, gas-exchange, hypoxic-vasoconstriction]
aliases: [rapporto ventilazione/perfusione, effetto shunt e spazio morto alveolare]
references:
  - title: "Ventilation/perfusion ratio"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ventilation/perfusion_ratio"
    license: "CC-BY-SA-4.0"
    note: "Whole-lung value near 0.8, higher ratio at the apex and lower at the base, extremes of shunt and dead space, conditions that lower or raise the ratio."
  - title: "Pathophysiology and Clinical Meaning of Ventilation-Perfusion Mismatch in the Acute Respiratory Distress Syndrome"
    author: "D. Slobod, A. Damia, M. Leali, E. Spinelli, T. Mauri"
    url: "https://doi.org/10.3390/biology12010067"
    license: "CC-BY-4.0"
    note: "Shunt and dead space equations, hypoxic vasoconstriction, constriction of airways when carbon dioxide is low, worsening of shunt when much oxygen washes out nitrogen."
  - title: "Hypoxic Pulmonary Vasoconstriction in Humans"
    author: "P. Ariyaratnam, M. Loubani, A. H. Morice"
    url: "https://doi.org/10.1155/2013/623684"
    license: "CC-BY-3.0"
    note: "Evidence in humans for diversion of blood from a lung with little oxygen, its limits and open questions, effect of oxygen lack in the whole lung."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Imagine a railway station where buses bring passengers and trains take them away. If ten full buses arrive at one platform while the trains leave from another, the totals look perfect and nobody travels. The lung has the same problem on hundreds of millions of platforms. Air must reach the alveoli that receive blood, and blood must reach the alveoli that receive air. The question is not only *how much* of each, but whether they meet.

The [previous page on alveolar gas](alveolar-gas-exchange.md) treated the lung as one well-mixed space. Here that assumption is dropped, and a surprising fact follows: a lung with normal total ventilation, normal total blood flow and thin walls can still leave the blood short of oxygen.

## One ratio decides

Take a small unit of lung with alveolar ventilation $\dot V_A$ and blood flow, or *perfusion*, $\dot Q$. The carbon dioxide breathed out by the unit must equal the amount its blood gives up. With $C$ for the carbon dioxide content of the blood, in litres per litre, the first is known from alveolar ventilation and the second is a simple balance:

$$
\frac{\dot V_A\,P_{A\mathrm{CO_2}}}{863} = \dot Q\,(C_{\bar v} - C_{c'}),
$$

where $\bar v$ stands for the mixed venous blood that arrives and $c'$ for the blood at the end of the capillary. Rearranging,

$$
\frac{\dot V_A}{\dot Q} = \frac{863\,(C_{\bar v} - C_{c'})}{P_{A\mathrm{CO_2}}} .
$$

Blood leaving the capillary is in balance with the alveolar gas, so $C_{c'}$ depends on the alveolar pressures, and the alveolar gas equation ties the oxygen pressure to that of carbon dioxide. For given inspired gas and venous blood, then, **the ratio alone fixes both pressures**. Doubling both flows changes how much gas is exchanged but not the composition of the alveolar gas. The ratio is dimensionless: litres per minute of gas over litres per minute of blood.

At rest, some $4$ to $5\unit{L/min}$ of alveolar ventilation meets about $5\unit{L/min}$ of blood, so the ratio for the whole lung is around $0.8$ to $1$.

## The two extremes

Lower or raise the ratio of a unit step by step, and its gas slides between two limits.

- **Ratio zero: shunt.** The unit has blood but no air. Its gas comes into balance with venous blood, near $40\unit{mmHg}$ for oxygen and $45\unit{mmHg}$ for carbon dioxide, and the blood leaves as it came. It is as if it had bypassed the lung.
- **Ratio infinite: dead space.** The unit has air but no blood. Its gas stays like moist inspired air, $150\unit{mmHg}$ of oxygen and no carbon dioxide. The breath is wasted.

![Two graphs against the ventilation-perfusion ratio on a logarithmic scale from 0.01 to 100. Left, alveolar oxygen pressure rises from 40 to nearly 150 mmHg and carbon dioxide pressure falls from 45 to nearly zero, with an ideal ratio of 0.85 marked. Right, on an axis that starts at 150, the oxygen content of the blood leaving each unit rises and then goes flat near 210 millilitres per litre; the average of unit A at ratio 0.2 and unit B at ratio 1.5 lies at 195, well below the curve.](../../../figures/physiology/respiratory-physiology/ventilation-perfusion-ratio.svg)

*Calculated for room air at sea level and fixed venous blood, with a haemoglobin curve and an approximate carbon dioxide curve. The straight dotted line joins the two units; blood mixed in equal parts lies at its middle.*

## The healthy lung is uneven

In an upright person both flows increase from the top of the lung to the bottom, but not equally.

**Blood.** The pulmonary circulation works at a low [pressure](../../fluid-dynamics/fluid-statics/pressure.md), with a mean of about $14\unit{mmHg}$ in the artery. The weight of a column of blood matters by comparison. For a height of $30\unit{cm}$,

$$
\rho g h = 1060\times9.81\times0.30 = 3.1\times10^3\unit{Pa} \approx 23\unit{mmHg}.
$$

The vessels at the base are therefore distended and those at the top are barely filled.

**Air.** Pleural pressure is [more negative at the top](mechanics-of-breathing.md). The upper alveoli are already stretched at rest, so they are stiffer and expand little with each breath; the smaller lower ones take in more.

Blood flow changes more steeply with height than ventilation does. The ratio is thus high at the apex, where there is little of both but relatively more air, and lower at the base. Position matters, and gravity is not the only cause: the branching of vessels and airways adds variation at the same height. In a healthy young adult the spread is modest and costs only a few mmHg of arterial oxygen.

## Why mismatch lowers oxygen: a worked example

Compare two lungs, each made of two units with equal blood flow and an average ratio of $0.85$.

1. **Matched.** Both units have a ratio of $0.85$. Both produce $101\unit{mmHg}$ of oxygen, and arterial blood leaves at that pressure.
2. **Mismatched.** Unit A has a ratio of $0.2$, unit B of $1.5$. The curves in the figure give

| | A | B | mixed arterial blood |
| --- | --- | --- | --- |
| ratio | $0.2$ | $1.5$ | $0.85$ on average |
| oxygen pressure / mmHg | $53$ | $119$ | $69$ |
| oxygen content / (mL/L) | $182$ | $208$ | $195$ |

The streams mix by *content*, not by pressure: $(182+208)/2 = 195\unit{mL/L}$. A content of $195$ corresponds to only about $69\unit{mmHg}$. Meanwhile the alveolar gas mixes in proportion to ventilation, mostly from B, and has $(0.2\times53+1.5\times119)/1.7 = 111\unit{mmHg}$. Nothing is wrong with the walls, yet a gap of $42\unit{mmHg}$ has opened between alveolar gas and arterial blood.

The reason is the shape of the oxygen curve of the blood, which *Oxygen transport by haemoglobin* derives. Unit B sits on the flat part. Its extra ventilation raises the pressure but adds hardly any oxygen, because the haemoglobin was already almost full: only about $2.5\unit{mL/L}$ more than at the ideal ratio, against the $24$ that A lacks. **High-ratio units cannot repay the debt of low-ratio ones.**

## Why carbon dioxide behaves differently

Carbon dioxide has no such ceiling. Over the working range its content in blood falls almost in proportion to its pressure, so an overventilated unit does give up extra carbon dioxide and can compensate. The body makes use of this: a slight rise in arterial carbon dioxide stimulates breathing. In the example, raising B's ratio from $1.5$ to $2.5$ lowers the arterial carbon dioxide pressure from $40$ to $37\unit{mmHg}$, but lifts oxygen by only $1\unit{mmHg}$.

This explains a common pattern in lung disease: low arterial oxygen with normal or even low carbon dioxide. Carbon dioxide rises when the extra work of breathing can no longer be sustained, or when too much ventilation goes to dead space.

## Measuring shunt and dead space

Model the lung as an ideal part plus a pure shunt that carries a flow $\dot Q_s$ out of the total $\dot Q_t$. Oxygen is conserved when the streams join:

$$
\dot Q_t C_a = (\dot Q_t-\dot Q_s)\,C_{c'} + \dot Q_s C_{\bar v}
\quad\Longrightarrow\quad
\frac{\dot Q_s}{\dot Q_t} = \frac{C_{c'}-C_a}{C_{c'}-C_{\bar v}},
$$

now with $C$ for oxygen content and $a$ for arterial blood. *Check:* if arterial blood equals end-capillary blood the shunt is zero; if it equals venous blood the shunt is one. For the dead space the same reasoning is applied to carbon dioxide in expired gas (Bohr's method): $V_D/V_T = (P_{A\mathrm{CO_2}} - P_{\bar E\mathrm{CO_2}})/P_{A\mathrm{CO_2}}$, with $\bar E$ for mixed expired gas.

Low ratios and true shunt look alike on room air, but part ways on pure oxygen. A poorly ventilated alveolus still receives some gas, and when that gas is all oxygen its blood fills. Shunted blood never meets it. For a shunt of 30% and the tissues taking $50\unit{mL}$ from each litre, the shunt equation gives an arterial oxygen pressure of about $56\unit{mmHg}$ on air and only about $116$ on pure oxygen, where an ideal lung would reach some $670$. The test has a flaw: with no nitrogen to hold them open, badly ventilated alveoli may collapse and turn into shunt.

## How the lung restores the match

- **Hypoxic pulmonary vasoconstriction.** Small arteries of the lung narrow where alveolar oxygen is low, which steers blood to better-ventilated regions. Systemic arteries do the opposite and widen. In a study of 12 healthy volunteers, giving one lung a gas poor in oxygen lowered its share of the blood flow from 55 to 33 %. An earlier study, in six anaesthetised patients, had found no shift, and the size and the exact site of the response in humans are still debated.
- **Local airway tone.** Where blood flow stops, carbon dioxide falls and the small airways narrow, which turns air away from dead space.

The first response helps when the lack of oxygen is local. When the whole lung is short of it, as at high altitude, narrowing everywhere redirects little and usually raises pulmonary arterial pressure instead. Populations differ: Tibetans living at high altitude show no such rise.

## In disease

Airway narrowing (asthma, chronic bronchitis) lowers the ratio of the regions beyond it. Alveoli filled with fluid or collapsed, as in pneumonia, pulmonary oedema or the acute respiratory distress syndrome, approach shunt. A clot in a pulmonary artery ([thrombosis and embolism](../../pathology/haemodynamic-disorders/thrombosis.md)) leaves ventilated regions without blood and creates dead space; since the diverted blood crowds into the rest of the lung, whose ratio falls, arterial oxygen often drops as well.

## Common misconceptions and limits

- **"A normal total ratio means normal gas exchange."** The example has a perfect average. The spread matters.
- **"Low arterial oxygen means too little breathing."** Pure underbreathing raises carbon dioxide and keeps the gap between alveolar and arterial oxygen small. A wide gap points to mismatch, shunt or limited diffusion.
- **"Shunt and dead space are opposites that cancel."** One mainly spoils oxygen, the other wastes ventilation. They add up.

Real lungs have a continuous distribution of ratios, not two compartments. The example also holds venous blood fixed; in life the tissues would go on extracting the same oxygen, venous content would fall and arterial oxygen would be lower still. The numbers illustrate a mechanism and are not reference values for patients.

This page builds on [the two circulations](../../anatomy/cardiorespiratory-system/systemic-and-pulmonary-circulation.md) and prepares *Control of breathing*, which closes the loop between blood gases and ventilation.
