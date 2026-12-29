---
id: planetary-science/surfaces-and-impacts/crater-counting-and-surface-ages
title: Crater counting and the dating of planetary surfaces
summary: How the number and size distribution of impact craters on a surface, calibrated against radiometric ages of lunar samples, gives the time since that surface formed, and where the method fails.
prerequisites: [planetary-science/surfaces-and-impacts/crater-morphology, planetary-science/solar-system-overview/radiometric-age-of-the-solar-system]
tags: [planetary-science, impact-craters, geochronology]
aliases: [conteggio dei crateri, datazione delle superfici planetarie]
references:
  - title: "Impact Craters (Astronomy 2e, 9.3)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59833/index.cnxml
    license: CC-BY-4.0
    note: Checked the present lunar cratering rates for 1, 10 and 100 km craters, the tenfold highland excess, and Meteor Crater's age and size.
  - title: "The Lunar Surface (Astronomy 2e, 9.2)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59832/index.cnxml
    license: CC-BY-4.0
    note: Checked the radiometric ages of highland and mare samples, the 83 and 17 percent area shares, and the age of the Orientale basin.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Impacts fall on a planetary surface more or less at random, and on an airless, geologically quiet world the craters they leave stay put. A fresh lava plain starts with no craters and collects them as time passes, like a sheet of paper left out in the rain collects spots. Count the spots per unit area and, if you know how fast the rain falls, you know how long the sheet has been out. That is the whole idea of **crater counting**. The difficulty lies in the rate: nobody has watched long enough to measure it directly, so it has to be calibrated on surfaces whose ages are known in another way. On the Moon, rocks returned by the Apollo and later missions have been dated in the laboratory, and the crater densities at their landing sites turn crater counts into absolute ages. The calibrated Moon is then used, with corrections, to date surfaces on Mercury, Mars and beyond, where no samples exist.

## What is counted and what age it gives

On an image of a surface unit, every crater above some diameter is measured, and the result is expressed as a **cumulative crater density** $N(>D)$, the number of craters with diameter larger than $D$ per unit area, usually per $10^6\unit{km^2}$. Two things are read from it. The total at a reference diameter, often $1\unit{km}$, measures age. The way $N$ falls with $D$, the **size-frequency distribution**, checks that the counted population is the one expected from impacts, and reveals when small craters have been erased or added.

The age obtained is the time since the surface was last wiped clean: since the lava that forms a mare cooled, since an ejecta blanket was laid down, or since an ice shell was resurfaced. It is not the age of the planet or of the rock below. A young lava flow on an old body has a young crater age.

## Counting as a rate problem

Suppose craters of diameter at least $D$ form at a rate $\phi(D,t)$ per unit area per unit time. A surface that formed at time $T$ before the present and has not been disturbed since holds

$$
N(>D) = \int_0^T \phi(D,t)\,\dd t .
$$

If the rate has been constant, $N = \phi T$ and the age is simply $T = N/\phi$. Because the impactor population changes slowly, the rate is usually written as a product of a size part and a time part, $\phi(D,t) = f(D)\,g(t)$, so the size distribution keeps the same shape at every age and only its height grows. This is why a single reference diameter is enough to compare surfaces of different ages.

The present-day lunar rate can be estimated in two independent ways: from the craters on the maria, whose ages are known, and from the number of asteroids and comets crossing the Moon's orbit today. Both give about one $1\unit{km}$ crater somewhere on the Moon every $200\,000$ years, one $10\unit{km}$ crater every few million years, and one or two $100\unit{km}$ craters every billion years. Dividing by the Moon's surface area, $4\pi(1738\unit{km})^2 = 3.80\times10^7\unit{km^2}$, turns the first figure into a rate per unit area:

$$
\phi(1\unit{km}) = \frac{1}{2\times10^5\unit{yr}\times3.80\times10^7\unit{km^2}} \approx 132 \text{ craters per } 10^6\unit{km^2} \text{ per } 10^9\unit{yr}.
$$

The same three rates also show the shape of $f(D)$. Per billion years the Moon gains about $5000$ craters of $1\unit{km}$, a few hundred of $10\unit{km}$ and one or two of $100\unit{km}$: each tenfold step in size cuts the number by a factor of between about ten and a few hundred. Small craters vastly outnumber large ones, so counts at small diameters give good statistics on small areas, and large craters are needed only for very old or very large regions.

## Calibration and the early bombardment

The constant-rate assumption can be tested on the Moon itself. The maria, with radiometric ages of $3.3$ to $3.8$ billion years, carry roughly the number of craters that today's rate would produce in that time. The highlands, whose rocks are $4.1$ to $4.4$ billion years old, carry about ten times as many craters per unit area. At a constant rate, ten times the craters would mean ten times the age, some 35 billion years, far more than the roughly $4.5$ billion year age of the solar system set by [radiometric dating of meteorites](../solar-system-overview/radiometric-age-of-the-solar-system.md). The conclusion is that the impact rate was much higher before about $3.8$ billion years ago and has been roughly steady since.

The calibrated relation between crater density and age, the **chronology function**, is therefore nearly a straight line for the last three billion years and turns steeply upwards for older surfaces. Its shape is fixed by fitting crater densities at sampled sites. In the old, steep part, a large difference in crater density means a small difference in age, so crater counting resolves ancient surfaces poorly in absolute terms but still orders them reliably. In the straight part, the age is directly proportional to the count.

![Expected density of 1 km lunar craters against surface age for a constant present-day impact rate, proportional to age and curved here only because the vertical axis is logarithmic; the maria, with radiometric ages of 3.3 to 3.8 billion years, sit on the line, while the highlands, with ten times the crater density and ages of 4.1 to 4.4 billion years, lie far above it, showing that early impact rates were much higher.](../../../figures/planetary-science/surfaces-and-impacts/crater-count-age.svg)

## Worked example: dating a mare plain

Take an illustrative mare plain of area $A = 1.0\times10^5\unit{km^2}$ on which a careful count finds $n = 45$ craters of about $1\unit{km}$ or larger (the count is invented for this example). The density is $N = n/A = 450$ per $10^6\unit{km^2}$. With the constant rate above,

$$
T = \frac{N}{\phi} = \frac{450}{132\text{ per }10^9\unit{yr}} \approx 3.4\times10^9\unit{yr}.
$$

Craters fall at random, so the count follows Poisson statistics with a standard deviation of $\sqrt{n} = 6.7$. The fractional error is $6.7/45 = 15$ percent, so the age is $3.4\pm0.5$ billion years from counting alone, before any uncertainty in the calibration. Counting over twice the area doubles $n$ and so reduces the fractional error only by a factor of $\sqrt2$.

```python
import numpy as np
A_moon = 4 * np.pi * 1738.0**2                 # km^2
phi = 1 / 2e5 * 1e9 / A_moon * 1e6             # per 10^6 km^2 per Gyr
n, area = 45, 1.0e5
N = n / area * 1e6
T = N / phi
print(f"phi = {phi:.0f}, N = {N:.0f}, T = {T:.2f} +/- {T/np.sqrt(n):.2f} Gyr")
```

```output
phi = 132, N = 450, T = 3.42 +/- 0.51 Gyr
```

As a check, the result lies inside the sampled range for the maria, which is how the rate was calibrated in the first place, so this is a consistency test rather than a new measurement. As a limiting case, a surface with no craters at all gives $T = 0$ with an upper limit: if the counted area should gain one crater every $\tau$ years and none is found, the surface is very probably younger than a few times $\tau$. Applied to Earth, where Meteor Crater in Arizona is about a kilometre across and about $50\,000$ years old, the method fails because erosion and plate tectonics remove craters far faster than they form.

## Where the method goes wrong

**Saturation.** On very old terrain, new craters destroy old ones as fast as they form, and the density stops rising. Counts on a surface near this state give only a minimum age, which is one reason the oldest lunar terrains are hard to date by craters.

**Secondary craters.** Blocks thrown out by a large impact make their own craters, often in clusters and chains. They are not part of the random primary population, and including them makes a surface look older. Counters avoid obvious clusters and rays, but scattered secondaries are hard to exclude at small diameters.

**Erasure and resurfacing.** Thin lava flows, dust, ice or slow slumping of the surface remove small craters first. The size-frequency distribution then bends below the expected curve at small $D$, and only the larger craters date the original surface.

**Target and impactor differences.** The same impact makes a larger crater in loose regolith than in solid rock, and gravity changes the scaling, as discussed in [impact cratering mechanics](impact-cratering-mechanics.md). Transferring the lunar chronology to Mars or Mercury also requires a model of how the flux of impactors there compares with that at the Moon. These corrections are a major source of disagreement between published ages for the same Martian surface.

## Misconceptions

A common error is to treat a crater age as the age of the planet. It dates the last resurfacing of one unit. Another is to assume that heavily cratered means proportionally older; because the early rate was so high, the oldest lunar terrains are only a few hundred million years older than the maria despite ten times the craters. Finally, relative ages from crater counts are often more secure than absolute ones: two surfaces on the same body, counted the same way, are compared without needing the calibration at all.

## Connections

The method relies on recognising impact craters and their size classes, set out in [crater morphology](crater-morphology.md), and on laboratory ages from [radiometric dating](../solar-system-overview/radiometric-age-of-the-solar-system.md). The Moon that supplies the calibration is described in [the Moon](../terrestrial-planets-and-the-moon/the-moon.md). Crater ages underpin the histories told on later pages about *lunar geology*, *Mars* and its *water and climate history*, and *tectonics on other worlds*, and they explain why the [space weathering and regolith](space-weathering-and-regolith.md) layer is thicker on older surfaces.
