---
id: machine-learning/learning-foundations/fairness-and-interpretability
title: Fairness and interpretability
summary: Explaining what a model relies on, and why reasonable definitions of fairness can conflict.
prerequisites: [machine-learning/learning-foundations/model-evaluation-and-cross-validation, probability-and-statistics/probability/conditional-probability-and-independence]
tags: [machine-learning, fairness, interpretability]
aliases: [equità algoritmica, interpretabilità dei modelli, algorithmic fairness]
references:
  - title: "Dive into Deep Learning, Environment and Distribution Shift"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_linear-classification/environment-and-distribution-shift.md
    license: CC-BY-SA-4.0
    note: Checked the remarks on decisions, unequal costs of errors, subpopulations and feedback loops; not the impossibility result.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A model that ranks loan applicants or patients can be accurate on average and still be unacceptable, because its mistakes fall mainly on one group or because it relies on something it should not use. Two questions arise. What does the model rely on? And are its errors shared out fairly? The first asks for an explanation and the second for a criterion. Both can be made precise, and precision brings a surprise: several criteria that each sound like common sense cannot in general be met together. The choice between them is then a decision about values that the data cannot settle.

## Three criteria for two groups

Let $A$ be the group of a person, $Y\in\{0,1\}$ the true outcome and $D\in\{0,1\}$ the decision, with $D=1$ meaning selected. Three families of criteria are common.

- **Demographic parity**: the selection rate $P(D=1\mid A)$ is equal in all groups.
- **Equal error rates**, or equalised odds: the true positive rate $P(D=1\mid Y=1,A)$ and the false positive rate $P(D=1\mid Y=0,A)$ are each equal in all groups.
- **Predictive parity**: the precision $P(Y=1\mid D=1,A)$ is equal in all groups.

They condition on different things and speak for different people. Equal error rates take the side of someone who would repay a loan and asks for the same chance as any other person who would repay. Predictive parity takes the side of the lender, for whom a selection should mean the same thing whatever the group.

## A worked example

Take invented numbers: 100 people in each group, with $50$ true positives to be found in group A and $20$ in group B. The **base rates** are thus $0.5$ and $0.2$.

A first classifier selects $50$ people in A, $40$ of them correctly, and $20$ in B, $16$ of them correctly. Precision is $0.8$ in both groups, and the true positive rate is $40/50 = 16/20 = 0.8$ in both. The false positive rates differ, however: $10/50 = 0.20$ in A against $4/80 = 0.05$ in B. An unqualified person in A is four times as likely to be selected.

A second classifier repairs this by giving B the rates of A: $16$ true positives and $0.20\times 80 = 16$ false positives. The error rates now agree, but precision in B falls to $16/32 = 0.5$. Selection rates are $0.50$ and $0.20$ under the first classifier, $0.50$ and $0.32$ under the second, so neither meets demographic parity.

![Outcomes for 100 people in each group under the two classifiers of the example. With equal precision the false positive rates are 0.20 and 0.05; with equal error rates the precision is 0.80 and 0.50. The true positive rate is 0.80 in all four bars.](../../../figures/machine-learning/learning-foundations/two-fairness-criteria.svg)

## Why the conflict cannot be engineered away

The example is no accident of its numbers. In a group with base rate $p$, let $t$ be the true positive rate, $f$ the false positive rate and $v$ the precision. Per person, true positives have frequency $pt$ and false positives $(1-p)f$. By the definition of precision,

$$
v = \frac{pt}{pt+(1-p)f}.
$$

Solving for $f$, with $0<p<1$ and $v>0$, gives

$$
f = \frac{p}{1-p}\cdot\frac{1-v}{v}\cdot t .
$$

Suppose two groups share $t$, $f$ and $v$ but have different base rates. The factor $p/(1-p)$ is strictly increasing in $p$, so it differs between them. The two right sides can agree only if $(1-v)\,t = 0$. Either $t=0$, so that no qualified person is selected, or $v=1$, so that $f=0$ and nobody is selected wrongly. Outside these cases at least one criterion must fail. This is a statement about arithmetic, and a better algorithm does not escape it unless it makes no false selections at all or, uselessly, selects no qualified person.

The identity can be checked on the example. For B under the first classifier, $f = \frac{0.2}{0.8}\cdot\frac{0.2}{0.8}\cdot 0.8 = 0.05$, as counted. In the limiting case of equal base rates the conflict disappears, since equal $t$ and $f$ then force equal $v$.

Demographic parity conflicts with equal error rates in a similar way. The selection rate is $pt+(1-p)f = f + p(t-f)$. If $t$ and $f$ are equal across groups and $p$ is not, the selection rates agree only when $t=f$, which means that the decision is unrelated to the outcome.

## Asking what a model relies on

Some models can be read directly: a small [decision tree](../classical-models/decision-trees-and-random-forests.md) states its rule. For the others there are tools that probe from outside. **Permutation importance** takes a fitted model $g$ and a held-out set, shuffles one column among the rows, and records how much the error grows. Shuffling keeps the values of the column but breaks their link with the outcome and with the other columns.

For a linear model the result can be found by hand. Let $g(x)=w_1x_1+w_2x_2$ and suppose for simplicity that $y=g(x)$ exactly, so the error starts at zero. When $x_1$ is replaced by the value $x_1'$ of another row, the squared error is $w_1^2(x_1-x_1')^2$. Over all shuffles, each row receives every row's value equally often, its own included, and the average of $(x_1-x_1')^2$ over all pairs is $2\operatorname{Var}(x_1)$. So the importance is

$$
I_1 = 2w_1^2\operatorname{Var}(x_1).
$$

With $w_1=3$, $w_2=1$ and both variances equal to $1$, the importances are $18$ and $2$.

Now add a column $x_3$ that is an exact copy of $x_1$. The model $3x_1+x_2$ still predicts perfectly and gives $x_3$ importance $0$. The model $1.5x_1+x_2+1.5x_3$ makes identical predictions on the data and gives $x_1$ and $x_3$ importance $2\cdot1.5^2 = 4.5$ each. Both answers are right about the model and neither is a fact about the world. Importance describes what this fitted model uses, not which quantity causes the outcome, and correlated columns share or hide it.

## Removing the group column is not enough

A tempting solution to unfairness is to delete the column $A$. The copied column shows why that may do little: if a postcode or a shopping habit is closely associated with the group, the model can recover much of the same information through it. Deleting $A$ also removes the means of checking, because the rates above can only be compared when the group of each person in the evaluation is known.

A deeper difficulty lies in the label. If $Y$ records arrests and not offences, or past hiring and not ability, a model that predicts $Y$ perfectly reproduces the process that generated the record. Every criterion that conditions on $Y$ inherits the problem. Decisions can then shape future data: where more patrols are sent, more offences are recorded, and the next model is trained on those records.

## Common mistakes

- Reporting one overall accuracy. In a population where a group makes up $5\%$, a model can fail for all of them and still be $95\%$ accurate. Rates should be computed by group, with attention to how few cases a small group supplies.
- Calling a model fair without naming the criterion. The first classifier above is fair by one definition and unfair by another.
- Treating an explanation as a justification. That a refusal was driven by income tells how the model behaved, not whether income ought to decide.
- Shuffling a column on the training set only. An overfitted model leans on noise there, and the importance measures that reliance and not its use for prediction.

## Connections

The rates used here come from the confusion matrix of [model evaluation](model-evaluation-and-cross-validation.md), computed separately for each group; moving the threshold of one group moves it along that group's ROC curve. The dependence of precision on the base rate is the same effect that makes a positive result for a rare condition uncertain. [Preparing data for learning](feature-engineering.md) covers which columns may be used at all, and [reinforcement learning](../decisions-and-learning/reinforcement-learning.md) treats systems whose decisions alter the data they later see.
