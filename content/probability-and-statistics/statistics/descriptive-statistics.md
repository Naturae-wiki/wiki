---
id: probability-and-statistics/statistics/descriptive-statistics
title: Descriptive statistics
summary: Summarising data with means, medians, quantiles, spread, histograms and box plots, and what each summary hides.
prerequisites: []
tags: [statistics, data, visualisation]
aliases: [statistica descrittiva, summary statistics]
references:
  - title: "OpenIntro Statistics: Summarizing data"
    author: Diez, Cetinkaya-Rundel, Barr
    url: https://github.com/OpenIntroStat/openintro-statistics/blob/master/ch_summarizing_data/TeX/ch_summarizing_data.tex
    license: CC-BY-SA-3.0
    note: Checked quartiles, the interquartile range, the 1.5 IQR whisker rule, skewness, bimodality and robust statistics.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A list of a thousand numbers is hard to look at. Descriptive statistics replaces it by a few numbers and pictures that keep what matters: where the values lie, how much they vary, and what shape they form. Every such summary throws information away, so the skill lies in knowing what each one keeps and what it hides.

The subject only describes the data at hand. Drawing conclusions about a wider population from a sample is the job of statistical inference, which starts from the summaries on this page.

One small data set will serve throughout. Eleven people waited these many minutes at an office (invented numbers, already sorted):

$$
3,\; 4,\; 5,\; 5,\; 6,\; 7,\; 8,\; 9,\; 10,\; 12,\; 41 .
$$

## The centre: mean and median

The **mean** of $n$ values $x_1, \dots, x_n$ is their sum divided by their number:

$$
\bar x = \frac1n\sum_{i=1}^n x_i .
$$

Here the sum is 110, so $\bar x = 110/11 = 10$ minutes. The mean is the balance point of the data: the deviations $x_i - \bar x$ add up to zero, because $\sum x_i - n\bar x = 0$.

The **median** is the middle value of the sorted list. With an odd number of values it is the one in position $(n+1)/2$; with an even number it is the mean of the two in the middle. Here it is the sixth value, 7 minutes.

The two disagree because of the person who waited 41 minutes. Without that value, the mean of the remaining ten is $69/10 = 6.9$ and the median is $(6 + 7)/2 = 6.5$. One observation moved the mean by $3.1$ and the median by $0.5$. If the longest wait had been 400 minutes instead of 41, the median would still be 7. A summary that a few extreme values cannot move far is called **robust**. The median is robust, the mean is not.

Neither is the correct one in general. The median tells what a typical person experienced. The mean is tied to the total: eleven people with mean 10 lost 110 minutes together, and no such calculation is possible from the median. The most frequent value, the **mode**, is mainly useful for categories and for counts.

## Why there are two centres

Mean and median answer two versions of the same question: which single number $c$ is closest to all the data?

If closeness is measured by the sum of squares $\sum(x_i - c)^2$, the answer is the mean. Write $x_i - c = (x_i - \bar x) + (\bar x - c)$ and expand the square. The cross term is $2(\bar x - c)\sum(x_i - \bar x) = 0$, so

$$
\sum_i (x_i - c)^2 = \sum_i (x_i - \bar x)^2 + n(\bar x - c)^2,
$$

which is smallest when $c = \bar x$.

If closeness is measured by the sum of distances $\sum|x_i - c|$, the answer is a median. Move $c$ a little to the right. Each value on the left of $c$ becomes further by that amount and each value on the right becomes nearer by the same amount. The sum decreases as long as more values lie to the right than to the left, and it stops decreasing when the two sides balance. Squaring gives a far value a large weight, and that is why the mean follows outliers.

## The spread: variance and standard deviation

Two offices with the same mean wait can be very different to use. The **sample variance** averages the squared deviations from the mean:

$$
s^2 = \frac{1}{n-1}\sum_{i=1}^n (x_i - \bar x)^2 .
$$

Its square root $s$ is the **standard deviation**, which is in the same unit as the data. The deviations in the example are $-7, -6, -5, -5, -4, -3, -2, -1, 0, 2, 31$. Their squares add up to 1130, so $s^2 = 1130/10 = 113$ and $s \approx 10.6$ minutes. Of the 1130, the last value alone contributes $31^2 = 961$. Without it, $s$ falls to about $2.8$.

Why divide by $n - 1$? The deviations are measured from the mean of the same data, which by the identity above makes the sum of squares as small as it can be. When the data are a sample, measuring from the unknown population mean would give a sum at least as large, and almost always larger, and the smaller divisor corrects for this on average. If the data are the whole population of interest, divide by $n$. For large $n$ the difference is negligible.

## Quantiles and the interquartile range

The **quartiles** cut the sorted data into four parts of about equal size. The first quartile $Q_1$ has about a quarter of the values below it, the second is the median, and $Q_3$ has about three quarters below it. Percentiles do the same with hundredths, and **quantile** is the general name.

One simple rule takes the medians of the lower and upper halves, leaving out the overall median when $n$ is odd. The lower half is $3, 4, 5, 5, 6$, so $Q_1 = 5$. The upper half is $8, 9, 10, 12, 41$, so $Q_3 = 10$. The **interquartile range**

$$
\mathrm{IQR} = Q_3 - Q_1 = 5
$$

is the width of the middle half of the data. Like the median, it is robust: replacing 41 by 400 leaves it unchanged.

Small data sets rarely split evenly, and software uses several conventions. Python's standard library offers two, which disagree here about $Q_3$:

```python
from statistics import mean, median, stdev, quantiles
waits = [3, 4, 5, 5, 6, 7, 8, 9, 10, 12, 41]
print(mean(waits), median(waits), round(stdev(waits), 2))
print(quantiles(waits, n=4, method="exclusive"))
print(quantiles(waits, n=4, method="inclusive"))
```

```output
10 7 10.63
[5.0, 7.0, 10.0]
[5.0, 7.0, 9.5]
```

## Pictures: histogram and box plot

A **histogram** divides the range into intervals, called bins, and draws over each a bar for the number of values in it. It shows the shape. A distribution with a long tail towards large values is **right-skewed**, and the tail usually pulls the mean above the median, as here. Two separate peaks (a **bimodal** shape) often mean that two groups were mixed. With bins of unequal width, the area and not the height must represent the count.

A **box plot** draws five numbers. The box runs from $Q_1$ to $Q_3$ with a line at the median. The whiskers extend to the most distant values that are still within $1.5 \times \mathrm{IQR}$ of the box, and anything beyond is drawn as a separate point. In the example the limits are $5 - 7.5 = -2.5$ and $10 + 7.5 = 17.5$, so the whiskers end at 3 and 12, and 41 is marked.

![The waiting times shown as a histogram with bins of 5 minutes, as single points and as a box plot, on one axis. The long wait of 41 minutes stands apart in all three; the dashed lines show that it pulls the mean to 10 while the median stays at 7.](../../../figures/probability-and-statistics/statistics/waiting-times-summaries.svg)

## What each summary hides

Consider the invented marks $1, 1, 1, 9, 9, 9$ and $4, 5, 5, 5, 5, 6$. Both sets have mean 5 and median 5, yet nobody in the first set scored anywhere near 5. The standard deviations, $4.4$ and $0.6$, reveal a difference in spread but not that the first set consists of two groups. A box plot would not show it either: for the first set it draws a box from 1 to 9 without whiskers. A histogram or a plot of the points shows it at once.

A histogram has its own blind spot. The width and position of the bins are chosen by the author, and a different choice can create or remove a peak. No summary of this kind shows the order in which the values were recorded, so a steady drift over time disappears from all of them.

## Common mistakes

Marking a point as an outlier is not a reason to delete it. The $1.5 \times \mathrm{IQR}$ rule is a convention that says "look here". The long wait may be a typing error, or it may be the most important fact in the list.

The rule that about 68% of values lie within one standard deviation of the mean belongs to bell-shaped data. In the example, the interval from $-0.6$ to $20.6$ contains 10 of the 11 values, and part of it is impossible for a waiting time.

Averages of groups cannot be averaged without weights. If one desk serves 10 people with mean wait 4 and another serves 30 with mean 8, the overall mean is $(40 + 240)/40 = 7$, not 6. Medians of groups cannot be combined into the overall median at all without the data.

## Where it leads

The mean and variance of data have counterparts for probability models, defined for [random variables](../probability/random-variables.md). Inference connects the two sides: it asks how far a sample mean may lie from the population mean. The [chi-squared and Student's t distributions](chi-squared-and-student-t-distributions.md) answer that question for samples from a normal population.
