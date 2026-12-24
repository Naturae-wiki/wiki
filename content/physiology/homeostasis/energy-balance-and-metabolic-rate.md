---
id: physiology/homeostasis/energy-balance-and-metabolic-rate
title: "Energy balance and metabolic rate"
summary: "The balance between energy intake and expenditure, and the basal metabolic rate as the energy cost of keeping the body alive at rest."
prerequisites: [physiology/homeostasis/homeostasis-and-feedback, physiology/cell-physiology/cellular-energy-metabolism]
tags: [physiology, metabolism, basal-metabolic-rate, energy-expenditure, indirect-calorimetry, leptin]
aliases: [bilancio energetico, metabolismo basale, tasso metabolico]
references:
  - title: "Basal metabolic rate"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Basal_metabolic_rate"
    license: "CC-BY-SA-4.0"
    note: "Measurement conditions, BMR and RMR, shares of daily expenditure, organ shares, Mifflin-St Jeor worked value, determinants, 2005 Scottish study of 150 adults."
  - title: "Indirect Calorimetry in Spontaneously Breathing, Mechanically Ventilated and Extracorporeally Oxygenated Patients: An Engineering Review"
    author: "S. Priem, J. Jonckheer, E. De Waele, J. Stiens"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC10144739/"
    license: "CC-BY-4.0"
    note: "Weir formula and its appendix: energy per litre of oxygen and respiratory quotient for carbohydrate, protein and fat; size of the protein term."
  - title: "Changes in Energy Expenditure with Weight Gain and Weight Loss in Humans"
    author: "M. J. Müller, J. Enderle, A. Bosy-Westphal"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC5097076/"
    license: "CC-BY-4.0"
    note: "Components of total expenditure; adaptive thermogenesis with negative energy balance; fall of leptin, thyroid hormone and sympathetic activity."
  - title: "Peptides and Food Intake"
    author: "C. Sobrino Crespo, A. Perianes Cachero, L. Puebla Jiménez, V. Barrios, E. Arilla Ferreiro"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC4005944/"
    license: "CC-BY-3.0"
    note: "Leptin, ghrelin, cholecystokinin, GLP-1 and the two opposing neuron groups of the hypothalamic arcuate nucleus."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A living body spends energy every second, even asleep: ions must be pumped, proteins rebuilt, blood moved. The energy comes from food, but food arrives a few times a day and spending never stops, so the body keeps a store and lets it absorb the difference. The picture to keep in mind is a water tank with an inflow, an outflow and a level. **Energy balance** is the relation between inflow and outflow; the level is the energy stored, mostly as fat. **Metabolic rate** is the outflow: energy spent per unit time. This page states the balance precisely, shows how the outflow is measured from breathing, and explains why body mass tends to settle instead of drifting without limit.

## The balance equation

Let $I$ be the rate at which usable energy is taken in, $E$ the rate at which it is spent, and $S$ the energy stored in the body. Conservation of energy, the first law of thermodynamics, gives

$$
\frac{\dd S}{\dd t} = I - E .
$$

All terms are powers. Physiologists use $\mathrm{kJ/day}$ or $\mathrm{kcal/day}$, with $1\unit{kcal} = 4.184\unit{kJ}$, and $1\unit{W} = 86.4\unit{kJ/day}$. If $I > E$ the balance is **positive** and stores grow; if $I < E$ it is **negative** and they shrink. In an adult with steady body mass the two are equal on average over weeks, though rarely on a given day.

"Usable" matters: energy lost in faeces and urine is not part of $I$. And $E$ includes external work, which is small; almost all of the energy spent finally leaves as heat.

## Where the energy goes

Total daily expenditure has three main parts, with approximate shares for a person who is not very active:

- **basal metabolism**, about $70\,\%$: the cost of staying alive at rest;
- **physical activity**, about $20\,\%$, and by far the most variable part between people and days;
- **diet-induced thermogenesis**, about $10\,\%$: the cost of digesting, absorbing and storing food.

The **basal metabolic rate** (BMR) is defined by the conditions of measurement: awake but at complete rest, in a comfortable temperature, and in the *post-absorptive* state, after the last meal has been digested. The **resting metabolic rate** (RMR) is measured under less strict conditions, is slightly higher, and is what most studies report.

A few organs dominate the basal rate. The liver takes about $27\,\%$, the brain $19\,\%$, skeletal muscle $18\,\%$, the kidneys $10\,\%$ and the heart $7\,\%$. Muscle is the largest of these by mass, so gram for gram resting muscle is a modest spender, while liver, brain, heart and kidneys are intensive ones.

![Left: two stacked bars. The first shows a whole day's energy use, about 70 per cent basal, 20 per cent activity and 10 per cent digestion. The second splits the basal part by organ: liver 27, brain 19, muscle 18, kidneys 10, heart 7 and other organs 19 per cent. Right: change in body mass over five years when intake is raised by 500 kilojoules per day; a dashed straight line, the static rule, rises without limit, while the solid model curve bends and settles at 5 kilograms.](../../../figures/physiology/homeostasis/energy-budget-and-weight.svg)

**What sets the BMR.** The best single predictor is **fat-free mass**, which contains the active organs. In a study of 150 adults in Scotland the mean was about $1500\unit{kcal/day}$, with a range from about $1030$ to $2500$; fat-free mass explained about $63\,\%$ of the variation between people, fat mass $6\,\%$, age $2\,\%$, and about $26\,\%$ remained unexplained. Thyroid hormone raises metabolic rate. These values vary between populations.

## Measuring metabolic rate from breathing

The oxidation of fuels described in [cellular energy metabolism](../cell-physiology/cellular-energy-metabolism.md) uses oxygen and releases carbon dioxide in fixed proportions, so gas exchange reveals the energy released. This is **indirect calorimetry**. The **respiratory quotient** is the ratio $\mathrm{RQ} = \dot V_{\mathrm{CO_2}} / \dot V_{\mathrm{O_2}}$ of the volumes of gas exchanged per unit time.

One litre of oxygen releases $5.047\unit{kcal}$ when it burns carbohydrate ($\mathrm{RQ} = 1$) and $4.735\unit{kcal}$ when it burns fat ($\mathrm{RQ} = 0.718$). Let $c$ and $f$ be the oxygen volumes used per minute for the two fuels, leaving protein out. Then

$$
\dot V_{\mathrm{O_2}} = c + f, \qquad \dot V_{\mathrm{CO_2}} = c + 0.718 f, \qquad E = 5.047\,c + 4.735\,f .
$$

Look for constants with $E = a\,\dot V_{\mathrm{O_2}} + b\,\dot V_{\mathrm{CO_2}}$ for every mixture. Matching the coefficients of $c$ and $f$ gives $a + b = 5.047$ and $a + 0.718\,b = 4.735$. Subtracting, $0.282\,b = 0.312$, so $b = 1.106$ and $a = 3.941$:

$$
E = 3.941\,\dot V_{\mathrm{O_2}} + 1.106\,\dot V_{\mathrm{CO_2}} ,
$$

in $\mathrm{kcal/min}$ with volumes in $\mathrm{L/min}$. This is the abbreviated **Weir formula**. Neglecting protein changes the result by only about $1\,\%$ on a usual diet.

**Worked example.** A resting adult consumes $0.25\unit{L/min}$ of oxygen and releases $0.20\unit{L/min}$ of carbon dioxide (round, illustrative values). Then:

- $\mathrm{RQ} = 0.20/0.25 = 0.80$, a mixture richer in fat than in carbohydrate;
- $E = 3.941 \times 0.25 + 1.106 \times 0.20 = 1.206\unit{kcal/min}$;
- over $1440$ minutes, $E \approx 1737\unit{kcal/day} \approx 7270\unit{kJ/day}$, a power of $84\unit{W}$.

A person at rest gives off about as much heat as a bright old-fashioned light bulb. If this is $70\,\%$ of the total, the whole day costs about $1737/0.70 \approx 2480\unit{kcal}$.

**Check.** The energy per litre of oxygen here is $1.206/0.25 = 4.83\unit{kcal/L}$, between the values for pure fat and pure carbohydrate, as it must be. The two differ by under $7\,\%$, which is why oxygen uptake alone already gives a fair estimate.

**Prediction without a measurement.** Formulas fitted to groups estimate RMR from mass $m$ in kg, height $h$ in cm and age $A$ in years. The Mifflin–St Jeor equation is $10\,m + 6.25\,h - 5\,A + s$ in $\mathrm{kcal/day}$, with $s = +5$ for men and $-161$ for women. For a woman aged 55, $59\unit{kg}$ and $168\unit{cm}$ it gives $590 + 1050 - 275 - 161 = 1204\unit{kcal/day}$. Such equations describe averages; an individual can lie well away from them.

## Why body mass settles

Suppose intake rises permanently by $\Delta I$. A static rule converts the whole surplus into tissue for ever. But a larger body spends more, so the outflow rises too. Let $m$ now be the change in body mass, $\rho$ the energy stored per kilogram gained, and $k$ the extra expenditure per kilogram. Then $S = \rho m$ and

$$
\rho\,\frac{\dd m}{\dd t} = \Delta I - k\,m .
$$

At steady state $m_\infty = \Delta I / k$. Writing $u = m_\infty - m$ turns the equation into $\dot u = -(k/\rho)\,u$, whose solution with $m(0) = 0$ is

$$
m(t) = \frac{\Delta I}{k}\left(1 - e^{-t/\tau}\right), \qquad \tau = \frac{\rho}{k} .
$$

This is negative feedback, as in [homeostasis and feedback control](homeostasis-and-feedback.md): the deviation itself produces the change in expenditure that stops it.

**Numbers.** Detailed models of adults give $k \approx 100\unit{kJ/day}$ per kilogram. Fat tissue change stores about $39.5\unit{MJ/kg}$ and lean tissue $7.6\unit{MJ/kg}$; for an assumed mixture of three quarters fat, $\rho = 31.5\unit{MJ/kg}$. For $\Delta I = 500\unit{kJ/day}$ (about $120\unit{kcal}$), $m_\infty = 5\unit{kg}$ and $\tau = 31\,500/100 = 315$ days. After one year the change is $3.4\unit{kg}$. The static rule gives $5.8\unit{kg}$ after one year and an absurd $58\unit{kg}$ after ten.

**Checks.** $\rho/k$ has units $(\mathrm{kJ/kg})/(\mathrm{kJ/(kg\,day)}) = \mathrm{day}$. For $t \ll \tau$, $m \approx \Delta I\,t/\rho$, the static rule, so the rule is right at first and wrong later. For $k \to 0$ it is right for ever. The full models approach the plateau more slowly than this one, taking about a year to cover half of the change instead of seven months, because fat and lean tissue change at different rates and expenditure also adapts.

## The signals behind the balance

Expenditure is only half of the regulation; appetite is the other. The integrator is the hypothalamus, whose *arcuate nucleus* holds two opposing groups of neurons, one that stimulates feeding and one that inhibits it.

- **Leptin**, secreted mainly by fat cells in proportion to the fat stored, inhibits the first group and activates the second. It reports the level in the tank.
- **Ghrelin**, from the stomach, rises before meals and stimulates feeding.
- **Cholecystokinin**, **GLP-1** and other gut hormones are released after eating and promote satiety.

When a person eats less than they spend, leptin, active thyroid hormone and sympathetic activity fall, and expenditure drops by more than the loss of tissue predicts. This **adaptive thermogenesis** amounted to roughly $50$ to $500\unit{kcal/day}$ in the weight-loss studies reviewed. How far the hormonal changes cause it is not settled: in some of those studies the two were not correlated.

## Common mistakes and limits

- **"The first law explains why people gain weight."** It is always true and explains nothing by itself: $I$ and $E$ are both regulated, influence each other, and depend on biology and surroundings.
- **"A slow metabolism goes with a large body."** Absolute BMR is usually higher in a larger body, because fat-free mass is higher too.
- **"BMR is the energy used in sleep."** It is defined awake.
- **"Day-to-day weight shows energy balance."** Shifts of water and glycogen hide it over days.
- **Limits of the model.** One compartment, constant $k$ and $\rho$, and a change of intake kept up perfectly are idealisations. The model shows the shape of the response, not what will happen to one person, and it is not dietary advice.

## Connections

This page adds up, over the whole body, the reactions of [cellular energy metabolism](../cell-physiology/cellular-energy-metabolism.md), and applies the loop of [homeostasis and feedback control](homeostasis-and-feedback.md). *Thermoregulation* follows the heat that metabolism releases, *Regulation of blood glucose* the traffic of the main short-term fuel, and *Hypothalamus* the integrator of hunger and expenditure.
