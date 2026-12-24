---
id: machine-learning/neural-networks/convolutional-neural-networks
title: Convolutional neural networks
summary: Networks for images that slide small shared filters, with pooling and growing receptive fields.
prerequisites: [machine-learning/neural-networks/backpropagation, analysis/fourier-analysis-and-transforms/convolution]
tags: [machine-learning, neural-networks, image-processing]
aliases: [reti neurali convoluzionali, CNN, ConvNet]
references:
  - title: "Dive into Deep Learning: Convolutions for Images"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_convolutional-neural-networks/conv-layer.md
    license: CC-BY-SA-4.0
    note: Checked cross-correlation against convolution, the output size without padding and the definition of receptive field.
  - title: "Dive into Deep Learning: Convolutional Neural Networks (LeNet)"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_convolutional-neural-networks/lenet.md
    license: CC-BY-SA-4.0
    note: Checked the layers of LeNet as implemented there, from which sizes and parameter counts were computed.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A fully connected layer treats an image as a list of numbers in no particular order. Every unit has a separate weight for every pixel, and what it learns about an edge in one corner tells it nothing about the same edge in another corner. Two facts about images suggest a better design. Neighbouring pixels belong together, so a unit can start by looking at a small patch. And a pattern keeps its meaning when it moves, so the same small detector can be used everywhere. A convolutional network slides small filters over the image, each producing a map of where its pattern occurs, and stacks such layers so that later filters look for patterns of patterns.

## The convolutional layer

Let $x_{ij}$ be a grey-scale image and $k$ a **filter** (or kernel) of $K \times K$ weights, with indices starting at $0$. The layer computes

$$
z_{ij} = \sum_{a=0}^{K-1}\sum_{b=0}^{K-1} k_{ab}\, x_{i+a,\,j+b} + c, \qquad h_{ij} = \varphi(z_{ij}),
$$

where $c$ is one bias for the whole map and $\varphi$ is an activation such as ReLU. The array $z$, or $h$, is a **feature map**. Compared with a fully connected layer, most weights are set to zero (*local connections*) and the remaining ones are forced to be equal from place to place (*weight sharing*).

The sum is not quite the [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md) of analysis, whose discrete form contains $x_{i-a,\,j-b}$. With plus signs it is a **cross-correlation**. The two differ by turning the filter through $180^\circ$. Since the weights are learned, a network trained with one convention would find the turned filters of the other, so the name convolution has stuck.

Real layers have several input and output **channels**: a colour image has three, and each filter of the first layer creates one new map. A filter then has a separate $K \times K$ slice per input channel, and the results are added. With $C_\text{in}$ and $C_\text{out}$ channels the layer has

$$
C_\text{out}\,(K^2 C_\text{in} + 1)
$$

parameters, whatever the size of the image. Take a $28 \times 28$ image and six output maps of the same size. Filters of $5\times5$ need $6 \times 26 = 156$ parameters. A fully connected layer with the same input and output has $784 \times 4704 + 4704 = 3\,692\,640$.

## Worked example: a vertical edge

The figure takes a binary image of $6\times6$ pixels and the filter whose three rows are all $(-1, 0, 1)$. It subtracts the left column of the window from the right column. At the top left corner the window covers three rows $(0, 0, 1)$, so the response is $3$. Two steps to the right the rows are $(1, 1, 0)$ and the response is $-3$: a bright region ends there. In the bottom row of responses the window contains one empty row, which leaves $2$ at the left edge, and nothing on the right, where the image does not change from column to column.

![A 6 by 6 image, the 4 by 4 map of responses to a vertical-edge filter, the same map after ReLU, and the 2 by 2 result of max pooling. The filter answers 3 or 2 at the left border of the bright shape and a negative number where the shape ends on the right; ReLU keeps only the first kind.](../../../figures/machine-learning/neural-networks/convolution-relu-pooling.svg)

ReLU then removes the negative responses. This filter with ReLU therefore detects changes from dark to bright, and a second filter with opposite signs would be needed for the other direction. Here we chose the weights by hand. In a network they start random and [backpropagation](backpropagation.md) adjusts them.

## Shifting the input shifts the output

**Statement.** On an unbounded image and with stride one, a convolutional layer commutes with translations. If $x'_{ij} = x_{i-r,\,j-s}$, then $z'_{ij} = z_{i-r,\,j-s}$.

*Proof.* Insert the definition: $z'_{ij} = \sum_{ab} k_{ab}\,x'_{i+a,\,j+b} + c = \sum_{ab} k_{ab}\,x_{(i-r)+a,\,(j-s)+b} + c = z_{i-r,\,j-s}$. The activation acts on each value separately and does not disturb this. $\blacksquare$

This property is called **equivariance**: the map moves with the object. It differs from *invariance*, where the output would not change at all. On a finite image it holds away from the borders, and it relies on the filter being the same everywhere.

## Padding, stride and pooling

Without extra care an $n \times n$ input gives $n - K + 1$ responses per side, since the window must fit. Adding $p$ rows or columns of zeros on every side (**padding**) and moving the window by $s$ pixels at a time (**stride**) changes this to

$$
n_\text{out} = \left\lfloor \frac{n + 2p - K}{s} \right\rfloor + 1 .
$$

The first window starts at position $0$ and the last allowed start is $n + 2p - K$; the formula counts the multiples of $s$ in that range. For odd $K$, $p = (K-1)/2$ and $s = 1$ preserve the size.

**Pooling** summarises small windows, usually $2 \times 2$ with stride $2$, by their maximum or their average, channel by channel and with no parameters. It reduces the amount of data and blurs the exact position. In the figure, the top left block of the activated map contains four $3$s and becomes a single $3$. The tolerance is partial. Move the shape one pixel to the right and the strong responses move from columns $0, 1$ to columns $1, 2$, so they fall into two pooling windows and the pooled rows change from $(3, 0)$ to $(3, 3)$.

## Receptive fields and a complete network

The **receptive field** of a unit is the set of input pixels that can influence it. Let $r_l$ be its side after layer $l$, and $j_l$ the distance in input pixels between neighbouring units. Start from $r_0 = j_0 = 1$. A window of $K_l$ units covers the field of one unit plus $K_l - 1$ further steps of length $j_{l-1}$, so

$$
r_l = r_{l-1} + (K_l - 1)\,j_{l-1}, \qquad j_l = s_l\, j_{l-1} .
$$

With stride one everywhere the field grows linearly with depth. Every stride larger than one multiplies the growth of all later layers. Two $3\times3$ layers have the same field as one $5 \times 5$ layer, $5$ pixels, with $18$ weights in place of $25$ (one channel) and an extra nonlinearity between them.

A small network of the LeNet type, for $28 \times 28$ images of digits, shows how the pieces fit.

| layer | output | parameters | $r$ | $j$ |
|---|---|---|---|---|
| 6 filters $5\times5$, padding 2 | $28\times28\times6$ | 156 | 5 | 1 |
| pooling $2\times2$, stride 2 | $14\times14\times6$ | 0 | 6 | 2 |
| 16 filters $5\times5$ | $10\times10\times16$ | 2416 | 14 | 2 |
| pooling $2\times2$, stride 2 | $5\times5\times16$ | 0 | 16 | 4 |
| fully connected, 120 units | 120 | 48 120 | all | |
| fully connected, 84 units | 84 | 10 164 | all | |
| fully connected, 10 units | 10 | 850 | all | |

The second line of filters has $16\,(25 \times 6 + 1) = 2416$ parameters, because each filter reads all six maps. The total is $61\,706$, and the two convolutional layers hold only $2572$ of them. They do however account for most of the multiplications, because each weight is used at many positions: $784$ times in the first layer, for $117\,600$ products.

## Gradients of shared weights

Backpropagation needs one change. A shared weight takes part in many units, and its derivative is the sum over all of them. With $\delta_{ij} = \partial\mathcal L/\partial z_{ij}$,

$$
\frac{\partial \mathcal L}{\partial k_{ab}} = \sum_{i,j} \delta_{ij}\, x_{i+a,\,j+b} .
$$

A one-dimensional case fits on a line. Let $x = (1, 2, 0, 3)$ and $k = (1, -1)$, so $z = (-1, 2, -3)$. If the later layers send back $\vec\delta = (1, 0, 2)$, then

$$
\frac{\partial \mathcal L}{\partial k_0} = 1\cdot1 + 0\cdot2 + 2\cdot0 = 1, \qquad \frac{\partial \mathcal L}{\partial k_1} = 1\cdot2 + 0\cdot0 + 2\cdot3 = 8 .
$$

The error passed to the input is $\partial\mathcal L/\partial x_m = \sum_a \delta_{m-a}\,k_a$, which gives $(1, -1, 2, -2)$. The minus sign in the index has returned: the backward pass of a cross-correlation is a true convolution of the errors with the filter. The program checks both results.

```python
import numpy as np

x, k = np.array([1.0, 2, 0, 3]), np.array([1.0, -1])
delta = np.array([1.0, 0, 2])

layer = lambda x, k: np.array([k @ x[i:i + len(k)] for i in range(len(x) - len(k) + 1)])
print(layer(x, k))
print(layer(x, delta))              # derivatives for the weights
print(np.convolve(delta, k))        # derivatives for the input
```

```output
[-1.  2. -3.]
[1. 8.]
[ 1. -1.  2. -2.]
```

## Common mistakes

- **Forgetting the input channels.** A "$3\times3$ filter" on a layer with $64$ channels has $3 \cdot 3 \cdot 64 = 576$ weights and one bias.
- **Calling the network translation invariant.** Convolution is equivariant, pooling tolerates some small shifts, and strides and borders break exact symmetry. Rotations and changes of scale are not covered at all by the construction; the network has to learn them from varied examples.
- **Reading the receptive field as the region that matters.** It is an upper limit. Pixels at its rim reach the unit along fewer paths than those in the centre, and trained weights may ignore them.
- **Using the design on data without spatial order.** If the columns of a table can be permuted without loss, neighbouring entries have no special relation and weight sharing has no justification.

## Connections

Leaving pooling aside, a convolutional network is a [multilayer network](multilayer-neural-networks.md) with constraints on its weights, so it represents no function that a fully connected network with the same layer sizes could not. Its advantage lies in learning from fewer examples, when the constraints match the data. Sequences allow the same idea in one dimension. [Recurrent networks](recurrent-neural-networks.md) share weights across time in another way, and [attention](attention-and-transformers.md) replaces the fixed neighbourhood by one computed from the data.
