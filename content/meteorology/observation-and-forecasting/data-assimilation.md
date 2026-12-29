---
id: meteorology/observation-and-forecasting/data-assimilation
title: "Data assimilation"
summary: "Combining observations with a model forecast to make the initial state: optimal interpolation, 3D-Var, 4D-Var and ensemble Kalman filters."
prerequisites: [meteorology/observation-and-forecasting/numerical-weather-prediction, control-engineering/state-space-control/kalman-filter]
tags: [data-assimilation, kalman-filter, variational-methods, weather-forecasting]
aliases: ["assimilazione dei dati", "analisi oggettiva", "interpolazione ottimale"]
references:
  - title: "Data assimilation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Data_assimilation
    license: CC-BY-SA-4.0
    note: "Checked: terms, 3D-Var and 4D-Var cost functions, Richardson's 1922 forecast, Sasaki 1958, Gandin 1963, Le Dimet and Talagrand 1986, size of the covariance problem, hybrid methods."
  - title: "Ensemble Kalman filter"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Ensemble_Kalman_filter
    license: CC-BY-SA-4.0
    note: "Checked: sample covariance with N - 1, perturbed observations and the update formula, rank deficiency with usually fewer than 100 members, localisation, Gaussian assumption."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A weather model can compute tomorrow only if it is told what the atmosphere is like now, everywhere: wind, temperature, pressure and humidity at every grid point. Nobody measures that. There are balloons over some cities, aircraft along some routes, and satellites that see radiation, not temperature. All readings contain errors, and over large areas there are none. But there is a second source: the forecast made a few hours ago for this very moment. **Data assimilation** blends the two, each weighted by how much it can be trusted. It is the reason why a forecast centre never starts from a blank map.

The first numerical forecast shows what happens without it. In 1922 Lewis Fry Richardson published a six-hour forecast for central Europe computed by hand. It gave a pressure change of $145\unit{hPa}$, wrong by about two orders of magnitude, because the pressures and winds he started from were not in balance with each other.

## The ingredients

- The **state** $\vec x$ is the list of all model variables at all grid points, with $n$ entries.
- The **background** $\vec x_b$ is a short forecast valid now. Its errors have zero mean and covariance matrix $B$, of size $n\times n$.
- The **observations** $\vec y$ are $m$ numbers, with error covariance $R$.
- The **observation operator** $H$ computes from a model state what each instrument would read. For a thermometer between grid points it interpolates. For a satellite it computes the infrared radiation reaching the sensor.
- The **innovation** $\vec d = \vec y - H\vec x_b$ is what the readings say that the background did not.
- The **analysis** $\vec x_a$ is the best estimate, from which the next forecast starts.

A forecast centre runs a cycle: short forecast, comparison with new data, analysis, short forecast again. Information from past observations is thus carried forward by the model, including into regions without instruments.

## Optimal interpolation

Start with one temperature. The background gives $12.0\unit{^\circ C}$ with standard deviation $\sigma_b = 1.5\unit{K}$, and a thermometer reads $14.0\unit{^\circ C}$ with $\sigma_o = 1.0\unit{K}$. As on the page about the [Kalman filter](../../control-engineering/state-space-control/kalman-filter.md), the combination with least error variance gives the innovation the weight

$$
K = \frac{\sigma_b^2}{\sigma_b^2 + \sigma_o^2} = \frac{2.25}{2.25 + 1.00} = 0.692 .
$$

The analysis is $12.0 + 0.692\times2.0 = 13.4\unit{^\circ C}$. Its standard deviation, $\sigma_b\sqrt{1 - K} = 0.83\unit{K}$, is smaller than either input.

Now the important step. A second grid point, $200\unit{km}$ away, has no thermometer. If the background is too cold here, it is probably too cold there too, because forecast errors come in patches hundreds of kilometres wide. Let the errors have correlation $r = e^{-s^2/2L^2}$ at distance $s$, with $L = 200\unit{km}$, so $r = 0.607$. The weight at the second point is the covariance of its error with that at the thermometer, over the same denominator:

$$
\frac{r\sigma_b^2}{\sigma_b^2 + \sigma_o^2} = \frac{1.365}{3.25} = 0.42 .
$$

The second temperature also rises, by $0.84\unit{K}$, and its uncertainty falls from $1.50$ to $1.29\unit{K}$. The covariances in $B$ spread each reading over space and also between variables: a pressure reading can correct the wind. The left panel of the figure shows this along a line. In matrix form,

$$
\vec x_a = \vec x_b + K\vec d, \qquad K = BH^\top(HBH^\top + R)^{-1}.
$$

This is the correction step of the Kalman filter with other letters. **Optimal interpolation**, introduced by Lev Gandin in 1963, uses it with a $B$ prescribed in advance. The full filter also propagates $B$ with the model. For $n = 10^6$ that matrix has $10^{12}$ entries, which take $8$ terabytes in double precision, and present global models have larger $n$.

![Left: optimal interpolation along a line, with invented data. The readings pull the analysis away from the background around them, over about the correlation length of 200 km. The band is one standard deviation wide on each side and narrows near the readings. Right: 4D-Var on the three-variable Lorenz system, with noisy readings (dots) of x alone. Inside the shaded window one adjusted initial state makes the trajectory follow the truth; afterwards the remaining error grows](../../../figures/meteorology/observation-and-forecasting/analysis-increments-and-4d-var.svg)

## Variational methods: 3D-Var and 4D-Var

If the errors are Gaussian, [Bayes' theorem](../../probability-and-statistics/probability/bayes-theorem.md) gives the probability of $\vec x$ given both sources as proportional to $e^{-J(\vec x)}$, with the **cost function**

$$
J(\vec x) = \tfrac12(\vec x - \vec x_b)^\top B^{-1}(\vec x - \vec x_b) + \tfrac12(\vec y - H\vec x)^\top R^{-1}(\vec y - H\vec x).
$$

The first term penalises distance from the background and the second distance from the readings. The most probable state minimises $J$. (Some texts omit the factors $\frac12$; the minimum is the same.) Setting the gradient to zero, with $\delta\vec x = \vec x - \vec x_b$ and $H$ linear,

$$
(B^{-1} + H^\top R^{-1}H)\,\delta\vec x = H^\top R^{-1}\vec d .
$$

The optimal interpolation formula solves this. Multiply out:

$$
(B^{-1} + H^\top R^{-1}H)BH^\top = H^\top + H^\top R^{-1}HBH^\top = H^\top R^{-1}(R + HBH^\top),
$$

so inserting $\delta\vec x = BH^\top(HBH^\top + R)^{-1}\vec d$ gives exactly $H^\top R^{-1}\vec d$. The two methods have the same answer. **3D-Var** finds it by moving downhill on $J$ with an [iterative minimiser](../../optimisation/convex-optimisation/conjugate-gradient-method.md), without inverting a large matrix, and it can accept a nonlinear $H$.

**4D-Var** adds time. Observations arrive throughout a window of some hours. Instead of pretending that they are simultaneous, one looks for the state at the *start* of the window whose forecast passes closest to all of them:

$$
J(\vec x_0) = \tfrac12(\vec x_0 - \vec x_b)^\top B^{-1}(\vec x_0 - \vec x_b) + \tfrac12\sum_i(\vec y_i - H_i\vec x_i)^\top R_i^{-1}(\vec y_i - H_i\vec x_i),
$$

where $\vec x_i$ is the model state at time $t_i$ computed from $\vec x_0$. The model equations act as a constraint, so a sequence of readings of one variable says something about the others. The gradient is obtained with the *adjoint* model, which carries sensitivities backwards in time. Writing and maintaining it is the main cost of the method.

In the right panel only $x$ is observed, yet the fitted run stays close to the truth: over the window the root-mean-square error in $x$ is $0.58$, against $8.75$ for the background. The unobserved $z$ improves too, from $11.7$ to $1.2$.

## Ensemble Kalman filters

In 3D-Var and optimal interpolation $B$ is an average over many days. In reality forecast errors are large near a deepening storm and small in a quiet high. The **ensemble Kalman filter** runs $N$ forecasts from slightly different states and estimates today's covariance from their scatter:

$$
B_e = \frac{1}{N - 1}\sum_{k=1}^{N}(\vec x_k - \bar x)(\vec x_k - \bar x)^\top .
$$

In the basic version each member is corrected with this matrix and with its own copy of the observations, to which random errors drawn from $R$ are added. Without that noise the scatter of the members would shrink too much. No adjoint is needed, and the result is a ready set of initial states for an [ensemble forecast](ensemble-forecasting.md).

The weakness is sampling. With $N = 50$, two unrelated variables show a random correlation of about $1/\sqrt{N - 1} = 0.14$. A reading in Rome would then alter the wind over Japan for no reason. **Localisation** cures this by multiplying the covariances by a factor that falls to zero with distance. Many centres now use *hybrid* schemes, in which a variational method takes part of its covariances from an ensemble.

## Checks, evidence and common mistakes

- **Limits.** If $R \to 0$ and $H$ is the identity, the analysis equals the readings. If $R \to \infty$, it equals the background.
- **How it is tested.** If the assumed errors are right, the innovations have zero mean and covariance $HBH^\top + R$. Centres monitor this for each instrument. A persistent nonzero mean reveals a bias in the instrument or in the model.
- **"Good data should simply replace the model values."** Pasted-in readings break the balance between pressure and wind and set off spurious waves, as Richardson's result showed.
- **"The analysis is an observation."** It contains the model, above all where data are sparse. This matters when *reanalyses*, past weather assimilated with one fixed system, are used to study climate trends.
- **Bias.** The theory assumes zero-mean errors. A systematic offset is not averaged away and must be estimated and removed.
- **Gaussian errors and near-linear models.** At kilometre scales, with clouds switching on and off, both assumptions weaken. How best to proceed there is a subject of research.
- **"Optimal"** means optimal for the assumed $B$ and $R$. Neither is known exactly.

An analysis is never perfect, and in a chaotic atmosphere the remaining error grows: see [predictability and chaos](predictability-and-chaos.md). The estimation theory behind this page is [Bayesian inference](../../probability-and-statistics/statistics/bayesian-inference.md).
