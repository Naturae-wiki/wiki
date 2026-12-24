---
id: experimental-methods/statistics-for-physics/unfolding
title: Unfolding
summary: "Correcting measured distributions for detector resolution and efficiency to recover the true distribution."
prerequisites: [experimental-methods/statistics-for-physics/least-squares-fitting]
tags: [statistics, data-analysis, inverse-problems, regularization, detector-resolution, deconvolution]
aliases: [unfolding, deconvoluzione degli spettri, problema inverso]
references:
  - title: "Optimization-based Unfolding in High-Energy Physics"
    author: "Simone Gasperini, Gianluca Bianco, Marco Lorusso, Carla Rieger, Michele Grossi"
    url: "https://arxiv.org/abs/2602.22776"
    license: "CC-BY-4.0"
    note: "Section 2: response matrix and folding equation with background, inversion estimator and its instability, curvature penalty, iterative Bayesian method, early stopping, likelihood limit."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A camera slightly out of focus turns a sharp star into a blob. Every detector does the same to the quantities it measures. An energy of $50$ units may be recorded as $48$ or $53$, and some events are not recorded at all. A histogram of measured energies is therefore a blurred and thinned version of the true one: peaks are lowered, valleys filled. Unfolding is the attempt to undo this, so that the result can be compared with other experiments and with theory without knowing the detector.

It sounds like a matter of solving equations, and formally it is. But blurring destroys fine detail, and trying to restore it magnifies the statistical noise of the data enormously. The real subject of unfolding is how to keep that noise under control, and what one pays for it.

## The folding equation

Divide the true quantity into $M$ bins and the measured one into $N$ bins.

- $\mu_j$ is the expected number of events produced in true bin $j$: the unknown.
- $n_i$ is the observed number in measured bin $i$, and $\nu_i$ is its expectation.
- $\beta_i$ is the expected background in bin $i$.
- $R_{ij}$ is the **response matrix**, the probability that an event produced in true bin $j$ is recorded in measured bin $i$.

All are pure numbers. Adding the ways of arriving in bin $i$,

$$
\nu_i = \sum_{j=1}^M R_{ij}\,\mu_j + \beta_i .
$$

The sum over all measured bins, $\varepsilon_j = \sum_iR_{ij}\le1$, is the **efficiency** for true bin $j$: the probability that the event is recorded somewhere. The matrix is found with a calibration source or a detector simulation. We assume that it is known, and that events are produced at random and independently, so that $n_i$ is a [Poisson](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md) variable of mean $\nu_i$ and variance $\nu_i$.

## Direct inversion, and why it fails

If $M=N$ and $R$ can be inverted, the obvious estimate is

$$
\hat{\vec\mu} = R^{-1}(\vec n-\vec\beta).
$$

This is also the [least squares](least-squares-fitting.md) solution: it reproduces the data exactly, so $\chi^2=0$. Since the average of $\vec n$ is $\vec\nu$, the average of $\hat{\vec\mu}$ is $R^{-1}(\vec\nu-\vec\beta) = \vec\mu$. The estimate is unbiased. What is wrong with it is its scatter.

**A detector with two bins** shows the mechanism. Let there be no background, full efficiency, and a probability $0.3$ of ending in the wrong bin:

$$
R = \begin{pmatrix}0.7&0.3\\0.3&0.7\end{pmatrix},\qquad
R^{-1} = \frac{1}{0.7^2-0.3^2}\begin{pmatrix}0.7&-0.3\\-0.3&0.7\end{pmatrix} = \begin{pmatrix}1.75&-0.75\\-0.75&1.75\end{pmatrix}.
$$

Add and subtract the two folding equations:

$$
\nu_1+\nu_2 = \mu_1+\mu_2,\qquad \nu_1-\nu_2 = 0.4\,(\mu_1-\mu_2).
$$

The sum passes through the detector untouched. The difference, which is the finest structure two bins can show, is reduced to $40\%$. The noise added afterwards by counting is *not* reduced. To recover the difference we divide by $0.4$, and multiply the noise by $2.5$.

Suppose we observe $n = (94, 66)$. Inversion gives $\hat\mu = (115, 45)$. The covariance matrix of the counts is estimated by $V=\mathrm{diag}(94,66)$, and since $\hat{\vec\mu}$ is linear in $\vec n$,

$$
\mathrm{cov}(\hat{\vec\mu}) = R^{-1}V(R^{-1})^{T} = \begin{pmatrix}325&-210\\-210&255\end{pmatrix}.
$$

So $\hat\mu_1 = 115\pm18$ and $\hat\mu_2 = 45\pm16$, with correlation coefficient $-0.73$. A direct count of $115$ events would have had an error of $11$. The total is as good as ever: its variance is $325+255-2\times210=160$, the number of events.

**Many bins** make it worse. In general the matrix has patterns of bins (its singular vectors) that pass through reduced by factors $s_1\ge s_2\ge\dots$, the singular values. Smooth patterns have $s$ near 1; patterns that alternate from bin to bin have very small $s$, because blurring averages them away. Inversion multiplies the noise in each pattern by $1/s$. The result is a violent zigzag, with neighbouring bins strongly anticorrelated.

## Regularization: accepting a little bias

The zigzag is compatible with the data but not with what we expect of a physical spectrum. **Regularization** adds the assumption that the true distribution is reasonably smooth. The cost is a **bias**, a systematic distortion toward the assumption.

The exchange can be calculated for one pattern. Let its true amplitude be $c$. The measured amplitude is $d = sc+e$, where the noise $e$ has zero mean and variance $\sigma^2$. Instead of $d/s$ use the damped estimate $\hat c = \varphi\,d/s$ with $0\le\varphi\le1$. Then

$$
\hat c - c = (\varphi-1)\,c + \varphi\,\frac es .
$$

The first term is the bias, the second the noise. Squaring and averaging, the mean squared error is

$$
Q(\varphi) = (1-\varphi)^2c^2 + \varphi^2\frac{\sigma^2}{s^2} .
$$

Setting $\dd Q/\dd\varphi = -2(1-\varphi)c^2+2\varphi\,\sigma^2/s^2$ to zero gives

$$
\varphi_\text{best} = \frac{c^2}{c^2+\sigma^2/s^2} .
$$

Patterns well measured ($s$ large) should be kept, $\varphi\approx1$. Patterns drowned in amplified noise should be suppressed. The best $\varphi$ is always below 1: *some bias always lowers the total error*. But it depends on the unknown $c$, so no recipe can find it from the data without an assumption.

In the two-bin example take a true difference $c=40$, with $\sigma^2 = 160$ and $s = 0.4$, so that $\sigma/s = 31.6$. Then $\varphi_\text{best} = 1600/(1600+1000) = 0.62$, and the root-mean-square error falls from $31.6$ to $24.8$.

Two methods are widely used.

**Penalized least squares (Tikhonov).** Minimize

$$
\chi^2(\vec\mu) + \tau\sum_j\left(\mu_{j+1}-2\mu_j+\mu_{j-1}\right)^2 .
$$

The added term is the squared curvature of the histogram, and $\tau\ge0$ sets its importance. It is still a linear least squares problem. Setting $\tau=0$ returns the inversion; large $\tau$ forces the result toward a straight line.

**Iterative unfolding.** Start from a guess $\mu_j^{(0)}$. If that guess were right, Bayes' theorem would give the probability that an event seen in bin $i$ came from bin $j$, neglecting background:

$$
P(j\mid i) = \frac{R_{ij}\,\mu_j^{(0)}}{\sum_kR_{ik}\,\mu_k^{(0)}} .
$$

Share the observed events among the true bins with these probabilities, correct for efficiency, and use the result as the next guess:

$$
\mu_j^{(r+1)} = \frac{1}{\varepsilon_j}\sum_i P^{(r)}(j\mid i)\,n_i .
$$

The estimates stay positive. Smooth structure is recovered in the first few steps and fine structure, with its noise, later. *Stopping early* is therefore the regularization. Physicists associate the method with the name of D'Agostini; in astronomy and imaging the same iteration is called Richardson–Lucy deconvolution. In spite of Bayes' theorem in the derivation, the result is not a posterior distribution. When continued, the iteration climbs towards the [maximum of the Poisson likelihood](maximum-likelihood-estimation.md).

## Worked example: a two-peak spectrum

![Left: the true spectrum (solid steps), the spectrum expected after blurring by one bin width (dashed steps), and one simulated set of counts (dots). The valley is partly filled and the peaks are lowered. Right: the same data unfolded. Direct matrix inversion (crosses joined by a thin line) oscillates wildly and even gives negative numbers; eight steps of the iterative method (dots) follow the true spectrum](../../../figures/experimental-methods/statistics-for-physics/unfolded-spectrum.svg)

A spectrum of $16$ bins holds about $5600$ events in two broad peaks. The detector adds a Gaussian error with standard deviation of one bin width. The smallest singular value of $R$ is about $0.007$, so in the worst pattern noise is multiplied by more than $100$. The table summarizes $4000$ simulated experiments. It shows the root-mean-square bias, scatter and total error for the twelve central bins, in events; the iteration starts from a flat spectrum.

| method | bias | scatter | total |
|---|---|---|---|
| 1 iteration | 119 | 11 | 119 |
| 4 iterations | 32 | 18 | 36 |
| 8 iterations | 16 | 24 | 29 |
| 50 iterations | 7 | 51 | 52 |
| direct inversion | 0 | 995 | 995 |

One step leaves the result close to the flat guess: the scatter is tiny and the answer wrong. Many steps bring back the noise. The optimum lies in between, here near eight. It would be different for other spectra, resolutions and event numbers, so the choice must be studied by simulation *before* using the real data.

## Checks

- **Perfect detector.** If $R$ is the identity, inversion returns $\hat{\vec\mu}=\vec n-\vec\beta$ with ordinary counting errors.
- **Only inefficiency.** If $R$ is diagonal, $\hat\mu_j = (n_j-\beta_j)/\varepsilon_j$, the simple efficiency correction.
- **Conservation.** In the iteration $\sum_j\varepsilon_j\mu_j^{(r+1)} = \sum_in_i$ at every step, because $\sum_jP(j\mid i)=1$: every recorded event is assigned exactly once.
- **Closure test.** Unfolding a simulated sample must return the spectrum that generated it. The test is stronger if that spectrum differs from the one used as starting guess.

## Common mistakes and limits

- **Unfolding when it is not needed.** To test a theory, or to fit its parameters, *fold* the prediction with $R$ and compare it with the raw counts, for example by a *chi-squared test*. That avoids both the amplified noise and the regularization bias. Unfold when the spectrum itself is to be published for unknown future uses, and publish $R$ too if possible.
- **Quoting only the errors on the diagonal.** The bins are correlated. Without the full covariance matrix nobody can fit the result correctly.
- **Taking small error bars for accuracy.** Strong regularization gives smooth points with small scatter and an unreported bias. Vary the regularization and the starting guess, and include the change in the uncertainty.
- **Correcting bin by bin.** Multiplying each count by the simulated ratio of true to recorded events ignores migration between bins, and pulls the result toward the simulation.
- **Choosing bins finer than the resolution.** The data hold no information on such scales; wider bins are the simplest regularization.
- **Neglecting the uncertainty of $R$.** An error in the assumed resolution is not reduced by collecting more events.

## Connections

Unfolding is [least squares fitting](least-squares-fitting.md) with one parameter per bin and nearly undetermined directions. For a response that depends only on the difference between true and measured value, folding is a [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md), and the small singular values correspond to high frequencies. The response matrix of a real instrument follows from its energy resolution, as discussed for *scintillation detectors* and *calorimeters*. Regularization by a smoothness assumption can be read as a prior in *Bayesian methods*.
