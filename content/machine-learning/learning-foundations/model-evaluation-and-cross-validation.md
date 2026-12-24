---
id: machine-learning/learning-foundations/model-evaluation-and-cross-validation
title: Model evaluation and cross-validation
summary: Measuring performance on unseen data, with held-out sets, cross-validation, precision, recall and ROC curves.
prerequisites: [machine-learning/learning-foundations/supervised-learning]
tags: [machine-learning, evaluation, statistics]
aliases: [valutazione dei modelli, validazione incrociata, curva ROC]
references:
  - title: "Dive into Deep Learning, Generalization"
    author: Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_linear-regression/generalization.md
    license: CC-BY-SA-4.0
    note: Checked the roles of training, validation and test sets and the procedure of K-fold cross-validation.
  - title: "Dive into Deep Learning, Generalization in Classification"
    author: Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_linear-classification/generalization-classification.md
    license: CC-BY-SA-4.0
    note: Checked the standard deviation of a test error and the 2,500 and 10,000 examples needed for a precision of 0.01.
  - title: "Receiver operating characteristic"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Receiver_operating_characteristic
    license: CC-BY-SA-4.0
    note: Checked the definitions of the two rates, the chance diagonal and the area as a ranking probability.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A student who has seen the exam questions in advance will do well, and the mark says little. A learned rule is in the same position when it is tested on the examples it was trained on. Evaluation therefore rests on one principle: measure on data that played no part in building the rule. The rest is about doing this when data are scarce, and about choosing a number that reflects what matters, since "percentage correct" can be badly misleading.

## Held-out data

Split the labelled examples at random into a training set and a test set. Fit the rule $\hat h$ on the first and compute its average loss on the second. Once the training is finished, $\hat h$ is a fixed function as far as the test examples are concerned, so if the examples are independent draws from the same source as future data, the expected value of the test loss is exactly the [risk](supervised-learning.md) of $\hat h$. For the training loss this argument fails, because $\hat h$ was chosen to make it small.

An unbiased estimate can still be a noisy one. If the true error rate of a classifier is $\epsilon$, each of $n$ test examples is misclassified with probability $\epsilon$, and the measured rate has standard deviation

$$
\sqrt{\frac{\epsilon(1 - \epsilon)}{n}} \le \frac{1}{2\sqrt n}
$$

With $\epsilon = 0.1$ and $n = 100$ this is $0.03$, so measured errors of 8% and 12% are compatible with the same true rate. In the worst case, $\epsilon = 0.5$, a standard deviation of $0.01$ needs 2500 test examples.

Often several rules are compared: different families, or different settings of one. If the test set is used to pick the winner, it has become part of the training. Suppose twenty useless classifiers guess fair coin flips on 100 test examples with two equally likely classes. Each has a true error of $0.5$, but the best of the twenty will probably show about $0.41$. The remedy is a three-way split. Fit on the training set, choose among rules on a validation set, and touch the test set once, at the end, to judge the final choice.

## Cross-validation

With few examples, setting some aside hurts twice: less to learn from, and a noisy measurement. In $k$-fold cross-validation the data are divided into $k$ parts of nearly equal size. Each part in turn is held out, the rule is fitted on the other $k-1$ parts, and its loss is measured on the part held out. The estimate is the average of all these losses. Every example is used for testing once and for training $k - 1$ times, yet no prediction is ever scored by a rule that saw its answer.

**Example.** Take the four points $(1,2)$, $(2,3)$, $(3,5)$, $(4,8)$ and the lines $h(x) = wx$ fitted by least squares, for which $w = \sum x_i y_i/\sum x_i^2$. On all four points $w = 55/30 \approx 1.833$ and the mean squared training error is $0.292$. Now use $k = 4$, holding out one point at a time, which is called leave-one-out. Without $(4, 8)$ the sums are $55 - 32 = 23$ and $30 - 16 = 14$, so $w = 23/14 \approx 1.643$. The prediction at $x = 4$ is $6.571$ and the squared error $1.429^2 \approx 2.041$. Doing the same for the other three points gives $0.030$, $0.592$ and $0.510$. The cross-validation estimate is

$$
\frac{0.030 + 0.592 + 0.510 + 2.041}{4} \approx 0.793
$$

nearly three times the training error. Each point pulls the line towards itself, and that advantage disappears when it is left out.

![(a) Leave-one-out cross-validation on four points: the shaded point is held out, the slope comes from the other three, and the last column is the squared error on the held-out point. (b) ROC curve of ten scored examples. Lowering the threshold moves along the curve from the lower left to the upper right; the filled point is the threshold 0.5, and the diagonal is what scores unrelated to the class give on average.](../../../figures/machine-learning/learning-foundations/cross-validation-and-roc.svg)

What does the result estimate? Not quite the risk of the final rule, which is normally refitted on all $n$ examples, but the average risk of rules trained on about $n(k-1)/k$ of them. Since more data usually help, the estimate tends to be slightly pessimistic, less so for large $k$. Large $k$ costs $k$ fits. Values of 5 or 10 are common compromises. When the procedure is used to choose a setting, the winning score is again optimistic, and a separate test set is still needed.

## Counting the kinds of error

Take two classes, positive (the one we look for) and negative. A prediction can be right or wrong in two ways each, which gives four counts: true positives TP, false positives FP, false negatives FN and true negatives TN. From them come

$$
\text{precision} = \frac{\text{TP}}{\text{TP} + \text{FP}}, \qquad
\text{recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}, \qquad
\text{false positive rate} = \frac{\text{FP}}{\text{FP} + \text{TN}}
$$

Precision answers "of those I flagged, how many were right?" and recall, also called the true positive rate, "of those I should have flagged, how many did I find?". Accuracy is the share of correct predictions, $(\text{TP} + \text{TN})$ over the total.

Why not just accuracy? Consider a condition present in 1% of 10 000 people, and a test with recall $0.9$ and false positive rate $0.05$. Of the 100 people with the condition it finds 90. Of the 9900 without it, it flags 495. The accuracy is $(90 + 9405)/10\,000 = 0.9495$. A rule that never flags anyone has accuracy $0.99$ and is useless. The precision of the test is $90/585 \approx 0.154$, so about five flagged people in six do not have the condition.

Recall and the false positive rate are each computed within one class, so they do not depend on how common the classes are. Precision does. If the same test is used where half the people have the condition, its precision is $0.9/(0.9 + 0.05) \approx 0.947$.

The two goals pull against each other: flagging more cases can only keep or raise recall, but usually lowers precision. The $F_1$ score, $2\,\text{TP}/(2\,\text{TP} + \text{FP} + \text{FN})$, is the harmonic mean of the two, and is low when either is low.

## ROC curves

Many classifiers output a score, and a threshold turns it into a decision. The receiver operating characteristic (ROC) curve shows all thresholds at once: it plots the true positive rate against the false positive rate as the threshold falls. Take ten examples, five of each class, sorted by score:

| score | 0.95 | 0.90 | 0.80 | 0.70 | 0.60 | 0.55 | 0.40 | 0.30 | 0.20 | 0.10 |
|---|---|---|---|---|---|---|---|---|---|---|
| class | + | + | − | + | + | − | − | + | − | − |

Start at $(0,0)$, where nothing is flagged. Going down the list, each positive moves the point up by $1/5$ and each negative moves it right by $1/5$, until everything is flagged at $(1,1)$. At threshold $0.5$ the counts are TP = 4, FP = 2, FN = 1 and TN = 3, so the point is $(0.4, 0.8)$, with precision $4/6 \approx 0.667$.

The area under the curve (AUC) has a direct meaning: it is the fraction of pairs, one positive and one negative, in which the positive has the higher score. To see this without ties, let there be $P$ positives and $N$ negatives. Each negative contributes a step to the right of width $1/N$, and the area below that step is $1/N$ times the current height, which is the number of positives already passed, those scoring higher, divided by $P$. Adding over the negatives gives the number of correctly ordered pairs divided by $PN$. A tied pair counts one half.

```python
scores = [0.95, 0.90, 0.80, 0.70, 0.60, 0.55, 0.40, 0.30, 0.20, 0.10]
labels = [1, 1, 0, 1, 1, 0, 0, 1, 0, 0]
pos = [s for s, y in zip(scores, labels) if y]
neg = [s for s, y in zip(scores, labels) if not y]
good = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
print(good, len(pos) * len(neg), good / (len(pos) * len(neg)))
```

```output
20.0 25 0.8
```

An AUC of 1 means that some threshold separates the classes perfectly. Scores unrelated to the class give $0.5$ on average. A value well below $0.5$ means that the ranking carries information but is the wrong way round. Because neither axis depends on how common the classes are, a high AUC does not promise a high precision when positives are rare.

## Common mistakes

**Leakage.** If any step before the split looks at all the data, such as selecting the features most correlated with the label, the held-out examples have already influenced the rule. In cross-validation every such step must be repeated inside each fold.

**Splitting dependent examples at random.** Several images of the same patient on both sides of the split let the rule recognise the patient. Keep such groups together. For data ordered in time, test on a period later than the training period.

**Reporting one number without its uncertainty or a baseline.** An accuracy of 90% means little until one knows the size of the test set and the accuracy of always naming the most common class.

**Choosing the threshold on the test set.** The threshold is a setting like any other, and belongs to the validation step. Which point of the curve is best depends on the costs of the two kinds of error.

## Connections

Cross-validation is the usual way to set the strength of a penalty in [regularisation](overfitting-and-regularisation.md) or the number of neighbours in [k-nearest neighbours](../classical-models/k-nearest-neighbours.md). ROC curves suit any method that outputs a score, such as [logistic regression](../classical-models/logistic-regression.md).
