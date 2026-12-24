---
id: analytical-chemistry/quantitative-analysis/calibration-and-standards
title: "Calibration and standards"
summary: "Turning an instrument signal into a concentration with external calibration, standard addition and internal standards."
prerequisites: [general-chemistry/chemical-reactions/concentration-and-dilution, experimental-methods/statistics-for-physics/least-squares-fitting]
tags: [analytical-chemistry, calibration, standard-addition, internal-standard, matrix-effect, linear-regression]
aliases: ["Retta di taratura", "Metodo delle aggiunte standard", "Standard interno"]
references:
  - title: "Standard addition"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Standard_addition"
    license: "CC-BY-SA-4.0"
    note: "Purpose, procedure with equal volumes, extrapolation to zero signal, background not corrected. Formulas were not readable in the extract and are derived here."
  - title: "Challenges in the quality assurance of elemental and isotopic analyses in the nuclear domain benefitting from high resolution ICP-OES and sector field ICP-MS"
    author: "Michael Krachler, Rafael Alvarez-Sarandes, Stefaan Van Winckel"
    url: "https://doi.org/10.1007/s10967-015-3952-5"
    license: "CC-BY-4.0"
    note: "External calibration and standard addition compared on the same sample; their agreement is used as a test for matrix effects."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most instruments do not measure concentrations. A spectrometer reports how much light was absorbed, a chromatograph the area of a peak, an electrode a voltage. To turn such a **signal** into a concentration, the instrument must be shown samples whose concentration is already known. These are the **standards**, and the comparison is the **calibration**.

The whole subject rests on one assumption: that a given concentration produces the same signal in the standard and in the sample. When this is true, a line drawn through a few standards is enough. When it is false, because something else in the sample changes the response, or because part of the sample gets lost on the way, the arrangement of the standards has to be changed so that they suffer in the same way as the sample. The three methods of this page, **external calibration**, **standard addition** and the **internal standard**, are three such arrangements.

## The signal as a function of concentration

Over a limited range many signals are linear in the concentration $c$ of the **analyte**, the substance to be determined:

$$
S = S_\text{b} + k\,c
$$

Here $S$ is the signal, in whatever unit the instrument gives, and $S_\text{b}$ is the signal of the **blank**, a solution treated like the sample but without analyte. The slope $k$ is the **sensitivity**, in units of signal per $\mathrm{mg/L}$ or per $\mathrm{mol/L}$. Everything else in the sample apart from the analyte is called the **matrix**.

The matrix can interfere in two ways that must be kept apart. It can add something to the signal, which shifts $S_\text{b}$. Or it can change the response to the analyte itself, which changes $k$; this is a **matrix effect** in the narrow sense. The remedies are different.

## External calibration

In external calibration a series of standards is prepared by [dilution](../../general-chemistry/chemical-reactions/concentration-and-dilution.md) of a stock solution, measured, and fitted with a straight line by [least squares](../../experimental-methods/statistics-for-physics/least-squares-fitting.md). Let $a$ and $b$ be the fitted intercept and slope, which estimate $S_\text{b}$ and $k$. The concentration of an unknown with signal $S_0$ follows by reading the line backwards:

$$
c_0 = \frac{S_0 - a}{b}
$$

**Example (illustrative data).** A mineral water is to be analysed for a dissolved metal. Six standards give:

| $c$ / (mg/L) | 0 | 2.00 | 4.00 | 6.00 | 8.00 | 10.00 |
|---|---|---|---|---|---|---|
| $S$ | 0.005 | 0.102 | 0.206 | 0.303 | 0.407 | 0.502 |

The fit gives $a = 0.0044$ and $b = 0.04996\unit{L/mg}$. Now $10.00\unit{mL}$ of the water is diluted to $50.00\unit{mL}$, and three readings of this solution average $S_0 = 0.164$. Then

$$
c_0 = \frac{0.164-0.0044}{0.04996\unit{L/mg}} = 3.20\unit{mg/L}
$$

and the water contains five times as much, $16.0\unit{mg/L}$.

## The uncertainty of the result

Two errors enter $c_0$: the scatter of the reading $S_0$, and the uncertainty of the line. Suppose all signals have the same standard deviation, estimated from the residuals $r_i$ of the $n$ standards as $s_r = \sqrt{\sum r_i^2/(n-2)}$. The denominator is $n-2$ because two parameters were fitted.

Write the line through the centre of the data, $S = \bar S + b(c-\bar c)$, where $\bar c$ and $\bar S$ are the means over the standards. In this form the errors of $\bar S$ and of $b$ are independent. Then $c_0 = \bar c + (S_0-\bar S)/b$, and small errors propagate as

$$
\delta c_0 = \frac{1}{b}\left(\delta S_0 - \delta\bar S - \frac{S_0-\bar S}{b}\,\delta b\right)
$$

The three variances are $s_r^2/m$ for the mean of $m$ readings, $s_r^2/n$ for $\bar S$, and $s_r^2/S_{cc}$ for the slope, with $S_{cc} = \sum(c_i-\bar c)^2$. Adding them with their squared coefficients gives

$$
s_{c_0} = \frac{s_r}{b}\sqrt{\frac1m + \frac1n + \frac{(S_0-\bar S)^2}{b^2S_{cc}}}
$$

In the example $s_r = 0.0024$, $m = 3$, $n = 6$, $S_{cc} = 70\unit{(mg/L)^2}$, and the three terms are $0.333$, $0.167$ and $0.047$. Hence $s_{c_0} = 0.035\unit{mg/L}$, or $0.18\unit{mg/L}$ for the undiluted water. Units agree: $s_r/b$ is a signal divided by signal per concentration.

The formula is also good advice. The last term vanishes when the sample falls in the middle of the standards, so the range should bracket the expected value. The first term is the largest here, so repeating the reading of the sample helps more than adding standards.

## Standard addition

The uncertainty just found describes scatter only. If the salts of the mineral water depress the signal, the standards made with pure water have the wrong slope, and nothing in the residuals shows it. The cure is to make the standards *inside the sample*.

Equal volumes $V_x$ of the sample, with unknown concentration $c_x$, go into several flasks. Increasing amounts of a standard are added, and all flasks are filled to the same volume $V$. Let $c_\text{add}$ be the added concentration in the flask and $f = V_x/V$ the dilution of the sample. After subtracting the background,

$$
S = k'\left(f c_x + c_\text{add}\right)
$$

with $k'$ the slope in this matrix, whatever it is. Plotted against $c_\text{add}$ this is a line with slope $k'$ and intercept $k'fc_x$. The ratio of the two no longer contains $k'$:

$$
\frac{\text{intercept}}{\text{slope}} = f c_x
$$

On the graph, the line prolonged to the left meets $S = 0$ at $c_\text{add} = -fc_x$.

![Illustrative data for one sample. Left: calibration line of six standards in pure water; the signal 0.164 of the diluted sample is read as 3.20 mg/L. Right: the same sample with known additions, background subtracted. The slope is only 0.0400 instead of 0.0500, and the dashed extrapolation reaches zero signal at −4.01 mg/L, so the diluted sample really contains 4.01 mg/L.](../../../figures/analytical-chemistry/quantitative-analysis/external-calibration-and-standard-addition.svg)

**Example.** Five flasks each receive $10.00\unit{mL}$ of the same water and a standard, and are filled to $50.00\unit{mL}$, so $f = 0.200$. The signals, corrected for the background, are:

| $c_\text{add}$ / (mg/L) | 0 | 2.00 | 4.00 | 6.00 | 8.00 |
|---|---|---|---|---|---|
| $S$ | 0.161 | 0.239 | 0.322 | 0.399 | 0.481 |

The fitted intercept is $0.1604$ and the slope $0.0400\unit{L/mg}$. So $fc_x = 0.1604/0.0400 = 4.01\unit{mg/L}$ and $c_x = 20.0\unit{mg/L}$. The slope is $20\%$ lower than in pure water: the matrix suppresses the signal, and the external calibration was too low by the same $20\%$, an error more than twenty times its calculated standard deviation.

The price is precision and work. The result is an extrapolation, for which the uncertainty formula becomes

$$
s_{fc_x} = \frac{s_r}{b}\sqrt{\frac1n + \frac{\bar S^2}{b^2S_{cc}}}
$$

because the point $S=0$ is assumed, not measured. Here it gives $0.052\unit{mg/L}$, and each sample needs its own series.

Standard addition corrects a wrong slope and nothing else. A background that adds a constant signal is carried into the intercept, and the result is too high unless it is measured and subtracted. The line must also be straight all the way down to zero, a region where there are no points to prove it.

## Internal standard

Some errors are not in the matrix but in the handling. A microlitre syringe never delivers quite the same volume, or an extraction loses a varying fraction. An **internal standard** (IS) is a different substance, absent from the original sample, added in a known amount to every standard and every sample. If it is lost, diluted or suppressed in the same proportion as the analyte (A), the *ratio* of the two signals is not affected.

Let a common factor $g$ describe what happened to a given solution. Then $S_\mathrm{A} = g\,k_\mathrm{A}c_\mathrm{A}$ and $S_\mathrm{IS} = g\,k_\mathrm{IS}c_\mathrm{IS}$, and $g$ cancels:

$$
\frac{S_\mathrm{A}}{S_\mathrm{IS}} = F\,\frac{c_\mathrm{A}}{c_\mathrm{IS}}, \qquad F = \frac{k_\mathrm{A}}{k_\mathrm{IS}}
$$

$F$ is the **response factor**, a pure number obtained from a mixture of known composition. It is generally not $1$.

**Example.** A mixture with $2.00\unit{mg/L}$ of analyte and $5.00\unit{mg/L}$ of internal standard gives peak areas $1840$ and $5120$, so $F = (1840/2.00)/(5120/5.00) = 0.898$. A sample spiked with the same $5.00\unit{mg/L}$ gives $2310$ and $4260$. Then

$$
c_\mathrm{A} = \frac{2310}{4260}\times\frac{5.00\unit{mg/L}}{0.898} = 3.02\unit{mg/L}
$$

The peak of the internal standard has shrunk to $83\%$ of its former size, which reveals that some material was lost. Comparing the analyte areas alone would have given $2.51\unit{mg/L}$.

The method is as good as the resemblance between the two substances. The closest match is usually the analyte itself labelled with a heavier isotope, which a mass spectrometer can tell apart.

## Which method when

| Problem | Remedy |
|---|---|
| none; matrix simple or easily imitated | external calibration |
| matrix changes the slope | standard addition, or standards prepared in the same matrix |
| losses or variable injected volume | internal standard |
| constant additional signal | measure and subtract the blank |

**Limiting cases.** With $k' = k$, standard addition and external calibration give the same answer, so comparing the slopes is a direct test for a matrix effect. With $g = 1$ and a constant $c_\mathrm{IS}$, the internal standard reduces to an ordinary calibration of the analyte.

## Common mistakes and limits

- **Trusting $R^2$.** A correlation coefficient of $0.999$ is compatible with a visible curvature. Plot the residuals: a systematic pattern shows it.
- **Extrapolating the external line.** Above the highest standard the detector may saturate. Dilute the sample instead.
- **Forcing the line through zero.** This is justified only if the blank has been subtracted and the intercept agrees with zero within its uncertainty.
- **Forgetting the dilution.** The line gives the concentration in the flask, not in the original sample.
- **Ignoring unequal scatter.** Over several powers of ten the standard deviation usually grows with the signal. Then the points need weights; without them the noisy high standards dominate the fit and spoil the low end.
- **Believing that a calibration can be better than its standards.** An error in the stock solution passes to every result, and no plot reveals it.

## Connections

This page combines [dilution](../../general-chemistry/chemical-reactions/concentration-and-dilution.md) with the [least-squares line](../../experimental-methods/statistics-for-physics/least-squares-fitting.md). *Detection limits and method validation* asks how small a concentration the line can still reveal, and how to prove that a method is correct. The linear signal comes from the *Beer-Lambert law* in absorption spectroscopy. Standard addition is common in *atomic absorption and emission analysis*, and internal standards in *gas* and *liquid chromatography*.
