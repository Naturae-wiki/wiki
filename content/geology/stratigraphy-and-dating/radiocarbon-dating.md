---
id: geology/stratigraphy-and-dating/radiocarbon-dating
title: "Radiocarbon dating"
summary: "Production of carbon-14 in the atmosphere, its uptake by organisms, calibration curves and the range of the method."
prerequisites: [geology/stratigraphy-and-dating/radiometric-dating-principles]
tags: [radiocarbon, geochronology, calibration, quaternary]
aliases: ["datazione al radiocarbonio", "metodo del carbonio-14"]
references:
  - title: "Radiocarbon dating"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Radiocarbon_dating
    license: CC-BY-SA-4.0
    note: "Checked: production, isotope ratio, half-lives, Libby's work, reservoir and hemisphere effects, contamination figures, sample sizes, age limit, IntCal20 and the tree-ring record."
  - title: "Radiocarbon calibration"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Radiocarbon_calibration
    license: CC-BY-SA-4.0
    note: "Checked: meaning of BP, 1967 curve, combination of errors, the 1180-1210 and 1270 BP examples, wiggle-matching and the New Zealand tephra date."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A living tree takes in carbon from the air every day, and a tiny part of that carbon is radioactive. When the tree dies the intake stops, but the decay goes on. The radioactive part, carbon-14, therefore shrinks at a known rate, and what is left in a piece of wood tells how long ago the tree stopped growing. The method works for what was once alive, and for shells and some other carbonates, over roughly the last 50,000 years. That is a very short stretch of geological time, but it covers the end of the last ice age and all of written history.

The idea came from Willard Libby, who tested it with James Arnold on objects of known age. They published the results in 1949, and Libby received the Nobel Prize in Chemistry in 1960.

## Where carbon-14 comes from and how it enters living things

Cosmic rays release neutrons high in the atmosphere. Some of these strike nitrogen nuclei and turn them into carbon-14:

$$
\mathrm{n + {}^{14}N \rightarrow {}^{14}C + p} .
$$

The new atom is soon oxidised to $\mathrm{CO_2}$ and mixes with the rest of the air. Plants take it up by [photosynthesis](../../biochemistry/metabolism/photosynthesis.md), and animals by eating plants. Meanwhile carbon-14 returns to nitrogen by [beta decay](../../nuclear-physics/decays/beta-decay.md), with a half-life of $5700 \pm 30$ years. Production and decay roughly balance, so the air holds a small and fairly steady amount: about $1.25$ atoms of carbon-14 for every $10^{12}$ of carbon-12.

**How little this is.** One gram of modern carbon has about $5\times10^{22}$ atoms, of which $6.2\times10^{10}$ are carbon-14. With the decay constant $\lambda = \ln 2/5700\unit{yr} = 3.85\times10^{-12}\unit{s^{-1}}$, this gives $0.24$ decays per second, or 14 per minute. A single milligram gives only about 21 decays in a whole day, although it still contains 62 million carbon-14 atoms.

These numbers explain the two ways of measuring. *Beta counting* waits for decays and typically needs at least $10\unit{g}$ of sample. *Accelerator mass spectrometry* (AMS) counts the atoms themselves, by separating the isotopes in a magnetic field. It can work with half a milligram of carbon, so a single seed can be dated.

## From a ratio to a radiocarbon age

The [law of radioactive decay](../../nuclear-physics/decays/radioactive-decay-law.md) says that after a time $t$ the fraction left is $e^{-t/\tau}$, where $\tau$ is the mean life. Let $F$ be the **fraction modern**: the $\mathrm{{}^{14}C/{}^{12}C}$ ratio of the sample divided by that of a standard, which represents the air of 1950 without the effect of fossil fuels. Solving for time gives the **radiocarbon age**

$$
t_\text{R} = -8033\unit{yr}\,\ln F .
$$

The constant 8033 years corresponds to a half-life of 5568 years, a value adopted in the early years of the method. It is about $2\%$ too short, and it is kept on purpose so that old and new results can be compared. The error does no harm, because the calibration described below uses the same constant and removes it.

Ages are quoted in radiocarbon years BP, "before present", where the present is fixed at 1950. Before the formula is applied, the ratio is corrected for **fractionation**: photosynthesis prefers light carbon, so different materials start with slightly different ratios. The shift is found from the stable isotope carbon-13, and all samples are converted to the value that wood would have.

**Example.** Charcoal from a hearth gives $F = 0.250 \pm 0.001$. Then $t_\text{R} = 8033\times\ln 4 = 11\,136$ years. The uncertainty is $8033\,\Delta F/F = 32$ years, so the result is written $11\,140 \pm 30$ BP. This is not yet a calendar age.

## Why a calibration is needed

The formula assumes that the air always had the same ratio. It did not. The production rate varies, and carbon moves between air, ocean and living matter. A change of $1\%$ in the ratio shifts an age by about 80 years.

Tree rings gave the way out. Each ring stops exchanging carbon after the year it grows, and its true age can be counted. Measuring carbon-14 ring by ring gives radiocarbon age as a function of calendar age. Hans Suess published the first such **calibration curve** in 1967. In the 2020 version, IntCal20, the continuous tree-ring record of the northern hemisphere reaches back to 13,910 years BP. Older parts rest on corals, cave deposits, lake layers and marine sediments, and are less exact. There are separate curves for the southern hemisphere and for the sea.

The curve has wiggles and flat parts, called **plateaus**. A plateau forms when the atmospheric ratio falls as fast as decay lowers the ratio in dead matter. Older and younger samples then look the same. One lies between about 750 and 400 BCE.

![Left: carbon-14 left in a sample against its radiocarbon age, for clean carbon and for the same carbon with one per cent of modern carbon mixed in; the dotted line is the usual limit of 50,000 years. Right: how calibration works, on an invented curve that is not real data. Two measurements with the same error of 25 years (bells on the left axis) give one narrow range of calendar ages on the steep part and a wide, many-peaked range on the flat part](../../../figures/geology/stratigraphy-and-dating/radiocarbon-decay-and-calibration.svg)

To calibrate, each calendar year is given a probability according to how close its radiocarbon age on the curve lies to the measured one. The errors of the sample and of the curve are combined as $\sigma^2 = \sigma_\text{sample}^2 + \sigma_\text{curve}^2$. The outcome is a set of ranges, not one number. On the 2013 curve, for example, the 30 radiocarbon years from 1180 to 1210 BP correspond to about a century, from 1080 to 1180 BP, and a result of $1270 \pm 10$ BP gives three peaks, near AD 710, 740 and 760. Calibrated ages are marked "cal BP" or "cal AD".

A series of samples in known order does better than one. Matching the wiggles in a set of rings to the curve can reach a precision of about a decade. Volcanic ash in New Zealand was dated in this way to AD $1314 \pm 12$.

## Reservoirs, contamination and the limit of the method

**Old carbon in the water.** Deep ocean water has been away from the air for about a thousand years, and it mixes into the surface. After the correction for fractionation, surface water holds about $95\%$ of the ratio of the air, so a living shell has an apparent age of $-8033\ln 0.95 \approx 410$ years. This is the **marine reservoir effect**. Its size varies from coast to coast by hundreds of years. In lakes and rivers on limestone, dissolved ancient carbonate can add even more, sometimes thousands of years.

**Human changes.** Fossil fuels contain practically no carbon-14 and have diluted the air since the nineteenth century. Nuclear tests then almost doubled the carbon-14 of the air by the mid-1960s. The "bomb" peak helps to date recent material.

**Contamination.** Suppose that a fraction $f$ of the carbon in a sample is modern. The measured value is $(1-f)F + f$. With $f = 1\%$, a sample of 17,000 years appears about 570 years too young, one of 34,000 years about 4200 years too young, and one of 50,000 years would read about 35,600. Old samples have so little signal of their own that any trace of new carbon swamps it. Adding $1\%$ of dead carbon instead makes every sample look about 80 years too old, whatever its age.

**The limit.** After 50,000 radiocarbon years $F = e^{-50\,000/8033} = 0.2\%$, about the level that handling in the laboratory can add. Special preparation has reached 60,000 and in some cases 75,000 years, but these results are exceptions.

## Common mistakes

- **Dating rocks or dinosaurs with carbon-14.** After a million years nothing measurable is left. Older materials need [other isotopes](radiometric-dating-principles.md), such as [uranium and lead](uranium-lead-dating.md).
- **Reading radiocarbon years as calendar years.** Around the end of the last ice age the two differ by more than a thousand years.
- **Confusing death with use.** The date is that of the growth of the material. The inner rings of an old tree were already centuries old when the tree was felled, and charcoal can be washed into younger sediment.
- **Treating $\pm$ as a limit.** One standard deviation covers about $68\%$ of cases, so roughly one result in three lies outside it.

## Connections

The method applies the [principles of radiometric dating](radiometric-dating-principles.md) in an unusual way: the starting amount is known from the atmosphere, and the daughter isotope is ignored because nitrogen is everywhere. It dates the later part of the [Quaternary](../earth-history/quaternary-period.md), [glacial retreat](../geomorphology/glacial-landforms.md) and river terraces. Probability enters as in [Bayes' theorem](../../probability-and-statistics/probability/bayes-theorem.md): the order of layers given by [stratigraphy](principles-of-stratigraphy.md) can be used to narrow the ranges of a whole series of dates.
