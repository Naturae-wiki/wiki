---
id: machine-learning/learning-foundations/feature-engineering
title: Preparing data for learning
summary: Cleaning, scaling and encoding data without leaking the answer into the training set.
prerequisites: [machine-learning/learning-foundations/model-evaluation-and-cross-validation, probability-and-statistics/statistics/descriptive-statistics]
tags: [machine-learning, preprocessing, data-leakage]
aliases: [ingegneria delle caratteristiche, preparazione dei dati, feature engineering]
references:
  - title: "Dive into Deep Learning, Predicting House Prices on Kaggle"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_multilayer-perceptrons/kaggle-house-price.md
    license: CC-BY-SA-4.0
    note: Checked mean imputation, standardisation and its two motivations, and one-hot encoding.
  - title: "The Turing Way, Missing Data Structures"
    author: The Turing Way Community
    url: https://github.com/the-turing-way/the-turing-way/blob/main/book/website/project-design/missing-data/missing-data-structures.md
    license: CC-BY-4.0
    note: Checked the three kinds of missingness and when they can cause bias.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most learning algorithms expect a table of numbers with no gaps. Real records contain blanks, words, dates, typing errors and quantities in unrelated units. Turning one into the other is called preprocessing, and choosing or constructing the columns is called feature engineering. The work looks clerical, but each step is a modelling decision, and each step that computes something from the data is itself a small piece of learning. The central rule follows from that: anything estimated from data must be estimated from the training part alone, then applied unchanged to everything else.

## Fit on the training rows, apply everywhere

Write a preprocessing step as a function $T_\theta$ that transforms one row, where $\theta$ stands for quantities computed from data, such as a mean or a list of categories. The step then has two phases. **Fitting** computes $\theta$ from the training rows. **Transforming** applies $T_\theta$ to any row, whether it comes from the training set, the test set or a customer who arrives next month.

The reason is the purpose of the test set. A test score estimates performance on new examples because the test rows had no influence on the predictor. The predictor is the whole chain, preprocessing included. If $\theta$ was computed with the test rows, they have influenced the predictor, and the argument for trusting the score no longer holds. In [cross-validation](model-evaluation-and-cross-validation.md) the training part changes with every fold, so $\theta$ has to be fitted again in every fold.

## Filling the gaps

Three situations are usually distinguished. Values are missing completely at random if the gaps are unrelated to any variable, as when a batch of samples is lost. They are missing at random if the chance of a gap depends only on columns that were observed. They are missing not at random if it depends on the missing value itself, for example when people with high incomes decline to state them.

The simplest repair, imputation by the training mean, keeps the column mean of the training rows but shrinks the variance, because the filled entries sit exactly at the centre. In the third situation the training mean itself is also biased, and in the second it can be: in the example, the average of the disclosed incomes is too low for those who kept silent. An extra column that is $1$ where the value was missing lets the model use the gap as information, although it does not recover the value.

## Scaling

**Standardisation** replaces $x$ by $z = (x-\mu)/\sigma$, with $\mu$ and $\sigma$ the training mean and standard deviation. On the training column the new mean is $(\mu-\mu)/\sigma = 0$ and the new variance is $\sigma^2/\sigma^2 = 1$. The formula needs $\sigma > 0$; a constant column carries no information for the training rows and can be dropped.

Scaling matters when the algorithm compares columns with one another. The distance used by [nearest neighbours](../classical-models/k-nearest-neighbours.md) adds squared differences, so a column in grams outweighs the same quantity in kilograms by a factor of $10^6$. A penalty on squared coefficients, as in [regularisation](overfitting-and-regularisation.md), treats coefficients alike even though their sizes depend on the units. [Gradient descent](gradient-descent.md) converges slowly when curvature differs greatly between directions. By contrast, a decision tree that splits one column at a threshold is essentially unaffected, since an increasing rescaling preserves the order of the values.

## Encoding categories

Coding the districts north, centre and south as $1, 2, 3$ tells a linear model that centre lies halfway between the others. **One-hot encoding** avoids this invented order with one column per category, holding $1$ in the column of the row's category and $0$ elsewhere. The columns of a complete encoding sum to $1$, which duplicates the intercept of a linear model, so for unpenalised least squares one column is normally left out.

The list of categories is part of $\theta$. A category that first appears after training has no column, and the rule for it must be fixed in advance; coding it as all zeros is one choice. A genuinely ordered category, such as small, medium and large, may reasonably be coded by its rank.

## A worked example

The invented training set has four flats with areas $40$, $60$, a missing value and $80\ \mathrm{m^2}$, in the north, centre, north and south.

1. The mean of the observed areas is $(40+60+80)/3 = 60$. The gap becomes $60$.
2. The filled column $40, 60, 60, 80$ has mean $60$ and variance $(400+0+0+400)/4 = 200$, so $\sigma \approx 14.14$. The standardised values are $-1.41, 0, 0, 1.41$.
3. With columns (north, centre, south), the districts become $(1,0,0)$, $(0,1,0)$, $(1,0,0)$, $(0,0,1)$.

A test flat of $100\ \mathrm{m^2}$ in the west becomes $z = (100-60)/14.14 = 2.83$ with districts $(0,0,0)$. That $2.83$ is large is a correct message: this flat is unlike the training data. Including it in the fit would have changed the mean to $70$, and with it the standardised value of every training flat whose area is known. The variance also shows the cost of imputation: the three observed areas alone have variance $800/3 \approx 266.7$, not $200$.

## How much leakage can matter

Leakage through a mean is often small. Leakage through a step that looks at the labels can be fatal. In the following experiment there is nothing to learn: 40 rows have random labels, 20 of each class, and 1,000 columns of random noise. We keep the 10 columns most associated with the label, then classify each held-out row by the nearer class mean, using five folds.

![Cross-validated accuracy in 20 repetitions of the noise experiment, one dot per repetition. Choosing the columns with all rows gives a mean accuracy of 0.894 although nothing can be learned; choosing them again inside each fold gives 0.508, close to the honest value of one half.](../../../figures/machine-learning/learning-foundations/selection-leak.svg)

The mechanism is selection. Among 1,000 noise columns, some separate the 40 labels fairly well by luck. Choosing them with all 40 rows picks columns whose luck includes the held-out rows, so the classifier appears to succeed there. When the choice uses only the 32 training rows, the luck does not carry over to the other eight, and the accuracy returns to about one half.

## Leaks that no split can repair

Some columns contain the answer. A table for predicting hospital readmission may include a discharge code written after the readmission; it predicts well in the table and is unavailable when the prediction is needed. The test for each column is to ask whether its value would be known at the moment of prediction.

The split itself can also leak. If several rows describe one patient, a random split may put some in training and others in test, and the model can recognise the patient instead of the disease. Whole patients should then be assigned to one side. For forecasts, training rows should precede test rows in time.

## Common mistakes

- Standardising the complete table and splitting it afterwards. The result often looks harmless, which is why the habit survives until a label-dependent step is added.
- Refitting the scaler on the test set. The same flat would then receive different values depending on which other flats arrive with it.
- Deleting outliers from the test set because they hurt the score. An impossible value, such as a negative area, may be treated by a rule fixed beforehand; a rare but real one belongs in the evaluation.
- Constructing dozens of features and choosing among them by test score. This is selection on the test labels, exactly the leak shown above.

## Connections

This page extends the discipline of [held-out evaluation](model-evaluation-and-cross-validation.md) to every step before the model. [Principal component analysis](../classical-models/principal-component-analysis.md) is another fitted transformation, with directions that must come from the training rows. [Neural networks](../neural-networks/multilayer-neural-networks.md) learn part of their features from data, which reduces the manual construction but leaves missing values, scaling and leakage to be handled as described here.
