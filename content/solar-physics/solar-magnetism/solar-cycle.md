---
id: solar-physics/solar-magnetism/solar-cycle
title: The solar cycle
summary: The eleven-year sunspot cycle, the butterfly diagram, Hale's polarity law and the twenty-two-year magnetic cycle.
prerequisites: [solar-physics/solar-magnetism/sunspots]
tags: [solar-physics, sunspots, solar-cycle, magnetic-field]
aliases: [ciclo solare, ciclo undecennale, diagramma a farfalla]
references:
  - title: "The Solar Cycle"
    author: David H. Hathaway
    url: https://arxiv.org/abs/1502.07020
    license: public-domain
    note: Checked Schwabe and Wolf, the dates and sizes of cycles, the average shape, the latitude law, Waldmeier effect, Hale's and Joy's laws and the polar field reversals.
  - title: "Observationally guided models for the solar dynamo and the role of the surface field"
    author: Robert H. Cameron and Manfred Schüssler
    url: https://arxiv.org/abs/2305.02253
    license: CC-BY-4.0
    note: Checked the exceptions to Hale's law, the transport of following polarity to the poles, and the link between polar field and next cycle.
  - title: "Long-term modulation of solar cycles"
    author: Akash Biswas, Bidya Binay Karak, Ilya Usoskin and Eckhard Weisshaar
    url: https://arxiv.org/abs/2302.14845
    license: CC-BY-4.0
    note: Checked the definition of the sunspot number, its revised version 2 and the history of the discovery.
  - title: "Astronomy 2e, The Solar Cycle"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59878/index.cnxml
    license: CC-BY-4.0
    note: Checked the polarity rules, the area covered by spots and the 22-year period.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Count the dark spots on the Sun every day for a few decades and a rhythm appears. In some years the disc is crowded with [sunspots](sunspots.md); some years later it may be blank for weeks; then the spots return. The rise and fall takes roughly eleven years and is called the **solar cycle**.

Each spot marks a place where strong magnetic field breaks through the surface, so counting spots is a crude way of measuring how much magnetic field the Sun is pushing out. When the direction of that field is measured too, the eleven-year rhythm turns out to be half of something longer: after one cycle the Sun's magnetic field has the opposite sign, and two cycles are needed to bring it back.

## Counting spots

Heinrich Schwabe, a German amateur, recorded sunspots from 1826 and announced in 1844 that their number varied with a period of about ten years. Rudolf Wolf then set up a daily index and extended it into the past with older observations. His **relative sunspot number** is

$$
R=k\,(10g+n),
$$

where $g$ is the number of spot groups on the disc, $n$ the number of individual spots, and $k$ a factor that brings different observers and telescopes to one scale. Groups get the weight of ten because they are much harder to miss than single small spots. An observer with $k=1$ who sees 3 groups containing 12 spots in all reports $R=30+12=42$. A single isolated spot already gives $R=11$, so the sunspot number is not the number of spots.

Daily values jump about as groups form, decay and rotate out of sight. The usual remedy is a running mean over 13 months, whose lowest and highest points define the *minimum* and *maximum* of a cycle. Cycles are numbered from the one that began in 1755. The series was later corrected ("version 2"), and numbers from different versions must not be mixed. This page uses the original scale.

## The shape and length of a cycle

No two cycles are alike. The smoothed maxima run from about 49 (cycles 5 and 6, early in the nineteenth century) to 201 (cycle 19, in 1958). Averaged together, cycles rise in about four years and fall in about seven. The average shape is well described by

$$
R(t)=\frac{A\,s^3}{e^{s^2}-c},\qquad s=\frac{t-t_0}{b},
$$

with $A=195$, $b=56$ months, $c=0.8$, and a start $t_0$ that falls 4 months before the minimum. The cubic makes the rise, the exponential the decline. This is a fit, not a theory.

Strong cycles climb faster. This is the **Waldmeier effect**, summarised by

$$
\text{rise time in months}\approx35+\frac{1800}{R_\text{max}} .
$$

A strong cycle with $R_\text{max}=200$ takes about 44 months to peak, and a weak one with $R_\text{max}=50$ about 71. The scatter is large, and the rule is much less clear when activity is measured by the number of groups alone.

## The butterfly diagram

Spots do not appear everywhere. At the start of a cycle they emerge in two belts, one in each hemisphere, centred some 25 to 28 degrees from the equator. As the years pass, new spots emerge closer and closer to the equator. Richard Carrington noticed this drift in the 1850s, and it is now known as **Spörer's law**. Plot the latitude of every spot against time, as in Maunder's diagram of 1904, and each cycle draws a pair of wings: the **butterfly diagram**.

The mean latitude of a belt follows nearly the same path in all cycles, strong or weak, if time is counted from the start $t_0$:

$$
\bar\lambda(t)=28^\circ\,e^{-(t-t_0)/90\ \text{months}},
$$

until it levels off near $7^\circ$. Individual spots do not make this journey, since they live from hours to a few months and stay close to the latitude where they were born. What moves is the *place of emergence*, which points to something migrating below the surface.

![Two average cycles. Top: a random sample of spot groups drawn from the average cycle shape and the mean latitude law, with a hand-chosen scatter. The leading spot has opposite polarity in the two hemispheres (filled circles and open squares), and the pattern swaps in the next cycle. Bottom: the average sunspot number with a sign that alternates between cycles, and a schematic north polar field, which passes through zero near each maximum.](../../../figures/solar-physics/solar-magnetism/solar-cycle-butterfly.svg)

## Hale's law and the twenty-two-year cycle

George Ellery Hale detected magnetic fields in sunspots in 1908 through the splitting of spectral lines, the method described in [solar magnetography](solar-magnetography.md). Spots often come in pairs lying roughly east to west. The spot in front, in the sense of the Sun's rotation, is called *leading*, the other *following*. After more than one cycle had been watched, Hale and his colleagues stated the **polarity laws** in 1919:

- the two spots of a pair have opposite polarity;
- during a given cycle nearly all leading spots in the northern hemisphere share one polarity, and nearly all those in the southern hemisphere have the other;
- in the next cycle both hemispheres switch.

The rule has exceptions, but it holds for up to 95 percent of the pairs. The simplest reading is that each pair is where a rope of east-west field has risen in a loop and cut the surface twice. The laws then say that the hidden east-west field, called *toroidal*, points in opposite directions north and south of the equator, and reverses from one cycle to the next.

The same study reported **Joy's law**: the pairs are slightly tilted, with the leading spot nearer the equator, and the tilt grows with latitude.

**Why eleven years looks like half of twenty-two.** Let the underlying field oscillate as $B(t)=B_0\sin(\pi t/P)$ with $P=11$ years. It returns to the same value and sign after $2P=22$ years. The number of spots cannot depend on the sign of $B$, because a spot is equally dark with either polarity. Suppose it goes as the square, the simplest function with that property:

$$
R\propto B^2=\tfrac12B_0^2\left[1-\cos\!\left(\frac{2\pi t}{P}\right)\right].
$$

This repeats every $P$. Any measure of activity that ignores sign has half the period of the field. The real curve is not a sine, but only the symmetry matters.

## The polar field

Around the poles there is a weaker, more spread-out field, of one polarity in the north and the other in the south, like that of a bar magnet. It is strongest near sunspot *minimum* and reverses near *maximum*. The first reversal observed took place in 1957 and 1958, and the two poles did not flip together: the south changed more than a year before the north.

Joy's law suggests the reason. When a tilted pair decays, its leading part, closer to the equator, tends to cancel with the leading flux of the other hemisphere, which has the opposite sign. More following flux is left behind, and surface flows carry it to the pole. There it first wipes out the old polar field, then builds a new one of opposite sign. The strength reached at minimum is strongly correlated with the size of the next maximum, which makes the polar field one of the best predictors of a coming cycle.

## Worked example: periods, sizes and drift

**Mean period.** Cycle 1 began at the minimum of February 1755 and cycle 23 ended at that of December 2008. The interval is 253 years and 10 months, or 3046 months, and contains 23 cycles:

$$
\bar P=\frac{3046}{23}=132.4\ \text{months}=11.0\ \text{years}.
$$

Single cycles stray far from the mean. Cycle 2 lasted from June 1766 to June 1775, 9.0 years; cycle 4 from September 1784 to April 1798, 13.6 years. The standard deviation of the 23 lengths is 14 months.

**Size at maximum.** Take $t-t_0=54$ months. Then $s=54/56=0.964$, $s^3=0.897$, $e^{s^2}=2.534$, and

$$
R=\frac{195\times0.897}{2.534-0.8}=101 .
$$

**Where the spots are.** At that moment $\bar\lambda=28^\circ e^{-0.6}=15.4^\circ$. The belt drifts at

$$
\left|\frac{\dd\bar\lambda}{\dd t}\right|=\frac{15.4^\circ}{90\ \text{months}}=0.171^\circ\ \text{per month}=2.05^\circ\ \text{per year}.
$$

One degree on the Sun is $2\pi\times6.96\times10^8\unit{m}/360=1.21\times10^7\unit{m}$, so the speed is $2.05\times1.21\times10^7/3.16\times10^7\approx0.8\unit{m/s}$. The belt moves at a slow walking pace.

**Overlap.** The next cycle starts, on average, 132 months after this one. The old belt is then at the $7^\circ$ limit while the new one appears near $28^\circ$. For a year or two both exist, and their opposite polarities tell them apart. A cycle therefore does not end when the next begins.

## Common misconceptions

**"The Sun is a clock with an eleven-year period."** Eleven years is an average, and the lengths above range from 9.0 to 13.6 years.

**"More spots make a dimmer Sun."** Averaged over months, the Sun is slightly *brighter* at maximum, because bright [faculae](active-regions-and-faculae.md) outweigh the dark spots. Spots cover less than half a percent of the surface even then.

**"The reversal is a sudden flip."** It is a gradual replacement of one weak polar field by another, spread over months to years and often out of step between the poles.

**"At minimum the magnetic field is gone."** The spots are few, but the polar field is then at its strongest.

## Connections

The cycle modulates nearly everything the Sun does, from flares to its ultraviolet output. *Grand minima and long-term solar activity* asks what happens when the cycle almost stops, and *the solar dynamo* explains how rotation and convection turn polar field into spot-forming field and back. That page must account for the facts collected here: the period, the drift towards the equator, the polarity laws and the offset between spots and poles.
