---
id: physiology/homeostasis/homeostasis-and-feedback
title: "Homeostasis and feedback control"
summary: "The maintenance of a stable internal environment by sensors, integrators and effectors acting through negative and, more rarely, positive feedback."
prerequisites: [anatomy/body-organization/levels-of-organization]
tags: [physiology, homeostasis, negative-feedback, positive-feedback, set-point, thermoregulation, blood-glucose]
references:
  - title: "Homeostasis"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Homeostasis"
    license: "CC-BY-SA-4.0"
    note: "Definition, Bernard 1849, Cannon 1926, sensors and effectors, ranges not fixed values, set-point resetting, thermoregulation, insulin and glucagon, baroreceptors, CO2 and pH, predictive homeostasis."
  - title: "Negative feedback"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Negative_feedback"
    license: "CC-BY-SA-4.0"
    note: "Error signal, large loop gain keeps the error small, phase shift causing overshoot and instability, biological examples including the baroreflex and hormone axes."
  - title: "Positive feedback"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Positive_feedback"
    license: "CC-BY-SA-4.0"
    note: "Oxytocin in childbirth, platelet activation in clotting, sodium channels in the action potential, lactation; loops ended by counter-signals or by removal of the stimulus."
  - title: "Human body temperature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Human_body_temperature"
    license: "CC-BY-SA-4.0"
    note: "Typical range 36.5-37.5 C, daily variation about 0.5 C, fever as a raised set point, hypothermia threshold 35 C."
  - title: "Thermoregulation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermoregulation"
    license: "CC-BY-SA-4.0"
    note: "Hypothalamus as the body's thermostat; warm and cold thermoreceptors in the peripheral and central nervous systems."
  - title: "Blood sugar level"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Blood_sugar_level"
    license: "CC-BY-SA-4.0"
    note: "Fasting range 3.9-5.5 mmol/L, after meals up to about 7.8 mmol/L, about 4 g of glucose in the blood of a 70 kg adult, insulin and glucagon."
aliases: [omeostasi, omeostasi e feedback, retroazione negativa e positiva]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The cells of the body live in a fluid whose temperature, acidity, salt content and sugar content must stay within narrow limits, while conditions outside change all the time: a person moves from a warm room into the snow, eats a large meal, or runs up a flight of stairs. **Homeostasis** is the set of processes that keeps the internal conditions roughly steady despite those changes. The idea was developed by the French physiologist Claude Bernard in the 19th century (he described it in 1849), and the American physiologist Walter Cannon coined the word in 1926.

The picture to keep in mind is a thermostat. A sensor measures the room temperature, a controller compares it with the setting, and a heater is switched on when the room is too cold and off when it is warm enough. The body uses the same logic, implemented by cells, nerves and hormones, at every [level of organisation](../../anatomy/body-organization/levels-of-organization.md) from single cells to the whole organism.

## The parts of a control loop

A homeostatic loop has three components acting on a **regulated variable**, the quantity being held steady, such as core temperature or blood glucose concentration.

- The **sensor** (or receptor) detects the value of the variable, or its change. Examples are thermoreceptors, which respond to warmth or cold; the **baroreceptors** in the walls of the aortic arch and carotid sinus, which respond to stretch caused by blood pressure; and the beta cells of the pancreas, which respond to the glucose concentration around them.
- The **integrator** (or control centre) compares the sensed value with a reference value, the **set point**, and sends out a command that depends on the difference, the **error**. For temperature the integrator is the hypothalamus, the body's "thermostat".
- The **effector** carries out the command and changes the variable. Effectors are muscles and glands: blood vessels in the skin, sweat glands, skeletal muscles, the liver.

The loop is closed because the effector changes the very variable the sensor measures. That closure is **feedback**. In **negative feedback**, the response opposes the deviation: a rise produces a response that lowers the variable, and a fall one that raises it. In **positive feedback**, the response reinforces the deviation, so that a change produces more of the same change.

![Left, a feedback loop: a change in the regulated variable, core temperature, is detected by a sensor (thermoreceptors), which signals the integrator (the hypothalamus); the integrator compares it with a set point and commands effectors (skin vessels, sweat glands, muscle), whose correction opposes the change. Right, a model response to a sustained disturbance starting at time zero: without feedback the deviation rises to the full disturbance, with negative feedback of gain 4 it settles at one fifth of it, and with positive feedback of gain 0.5 it grows to twice the disturbance](../../../figures/physiology/homeostasis/feedback-loop.svg)

The left half of the figure is the loop in words; the right half shows what negative and positive feedback do to the size of a deviation, using the simple model worked out below.

## Two physiological loops

**Core body temperature.** In healthy adults it typically lies between about $36.5$ and $37.5\unit{^\circ C}$, and in one person it varies by about $0.5\unit{^\circ C}$ over the day. Mammals sense core temperature with thermoreceptors in the hypothalamus itself, helped by warm and cold receptors elsewhere in the nervous system. When the core cools, the hypothalamus commands strong constriction of the blood vessels in the skin, which reduces heat loss, followed by shivering, heat production by skeletal muscle, if that is not enough. When the core warms, the skin vessels widen and sweating cools the body by evaporation. Each response opposes the deviation that set it off: this is negative feedback. Below about $35\unit{^\circ C}$ the regulation has failed and the state is called hypothermia.

**Blood glucose.** In a fasting adult without diabetes, glucose in blood plasma is usually about $3.9$ to $5.5\unit{mmol/L}$, and after a meal it may briefly rise to about $7.8\unit{mmol/L}$. When it rises, the beta cells of the pancreatic islets secrete **insulin**, which acts mainly on the liver, muscle and fat cells, making them take up glucose and store it, for example as glycogen in the liver. When glucose falls, insulin secretion drops to a low level and the alpha cells secrete **glucagon**, which releases glucose from the glycogen stores. Here a single cell type is both sensor and integrator, a reminder that the three components are roles, not necessarily separate organs. Reference ranges for glucose, like all laboratory ranges, vary between laboratories and populations.

Many other variables are held by negative feedback: arterial pressure through the baroreceptor reflex, and blood pH, around $7.4$, partly through the breathing centre, which adjusts the rate and depth of breathing and so the amount of carbon dioxide in the blood.

## Worked example 1: how much work does glucose regulation do?

The blood of a $70\unit{kg}$ adult holds only about $4\unit{g}$ of dissolved glucose. Suppose, as a round illustration, that a meal delivers $50\unit{g}$ of glucose to the blood, and that none of it left. The concentration would rise in proportion to the amount:

$$
c = 5.5\unit{mmol/L} \times \frac{4\unit{g} + 50\unit{g}}{4\unit{g}} \approx 74\unit{mmol/L},
$$

more than thirteen times the fasting value. In fact it rarely goes above about $7.8\unit{mmol/L}$, which corresponds to $4\unit{g} \times 7.8 / 5.5 \approx 5.7\unit{g}$ in the blood. So at least $(54 - 5.7) / 50 \approx 97\,\%$ of the incoming glucose must be moved out of the blood, into the liver, muscle and fat cells, while the meal is being absorbed. The estimate is rough, because absorption is spread over hours and glucose also spreads into the fluid around the cells, but its message holds: the regulated pool is small compared with the flows through it, so the loop must act continuously.

**Check.** The two numbers are consistent: $4\unit{g}$ at $5.5\unit{mmol/L}$, with a molar mass of $180\unit{g/mol}$ ($5.5\unit{mmol/L} \approx 0.99\unit{g/L}$), implies a volume of about $4\unit{L}$: the pool is a few litres of circulating fluid, not the whole body water.

## Worked example 2: why strong negative feedback holds a variable close to its set point

Let $x$ be the deviation of a variable from its set point and $d$ a sustained disturbance: the deviation it would cause with no regulation at all. Suppose the effectors produce a correction proportional to the deviation, $u = -Gx$, where the dimensionless number $G$ is the **loop gain**. At steady state the deviation is the disturbance plus the correction:

$$
x = d + u = d - Gx \quad\Longrightarrow\quad x = \frac{d}{1 + G}.
$$

Take, as an illustration, a heat load that would raise core temperature by $d = 2.0\unit{^\circ C}$ without regulation. A loop with $G = 4$ leaves $x = 2.0 / 5 = 0.4\unit{^\circ C}$; a loop with $G = 19$ leaves $0.1\unit{^\circ C}$. The values of $G$ are chosen for the example, not measured. Two lessons follow. A stronger loop holds the variable closer to the set point, as large loop gains keep the error signal small in any feedback system. But a proportional loop never removes the deviation completely: some error must remain to keep the effectors working.

For positive feedback the correction has the other sign, $u = +Gx$, and the same algebra gives $x = d/(1 - G)$: the deviation is amplified, doubled for $G = 0.5$, and for $G \ge 1$ there is no steady state at all and the deviation runs away.

**Checks.** With no feedback, $G = 0$, both formulas give $x = d$. As $G \to \infty$ in negative feedback, $x \to 0$. Both sides of each equation have the units of the variable, since $G$ is a pure number. The right half of the figure shows the same three cases in time, for a variable that relaxes with time constant $\tau$.

## Positive feedback

Positive feedback is useful when the body needs a fast, all-or-none event rather than stability. During childbirth, the hormone oxytocin drives contractions of the uterus, and the contractions in turn lead to the release of more oxytocin. In blood clotting, activated platelets release substances that activate more platelets. In a nerve cell, a small entry of sodium ions opens more sodium channels, producing the action potential. Each loop must be ended by a counter-signal or by the removal of its stimulus: the stretching of the cervix that feeds the loop ends once the baby is born, and other chemicals break down the clot. Without such a stop, positive feedback is a runaway.

## Common mistakes and limits

- **"Homeostasis means constant."** Variables are held within physiological ranges, not at fixed values, and the set point itself can move: core temperature follows a daily rhythm, and in **fever** the set point is raised, so the body warms itself deliberately.
- **"Negative feedback is bad, positive feedback is good."** The words describe the sign of the response, not its value. Negative feedback is the main way the body stays healthy.
- **Delays cause oscillation.** If the correction arrives late, it can overshoot, and a feedback loop with too much delay at high gain can become unstable and swing back and forth.
- **Not all control is feedback.** The body also acts in anticipation of a change, before any error appears, and then relies on negative feedback to correct any overshoot. Behaviour, such as seeking shade, is part of regulation too.
- **Loss of a loop causes disease.** If the glucose feedback loop fails, blood glucose rises far beyond its range, as in diabetes mellitus.

## Connections

This page sets up the vocabulary for many later ones. *Thermoregulation*, *Regulation of blood glucose*, *Regulation of arterial blood pressure* and *Control of breathing* each work through one loop in detail. *Energy balance and metabolic rate* applies the same logic to body mass, and the *Hypothalamus* and *The hypothalamic–pituitary axis* describe the main integrator and the hormone loops it runs. In pathology, *Cellular adaptations to stress* begins where a cell can no longer hold its internal environment steady, and *Progression of chronic kidney disease* shows what happens when an organ that serves many loops slowly fails.
