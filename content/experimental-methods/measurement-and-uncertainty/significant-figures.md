---
id: experimental-methods/measurement-and-uncertainty/significant-figures
title: Significant figures
summary: "Conventions for reporting numerical results with appropriate precision."
prerequisites: [experimental-methods/measurement-and-uncertainty/si-units]
tags: [measurement, significant-figures, rounding, precision, uncertainty]
aliases: [cifre significative]
references:
  - title: Significant figures
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Significant_figures
    license: CC-BY-SA-4.0
    note: Checked the counting rules, ambiguous trailing zeros, exact numbers, the rules for products, sums and logarithms, and how a value is matched to its uncertainty.
  - title: Rounding
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Rounding
    license: CC-BY-SA-4.0
    note: Checked rounding half to even, its lack of bias and use as the IEEE 754 default, the error of rounding twice (9.46), and the Vancouver Stock Exchange index.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A calculator divides $10$ by $3$ and shows ten digits. If the $10$ was a length in centimetres read from a ruler, almost all those digits are noise: the ruler could not tell $10.0$ from $10.05$. A number in science carries two messages, *how much* and *how well we know it*, and the second is carried by the number of digits we choose to write. Significant figures are the convention that keeps this second message honest.

## The idea in words

Writing a length as $4.7\unit{cm}$ says that the $4$ is certain, that the $7$ is the best estimate of the next digit, and that nothing is known of the digit after it. Writing $4.70\unit{cm}$ is a stronger claim: that digit has been measured and is a zero. The two numbers are equal in arithmetic, but not as reports of a measurement.

If nothing else is said, a reader may take the true value to lie within about **half a unit of the last digit written**: $4.7\unit{cm}$ stands for something between $4.65$ and $4.75\unit{cm}$. This is a rough convention. When precision matters, the uncertainty should be stated explicitly. But it is enough to avoid claiming what we do not know.

## Counting the figures

The **significant figures** of a number are the digits that carry information about its value, as opposed to those that only locate the decimal point.

- All non-zero digits count: $12.35$ has four.
- Zeros between them count: $1.007$ has four.
- Zeros to the left never count: $0.0047$ has two. They depend only on the unit, since $0.0047\unit{m} = 4.7\unit{mm}$.
- Zeros to the right, after the decimal point, count: $4.700$ has four. There is no other reason to write them.
- Zeros at the end of a whole number are **ambiguous**: $1300\unit{m}$ may have two, three or four.

Scientific notation removes the ambiguity, because the power of ten takes care of the size and every digit in front counts: $1.3\times10^3$ has two figures, $1.30\times10^3$ has three. A change of [SI prefix](si-units.md) does the same: $1.30\unit{km}$.

**Exact numbers** have no uncertainty and never limit a result. Examples are counted objects, the $2$ in $2\pi r$, conversion factors fixed by definition ($1\unit{h} = 3600\unit{s}$), and the defining constants of the SI.

## What the number of figures says

Let a number have $n$ significant figures, and write it as $x = d\times10^p$ with $1 \le d < 10$. The last digit of $d$ is in the place $10^{-(n-1)}$, so half a unit of it is $\tfrac12\times10^{-(n-1)}$, and the relative uncertainty implied is

$$
\frac{\delta x}{x} = \frac{\tfrac12\times10^{-(n-1)}}{d},\qquad\text{between}\quad 0.5\times10^{-n}\quad\text{and}\quad 0.5\times10^{-(n-1)} .
$$

The limits come from $d \to 10$ and $d = 1$. Two figures thus mean a precision between $0.5\%$ and $5\%$; three figures, between $0.05\%$ and $0.5\%$. **The number of significant figures measures relative precision**, while the *position* of the last digit measures absolute precision. This distinction is the key to the two rules that follow.

## Rules for calculations, and where they come from

**Products and quotients: keep as many figures as the least precise factor has.** Let $x$ and $y$ have small errors $\delta x$ and $\delta y$. Then

$$
(x + \delta x)(y + \delta y) = xy\left(1 + \frac{\delta x}{x} + \frac{\delta y}{y} + \frac{\delta x\,\delta y}{xy}\right).
$$

The last term is a product of two small numbers and can be dropped. The relative errors add, so the larger one dominates, and the result is known about as well, in relative terms, as the worst factor. For a quotient the same holds, since $1/(1 + \varepsilon) \approx 1 - \varepsilon$ for small $\varepsilon$.

**Sums and differences: keep digits up to the last place known in every term.** Here

$$
(x + \delta x) + (y + \delta y) = (x + y) + (\delta x + \delta y),
$$

so it is the *absolute* errors that add. The number of figures is irrelevant; the decimal place counts. For example $12.11 + 18.0 + 1.013 = 31.123$ is reported as $31.1$, because $18.0$ is unknown beyond the first decimal.

**Logarithms: as many decimals as the argument has figures.** Since $\dd(\log_{10}x) = 0.434\,\dd x/x$, a relative error in $x$ becomes an absolute error in the logarithm. So $\log_{10}(3.0\times10^4) = 4.48$: the two figures of $3.0$ become two decimals, and the $4$ in front records only the power of ten.

## Rounding

To round, drop the digits after the last one kept, and increase the last kept digit by $1$ if the dropped part is more than half a unit. If the dropped part is *exactly* half a unit there is a choice. Always going up shifts long sums of positive numbers upwards. **Rounding half to even** avoids this: choose the neighbour whose last digit is even, so $2.345 \to 2.34$ and $2.355 \to 2.36$. Computers do this by default in binary floating-point arithmetic.

Two rules matter more than the treatment of ties. First, **round once, from the full value**. Rounding $9.46$ to $9.5$ and then to a whole number gives $10$, but the nearest whole number is $9$. Second, **round only at the end**. In 1982 the Vancouver Stock Exchange started an index at $1000$ and cut it to three decimals at each of its thousands of daily updates. After $22$ months it stood near $520$, when the correct value was about $1099$.

## Worked examples

**Area of a plate.** The sides are $4.7\unit{cm}$ and $12.35\unit{cm}$. The calculator gives $58.045\unit{cm^2}$. The first side has two figures, so the area is $58\unit{cm^2}$. We can test the rule by brute force. The smallest and largest areas compatible with the data are

$$
4.65\times12.345 = 57.40\unit{cm^2},\qquad 4.75\times12.355 = 58.69\unit{cm^2}.
$$

Even the third figure of $58.045$ is unknown. Writing $58$, which stands for $57.5$ to $58.5$, matches the real range well.

![Top bar: the possible areas of a plate with sides of 4.7 cm and 12.35 cm, each known to half a unit of its last digit. Lower bars: the range implied by writing the area with five, three, two and one significant figures. Two figures, as in the less precise side, describe best what is known](../../../figures/experimental-methods/measurement-and-uncertainty/product-implied-intervals.svg)

**Gravity from a pendulum.** A pendulum of length $l = 0.850\unit{m}$ has a period $T_p = 1.85\unit{s}$. From $g = 4\pi^2l/T_p^2$,

$$
g = \frac{4\pi^2\times0.850\unit{m}}{(1.85\unit{s})^2} = 9.8047\dots\unit{m/s^2} \to 9.80\unit{m/s^2},
$$

with three figures, as in the data; $4\pi^2$ is exact. Had we rounded halfway, $T_p^2 = 3.4225 \to 3.4\unit{s^2}$, the result would have been $9.87\unit{m/s^2}$. The error made by rounding would exceed the one due to the measurements.

**A difference of near values.** A beaker weighs $25.38\unit{g}$ empty and $25.43\unit{g}$ with a grain of salt. The salt weighs $0.05\unit{g}$: *one* significant figure, from two data with four. Subtracting nearly equal numbers destroys relative precision, and no later calculation restores it. The remedy is to measure the difference directly.

## With a stated uncertainty

When the uncertainty is known, it decides the digits. The usual practice is to round the uncertainty to one or two figures, then the value to the same decimal place: $9.80 \pm 0.06\unit{m/s^2}$, not $9.8047 \pm 0.06$ nor $9.8 \pm 0.06$. In the pendulum example, half a unit in the last digit of $T_p$ and of $l$ allows $g$ to run from $9.75$ to $9.86\unit{m/s^2}$, so $\pm0.06$ is a fair statement, while the bare "$9.80$" suggests $\pm0.005$ and is too optimistic. There are two reasons. Three figures claim about five times more relative precision in $9.80$ than in $1.85$, because the first digit is larger; and the square of $T_p$ doubles its relative error. The counting rule sees neither.

## Limits and common mistakes

- **Taking the rules for a theory of errors.** They are a quick estimate, which may be wrong by a factor of several. $1.1$ and $9.9$ both have two figures, but imply $4.5\%$ and $0.5\%$. Serious work needs the propagation of uncertainties.
- **Copying the whole display.** Extra digits are not harmless extra care; they state something false.
- **Rounding too much, or too early.** Keep at least one or two spare digits in intermediate steps. Throwing away measured digits loses information as surely as inventing them misleads.
- **Dropping final zeros.** If the scale shows $2.50\unit{g}$, write $2.50\unit{g}$.
- **Applying the product rule to sums.** $100.2 + 0.31 = 100.5$, with four figures, although $0.31$ has only two.
- **Confusing many digits with truth.** A badly set scale may give $25.380\unit{g}$ every time and be wrong by a gram.

## Connections

This page gives the written form of a measurement expressed in [SI units](si-units.md). *Dimensional analysis* checks whether a result makes sense at all; significant figures say how far it can be trusted. The last mistake above introduces the difference between *random and systematic errors*, and the products and sums of small errors used here become, with statistics added, the *propagation of uncertainty*.
