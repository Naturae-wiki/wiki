---
id: climate-science/observed-and-projected-change/detection-and-attribution
title: "Detection and attribution of climate change"
summary: "Separating forced change from variability with fingerprints, optimal detection and model ensembles, and the human contribution."
prerequisites: [climate-science/observed-and-projected-change/observed-changes-in-the-climate-system, geophysics/climate-and-energy/climate-models]
tags: [attribution, fingerprints, optimal-detection, climate-change, statistics]
aliases: [rilevamento e attribuzione dei cambiamenti climatici, attribuzione dei cambiamenti climatici, impronte climatiche]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Causes of climate change"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Causes_of_climate_change"
    license: "CC-BY-SA-4.0"
    note: "Fingerprint studies, stratospheric cooling, human-induced warming 1.07 C (0.8 to 1.3), natural forcings +-0.1 C, internal variability +-0.2 C, consensus statement."
  - title: "Extreme event attribution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Extreme_event_attribution"
    license: "CC-BY-SA-4.0"
    note: "Factual and counterfactual worlds, fraction of attributable risk, first use for the 2003 heatwave, 1990 and 2001 IPCC statements, dependence on framing."
  - title: "Effects of climate change"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Effects_of_climate_change"
    license: "CC-BY-SA-4.0"
    note: "Heat events expected once in ten years before global warming now occur 2.8 times as often."
---
A detective who finds a footprint asks two questions. Is it really a footprint, or a random mark in the mud? And whose shoe made it? Climate science asks the same two of a trend. **Detection** is showing that a change is larger than the climate's own fluctuations can plausibly explain. **Attribution** is working out which causes contributed, how much each, and with what confidence.

There is no second Earth to serve as a control. The answer has to combine observations, physical understanding of how each cause acts, and models that supply the missing experiments.

## Why a trend is not enough

The [observed changes](observed-changes-in-the-climate-system.md) are the sum of a response to external forcings and of [internal variability](../variability-and-natural-forcing/internal-climate-variability.md), the wandering that would occur anyway. To detect a change one needs an estimate of that wandering. It comes from long **control simulations**, in which a [climate model](../../geophysics/climate-and-energy/climate-models.md) runs with constant forcing, and from observations and proxies after removing the estimated forced part.

Detection alone says nothing about the cause. A brighter Sun and more carbon dioxide both warm the surface. What separates them is the **fingerprint**, the pattern of the response in space, height, season or time:

- greenhouse gases warm the troposphere and cool the stratosphere;
- a brighter Sun warms both;
- volcanic aerosol cools the surface and warms the stratosphere, for a few years after an eruption;
- sulfate from industry cools the surface mainly in the hemisphere and the decades in which it was emitted.

The physical reason for the first two is simple. Carbon dioxide makes the thin stratosphere radiate heat to space more effectively, so it cools. (In the lower stratosphere the loss of ozone has added to the cooling, and studies treat it as a separate forcing.) Additional sunlight is absorbed there by ozone and heats it.

## The regression model

Put the observations into a vector $\mathbf y$ with $n$ components, for example temperature changes in different regions, layers and decades. Let the columns of the matrix $X$ be the simulated responses $\mathbf x_1,\dots,\mathbf x_m$ to each forcing separately, averaged over many runs to reduce noise. Assume that the responses add, that the simulated *patterns* are right although their *amplitudes* may not be, and that internal variability is a Gaussian noise $\mathbf u$ with zero mean and covariance matrix $\Sigma$:

$$
\mathbf y=X\boldsymbol\beta+\mathbf u,\qquad\langle\mathbf u\mathbf u^{\mathsf T}\rangle=\Sigma .
$$

The unknown **scaling factors** $\beta_i$ tell by how much each simulated response must be multiplied to match reality.

The probability of the observations given $\boldsymbol\beta$ is greatest where

$$
\chi^2(\boldsymbol\beta)=(\mathbf y-X\boldsymbol\beta)^{\mathsf T}\Sigma^{-1}(\mathbf y-X\boldsymbol\beta)
$$

is least. Setting the gradient to zero, $-2X^{\mathsf T}\Sigma^{-1}(\mathbf y-X\boldsymbol\beta)=0$, and solving gives

$$
\hat{\boldsymbol\beta}=V X^{\mathsf T}\Sigma^{-1}\mathbf y,\qquad V=\left(X^{\mathsf T}\Sigma^{-1}X\right)^{-1}.
$$

Insert the model for $\mathbf y$: $\hat{\boldsymbol\beta}=\boldsymbol\beta+VX^{\mathsf T}\Sigma^{-1}\mathbf u$. The estimate is unbiased, and its covariance is $VX^{\mathsf T}\Sigma^{-1}\Sigma\,\Sigma^{-1}XV=V$. This is generalised [least squares](../../experimental-methods/statistics-for-physics/least-squares-fitting.md). The matrix $\Sigma^{-1}$ gives little weight to the directions in which the climate fluctuates strongly. Looking where the noise is small, rather than where the signal is large, is what makes the detection **optimal**.

The result is read as follows.

- **Detected:** the confidence interval of $\beta_i$ excludes zero.
- **Consistent with the model:** the interval includes one.
- **Residual test:** the minimum of $\chi^2$ should be compatible with internal variability. If it is too large, something is missing.

The simulated patterns contain noise as well, because ensembles are finite. Ordinary regression then underestimates $\beta$, and studies use *total least squares* or related methods that allow errors in $X$.

## A worked example with two forcings

Use two numbers: the warming of the troposphere and of the stratosphere, in kelvin. All values here are illustrative. Suppose models give for greenhouse gases $\mathbf x_G=(0.90,\,-1.20)$ and for a brightening Sun $\mathbf x_S=(0.20,\,0.30)$. Observations give $\mathbf y=(0.95,\,-1.10)$. Internal variability has standard deviations $0.10$ and $0.30\unit{K}$, uncorrelated.

With two observations and two unknowns the fit is exact. The determinant is $0.90\times0.30+1.20\times0.20=0.51$, so

$$
\beta_G=\frac{0.95\times0.30+1.10\times0.20}{0.51}=0.99,\qquad
\beta_S=\frac{0.90\times(-1.10)+1.20\times0.95}{0.51}=0.29 .
$$

The matrix $V$ gives the standard errors

$$
\sigma_G=\frac{\sqrt{0.30^2\times0.10^2+0.20^2\times0.30^2}}{0.51}=0.13,\qquad
\sigma_S=\frac{\sqrt{1.20^2\times0.10^2+0.90^2\times0.30^2}}{0.51}=0.58 .
$$

With two standard errors, $\beta_G=0.99\pm0.26$: detected and consistent with one. For the Sun, $\beta_S=0.29\pm1.16$ includes zero: not detected. The attributed tropospheric warming is $0.99\times0.90=0.89\unit{K}$ from greenhouse gases and $0.29\times0.20=0.06\unit{K}$ from the Sun.

**Checks.** The sum is $0.95\unit{K}$, as observed. If only the troposphere had been measured, any pair with $0.90\beta_G+0.20\beta_S=0.95$ would fit and no attribution would be possible: the stratosphere breaks the tie. "Not detected" does not mean "zero". It means that these data cannot distinguish the solar contribution from none.

![(a) The worked example: best estimate and region of two standard errors (ellipse with chi-squared equal to 4) for the two scaling factors, with the line of combinations allowed by the tropospheric value alone. (b) Assessed contributions to the warming from 1850-1900 to 2010-2019, with ranges](../../../figures/climate-science/observed-and-projected-change/scaling-factors-and-contributions.svg)

## The assessed human contribution

Early reports were cautious. In 1990 the Intergovernmental Panel on Climate Change considered it virtually impossible to demonstrate cause and effect with high confidence from a single variable. In 2001 it reported that studies consistently found a human signal in the previous 35 to 50 years. The longer record and better models have since strengthened the result.

The current assessment, for the change from 1850-1900 to 2010-2019, is:

| Contribution | Assessed range |
|---|---|
| Observed warming | $0.9$ to $1.2\,^\circ\mathrm{C}$ |
| Human influence | $0.8$ to $1.3\,^\circ\mathrm{C}$, best estimate $1.07$ |
| Solar and volcanic forcing | $-0.1$ to $+0.1\,^\circ\mathrm{C}$ |
| Internal variability | $-0.2$ to $+0.2\,^\circ\mathrm{C}$ |

The best estimate of the human part is thus about equal to the whole observed warming. The human part is itself a balance: greenhouse gases alone would have warmed more, and [aerosols](../climate-system-and-forcing/aerosols-and-climate.md) have hidden some of it. The separation between these two is less certain than their sum, because their patterns are partly similar.

The assessment that human influence has warmed the atmosphere, ocean and land is stated as unequivocal. It does not rest on one regression. Human signals have been identified in ocean heat content, the height of the tropopause, atmospheric moisture and Arctic sea ice, among others.

## Single events

For a heatwave or a flood the question must be phrased with care. "Was it caused by climate change?" has no sharp answer, since similar events occurred before. One can ask how the *probability* changed. Let $p_1$ be the probability of exceeding a threshold in the present world and $p_0$ in a simulated world without human influence. The **probability ratio** is $p_1/p_0$, and the **fraction of attributable risk** is

$$
\text{FAR}=\frac{p_1-p_0}{p_1}=1-\frac{p_0}{p_1}.
$$

**Example.** Heat events expected once in ten years before global warming now occur about $2.8$ times as often. Taking that change as due to human influence, $p_0=0.10$, $p_1=0.28$ and $\text{FAR}=1-1/2.8=0.64$. Of a large number of such events, $64\,\%$ would not have occurred without the change. This is a statement about the class of events, not about one of them.

The method was first applied to the European heatwave of 2003, in a study published in 2004. One can also ask how much *hotter* the event was made. The two answers may sound contradictory: a small change in intensity can be a large change in probability. Confidence is greatest for heat, lower for heavy rain, and lower still for droughts and storms; see [extreme events](extreme-events-in-a-warming-climate.md).

## Limits and common mistakes

- **Dependence on models.** The patterns and usually the variability come from models. If a model fluctuates too little, detection becomes too easy. Comparing several models and doubling the assumed variability are standard tests.
- **"Correlation with carbon dioxide is the proof."** The argument rests on patterns and energy, not on two rising curves.
- **"Models are tuned to the warming, so the result is circular."** The amplitude is fitted to observations through $\beta$; only the pattern is taken from the model. Tuning remains a legitimate concern for studies that use amplitudes directly.
- **Reading $\beta_i$ as a percentage of the warming.** It scales the simulated response of one forcing. The contribution is $\beta_i\mathbf x_i$.
