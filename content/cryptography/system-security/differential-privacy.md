---
id: cryptography/system-security/differential-privacy
title: Differential privacy
summary: Publishing statistics with noise, so that the output reveals little about whether any one person is in the data.
prerequisites: [probability-and-statistics/probability/expectation-and-variance, probability-and-statistics/probability/conditional-probability-and-independence]
tags: [privacy, probability, statistics]
aliases: [privacy differenziale, riservatezza differenziale]
references:
  - title: "Differential privacy"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Differential_privacy
    license: CC-BY-SA-4.0
    note: Checked neighbouring data sets, sensitivity, composition, post-processing, randomised response and the 2006 origin.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A hospital wants to publish how many of its patients have a certain condition. The number looks harmless: it names nobody. Yet if it publishes 41 today and 40 tomorrow, and one knows that only Ada left the data in between, Ada's condition is public. Removing names does not help, because the leak came from exact totals. Differential privacy answers by adding random noise of a carefully chosen size, so that the published result would have been almost as likely without Ada as with her.

## The definition

Call two data sets **neighbouring** if one is obtained from the other by adding or removing the record of one person. A **mechanism** $M$ is a randomised procedure that takes a data set and returns an output. For $\varepsilon \ge 0$, $M$ is **$\varepsilon$-differentially private** if for all neighbouring $D$ and $D'$ and each (measurable) set $S$ of outputs

$$
P(M(D) \in S) \le e^{\varepsilon}\, P(M(D') \in S).
$$

The probability is over the mechanism's own randomness; the data sets are fixed. Since the roles of $D$ and $D'$ can be exchanged, the ratio of the two probabilities, where defined, lies between $e^{-\varepsilon}$ and $e^{\varepsilon}$.

The parameter $\varepsilon$ measures the permitted loss. At $\varepsilon = 0$ the output has the same distribution for all data sets connected by such steps, so it is perfectly private and useless. For small $\varepsilon$, $e^\varepsilon \approx 1 + \varepsilon$: at $\varepsilon = 0.1$ probabilities may differ by a factor of about 1.105. At $\varepsilon = 10$ the factor is about 22 000, and the guarantee says little.

The definition is a property of the *procedure*. One cannot look at a published number and tell whether it is differentially private.

## What it means for an observer

Suppose an observer knows everybody's data but Ada's, and is unsure whether the data set is $D$ (with Ada) or $D'$ (without). By Bayes' theorem, seeing output $y$ multiplies the odds of $D$ against $D'$ by the ratio $P(M(D)=y)/P(M(D')=y)$, with densities in place of probabilities for continuous outputs. That ratio is at most $e^\varepsilon$. So

$$
\text{odds after} \le e^{\varepsilon} \times \text{odds before}.
$$

With even odds beforehand and $\varepsilon = 0.5$, the odds afterwards are at most $e^{0.5} \approx 1.649$, a probability of at most $1.649/2.649 \approx 0.62$. The observer learns something, but the amount is capped, and the cap holds whatever else the observer knows about the other people.

The promise is about participation, not about all harm. If a study finds that smoking causes disease, an insurer may draw conclusions about Ada, a known smoker, even if she took no part. That inference comes from a fact about the population.

## The Laplace mechanism

How much noise is needed depends on how far one person can move the answer. The **sensitivity** of a numerical query $f$ is

$$
\Delta = \max_{D, D'\ \text{neighbouring}} |f(D) - f(D')| .
$$

A count has $\Delta = 1$, because one person changes it by at most 1. A sum of incomes has no finite sensitivity until incomes are clipped to a range.

The **Laplace distribution** centred at 0 with scale $b$ has density $\frac{1}{2b} e^{-|x|/b}$, mean 0 and variance $2b^2$. The mechanism publishes $f(D) + Z$, where $Z$ has this distribution with $b = \Delta/\varepsilon$.

**Proof of privacy.** Write $c = f(D)$ and $c' = f(D')$. The densities of the output at a point $y$ have the ratio

$$
\frac{e^{-|y - c|/b}}{e^{-|y - c'|/b}} = e^{(|y - c'| - |y - c|)/b} \le e^{|c - c'|/b} \le e^{\Delta/b} = e^{\varepsilon}.
$$

The first inequality is the triangle inequality, $|y - c'| \le |y - c| + |c - c'|$. The density under $D$ is thus at most $e^\varepsilon$ times that under $D'$ at each point, and integrating over $S$ gives the definition.

![Densities of the published count for two neighbouring data sets with true counts 40 and 41, at epsilon 0.5. The curves overlap heavily; at the published value 44 their ratio is 1.65, the largest that epsilon 0.5 permits.](../../../figures/cryptography/system-security/laplace-neighbours.svg)

## A worked example

Take the count 40 and $\varepsilon = 0.5$. Then $b = 1/0.5 = 2$, the variance is $2 \cdot 2^2 = 8$ and the standard deviation about 2.83.

How far off may the published number be? By symmetry,

$$
P(|Z| > t) = 2\int_t^\infty \frac{1}{2b} e^{-x/b}\,\dd x = e^{-t/b}.
$$

Setting this to $0.05$ gives $t = b \ln 20 \approx 2 \times 2.996 = 5.99$. So with probability 95% the answer is within 6 of the truth. For a count of 40 this is an error of up to 15%; for a count of 40 000 it is 0.015%. The noise does not grow with the data set, which is why large populations can be described accurately while small groups cannot. As a limiting check, $\varepsilon \to 0$ sends $b$ to infinity, and $\varepsilon \to \infty$ returns the exact count.

Rounding the result to an integer, or replacing negative values with 0, is allowed. This is **post-processing**: a function of the output that does not look at the data again cannot weaken the guarantee, since the set of outputs mapped into $S$ is itself one of the sets that the definition covers.

## The budget

Each answer spends some privacy. Let $M_1$ and $M_2$ be mechanisms with parameters $\varepsilon_1$ and $\varepsilon_2$, using independent randomness on the same data. For outputs $y_1, y_2$ the joint probability factorises, so the ratio for the pair is the product of the two ratios, at most $e^{\varepsilon_1} e^{\varepsilon_2} = e^{\varepsilon_1 + \varepsilon_2}$. This is **sequential composition**: the parameters add up.

It has to be so. If the same count were released 100 times with fresh noise of standard deviation 2.83, the average of the answers would have standard deviation $2.83/\sqrt{100} = 0.283$, and the exact integer would usually be visible. The total $\varepsilon$ of $100 \times 0.5 = 50$ states honestly that little protection is left. An organisation therefore fixes a total budget and stops answering when it is spent.

If the queries concern *disjoint* groups of people, such as separate age bands, adding or removing one person affects one group only. Then the total cost is the maximum of the parameters rather than their sum, a rule called **parallel composition**.

The guarantee also scales with group size. Data sets that differ in $k$ people are linked by $k$ neighbouring steps, each costing a factor $e^\varepsilon$, so the bound becomes $e^{k\varepsilon}$. A family of five is protected less than one of its members.

## Without a trusted collector

So far the hospital sees the true data. In **randomised response** each person adds the noise before answering. Toss a fair coin. On heads, answer truthfully. On tails, toss again, and say yes on heads and no on tails, whatever the truth.

A person whose truth is yes says yes with probability $\frac12 + \frac14 = \frac34$; one whose truth is no says yes with probability $\frac14$. The ratios are $3$ for the answer yes and $\frac{3/4}{1/4} = 3$ for the answer no, so changing one person's true answer changes probabilities by a factor of at most 3, and $\varepsilon = \ln 3 \approx 1.10$. Here neighbouring means that one person's answer changes, a common variant of the definition.

If a fraction $p$ of people have the truth yes, the expected fraction of yes answers is $\frac14 + \frac{p}{2}$. From 40% observed, the estimate is $p = 2(0.40 - 0.25) = 0.30$. Individual answers are deniable, yet the total can be estimated. The price is accuracy: with $n$ people, the error in the estimated number of yes truths grows like $\sqrt n$, while the central Laplace noise stays fixed.

## Common mistakes

- **Reusing or saving the noise-free value.** Publishing the exact total elsewhere cancels the protection.
- **Choosing the scale from the observed data.** Sensitivity is a maximum over possible data sets, not the largest change seen in this one.
- **Treating $\varepsilon$ as a probability.** It bounds the logarithm of a ratio and can exceed 1.
- **Counting records when people have several.** If one person may contribute 10 visits, a count of visits has sensitivity 10 when the guarantee is meant per person.
- **Trusting ideal arithmetic.** The proof uses real numbers. Noise computed in floating point can leave patterns that betray the true value, so tested libraries are preferable to a few lines of code.

The definition was introduced in 2006 by Dwork, McSherry, Nissim and Smith. A widely used relaxation, $(\varepsilon, \delta)$-differential privacy, adds a small constant $\delta$ to the right-hand side, which allows other kinds of noise such as Gaussian. Like the definitions of [security for ciphers](../symmetric-cryptography/security-goals-and-attack-models.md), it replaces "seems anonymous" with a statement that can be proved.
