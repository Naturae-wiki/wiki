---
id: analytical-chemistry/quantitative-analysis/detection-limits-and-validation
title: "Detection limits and method validation"
summary: "Accuracy, precision, sensitivity and selectivity of an analytical method, and how the limits of detection and quantification are defined."
prerequisites: [analytical-chemistry/quantitative-analysis/calibration-and-standards, experimental-methods/measurement-and-uncertainty/random-and-systematic-errors]
tags: [analytical-chemistry, detection-limit, method-validation, precision, accuracy, selectivity]
aliases: ["Limite di rivelabilità", "Limite di quantificazione", "Validazione di un metodo analitico"]
references:
  - title: "Detection limit"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Detection_limit"
    license: "CC-BY-SA-4.0"
    note: "Factors 3 and 10 times the blank standard deviation, false negatives of 50% at the limit, sensitivity as slope, the seven-sample method limit with t = 3.14."
  - title: "Chemistry 2e, Measurement Uncertainty, Accuracy, and Precision"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68690/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definitions of accuracy and precision."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A laboratory reports "lead: not detected". This does not say that the water contains no lead. It says that the signal could not be told apart from the signal of clean water. How much lead could be there and still escape notice? A report without that number is almost worthless, and finding it is a question of statistics: how large must a signal be before chance is an unlikely explanation?

The second question of this page is broader. Before a method is used to accept a batch of medicine or to close a well, somebody must show that it gives the right answer, reproducibly, for that kind of sample. This demonstration is called **validation**. It consists of measuring a short list of properties, of which the limit of detection is one.

## Accuracy, precision and their tests

A result can miss the truth through [random and systematic errors](../../experimental-methods/measurement-and-uncertainty/random-and-systematic-errors.md), and a validation examines them separately.

**Precision** is the agreement of repeated results with each other. It is expressed by the standard deviation $s$ or by the relative standard deviation, $\mathrm{RSD} = s/\bar x$, where $\bar x$ is the mean. The conditions must be stated, because the scatter depends on what is allowed to vary:

- **repeatability**: same operator, instrument and day;
- **intermediate precision**: same laboratory, but different days, operators or instruments;
- **reproducibility**: different laboratories.

The scatter normally grows down this list, since each step turns more hidden biases into visible scatter.

**Trueness** is the closeness of the mean of many results to the true value. Its opposite is the bias. In the strict usage of analytical chemistry **accuracy** covers both, trueness and precision; in everyday usage it often means trueness alone. Bias is found by analysing something whose content is known: a certified reference material, a sample measured with an independent method, or a real sample to which a known amount has been added. In the last case one reports the **recovery**, the fraction of the added amount that is found.

**Example (illustrative data).** A reference water certified at $5.00\unit{mg/L}$, with negligible uncertainty, is analysed six times: $4.86$, $5.09$, $4.93$, $4.79$, $5.02$, $4.91\unit{mg/L}$. The mean is $4.93$, the standard deviation $0.108\unit{mg/L}$, so the RSD is $2.2\%$. Is the difference of $-0.067\unit{mg/L}$ a bias or chance? Compare it with the standard error of the mean:

$$
t = \frac{\bar x - \mu}{s/\sqrt n} = \frac{-0.067}{0.108/\sqrt6} = -1.5
$$

For five degrees of freedom $|t|$ exceeds $2.57$ by chance in only $5\%$ of cases. The value $1.5$ is well inside, so these data give no evidence of a bias. They do not prove its absence either: a bias of about $0.1\unit{mg/L}$ could still hide in this scatter.

## Sensitivity and selectivity

For a linear method the signal is $S = S_\text{b} + kc$, with $S_\text{b}$ the mean signal of the blank and $c$ the concentration, as on the page about [calibration](calibration-and-standards.md). The **sensitivity** is the slope $k$: how much the signal changes per unit of concentration. It is not a measure of the smallest detectable amount. Doubling the amplification doubles $k$, but it doubles the noise as well, and nothing has been gained.

**Selectivity** is the ability to respond to the analyte and not to other substances. Suppose an interfering substance I also gives a signal, with its own slope $k_\mathrm{I}$:

$$
S = S_\text{b} + k\,c + k_\mathrm{I}c_\mathrm{I}
$$

Read as if only the analyte were present, this signal gives $c + (k_\mathrm{I}/k)\,c_\mathrm{I}$. The ratio $k_\mathrm{I}/k$ is the **selectivity coefficient**. Even a coefficient of $0.002$ produces an error of $0.10\unit{mg/L}$ if the interfering substance is present at $50\unit{mg/L}$. For traces in a concentrated matrix this, rather than noise, is often what limits the method.

## When is a signal real?

Measure many blanks. Their signals scatter around $S_\text{b}$ with standard deviation $\sigma$. Take the scatter to be normal, and take $S_\text{b}$ and $\sigma$ as well known for the moment. We now measure one sample and must decide whether it contains analyte.

**Step 1: a threshold against false alarms.** Declare "detected" only if the signal exceeds a **critical level**

$$
S_\text{C} = S_\text{b} + z_\alpha\,\sigma
$$

A blank exceeds it by chance with probability $\alpha$. For $\alpha = 5\%$ the normal distribution gives $z_\alpha = 1.645$.

**Step 2: a concentration that is seldom missed.** Suppose the sample truly contains enough analyte to place its mean signal exactly at $S_\text{C}$. The actual reading falls below the threshold in half of the cases, so the substance is missed half of the time. To reduce this probability to $\beta$, the mean signal must lie another $z_\beta\sigma$ higher:

$$
S_\text{D} = S_\text{C} + z_\beta\,\sigma = S_\text{b} + (z_\alpha+z_\beta)\,\sigma
$$

if the scatter near the limit is still that of the blank. The **limit of detection** (LOD) is the corresponding concentration. Dividing by the slope,

$$
c_\text{LOD} = \frac{S_\text{D}-S_\text{b}}{k} = \frac{(z_\alpha+z_\beta)\,\sigma}{k}
$$

With $\alpha=\beta=5\%$ the factor is $3.29$. The units are right: $\sigma$ is a signal, $k$ a signal per concentration.

![Calculated distributions of the signal for a blank (solid), a sample at the detection limit (dashed) and one at the quantification limit (dotted). The critical level at 1.64 standard deviations leaves 5% of the blanks above it, the false alarms, and 5% of the samples at the detection limit below it, the missed ones. The quantification limit, at 10 standard deviations, is far from the blank.](../../../figures/analytical-chemistry/quantitative-analysis/blank-detection-and-quantification-limits.svg)

## The factors 3 and 10

In practice one meets a simpler convention:

$$
c_\text{LOD} = \frac{3\,s_\text{b}}{k}, \qquad c_\text{LOQ} = \frac{10\,s_\text{b}}{k}
$$

where $s_\text{b}$ is the standard deviation estimated from repeated blanks. The first factor is close to $3.29$, but its meaning depends on where the threshold is placed. If "detected" requires a signal above $S_\text{b}+3\sigma$, false alarms are very rare, $0.13\%$ for a normal distribution, but a sample exactly at the LOD is missed in $50\%$ of the cases. With the threshold at $1.645\sigma$ the same sample is missed in $9\%$.

The **limit of quantification** (LOQ) is the smallest concentration that can be *measured*, not only noticed, with acceptable uncertainty. For a concentration obtained from a single reading, the standard deviation is $\sigma/k$, so its relative value is

$$
\frac{\sigma/k}{c} = \frac{\sigma}{k\,c}
$$

At $c = 10\sigma/k$ this is $1/10$. The factor 10 therefore means an RSD of $10\%$; at $3\sigma/k$ it would be $33\%$. In regulated work other criteria may be prescribed.

**Example.** Ten blanks have a mean signal of $0.0045$ and a standard deviation of $s_\text{b} = 0.00092$. The slope is $k = 0.0500\unit{L/mg}$. Then

$$
c_\text{LOD} = \frac{3\times0.00092}{0.0500\unit{L/mg}} = 0.055\unit{mg/L}, \qquad c_\text{LOQ} = 0.18\unit{mg/L}
$$

Three samples now give $0.0065$, $0.0110$ and $0.0245$. Subtracting the blank and dividing by the slope gives $0.04$, $0.13$ and $0.40\unit{mg/L}$. With the threshold at three standard deviations, the first is reported as "below the detection limit of $0.055\unit{mg/L}$"; the second as "detected, below the quantification limit"; the third as a number.

## Making the estimate honest

Four refinements matter, and all of them raise the limit.

- **Few blanks.** With $\sigma$ estimated from ten blanks, the normal factor $1.645$ must be replaced by Student's $t$ for nine degrees of freedom, $1.83$. With seven samples and $1\%$ false alarms the factor is $3.14$ rather than $2.33$.
- **Blank subtraction.** If each sample is corrected with a single blank of its own, two signals of variance $\sigma^2$ are subtracted, and $\sigma$ becomes $\sqrt2\,\sigma$. The factor $3.29$ grows to $4.65$. Using the mean of $n$ blanks gives $\sqrt{1+1/n}$ instead of $\sqrt2$.
- **The whole procedure.** Repeated readings of one blank measure the noise of the instrument. The *method* limit needs independent blanks that have gone through weighing, digestion and dilution. It is usually larger, sometimes by a lot, because reagents and vessels contribute traces of their own.
- **Dilution.** The limit refers to the measured solution. If the sample was diluted fivefold, the limit for the original sample is five times higher.

There are two ways to lower the limit: a steeper response or a quieter blank. Averaging $m$ readings of the sample and of the blank reduces the random part by $\sqrt m$, but no averaging removes a contamination of the reagents.

## What a validation contains

| Property | Typical test |
|---|---|
| selectivity | blanks and samples with likely interfering substances |
| linearity and range | standards over the range, residuals without a pattern |
| trueness | reference material, or recovery of an addition |
| precision | replicates on one day and on different days |
| LOD and LOQ | independent blanks or samples close to the limit |
| robustness | small deliberate changes of pH, temperature or time |

The properties belong to a *method applied to a type of sample*, not to an instrument. The same spectrometer has one detection limit in rain water and another in sea water. Validation also asks for fitness for purpose. If a legal limit is $0.10\unit{mg/L}$, the method above detects the substance there but cannot quantify it well, since its LOQ is $0.18\unit{mg/L}$; it would have to be improved before being used for that decision.

## Common mistakes and limits

- **Reporting "zero".** The correct statement is "less than", followed by the limit.
- **Confusing sensitivity with a low LOD.** The LOD is $\sigma$ divided by $k$; both matter.
- **Quoting three digits.** From ten blanks the standard deviation itself is uncertain by about $24\%$, and so is the LOD.
- **Extrapolating the noise.** At high concentration the scatter is usually larger than that of the blank, so $\sigma$ at the LOD must not be used there.
- **Comparing limits with different definitions.** A limit is meaningful only with its factor, its number of replicates and its matrix.
- **Assuming normal blanks.** If most blanks read exactly zero, or a few are contaminated, the calculation above fails. The limit is then best determined with samples containing a small known amount.

As a limiting case, let $\sigma\to0$. The formula gives a vanishing LOD, which only shows that something else has taken over: contamination, interference or the resolution of the display.

## Connections

The slope, the blank and the matrix come from [calibration and standards](calibration-and-standards.md), the separation of scatter and bias from [random and systematic errors](../../experimental-methods/measurement-and-uncertainty/random-and-systematic-errors.md). Choosing a threshold with two kinds of error is a case of *hypothesis testing*. Every instrumental method, from *atomic absorption and emission analysis* to *fluorescence spectroscopy* and *mass spectrometry*, is compared with others through the limits defined here.
