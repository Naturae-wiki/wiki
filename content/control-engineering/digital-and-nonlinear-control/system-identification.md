---
id: control-engineering/digital-and-nonlinear-control/system-identification
title: "System identification"
summary: "Building a model from measured inputs and outputs: step tests, least squares on difference equations, and validation on new data."
prerequisites: [signals-and-systems/digital-signal-processing/z-transform, control-engineering/classical-control/transient-response]
tags: [control, system-identification, least-squares, modelling, validation]
aliases: ["identificazione dei sistemi", "identificazione di modelli dinamici", "identificazione parametrica"]
references:
  - title: "System identification"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/System_identification
    license: CC-BY-SA-4.0
    note: "Checked: definition from measured data, white-, grey- and black-box models, dependence of the result on the quality of the input, aim of a model good enough for control."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
To control a motor we need to know how it responds. We could calculate this from its mass, friction and winding, but the friction is not on the data sheet. The alternative is to ask the motor: apply a known voltage, record the speed, and look for the equation that connects the two records. **System identification** is the art of building a model of a dynamic system from measured inputs and outputs. It has three parts. We choose an experiment that makes the system show its behaviour, we fit the parameters of a model, and we test the model on data that it has not seen.

A model derived from physical laws alone is called *white-box*, and one fitted to data without physical insight is *black-box*. Between them is the *grey-box* model, whose form comes from physics and whose numbers come from data.

## The quickest experiment: a step test

Hold the input constant until the output is at rest, then change it by $\Delta u$ and record. Many processes answer with a delay followed by a smooth rise, which is described by three numbers: the static gain $K$, the time constant $\tau$ and the dead time $L$, the last two in $\mathrm{s}$. After the delay, the [first-order response](../classical-control/transient-response.md) is

$$
\Delta y(t) = K\,\Delta u\left(1 - e^{-(t-L)/\tau}\right), \qquad t \ge L .
$$

The gain is the final change of the output divided by $\Delta u$. For the other two, use two points of the curve. At $t = L + \tau$ the output has covered $1 - e^{-1} = 63.2\%$ of its change, and at $t = L + \tau/3$ it has covered $1 - e^{-1/3} = 28.3\%$. Call these times $t_{63}$ and $t_{28}$. Their difference is $\tfrac23\tau$, so

$$
\tau = \tfrac32\,(t_{63} - t_{28}), \qquad L = t_{63} - \tau .
$$

**Example.** The power of an oven is raised by $10\%$ of its range, and the temperature goes from $20.0$ to $45.0\unit{^\circ C}$. The levels to look for are $27.1$ and $35.8\unit{^\circ C}$. They are reached $75\unit{s}$ and $135\unit{s}$ after the step. Then $K = 2.5\unit{^\circ C}$ per percent, $\tau = 90\unit{s}$ and $L = 45\unit{s}$.

The method is fast and gives a picture, but it uses only a few points of the record, so noise at those points goes directly into the result.

## Least squares on a difference equation

A computer records samples $u[k]$ and $y[k]$ at times $kT$. In the [z-transform](../../signals-and-systems/digital-signal-processing/z-transform.md) description, a linear system of order $n$ is a difference equation. For $n = 1$,

$$
y[k+1] = a\,y[k] + b\,u[k] + w[k] ,
$$

where $a$ and $b$ are unknown and $w[k]$, the **equation error**, collects what the model does not explain. This form is called ARX (autoregressive with an external input). It has one great advantage: the unknowns appear *linearly*, although the response depends on them in a nonlinear way.

Write the equation for all the samples, one row each. Let $Y$ be the column of the values $y[k+1]$, $\Psi$ the matrix with rows $(y[k],\ u[k])$, and $\theta = (a, b)^\top$. We look for the $\theta$ that minimises the sum of the squared errors,

$$
V(\theta) = (Y - \Psi\theta)^\top(Y - \Psi\theta) = Y^\top Y - 2\theta^\top\Psi^\top Y + \theta^\top\Psi^\top\Psi\,\theta .
$$

The gradient is $-2\Psi^\top Y + 2\Psi^\top\Psi\theta$. Setting it to zero gives the **normal equations**

$$
\Psi^\top\Psi\,\hat\theta = \Psi^\top Y ,
$$

with the unique solution $\hat\theta = (\Psi^\top\Psi)^{-1}\Psi^\top Y$ if the columns of $\Psi$ are linearly independent. It is the same calculation as in [least-squares fitting](../../experimental-methods/statistics-for-physics/least-squares-fitting.md). For order $n$ each row holds $n$ past outputs and $n$ past inputs.

To return to physical parameters, compare with the exactly sampled first-order plant of [digital control](digital-control.md), where $a = e^{-T/\tau}$ and $b = K(1-a)$. Hence

$$
\tau = -\frac{T}{\ln a}, \qquad K = \frac{b}{1-a} .
$$

## Worked example

A small motor is sampled every $T = 0.05\unit{s}$. The input is a voltage in $\mathrm{V}$, the output a speed in $\mathrm{rad/s}$. Five samples are

| $k$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $u[k]$ | 1 | 1 | 0 | $-1$ | |
| $y[k]$ | 0 | 0.20 | 0.35 | 0.33 | 0.10 |

There are four equations. The sums over $k = 0,\dots,3$ are $\sum y[k]^2 = 0.2714$, $\sum y[k]u[k] = -0.13$, $\sum u[k]^2 = 3$, $\sum y[k]y[k+1] = 0.2185$ and $\sum u[k]y[k+1] = 0.45$. The normal equations are

$$
\begin{pmatrix} 0.2714 & -0.13 \\ -0.13 & 3 \end{pmatrix}
\begin{pmatrix} a \\ b \end{pmatrix} =
\begin{pmatrix} 0.2185 \\ 0.45 \end{pmatrix} .
$$

The determinant is $0.7973$, and Cramer's rule gives $a = 0.896$ and $b = 0.189$. So $\tau = 0.45\unit{s}$ and $K = 1.8\unit{rad/s}$ per volt. Four equations for two unknowns are not many, and a longer record will tell us how good this is.

**A longer record.** We simulate a motor with $\tau = 0.50\unit{s}$ and $K = 2.0$, that is $a = 0.905$ and $b = 0.190$. The input switches at random between $+1$ and $-1\unit{V}$, holding each value for at least $0.25\unit{s}$. The equation error is random with standard deviation $0.05\unit{rad/s}$. From $200$ samples, least squares gives $a = 0.900$ and $b = 0.193$, so $\tau = 0.47\unit{s}$ and $K = 1.92$.

How uncertain is this? If the errors are independent with variance $\sigma^2$, then for long records the covariance of $\hat\theta$ is approximately $\sigma^2(\Psi^\top\Psi)^{-1}$. Here it gives a standard deviation of $0.0043$ for $a$, which corresponds to $0.02\unit{s}$ for $\tau$. The true value is a little more than one standard deviation away.

## Validation on new data

A model with more parameters always fits the data used for the fit at least as well, because the smaller model is a special case of it. That proves nothing. The test is a second record, not used in the fit.

![Left: speed of the simulated motor in a second experiment (dots) and the speed calculated by the fitted first-order model from the input alone (line); the input, not to scale, is drawn below. Right: rms one-step error against the order of the model. On the data used for the fit (dashed) it falls steadily, on new data (solid) it stops improving and then rises above the noise in the equation (dotted).](../../../figures/control-engineering/digital-and-nonlinear-control/identified-motor-validation.svg)

In the right panel, order $40$ brings the error on the fitted data down from $0.048$ to $0.030\unit{rad/s}$, below the true noise of $0.05$. On new data the same model has an error of $0.065$, worse than the $0.049$ of the first-order model. It has learned the noise. This is [overfitting](../../machine-learning/learning-foundations/overfitting-and-regularisation.md).

The kind of prediction matters too. A **one-step prediction** uses the measured $y[k]$ to calculate $y[k+1]$. A **simulation** uses only the input and its own past outputs, so its errors can accumulate. Define the fit as $100\%\,(1 - \lVert y - \hat y\rVert/\lVert y - \bar y\rVert)$, with $\bar y$ the mean of $y$ and $\lVert\cdot\rVert$ the root of the sum of squares. On new data the first-order model reaches $94\%$ for one step and $92\%$ in simulation. The prediction "nothing changes", $\hat y[k+1] = y[k]$, already reaches $79\%$ for one step. A good one-step figure alone is weak evidence.

A further test looks at the residuals $Y - \Psi\hat\theta$. If the model has captured the dynamics, they should look like independent noise and show no correlation with past inputs.

## Mistakes and limits

- **An input that does not excite.** If the system sits at rest with constant $u$, then $y = Ku$. The two columns of $\Psi$ are proportional, $\Psi^\top\Psi$ is singular, and only $K$ can be found. The input must vary, over the range of frequencies where the model will be used.
- **Data from a closed loop.** With pure feedback $u[k] = -K_cy[k]$ the columns are again proportional. An external signal, for example a changing reference, is needed.
- **Noise in the sensor.** Least squares assumes that the noise enters the equation, not the measurement. We gave the same motor no equation error but a sensor noise of $0.2\unit{rad/s}$. With $20\,000$ samples the estimate is $a = 0.859$, so $\tau = 0.33\unit{s}$. More data do not help: the error is a bias, because the noisy $y[k]$ is also in $\Psi$. Methods that minimise the simulation error avoid it, at the price of a nonlinear search.
- **Wrong sampling period.** If $T \ll \tau$, $a$ is so close to $1$ that a small error in it gives a large one in $\tau$. If $T \gg \tau$, $a \approx 0$ and the transient is over between two samples.
- **Leaving the operating point.** A linear model describes small changes around the conditions of the test.

**Check.** For $T \to 0$, $a \approx 1 - T/\tau$ and $b \approx KT/\tau$, and the difference equation tends to $\tau\dot y + y = Ku$. The formula for $\tau$ requires $0 < a < 1$. An estimate outside this range says that a stable first-order lag is the wrong model or that the data are too poor.

A model for control need not be perfect. It must be accurate near the frequencies where the loop works, and the remaining uncertainty is covered by [stability margins](../classical-control/gain-and-phase-margins.md) or treated explicitly in [robust control](robust-control.md). The step-test numbers feed the tuning rules of [PID control](../classical-control/pid-control.md) and the Smith predictor of [dead time and feedforward](../classical-control/time-delay-and-feedforward.md). Difference equations are the natural model for [model predictive control](../state-space-control/model-predictive-control.md).
