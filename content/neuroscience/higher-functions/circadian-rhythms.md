---
id: neuroscience/higher-functions/circadian-rhythms
title: "Circadian rhythms"
summary: "The roughly 24-hour biological clock in the suprachiasmatic nucleus, its molecular feedback loop and its resetting by light."
prerequisites: [neuroscience/nervous-system-organisation/hypothalamus]
tags: [neuroscience, circadian-rhythm, suprachiasmatic-nucleus, clock-genes, entrainment, melatonin, phase-response-curve]
aliases: [ritmi circadiani, orologio biologico, nucleo soprachiasmatico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Photic Entrainment of the Circadian System"
    author: "A. Ashton, R. G. Foster, A. Jagannath"
    url: "https://doi.org/10.3390/ijms23020729"
    license: "CC-BY-4.0"
    note: "Clock-gene loop, phase response curve, melanopsin cells, retinohypothalamic tract, induction of Per1 and Per2, resetting of about one hour per day."
  - title: "Off the Clock: From Circadian Disruption to Metabolic Disease"
    author: "E. Maury"
    url: "https://doi.org/10.3390/ijms20071597"
    license: "CC-BY-4.0"
    note: "About 20,000 neurons in the nucleus, grafts that carry their own period, REV-ERB and ROR loop, casein kinase 1, clocks in other organs, simulated shift work."
  - title: "Non-24-Hour Sleep–Wake Rhythm Disorder in the Totally Blind: Diagnosis and Management"
    author: "M. A. Quera Salva, S. Hartley, D. Léger, Y. A. Dauvilliers"
    url: "https://doi.org/10.3389/fneur.2017.00686"
    license: "CC-BY-4.0"
    note: "Free-running rhythms without light perception, the drift for a period of 25.2 h, melatonin and its suppression by light."
  - title: "Circadian Rhythms of the Hypothalamus: From Function to Physiology"
    author: "R. Van Drunen, K. Eckel-Mahan"
    url: "https://doi.org/10.3390/clockssleep3010012"
    license: "CC-BY-4.0"
    note: "Lesions of the nucleus in rats (1972), fetal grafts in hamsters, rhythm of the isolated tissue, food-anticipatory activity without the nucleus."
  - title: "Circadian rhythm"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Circadian_rhythm"
    license: "CC-BY-SA-4.0"
    note: "Three defining criteria, de Mairan, Konopka and Benzer, Nobel Prize 2017, mean human period, time of the temperature minimum."
---
Put a person in a cave, or in a laboratory without clocks, windows or a timetable, and they will still sleep and wake once in about a day. Body temperature will still fall at night, and the hormone melatonin will still rise. Nothing outside gives the signal, so the signal must come from inside: the body *carries* a clock.

A **circadian rhythm** (Latin *circa*, about, and *dies*, day) is such a self-made daily rhythm. The word "about" is the key to this page. The inner clock is not exact. Like a cheap wristwatch, it is useful because something corrects it every day, and in mammals that something is chiefly **light**.

## What counts as circadian

A daily change is not enough: a stone in the garden is warm every afternoon. Three properties mark a circadian rhythm.

1. **It persists in constant conditions**, with its own period of about 24 hours. The rhythm is then said to *free-run*.
2. **It can be entrained**: outside signals, called **zeitgebers** (time givers), pull it into step with the day.
3. **It is temperature-compensated**: its period changes little with temperature, whereas most chemical reactions speed up in the warmth.

In 1729 Jean-Jacques d'Ortous de Mairan saw the leaves of a mimosa keep their daily movement in continuous darkness, an early sign of the first property.

## Where the master clock is

The **suprachiasmatic nucleus** (SCN) is a pair of small cell groups in the [hypothalamus](../nervous-system-organisation/hypothalamus.md), just above the crossing of the optic nerves, with some $20\,000$ neurons. Three kinds of experiment single it out.

- Destroying it in rats abolishes the daily rhythm of movement and drinking.
- Tissue taken out of the brain goes on oscillating by itself in a dish.
- Hamsters without an SCN regain a rhythm when fetal SCN tissue is grafted, and the *period* of the new rhythm is that of the **donor's** genes.

A lesion shows that a part is needed; the graft shows that it sets the time.

Clocks of the same molecular type also run in cells of the liver and many other organs. The SCN keeps them in step, but meals can shift some of them, the liver's in particular, away from it.

## A loop that takes a day

How can molecules measure 24 hours, when their reactions take seconds? By **negative feedback with a long delay**.

1. Two proteins, **CLOCK** and **BMAL1**, join and switch on the *Period* (*PER*) and *Cryptochrome* (*CRY*) genes.
2. The messenger RNA is translated, and PER and CRY proteins slowly build up. Enzymes such as casein kinase 1 mark them for destruction, which slows the build-up.
3. PER and CRY enter the nucleus and block CLOCK and BMAL1. Their own genes fall silent.
4. The existing PER and CRY are broken down. The block is lifted, and the cycle starts again.

[Feedback](../../physiology/homeostasis/homeostasis-and-feedback.md) without much delay holds a quantity steady. With a long delay, the brake arrives late, the product overshoots, the brake then stays on too long, and the level swings up and down. A second loop, through the proteins REV-ERB and ROR, makes *BMAL1* itself rise and fall and helps to stabilise the rhythm.

The speed of the breakdown sets the pace. Some people with *familial advanced sleep phase disorder* carry a change in PER2, or in casein kinase 1, that alters this step; they become sleepy in the late afternoon and wake very early.

The first mutation of a clock gene, *period*, was found in fruit flies by Ron Konopka and Seymour Benzer and published in 1971. Work on the mechanism in flies brought Jeffrey Hall, Michael Rosbash and Michael Young the Nobel Prize in 2017.

![Left, a clock cell: in the nucleus CLOCK and BMAL1 switch on the genes PER and CRY; over hours the proteins PER and CRY accumulate and block CLOCK and BMAL1, then are broken down and the cycle restarts; light at night, through the eye and the suprachiasmatic nucleus, makes the cell produce more PER. Right, a model curve of the shift of the clock against the body time of light, in hours after the temperature minimum: light from hour 0 to 12 moves the clock up to one hour earlier, light from hour 12 to 24 up to one hour later; the needed advance of 0.15 hours is met at a stable point at hour 11.4 and an unstable one at hour 0.6](../../../figures/neuroscience/higher-functions/circadian-rhythms.svg)

## How light sets the clock

A small group of ganglion cells in the retina contain their own light-sensitive pigment, **melanopsin**. They also collect signals from rods and cones. Their axons run to the SCN in the *retinohypothalamic tract* and release glutamate and a peptide, PACAP. In the SCN cell calcium and cyclic AMP rise, the factor **CREB** is activated, and more *PER* is transcribed.

The same event has opposite results at different times.

- **In the evening and early night**, PER is due to fall. Extra PER postpones the fall: the clock is **delayed**.
- **In the late night and early morning**, PER is due to rise. Extra PER starts the rise sooner: the clock is **advanced**.
- **By day** the response is damped, and in many animals, above all nocturnal rodents, light then has little effect. In people the insensitive stretch is less clear.

A graph of the shift against the time of light is a **phase response curve**. In people the change from delay to advance falls near the minimum of body temperature, on average around 5 in the morning, some two hours before usual waking.

## Worked example 1: a clock without light

In a month-long study of 157 people the free-running period averaged $24.15\unit{h}$, nine minutes too long, with a standard deviation of $12$ minutes. In people who perceive no light at all the correction is often missing. In some of them the rhythm drifts round the clock, and spells of poor sleep come and go with it.

Let the period be $\tau$. After each internal day the clock is late by $\tau - 24$. It is back in step when the delays add up to a full day, after $n = 24/(\tau - 24)$ internal days. In calendar days this takes

$$
\frac{n\tau}{24} = \frac{\tau}{\tau - 24}.
$$

For $\tau = 24.5\unit{h}$ this gives $24.5/0.5 = 49$ days, in which the person's body has lived through only $48$. For $\tau = 25.2\unit{h}$ it gives $21$ days. **Check:** a clinical review gives the same figure: with a period of $25.2\unit{h}$ a person is in step with the day, and free of symptoms, for a short time every three weeks. *Limiting case:* as $\tau \to 24$ the time becomes infinite, since a perfect clock never drifts.

## Worked example 2: six time zones

Model the phase response as $s(p) = a\sin(2\pi p/24)$, where $p$ is the body time at which the day's light is centred, in hours after the temperature minimum. A positive $s$ is an advance. Take $a = 1\unit{h}$, an assumed value for ordinary light. Each day $p$ changes by

$$
p_\text{new} = p + s(p) - (\tau - 24).
$$

In a steady state $s(p) = 0.15\unit{h}$. There are two solutions, $p = 0.6$ and $p = 11.4$. At the second a small error corrects itself: if light comes a little early in body time, it advances the clock more, and vice versa. At the first, errors grow. Light therefore settles in the middle of the *body's* day, where it disturbs least.

Now fly east across six time zones. Local light arrives six hours early for the body, at $p = 5.4$. The rule gives a remaining error of $5.2$, $4.3$, $3.5$ and $2.8\unit{h}$ after one to four days, and $0.5\unit{h}$ after ten. Flying west by six zones it gives $2.2\unit{h}$ after four days and $0.4$ after ten. The westward shift is faster because a clock that naturally runs late has only to be allowed to do so.

**Check.** The fastest change, just over an hour a day, agrees with the rate of about an hour a day typical of mammals. In the laboratory, $6.7$ hours of very bright light shifted people more: the curve measured $5\unit{h}$ from its lowest to its highest point, as with $a = 2.5$. *Limit:* a shift of about twelve zones puts the light near the unstable point, and the clock may move either way.

## From the clock to the body

SCN neurons fire faster by day than by night. Their signals, carried through neighbouring parts of the hypothalamus, time sleepiness, body temperature, cortisol and **melatonin**. Melatonin is made by the pineal gland at night and suppressed by light, so it reports darkness to the body and back to the SCN. It peaks at night in day-active and night-active animals alike: a signal of *night*, not of sleep.

When behaviour and clock disagree, as in night work, the organs receive contradictory orders. In healthy volunteers, three days of imposed misalignment were enough to raise 24-hour blood pressure and markers of inflammation.

## Common mistakes and limits

- **"The clock makes us sleep."** It opens and closes a window. How tired we are also depends on how long we have been awake.
- **"Without light there is no rhythm."** There is one, but it drifts.
- **"Everyone's clock runs slow."** In the study above, $35\,\%$ of the women and $14\,\%$ of the men had periods below 24 hours.
- **"Blind people cannot be entrained."** The melanopsin cells can survive when rods and cones are lost, and many people without light perception keep a normal rhythm, probably with help from other signals.
- **Limits.** The gene circuit is known mainly from mice and cell cultures. The sine curve treats a whole day's light as one pulse and ignores its strength, colour and history.

## Place in the wiki

This page gives a time axis to the [hypothalamus](../nervous-system-organisation/hypothalamus.md) and shows feedback working as an oscillator. *Sleep stages and their regulation* adds the second process that controls sleep, and *Retina and phototransduction* describes the cells of the eye.
