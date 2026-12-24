---
id: particle-physics/standard-model/precision-tests
title: Precision tests of the Standard Model
summary: Comparison of measured electroweak observables with predictions, constraining parameters and new physics.
prerequisites: [quantum-field-theory/electroweak-theory/higgs-mechanism]
tags: [particle-physics, standard-model, electroweak-fit, z-boson, oblique-parameters]
aliases: [test di precisione del Modello Standard, fit elettrodebole globale]
references:
  - title: The Higgs boson through the lens of electroweak precision data
    author: Y. Fischer, J. Haller, A. Hoecker, R. Kogler, F. Labe, K. Mönig, D. Schwarz, J. Stelzer
    url: https://arxiv.org/abs/2607.09861
    license: CC-BY-4.0
    note: "Table 2, figures 1 to 3 and equations 8 to 13: all measured values, indirect determinations, pulls, chi-squared, the CDF W mass, and S and T."
  - title: Quantum Field Theory and the Electroweak Standard Model
    author: E. Boos
    url: https://arxiv.org/abs/1608.02382
    license: CC-BY-4.0
    note: "Section 14: origin of the large corrections, dependence of the W mass on the top and Higgs masses."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A theory with free parameters can be adjusted to fit a few measurements. It is tested when there are more measurements than parameters. In the electroweak part of the Standard Model about twenty quantities have been measured, several of them to better than one part in a thousand, and a handful of parameters must describe them all. The comparison is sharp enough to detect the effect of virtual particles. It pointed to the mass of the top quark and to that of the Higgs boson before either had been observed. Now that all masses are known, it is a search for particles that nobody has seen.

We use $\hbar=c=1$ and the notation of the [Higgs mechanism](../../quantum-field-theory/electroweak-theory/higgs-mechanism.md).

## The idea in words

The gauge sector has three parameters, $g$, $g'$ and $v$. Three very precise measurements fix them: the fine-structure constant $\alpha$, the Fermi constant $G_F$ and the mass of the $Z$. Everything else is then predicted: the mass of the $W$, the widths of the bosons, the asymmetries in $Z$ decays.

At lowest order the predictions fail, and this is what makes them interesting. Each observable is shifted by loops, in which particles of any mass appear for a short time. The shift depends on the masses of the top quark and the Higgs boson, and it would depend on unknown particles too. An accurate measurement at $91\unit{GeV}$ therefore carries information about much heavier objects.

## Precise statement

Let $O_i$ be a measured value with uncertainty $\sigma_i$, and $O_i(p)$ the prediction for parameters $p$: the masses $M_Z$, $m_t$, $m_h$, the strong coupling $\alpha_s$, and the change $\Delta\alpha$ of the electric coupling between low energy and $M_Z$. If the errors are independent, a **global fit** minimizes

$$
\chi^2(p)=\sum_i\frac{\left[O_i(p)-O_i\right]^2}{\sigma_i^2} .
$$

With correlated errors the sum contains the inverse of the covariance matrix. For a correct theory the minimum should be close to the number of degrees of freedom, that is measurements minus fitted parameters. The **pull** of one observable is the fit value minus the measurement, divided by $\sigma_i$. An **indirect determination** of a quantity is the result of a fit that leaves out its own measurement.

## Derivation 1: the W mass at lowest order

From $G_F/\sqrt2=g^2/(8M_W^2)$, $e=g\sin\theta_W$, $e^2=4\pi\alpha$ and $\sin^2\theta_W=1-M_W^2/M_Z^2$,

$$
M_W^2\left(1-\frac{M_W^2}{M_Z^2}\right)=\frac{\pi\alpha}{\sqrt2\,G_F}=(37.28\unit{GeV})^2 .
$$

With $M_Z=91.188\unit{GeV}$ the larger solution is $M_W=80.94\unit{GeV}$. The measured average is $80.3625\pm0.0077\unit{GeV}$. The lowest order is wrong by 75 standard deviations.

The two largest corrections are the growth of the electric coupling, from $1/137.0$ to about $1/128.9$ at $M_Z$, and the loops of top and bottom quarks, which change the ratio $M_W^2/(M_Z^2\cos^2\theta_W)$ from 1 to $1+\Delta\rho$ with

$$
\Delta\rho=\frac{3G_Fm_t^2}{8\sqrt2\,\pi^2}\approx0.009 .
$$

The page on *electroweak renormalization* derives them. The complete calculation gives $80.356\pm0.006\unit{GeV}$ when the $W$ mass itself is left out of the fit. The difference from the measurement is $0.7$ standard deviations.

## Derivation 2: asymmetries at the Z

The $Z$ couples to a left-chiral fermion with $g_L=T_3-Q\sin^2\theta$ and to a right-chiral one with $g_R=-Q\sin^2\theta$, where $T_3$ is the weak isospin and $Q$ the charge. The angle that includes the loop corrections to these couplings is called **effective**, $\theta_\text{eff}$. Define

$$
A_f=\frac{g_L^2-g_R^2}{g_L^2+g_R^2} .
$$

In $e^+e^-\to Z\to f\bar f$, angular momentum along the beam favours one direction. If $e^-$ and $f$ have the same chirality the rate is proportional to $(1+\cos\vartheta)^2$, with $\vartheta$ the angle between them; if they have opposite chirality, to $(1-\cos\vartheta)^2$. Let $a=g_L^2$, $b=g_R^2$ for the electron and $c$, $d$ for $f$. The integral of $(1+x)^2$ from 0 to 1 is $\frac73$, and that of $(1-x)^2$ is $\frac13$. The forward rate minus the backward rate, divided by the sum, is

$$
A_\text{FB}=\frac{(\frac73-\frac13)\,(ac+bd-ad-bc)}{(\frac73+\frac13)\,(ac+bd+ad+bc)}=\frac34\,A_eA_f .
$$

For charged leptons $g_L=-\frac12+\sin^2\theta$ and $g_R=\sin^2\theta$ are almost opposite, so $A_\ell$ is small and very sensitive to the angle: near the measured value, $\dd A_\ell/\dd\sin^2\theta_\text{eff}=-7.9$.

## Worked example: two measurements that disagree

**The prediction.** With $\sin^2\theta_\text{eff}=0.23149$, $A_\ell=0.1473$. For the $b$ quark, whose loop corrections differ slightly, the prediction is $A_b=0.935$, so $A^b_\text{FB}=\frac34\times0.1473\times0.935=0.1033$.

**Measurement 1.** The SLD experiment used polarized electrons and found $A_\ell=0.1513\pm0.0021$. Solving for the angle, $\sin^2\theta_\text{eff}=0.2310\pm0.0003$.

**Measurement 2.** The LEP experiments found $A^b_\text{FB}=0.0996\pm0.0016$. Dividing by $\frac34A_b$ gives $A_\ell=0.1420$ and $\sin^2\theta_\text{eff}=0.2322\pm0.0003$.

The two results differ by $0.0012$, about three standard deviations, and lie on opposite sides of the prediction. Their average agrees with it, and so do the measurements at hadron colliders, $0.23149\pm0.00021$. The origin of the difference is not known. It may be a fluctuation, an overlooked error, or something new in the $b$ quark couplings.

## The global fit

| quantity | measured | indirect determination |
|---|---|---|
| $M_W$ (GeV) | $80.3625\pm0.0077$ | $80.3558\pm0.0061$ |
| $\Gamma_Z$ (GeV) | $2.4955\pm0.0023$ | $2.4945\pm0.0006$ |
| $A_\ell$ (LEP and SLD) | $0.1499\pm0.0018$ | $0.1472\pm0.0004$ |
| $A^b_\text{FB}$ | $0.0996\pm0.0016$ | $0.1033\pm0.0003$ |
| $m_t$ (GeV) | $172.52\pm0.60$ | $173.6\pm1.5$ |
| $m_h$ (GeV) | $125.13\pm0.11$ | $112^{+19}_{-17}$ |

These values are from the fit of the Gfitter group published in July 2026. Its minimum is $\chi^2=13.8$ for 17 degrees of freedom. A correct theory would give a larger value in $68\%$ of cases.

![Left: pulls of the 22 observables of the 2026 global fit; most bars are shorter than one standard deviation, the longest are 2.3 for the b-quark asymmetry and minus 2.0 for the SLD lepton asymmetry. Right: predicted W mass against top mass for Higgs masses of 125 GeV, solid, and 500 GeV, dashed; the measured point lies within one standard deviation of the solid line](../../../figures/particle-physics/standard-model/electroweak-fit-pulls.svg)

**How the masses enter.** Raising $m_t$ by $1\unit{GeV}$ raises the predicted $M_W$ by $6\unit{MeV}$. Doubling $m_h$ from $125$ to $250\unit{GeV}$ lowers it by $44\unit{MeV}$. The dependence on $m_t$ is quadratic and that on $m_h$ logarithmic, so the indirect $m_t$ has an error of $1\%$ and the indirect $m_h$ one of about $16\%$.

**One measurement left out.** In 2022 the CDF experiment published a $W$ mass well above the others, $80.432\pm0.016\unit{GeV}$ in the form adjusted for the combination. It differs from the average of the other experiments by almost four standard deviations. The combined value above does not include it. Results from ATLAS, CMS and LHCb agree with the prediction.

## Limits on new particles

If unknown particles are heavy and act mainly through the self-energies of $W$, $Z$ and photon, their effect is described by three numbers called **oblique parameters**, $S$, $T$ and $U$, which are zero in the Standard Model. $T$ is the extra shift of the mass ratio, $\Delta\rho_\text{new}=\alpha T$, with $\alpha\approx1/129$ taken at $M_Z$. $S$ measures a change in how the neutral self-energies vary with momentum. $U$ is small in most models. With $U=0$ the fit gives

$$
S=0.01\pm0.07,\qquad T=0.02\pm0.05 .
$$

**What this excludes.** An error of $0.05$ on $T$ is $4\times10^{-4}$ on $\Delta\rho$, 24 times less than the effect of the top quark. Consider an additional doublet of colored fermions coupled like the top and bottom, with masses that differ by $\Delta m$, small compared with either mass. It contributes $\Delta\rho=(\Delta m)^2/(4\pi^2v^2)$. For $T<0.12$, two standard deviations above the central value, the difference must be below about $47\unit{GeV}$, whatever the mean mass. This estimate ignores the contribution of the same particles to $S$, which is correlated with $T$ in the fit.

## Checks

- **Counting pulls.** The squares of the 22 pulls in the figure add up to $14.4$, close to the quoted $\chi^2$. The small difference comes from rounding, correlations and theoretical uncertainties.
- **Outliers.** Among 22 independent pulls, the chance that at least one exceeds $2.3$ in size is $38\%$. The $b$ asymmetry alone is not evidence against the theory.
- **Limiting case.** For $\sin^2\theta=\frac14$ the lepton couplings have equal size, $A_\ell=0$, and all lepton asymmetries vanish.

## Common mistakes and limits

- **"A good fit proves the Standard Model."** It limits deviations of a certain size. Particles that are heavy enough, or weakly coupled, leave no visible trace.
- **Comparing different mixing angles.** The effective angle, $0.2315$, and $1-M_W^2/M_Z^2=0.2233$ differ by definition, not by experimental error.
- **Reading an indirect determination as a discovery.** It assumes that no unknown particle contributes.
- **Forgetting the theory error.** For $M_W$ the uncalculated higher orders, $4\unit{MeV}$, are as important as the uncertainties of the input parameters.
- **What is not tested here.** The fit says little about neutrino masses or dark matter, and it does not explain why the parameters have their values.

## Connections

The lowest-order relations come from the [Higgs mechanism](../../quantum-field-theory/electroweak-theory/higgs-mechanism.md), the corrections from *electroweak renormalization*. The couplings of the $Z$ are discussed under *W and Z bosons*. The statistical meaning of $\chi^2$ is on the page on the [chi-squared distribution](../../probability-and-statistics/statistics/chi-squared-and-student-t-distributions.md). The *hierarchy problem* leads one to expect new particles, and the results of this page restrict them.
