---
id: machine-learning/classical-models/naive-bayes-classifier
title: Naive Bayes classifier
summary: Classifying with Bayes' theorem and the assumption that features are independent within a class.
prerequisites: [machine-learning/learning-foundations/supervised-learning, probability-and-statistics/probability/probability-axioms]
tags: [machine-learning, classification, probability]
aliases: [classificatore bayesiano ingenuo, classificatore naive Bayes]
references:
  - title: "Dive into Deep Learning: Naive Bayes"
    author: Zhang, Lipton, Li and Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_appendix-mathematics-for-deep-learning/naive-bayes.md
    license: CC-BY-SA-4.0
    note: Checked the factorisation, the count of parameters, add-one smoothing for binary features and the use of logarithms.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A message contains the words "free" and "link" but not "meeting". Is it spam? Each clue on its own is easy to assess: count how often it appears in past spam and in past legitimate mail. The naive Bayes classifier multiplies these separate pieces of evidence together, as if each clue were independent of the others once the class is known. That assumption is usually false, hence "naive", yet the method learns by counting, needs little data, and often classifies well.

## From Bayes' theorem to the classifier

Let $y$ be the class and $x_1, \dots, x_d$ the features. [Bayes' theorem](../../probability-and-statistics/probability/probability-axioms.md) turns the probability we want into ones we can estimate:

$$
P(y \mid x_1, \dots, x_d) = \frac{P(y)\,P(x_1, \dots, x_d \mid y)}{P(x_1, \dots, x_d)} .
$$

The denominator does not depend on $y$, so to compare classes it can be ignored. The difficulty lies in $P(x_1, \dots, x_d \mid y)$. With $d$ yes-or-no features there are $2^d$ combinations, and for each class a table of $2^d - 1$ free numbers. For $d = 30$ that is more than a billion, and most combinations never occur in the training data.

The naive assumption is that the features are independent given the class:

$$
P(x_1, \dots, x_d \mid y) = \prod_{j=1}^d P(x_j \mid y) .
$$

Now each class needs only $d$ numbers, one per feature: 30 instead of a billion. The classifier predicts

$$
\hat y = \arg\max_y\; P(y)\prod_{j=1}^d P(x_j \mid y) ,
$$

and if probabilities are wanted, the products are divided by their sum over the classes.

Independence given the class is not plain independence. "Free" and "link" may well occur together in the whole collection, simply because both are common in spam. What is assumed is that within spam, and separately within legitimate mail, knowing one says nothing about the other.

## Learning by counting

Training estimates the factors from the examples. $P(y)$ is the fraction of examples in class $y$. For a yes-or-no feature, the natural estimate of $P(x_j = 1 \mid y)$ is the fraction $n_{jy}/n_y$, where $n_{jy}$ of the $n_y$ examples in class $y$ have the feature.

This fails when a count is zero. A word never seen in spam would get probability zero, and since the factors are multiplied, a single such word would make spam impossible whatever the rest of the message says. The remedy is to pretend that every value was seen once more than it was, which for a feature with two values gives

$$
P(x_j = 1 \mid y) \approx \frac{n_{jy} + 1}{n_y + 2} .
$$

This is Laplace or add-one smoothing. The $2$ in the denominator keeps the estimates for "yes" and "no" adding to $1$. With no data at all it returns $1/2$, and as $n_y$ grows its effect fades.

## A worked example

Ten past messages, four spam and six legitimate, contain three words this often:

| word | in spam (of 4) | smoothed | in legitimate (of 6) | smoothed |
|---|---|---|---|---|
| free | 3 | $4/6$ | 1 | $2/8$ |
| link | 2 | $3/6$ | 2 | $3/8$ |
| meeting | 0 | $1/6$ | 3 | $4/8$ |

A new message has "free" and "link" but not "meeting". The absent word is evidence too, and enters with the probability of "no":

$$
\begin{aligned}
\text{spam:}&\quad \tfrac{4}{10}\cdot\tfrac46\cdot\tfrac36\cdot\tfrac56 = \tfrac19 \approx 0.1111,\\
\text{legitimate:}&\quad \tfrac{6}{10}\cdot\tfrac28\cdot\tfrac38\cdot\tfrac48 = 0.0281 .
\end{aligned}
$$

Dividing by the sum, $P(\text{spam}) = 0.1111/(0.1111 + 0.0281) \approx 0.80$. If the message contains "meeting" as well, the last factors become $1/6$ and $4/8$. Spam scores $0.0222$, the other class still $0.0281$, and the probability of spam drops to $0.44$. Without smoothing it would have been exactly zero.

## The evidence adds up

Products of hundreds of probabilities become too small for floating-point numbers. The logarithm solves this and also makes the structure visible. For two classes, take the logarithm of the ratio of their scores:

$$
\ln\frac{P(\text{spam}\mid \vec x)}{P(\text{legit}\mid\vec x)} = \ln\frac{P(\text{spam})}{P(\text{legit})} + \sum_{j=1}^d \ln\frac{P(x_j\mid\text{spam})}{P(x_j\mid\text{legit})} .
$$

The prior gives a starting value, and each feature adds a fixed amount, positive or negative. The sign of the total is the decision. In the example the prior contributes $\ln(4/6) = -0.41$, "free" adds $\ln\frac{4/6}{2/8} = 0.98$, "link" adds $0.29$, and the absence of "meeting" adds $\ln\frac{5/6}{4/8} = 0.51$. The total is $1.37$. The presence of "meeting" would instead contribute $\ln\frac{1/6}{4/8} = -1.10$.

![Log-odds of spam built up from the prior and three words for the two messages of the example. Bars to the right are evidence for spam and bars to the left against it. Without the word meeting the total is positive, 1.37; with it the total is negative, −0.24, and the decision changes.](../../../figures/machine-learning/classical-models/naive-bayes-evidence.svg)

The program stores the messages as sets of words and reproduces the hand calculation.

```python
from math import exp, log

spam = [{"free", "link"}, {"free", "link"}, {"free"}, set()]
legit = [{"meeting"}, {"meeting", "link"}, {"meeting"}, {"free"}, {"link"}, set()]
vocabulary = ["free", "link", "meeting"]

def p_yes(word, messages):
    return (sum(word in m for m in messages) + 1) / (len(messages) + 2)

def spam_probability(message, words=vocabulary):
    total = log(len(spam) / len(legit))
    for word in words:
        s, h = p_yes(word, spam), p_yes(word, legit)
        total += log(s / h) if word in message else log((1 - s) / (1 - h))
    return 1 / (1 + exp(-total))

print(round(spam_probability({"free", "link"}), 3))
print(round(spam_probability({"free", "link", "meeting"}), 3))
print(round(spam_probability({"free", "link", "meeting"}, vocabulary + ["free"]), 3))
```

```output
0.798
0.441
0.678
```

## When the assumption fails

The last line of the output shows the price of naivety. The word "free" was entered twice in the vocabulary, as would happen in effect with two words that always occur together. Nothing new has been learned, but its evidence is counted twice, and the probability jumps from $0.44$ to $0.68$: the decision has flipped. Correlated features make naive Bayes overconfident, and its probabilities tend to lie too close to $0$ or $1$.

Even so, the decision needs only the right sign, not the right size. If the double counting pushes the total further in the direction it already had, the class is unchanged. This helps to explain why the method can classify well while its probabilities are poor.

There are cases where it cannot work. Let $x_1$ and $x_2$ be independent fair bits and let the class be $1$ when they differ. Within either class each bit is $0$ or $1$ with probability $1/2$, so both features contribute $\ln 1 = 0$, and the classifier is left with the prior, although the two bits together determine the class completely. Naive Bayes sees only what each feature says alone.

In the other direction, if the features really are independent within each class and the probabilities are known exactly, the rule is Bayes' theorem without approximation, and no classifier makes fewer errors on average.

## Other kinds of features

A feature with $m$ possible values is smoothed by adding $1$ to each count and $m$ to the total. For documents one may count repetitions, treating the text as draws from a distribution over the vocabulary in each class; this multinomial version uses only the words present. For numerical features a common choice is a [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md) for each feature and class, with the mean and variance measured on the training examples. Densities then replace the probabilities in the product.

## Common mistakes

Forgetting the prior is one: if only one message in a thousand is spam, strong evidence is needed to call something spam. Leaving out absent features is another, since in the yes-or-no model "no" has its own factor. Reading the output as a reliable degree of confidence is a third. It should be calibrated on held-out data first.

## Connections

The log-odds formula is linear in yes-or-no features, so naive Bayes draws the same kind of boundary as [logistic regression](logistic-regression.md). The two differ in how the coefficients are found. Naive Bayes models how each class produces its features and counts them separately. Logistic regression fits all the coefficients jointly, so duplicated features share the credit instead of doubling it, at the price of an iterative fit and, often, a need for more data.
