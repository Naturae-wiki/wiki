---
id: machine-learning/neural-networks/transfer-learning
title: Transfer learning
summary: Reusing a network trained on a large task for a new task with little data, by freezing or fine-tuning its weights.
prerequisites: [machine-learning/neural-networks/convolutional-neural-networks, machine-learning/neural-networks/language-models]
tags: [machine-learning, neural-networks, fine-tuning]
aliases: [apprendimento per trasferimento, fine-tuning, pre-addestramento]
references:
  - title: "Dive into Deep Learning: Fine-Tuning"
    author: Zhang et al.
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_computer-vision/fine-tuning.md
    license: CC-BY-SA-4.0
    note: Checked the steps of fine-tuning, the replaced output layer, the smaller learning rate for copied weights and the motivation.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A deep network has far more weights than a small data set can determine. With a few hundred labelled photographs of chairs, a large network trained from random weights will probably memorise them. Yet much of what it needs is not about chairs: edges, textures and shapes are useful in almost any photograph. Transfer learning takes a network already trained on a large source task, keeps the part that computes such general features, and adapts it to the target task. The small data set then has to correct a good starting point instead of building everything.

## Body and head

Write a trained network as a composition $f(x) = g(\phi(x))$. The body $\phi$ is the stack of layers that turns the input into a vector of features. The head $g$ is the last layer or layers, which turns features into the answers of the source task. The head is tied to the source labels: if it has 1,000 outputs, one per source class, it is of no direct use for 3 kinds of chair. So we remove it and attach a new head with 3 outputs and random initial weights. The copied body is then treated in one of two ways.

**Feature extraction** freezes the body. Its weights do not change, and the head alone is trained. If the head is a single linear layer with a softmax output, this is [logistic regression](../classical-models/logistic-regression.md) with several classes on the inputs $\phi(x)$. Each training image needs one pass through the body, after which its features can be stored, unless images are altered at random during training.

**Fine-tuning** continues to train the body as well, starting from the copied weights. The body normally gets a small learning rate, so that good weights are not destroyed, while the new head, which starts from nothing, can use a larger one, for example ten times as large.

Between the two lies fine-tuning the last few layers of the body. In convolutional networks the early layers tend to respond to simple patterns and the later ones to combinations closer to the source classes, so the later layers are the first candidates for change.

The count of trained parameters shows the difference. Suppose a body has ten million weights and gives 512 features. A new linear head for 3 classes has $512 \times 3 + 3 = 1539$ parameters. Feature extraction fits those 1539 numbers; full fine-tuning adjusts all ten million and relies on the starting point to keep them reasonable.

## Why the starting point matters

It may seem that a starting point should be forgotten once training has converged. It is not, when there are fewer examples than weights, because many weight vectors fit the data and the start decides which one is reached.

Take the linear model $\hat y = w \cdot x$ and one training example $(x, y)$ with loss $\tfrac12 (y - w \cdot x)^2$. The gradient with respect to $w$ is $-(y - w \cdot x)\,x$, a multiple of $x$. Every step of gradient descent therefore moves $w$ along the direction of $x$, and components perpendicular to $x$ keep their initial values for ever. If the steps are small enough to converge, the final weights are

$$
w = w_0 + \frac{y - w_0 \cdot x}{|x|^2}\, x
$$

which fits the example exactly and, of all vectors that do so, is the closest to $w_0$, since the correction is perpendicular to the set of solutions. The same argument with several examples says that $w - w_0$ remains a combination of the training inputs.

**Example.** Suppose the true target weights are $(2.6, 1.4)$ and a related source task has given $w_0 = (2, 1)$. There is one target example, $x = (1, 1)$ with $y = 4$. The source weights predict 3, an error of 1, and $|x|^2 = 2$, so fine-tuning ends at $(2, 1) + \tfrac12 (1, 1) = (2.5, 1.5)$. Starting from zero, the error is 4 and the result is $(2, 2)$. Both fit the training example perfectly. On new inputs they differ:

| Input | Truth | Source weights, unchanged | Fine-tuned | From zero |
|---|---|---|---|---|
| $(1, 0)$ | 2.6 | 2 | 2.5 | 2 |
| $(1, -1)$ | 1.2 | 1 | 1.0 | 0 |

The target example corrected the sum of the two weights. The difference between them, about which the example says nothing, was inherited from the source task, and it was nearly right.

In a deep network the loss is not quadratic and this exact statement does not hold, but the picture remains useful: training from a good start with small steps looks for a solution near that start.

## How the benefit changes with the amount of data

The figure repeats the experiment with 20 weights and noisy examples, averaged over 2,000 random trials. All models are trained with the same penalty $5\,|w - w_0|^2$ on the distance from their starting weights, which plays the part of small learning rates and early stopping. The quantity plotted is $|w - w_\text{target}|^2$, the expected squared prediction error in excess of the noise when input components are independent with variance 1.

![Excess error against the number of target examples for three starting points: a related source starts low and stays best throughout, zero starts higher, and an unrelated source starts highest; the three curves nearly meet at 80 examples.](../../../figures/machine-learning/neural-networks/transfer-learning-curves.svg)

With 10 examples the related source gives an average error of $0.18$, against $0.65$ from zero. With 80 examples the errors are $0.070$ and $0.076$: the data have replaced most of what the source supplied. The unrelated source gives $1.20$ at 10 examples, worse than starting from zero. This is negative transfer, and it shows that the gain comes from the relation between the tasks, not from pretraining as such.

The error of the related source rises slightly, from $0.16$ with no examples to $0.19$ with 20, before it falls. The penalty is too weak for such a good start, and the weights follow the noise. Fine-tuning on very few examples can harm a good model; a stronger pull towards the source, or a frozen body, is then safer.

## Language models

The most widespread use today concerns text. A [language model](language-models.md) is trained to predict the next token, or a hidden one, on a very large body of text, for which no human labels are needed. To predict well it must represent grammar, word meaning and some facts, and these representations serve other tasks. The model can then be fine-tuned on a small labelled set, for example to sort messages by topic, with a new head on top of its last vectors.

For very large models, storing a separate fine-tuned copy per task is expensive. One remedy keeps each large weight matrix $W$ fixed and learns a correction of low rank, $W + AB$. If $W$ is $1000 \times 1000$ and the rank is 8, $A$ and $B$ together hold $2 \times 8 \times 1000 = 16\,000$ numbers instead of a million.

## Common mistakes

Inputs must be prepared as they were for the source model: the same scaling of pixel values, or the same division of text into tokens. A mismatch raises no error and quietly spoils the features.

Batch normalisation layers deserve care. Freezing the weights does not by itself freeze their running averages, which may drift while the head is trained.

The test set must be new to the whole process. If the pretraining data already contained the test images, the measured accuracy is too high. And the choice between freezing, partial and full fine-tuning should be made on a validation set, not on the test set.

Finally, fine-tuning on the target can degrade performance on the source task, an effect called catastrophic forgetting. It matters when one model must serve both. A transferred model may also carry over the errors and biases of its source data.

## Which method to choose

As a rough guide, few target examples and a similar task favour a frozen body. More data, or a less similar task, favour training more of the layers. With plenty of target data and an unrelated source, training from random weights is a serious candidate, and should be tried as a baseline. The mechanics of training itself are those described for [deep networks](training-deep-networks.md) and [convolutional networks](convolutional-neural-networks.md).
