---
id: machine-learning/neural-networks/generative-models
title: Generative models
summary: Learning to produce new samples, with autoencoders, adversarial networks and diffusion models.
prerequisites: [machine-learning/neural-networks/backpropagation, information-theory/information-and-entropy/relative-entropy]
tags: [machine-learning, neural-networks, sampling]
aliases: [modelli generativi, reti generative avversarie, modelli di diffusione]
references:
  - title: "Dive into Deep Learning: Generative Adversarial Networks"
    author: Aston Zhang, Zachary C. Lipton, Mu Li, Alexander J. Smola
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_generative-adversarial-networks/gan.md
    license: CC-BY-SA-4.0
    note: Checked the two networks, their objective and the modified generator loss.
  - title: "Diffusion model"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Diffusion_model
    license: CC-BY-SA-4.0
    note: Checked in words the one-step noising, the regression on the noise, deterministic sampling and latent diffusion; formulas derived here.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A classifier answers questions about data: is this a cat? A generative model makes data: draw a cat. Behind the examples we imagine an unknown distribution $p$ over all possible images, and we want a machine whose random outputs follow it. Computers are good at producing simple randomness, such as Gaussian numbers, and networks are good at approximating functions. The common plan is therefore to feed simple noise into a network and shape it until it looks like data. The methods differ in how they tell the network what to change, since no example says which noise should become which image.

Below, $p$ is the data distribution, $q$ or $p_\theta$ distributions given by networks, and $\mathcal N(\mu, \sigma^2)$ a Gaussian. Logarithms are natural, so [relative entropies](../../information-theory/information-and-entropy/relative-entropy.md) are in nats, and for continuous variables sums become integrals over densities.

## Autoencoders and their variational form

An **autoencoder** is a pair of networks. The encoder squeezes $x$ into a short code $z$, the decoder rebuilds $x$ from $z$, and both are trained with [backpropagation](backpropagation.md) to make the reconstruction error small. This teaches a compact description, but not how to generate: nothing says which codes are plausible, and a code chosen at random may decode into nonsense.

The **variational autoencoder** fixes the distribution of codes in advance, $p(z) = \mathcal N(0, 1)$ in each component, and lets the decoder define $p_\theta(x\mid z)$. The model's probability of $x$ is $p_\theta(x) = \int p(z)\,p_\theta(x \mid z)\,\dd z$, an integral that cannot normally be computed. The encoder helps by proposing, for each $x$, a distribution $q(z \mid x)$ of likely codes. For every $z$ we have $p_\theta(x) = p_\theta(x\mid z)\,p(z)/p_\theta(z \mid x)$. Take the logarithm, multiply and divide by $q(z\mid x)$, and average over $q$:

$$
\ln p_\theta(x) = \underbrace{E_q\big[\ln p_\theta(x\mid z)\big] - D\big(q(z\mid x)\,\|\,p(z)\big)}_{\text{evidence lower bound}} + D\big(q(z\mid x)\,\|\,p_\theta(z\mid x)\big).
$$

The last term cannot be computed, but it is never negative, so the first two are a lower bound for the log-likelihood. Training maximises the bound. Its first term rewards good reconstruction and the second keeps the codes close to $\mathcal N(0,1)$, so that random codes decode sensibly.

For $q = \mathcal N(\mu, \sigma^2)$ the penalty has a closed form. The logarithm of the ratio of the densities is $-\ln\sigma - (z-\mu)^2/2\sigma^2 + z^2/2$, and averaging with $E[(z-\mu)^2] = \sigma^2$ and $E[z^2] = \mu^2 + \sigma^2$ gives

$$
D = \tfrac12\left(\mu^2 + \sigma^2 - 1 - \ln\sigma^2\right).
$$

It vanishes for $\mu = 0$, $\sigma = 1$. For $\mu = 1$, $\sigma = 0.5$ it is $\tfrac12(1 + 0.25 - 1 + 1.386) = 0.818$. To differentiate through a random code one writes $z = \mu + \sigma\varepsilon$ with $\varepsilon$ drawn from $\mathcal N(0,1)$. The randomness then sits in $\varepsilon$, and the encoder's outputs $\mu$ and $\sigma$ enter by ordinary arithmetic.

## Adversarial networks

A **generative adversarial network** learns the criterion too. The generator $G$ turns noise into samples, whose distribution we call $q$. The discriminator $D(x)$, a number between $0$ and $1$, estimates the probability that $x$ is real, when real and generated samples are presented equally often. (With two arguments, as in $D(p\,\|\,m)$, the letter $D$ still means relative entropy.) They compete over

$$
\min_G \max_D\; \Phi, \qquad \Phi = E_{x\sim p}\big[\ln D(x)\big] + E_{x\sim q}\big[\ln(1 - D(x))\big].
$$

**The best discriminator.** Fix $q$ and look at one value $x$. Its contribution is $p\ln D + q\ln(1-D)$, with derivative $p/D - q/(1-D)$, which changes from positive to negative at

$$
D^*(x) = \frac{p(x)}{p(x) + q(x)} .
$$

Insert this in $\Phi$ and let $m = (p+q)/2$ be the average distribution. Since $p/(p+q) = p/2m$,

$$
\Phi^* = -2\ln2 + D(p\,\|\,m) + D(q\,\|\,m) .
$$

Both relative entropies are non-negative and vanish only when $p = q$. With an ideal discriminator, the generator's best move is to reproduce the data distribution, and then $D^* = \tfrac12$ everywhere.

**Example.** Data take two values with $p = (\tfrac12, \tfrac12)$ and the generator produces $q = (\tfrac14, \tfrac34)$. Then $D^* = (\tfrac23, \tfrac25)$ and

$$
\Phi^* = \tfrac12\ln\tfrac23 + \tfrac12\ln\tfrac25 + \tfrac14\ln\tfrac13 + \tfrac34\ln\tfrac35 = -1.3187 ,
$$

which exceeds $-2\ln 2 = -1.3863$ by $0.0676$. The discriminator is more suspicious of the second value, which the generator produces too often, and this tells the generator what to change.

The theory hides two difficulties. If $p$ and $q$ do not overlap at all, a perfect discriminator exists, $\Phi^* = 0$ however far apart they are, and the generator gets no useful gradient. A common remedy is to let the generator maximise $\ln D(G(z))$ instead, which has a strong gradient when the fakes are easily recognised. Moreover, real training alternates small steps of two networks and need not settle down; the generator may produce only a few kinds of sample, a failure called **mode collapse**.

## Diffusion models

Destroying an image with noise is easy. A **diffusion model** learns to undo the destruction one small step at a time. Starting from data $x_0$, the forward process repeats

$$
x_t = \sqrt{1 - \beta_t}\;x_{t-1} + \sqrt{\beta_t}\;\varepsilon_t , \qquad t = 1, \dots, T,
$$

with independent $\varepsilon_t \sim \mathcal N(0,1)$ in each component and small chosen numbers $\beta_t$. All steps can be jumped at once. With $\bar\alpha_t = \prod_{s\le t}(1 - \beta_s)$,

$$
x_t = \sqrt{\bar\alpha_t}\;x_0 + \sqrt{1 - \bar\alpha_t}\;\varepsilon, \qquad \varepsilon\sim\mathcal N(0,1).
$$

*Proof by induction.* If it holds at $t-1$, the factor of $x_0$ becomes $\sqrt{1-\beta_t}\sqrt{\bar\alpha_{t-1}} = \sqrt{\bar\alpha_t}$. The noise is a sum of two independent Gaussians, whose variances add: $(1-\beta_t)(1-\bar\alpha_{t-1}) + \beta_t = 1 - \bar\alpha_t$. $\blacksquare$

As $\bar\alpha_T \to 0$ the data are forgotten and only noise remains. For training, pick an example, a step and a noise $\varepsilon$, form $x_t$, and ask a network $\hat\varepsilon(x_t, t)$ to guess $\varepsilon$ with the squared error as loss. This is ordinary supervised learning with labels we made ourselves. The best guess is the average of $\varepsilon$ over everything compatible with $x_t$, equivalent to an average clean image $\hat x_0 = (x_t - \sqrt{1-\bar\alpha_t}\,\hat\varepsilon)/\sqrt{\bar\alpha_t}$.

To generate, start from pure noise and repeat: estimate $\hat x_0$ and $\hat\varepsilon$, then set $x_{t-1} = \sqrt{\bar\alpha_{t-1}}\,\hat x_0 + \sqrt{1 - \bar\alpha_{t-1}}\,\hat\varepsilon$. This version is deterministic after the first draw; others add fresh noise at each step.

## A diffusion model without a network

Let the data be the number $+1$ with probability $\tfrac34$ and $-1$ with probability $\tfrac14$. Write $\bar\alpha_t = \cos^2 a$. Given $x_t = x$, Bayes' theorem gives the odds of $+1$ against $-1$ as $3\,e^{2x\cos a/\sin^2 a}$, the prior odds times the ratio of two Gaussian densities. A probability with odds $e^{2s}$ has mean value $\tanh s$ on $\pm1$, so the ideal estimate is

$$
\hat x_0 = \tanh\!\left(\frac{x\cos a}{\sin^2 a} + \tfrac12\ln 3\right).
$$

At $\bar\alpha_t = 0.5$ and $x = 0.3$ this is $\tanh(0.4243 + 0.5493) = 0.750$. The program uses it in the sampler, with $1000$ equally likely noise values as starts.

```python
from math import cos, log, pi, sin, tanh
from statistics import NormalDist

def sample(x, T):
    for t in range(T, 0, -1):
        a, b = pi / 2 * t / T, pi / 2 * (t - 1) / T
        clean = tanh(x * cos(a) / sin(a) ** 2 + log(3) / 2)
        noise = (x - cos(a) * clean) / sin(a)
        x = cos(b) * clean + sin(b) * noise
    return x

starts = [NormalDist().inv_cdf((i + 0.5) / 1000) for i in range(1000)]
print("steps  positive  within 0.01 of a data point")
for T in (1, 5, 50, 200):
    out = [sample(x, T) for x in starts]
    print(T, sum(x > 0 for x in out) / 1000, sum(abs(abs(x) - 1) < 0.01 for x in out) / 1000)
```

```output
steps  positive  within 0.01 of a data point
1 1.0 0.0
5 0.778 0.901
50 0.752 1.0
200 0.751 1.0
```

With many steps the noise splits in the right proportion. With a single step every start lands on $0.5$, the mean of the data, which is not a possible value. In images the same effect is a blur: the best guess in the sense of least squares averages over all the possibilities, and it takes many steps to commit to one.

![Paths of the sampler for sixteen equally likely noise values, from pure noise on the left to finished samples on the right. Twelve paths end at the data value +1 and four at −1, matching the probabilities 3/4 and 1/4.](../../../figures/machine-learning/neural-networks/diffusion-two-points.svg)

## Comparison and common mistakes

Variational autoencoders and adversarial networks generate with one pass through a network, diffusion models need many. The first and the last minimise a fixed loss, while adversarial training is a game. The ideas also combine: many image generators run the diffusion on the short codes of an autoencoder.

- **Judging by appearance alone.** A model that copies its training images produces perfect pictures and has learned nothing new. Variety and distance from the training set must be checked too.
- **Reading $D^* = \tfrac12$ as failure of the discriminator.** It is the intended end state, although a badly trained discriminator gives $\tfrac12$ as well.
- **Expecting the denoiser to return the original image.** It returns an average of the candidates.

## Connections

All three methods rest on the comparison of distributions by relative entropy or on a regression that avoids it. Language models are generative as well: they choose one word at a time from predicted probabilities, usually with [transformers](attention-and-transformers.md).
