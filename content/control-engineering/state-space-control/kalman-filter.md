---
id: control-engineering/state-space-control/kalman-filter
title: "Kalman filter"
summary: "The recursive estimate of a state from noisy measurements that weighs prediction and data by their uncertainties."
prerequisites: [control-engineering/state-space-control/state-space-models, probability-and-statistics/probability/gaussian-distribution]
tags: [kalman-filter, state-estimation, sensor-noise, covariance]
aliases: [filtro di Kalman, stimatore ottimo dello stato]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Notes on Kalman Filter (KF, EKF, ESKF, IEKF, IESKF)"
    author: "Gyubeom Edward Im"
    url: https://arxiv.org/abs/2406.06427
    license: CC-BY-4.0
    note: "Section 3: checked the linear Gaussian model, the prediction and correction equations with the gain, and the scalar form of the update."
---

You walk through a fog counting your steps, so you have a fair idea of where you are. Then a landmark appears, dimly, and suggests a slightly different place. You do not throw away either piece of information: you move your guess towards the landmark, by a large amount if your step count has become unreliable and by a small amount if the landmark is hard to see. The **Kalman filter** does this at every time step. It predicts the state with a model, compares the prediction with a measurement, and corrects it by an amount set by the two uncertainties.

## The model and the algorithm

The system is a [state-space model](state-space-models.md) in discrete time, with step number $k$:

$$
x_{k+1} = Fx_k + Gu_k + w_k, \qquad y_k = Cx_k + v_k .
$$

Here $x_k$ is the state, $u_k$ the known input and $y_k$ the measurement. For a continuous model sampled with period $h$, $F = e^{Ah}$. The **process noise** $w_k$ stands for unknown pushes and model errors, and the **measurement noise** $v_k$ for sensor errors. Both have zero mean, with covariance matrices $Q$ and $R$. These are not the weights of the [linear-quadratic regulator](linear-quadratic-regulator.md), although the letters are the same. The noises are independent from step to step, of each other and of the initial state.

A covariance matrix holds the variances of the components on its diagonal and their covariances off it. The filter carries two objects: the estimate $\hat x_k$, and the covariance $P_k$ of the error $x_k - \hat x_k$. A superscript minus marks values before the measurement $y_k$ is used.

**Predict:**

$$
\hat x_k^- = F\hat x_{k-1} + Gu_{k-1}, \qquad P_k^- = FP_{k-1}F^\top + Q .
$$

**Correct:**

$$
L_k = P_k^-C^\top\left(CP_k^-C^\top + R\right)^{-1}, \quad
\hat x_k = \hat x_k^- + L_k\left(y_k - C\hat x_k^-\right), \quad
P_k = (I - L_kC)P_k^- .
$$

The difference $y_k - C\hat x_k^-$ is the **innovation**, the part of the measurement that the prediction did not expect. The matrix $L_k$ is the **Kalman gain**. Many books call it $K$; here $K$ is kept for state feedback. The filter is recursive: the last estimate and its covariance replace the whole list of past data.

## Where the gain comes from

**One variable.** Suppose the prediction says that a quantity is $\hat x^-$ with variance $p$, and an independent sensor reads $y$ with variance $R$. Try $\hat x = \hat x^- + L(y - \hat x^-)$, that is, $(1 - L)\hat x^- + Ly$. The errors are independent, so the variance of the result is

$$
(1 - L)^2p + L^2R .
$$

Its derivative with respect to $L$ is $-2(1 - L)p + 2LR$. It is zero at

$$
L = \frac{p}{p + R}, \qquad \text{with variance} \quad \frac{pR}{p + R} .
$$

The more uncertain source gets the smaller weight. The result can also be written $1/p_\text{new} = 1/p + 1/R$: the inverse variances add, so the combination is better than either source alone.

**Several variables.** Let $e^-$ be the error before the correction, with covariance $P^-$. Substituting $y = Cx + v$ in the correction gives the new error $e = (I - LC)e^- - Lv$. Since $e^-$ and $v$ are independent,

$$
P = (I - LC)P^-(I - LC)^\top + LRL^\top .
$$

Put $S = CP^-C^\top + R$, the covariance of the innovation, and expand:

$$
P = P^- - LCP^- - P^-C^\top L^\top + LSL^\top .
$$

With $L^* = P^-C^\top S^{-1}$ this is a completed square:

$$
P = P^- - L^*SL^{*\top} + (L - L^*)\,S\,(L - L^*)^\top .
$$

The last term adds a variance that is never negative, and it vanishes for $L = L^*$. So $L^*$ minimises the error variance of every component at once. Inserting it gives $P = P^- - L^*CP^- = (I - L^*C)P^-$.

The prediction formulas follow in the same way. The error becomes $Fe + w$, with covariance $FPF^\top + Q$ because $w$ is independent of $e$.

This proof uses only means and covariances: the filter has the smallest error variance among linear estimators. If in addition the noises and the initial state follow a [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md), then the state given the data is also Gaussian, with mean $\hat x_k$ and covariance $P_k$, and no estimator, linear or not, has a smaller mean square error.

## Worked example: a cart with a noisy position sensor

A cart moves along a line. Every $h = 1\unit{s}$ a sensor reads its position with standard deviation $1\unit{m}$. There is no known input, but unknown pushes give an acceleration that is constant during each step and random from step to step, with standard deviation $0.2\unit{m/s^2}$. An acceleration $a$ changes the position by $ah^2/2$ and the velocity by $ah$. In SI units, with state (position, velocity),

$$
F = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}, \quad C = \begin{pmatrix} 1 & 0 \end{pmatrix}, \quad
Q = 0.2^2\begin{pmatrix} 0.25 & 0.5 \\ 0.5 & 1 \end{pmatrix} = \begin{pmatrix} 0.01 & 0.02 \\ 0.02 & 0.04 \end{pmatrix}, \quad R = 1 .
$$

At the start we believe that the position is $0 \pm 2\unit{m}$ and the velocity $1 \pm 1\unit{m/s}$, so $P_0$ is diagonal with entries $4$ and $1$.

**Predict.** The estimate moves to position $1\unit{m}$, velocity $1\unit{m/s}$. Its covariance becomes

$$
P_1^- = \begin{pmatrix} 5 & 1 \\ 1 & 1 \end{pmatrix} + Q = \begin{pmatrix} 5.01 & 1.02 \\ 1.02 & 1.04 \end{pmatrix} .
$$

The position is now less certain than before, because the uncertain velocity has acted for a second.

**Correct.** The sensor reads $2.2\unit{m}$. The innovation is $1.2\unit{m}$ and $S = 5.01 + 1 = 6.01\unit{m^2}$. Then

$$
L_1 = \frac{1}{6.01}\begin{pmatrix} 5.01 \\ 1.02 \end{pmatrix} = \begin{pmatrix} 0.834 \\ 0.170 \end{pmatrix}, \qquad
\hat x_1 = \begin{pmatrix} 1 + 0.834 \times 1.2 \\ 1 + 0.170 \times 1.2 \end{pmatrix} = \begin{pmatrix} 2.00 \\ 1.20 \end{pmatrix} .
$$

The standard deviation of the position falls from $2.24\unit{m}$ to $0.91\unit{m}$, below the $1\unit{m}$ of the sensor. The velocity has changed too, although nobody measured it. A cart found ahead of its prediction was probably moving faster than we thought. The off-diagonal entry $1.02$ carries this information.

Repeating the steps, the gain settles at $0.467$ for the position and $0.146\unit{s^{-1}}$ for the velocity. The standard deviations settle at $0.68\unit{m}$ and $0.33\unit{m/s}$.

![Left: the first update of the example. The narrow curve of the estimate lies between the prediction and the reading, much closer to the reading, which is the more certain of the two. Right: errors of the readings and of the filter in one simulated run of the same cart; the band is plus or minus two standard deviations of the position error as computed by the filter.](../../../figures/control-engineering/state-space-control/kalman-update-and-errors.svg)

In the simulated run of the figure, the root-mean-square error is $1.07\unit{m}$ for the readings and $0.72\unit{m}$ for the estimates. One estimate in $25$ lies outside the band of two standard deviations. For a Gaussian error we expect about $5\%$.

## Checks, mistakes and connections

- **Poor sensor.** As $R$ grows without limit, $L \to 0$ and the filter follows the model.
- **Perfect sensor.** If $C = I$ and $R \to 0$, then $L \to I$ and the estimate equals the reading.
- **Constant quantity.** For one variable with $F = 1$, $Q = 0$ and no initial knowledge, the gain at step $k$ is $1/k$ and the filter computes the ordinary mean of the readings.
- **Dimensions.** Entries of $L$ have the unit of a state component divided by that of a measurement: here a pure number and $\mathrm{s^{-1}}$.
- **$P$ does not look at the data.** For a linear model, $P_k$ and $L_k$ depend on $F$, $C$, $Q$, $R$ and $P_0$, not on the readings. If $Q$ or $R$ is wrong, the filter can report a small uncertainty and still be far off. Compare the innovations with $S$ to find out.
- **$Q$ set to zero.** The filter then trusts its model more and more, and the gain can shrink until new data are almost ignored. If the real system departs from the model, the estimate drifts away.
- **Biased sensors.** A constant offset is not zero-mean noise. Averaging does not remove it. It can be added as an extra state if the other measurements make it observable.
- **It cannot see hidden modes.** A mode that does not affect the output is not corrected. If it is unstable, its uncertainty grows without limit. This is the question of [observability](controllability-and-observability.md).

The method given here is for linear models. For nonlinear ones, the extended Kalman filter linearises around the current estimate, and it can fail when the error is large compared with the range where the linearisation holds.

With a constant gain, the filter has the structure of a [state observer](state-observers.md). The observer's designer chooses the gain through its eigenvalues, while here it follows from the noise. Finding the steady gain means solving a Riccati equation, the dual of the one in the [linear-quadratic regulator](linear-quadratic-regulator.md). Feeding the estimate to that regulator gives the linear-quadratic-Gaussian controller, usually run on a computer as described in [digital control](../digital-and-nonlinear-control/digital-control.md).
