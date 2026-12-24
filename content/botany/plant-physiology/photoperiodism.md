---
id: botany/plant-physiology/photoperiodism
title: "Photoperiodism"
summary: "How plants measure the length of the night with phytochrome and a clock, and time their flowering."
prerequisites: [botany/plant-physiology/plant-hormones]
tags: [photoperiodism, phytochrome, flowering, circadian-clock, florigen]
aliases: ["fotoperiodismo", "fotoperiodo"]
references:
  - title: "Biology 2e, Plant Sensory Systems and Responses"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66601/index.cnxml
    license: CC-BY-4.0
    note: "Pr and Pfr, peaks near 667 and 730 nm, slow dark reversion, short-day, long-day and day-neutral plants, use of blackout cloth and lamps."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A warm week in February and a cool one in June can mislead a plant that relies on temperature. The length of the night does not: at a given place it follows the same course every year. Many plants use it as a calendar. The picture to keep in mind is a clock that asks a question at a certain hour: is it light or dark now? The answer changes with the season.

## Short-day, long-day and day-neutral plants

**Photoperiodism** is a biological response to the relative lengths of day and night. Besides flowering it can control the setting of winter buds, the formation of tubers and other changes. For flowering, plants fall into three broad groups.

- **Short-day plants** flower, or flower sooner, when the night is *longer* than a **critical night length**. Many chrysanthemums, soybean and rice varieties behave this way.
- **Long-day plants** flower, or flower sooner, when the night is *shorter* than a critical length. Spinach and *Arabidopsis thaliana* are examples.
- **Day-neutral plants** do not use day length to time flowering, as in many tomato varieties.

The critical length depends on the species and variety, and often on age and temperature. In some plants the requirement is absolute; in others the right photoperiod only hastens flowering. The names say on which *side* of the threshold a plant flowers, not how long the threshold is. If a short-day plant needs more than 10 h of night and a long-day plant needs less than 13 h, both flower with a night of 12 h.

## The night is what counts

In nature day and night add up to 24 h, so a longer night always means a shorter day. In a growth chamber they can be separated. Consider a short-day plant with a critical night of 10 h:

| Treatment | Longest unbroken dark period | Short-day plant |
|---|---|---|
| 12 h light, 12 h dark | 12 h | flowers |
| 16 h light, 8 h dark | 8 h | stays vegetative |
| 12 h light, 12 h dark with a brief flash of light in the middle | 6 h | stays vegetative |
| 12 h light with a brief dark break, 12 h dark | 12 h | flowers |

The third row is the decisive one. The total darkness has hardly changed, but the flash, a **night break**, cancels its effect. Darkness must be *continuous*. In many long-day plants a night break does the reverse and promotes flowering, though often a longer exposure is needed. The table shows the typical pattern; the strength of the effect depends on species and on the hour of the flash.

## Phytochrome: the light detector

Which pigment sees the flash? Red light is the most effective colour in the classic short-day cases, and far-red light given just after it can undo the effect. This reversibility points to **phytochrome**, a protein with a bound pigment and two forms:

$$
\mathrm{P_r} \;\underset{\text{far-red, about } 730\ \mathrm{nm}}{\overset{\text{red, about } 667\ \mathrm{nm}}{\rightleftharpoons}}\; \mathrm{P_{fr}}
$$

$\mathrm{P_{fr}}$ is the active form for most responses. Sunlight contains much red light, so by day a large share of the phytochrome is $\mathrm{P_{fr}}$. It is a share and not the whole, because both forms absorb over broad, overlapping bands. In darkness $\mathrm{P_{fr}}$ slowly reverts to $\mathrm{P_r}$ or is broken down.

In a sequence of flashes the *last* colour decides: red, far-red, red acts like red; red, far-red, red, far-red acts like darkness. The far-red must follow promptly, before $\mathrm{P_{fr}}$ has passed on its signal.

## Why a simple hourglass is not enough

An attractive idea is that the plant times the night by the decay of $\mathrm{P_{fr}}$, as sand runs through an hourglass. Suppose that it decays exponentially with half-life $t_{1/2}$:

$$
\frac{P(t)}{P(0)} = 2^{-t/t_{1/2}}
$$

With an illustrative half-life of 1 h, after 8 h the fraction left is $2^{-8} = 0.0039$, and after 10 h it is $2^{-10} = 0.00098$. To tell these nights apart, a cell would have to distinguish 0.4% from 0.1%. A slower decay would leave more signal, but the rate of such a reaction usually changes with temperature, so that a warm night would seem longer than a cold one.

The model also fails a test. When plants are kept in very long darkness and given a night break at different hours, sensitivity to the flash often rises and falls with a period of about a day. An hourglass runs out once; a rhythm returns. Time is therefore kept mainly by the **circadian clock**, an internal oscillator with a period near 24 h, which is reset by light and compensated for temperature. Phytochrome and the blue-light receptors tell the clock when it is day, and tell the flowering pathway whether light is present.

## Coincidence: how the clock reads the season

The **external coincidence model** joins the two parts. The clock opens a light-sensitive phase at a fixed time of its cycle. Light during that phase gives one result, darkness another.

*Arabidopsis*, a long-day plant, shows the mechanism:

1. The clock makes the messenger RNA of the gene *CONSTANS* (*CO*) abundant late in the day and into the night.
2. In darkness the CO protein is quickly destroyed. In the light of a late afternoon it is stabilised.
3. On a short day the RNA peaks after dusk, so little protein accumulates. On a long day the RNA and the light overlap, and CO builds up.
4. CO switches on *FLOWERING LOCUS T* (*FT*) in the veins of the leaf.
5. The FT protein travels in the phloem to the shoot tip, where with a partner protein it activates genes that turn a leaf-making meristem into a flower-making one.

FT is a main component of **florigen**, the mobile flowering signal inferred long before from grafts: a leaf from an induced plant can make an uninduced one flower. The leaf perceives day length, the tip responds. Unlike the classical hormones, this messenger is a protein.

Rice, a short-day plant, has related genes, but its CO relative represses the *FT*-like gene on long days. Similar parts wired with a different sign give the opposite response. Other species use further variants, so *Arabidopsis* is a model and not a universal plan.

## A calendar worked out for one latitude

For latitude $\varphi$ and solar declination $\delta$, treating the Sun as a point and neglecting refraction, the night lasts

$$
N = 24\unit{h} - \frac{24\unit{h}}{\pi}\arccos(-\tan\varphi\,\tan\delta)
$$

with the arccosine in radians. The formula holds where the Sun rises and sets every day; near the poles in midsummer or midwinter the arccosine has no value. At the equator $\tan\varphi = 0$, the arccosine is $\pi/2$ and $N = 12\unit{h}$ all year, as expected.

At $45^\circ$ north on the June solstice, $\delta = 23.44^\circ$ and $-\tan\varphi\,\tan\delta = -0.434$. The arccosine is $2.019$, so $N = 24 - 15.4 = 8.6\unit{h}$. In December it is $15.4\unit{h}$.

![Length of the night through the year at 30, 45 and 60 degrees north, shortest in June. The farther north, the larger the swing. The horizontal dashed line marks a critical night of 10 hours: the 45 degree curve is below it between the two circles, from late April to mid August, while the 30 degree curve never falls below it.](../../../figures/botany/plant-physiology/night-length-and-critical-night.svg)

A plant with a critical night of 10 h at $45^\circ$ meets its threshold around 29 April and again around 12 August. A short-day plant that germinates in May stays vegetative until August, then receives nights long enough to flower. At $30^\circ$ the shortest night is about $10.1\unit{h}$, so the same variety is never held back. This is one reason why crop varieties are bred for bands of latitude. Real plants also respond to twilight, which makes the effective night somewhat shorter than this formula.

## Common mistakes

- **"Short-day plants need little light."** They need long nights. They still have to photosynthesise.
- **"Short-day means a critical day below 12 h."** The threshold can lie on either side of 12 h.
- **"Phytochrome is the clock."** It is a light detector that informs the clock and the pathway.
- **"Day length alone decides."** Many plants must first reach a certain age, and some need a long cold period, called vernalisation.

## Connections

The flowering signal extends the picture of long-distance messengers given in [plant hormones](plant-hormones.md), and gibberellins also promote flowering in many long-day plants. The organs that result are described in *Flowers*. *Tropisms* covers the response to the direction of light, and *Circadian rhythms* explains how a cell builds a clock.
