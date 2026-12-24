---
id: cosmology/inflation/primordial-perturbations-from-inflation
title: Primordial perturbations from inflation
summary: Quantum fluctuations stretched to cosmic scales that seed density perturbations and primordial gravitational waves.
prerequisites: [cosmology/inflation/slow-roll-inflation]
tags: [cosmology, inflation, quantum-fluctuations, spectral-index, tensor-to-scalar-ratio, primordial-gravitational-waves]
aliases: [perturbazioni primordiali, fluttuazioni primordiali]
references:
  - title: "The Atacama Cosmology Telescope: DR6 Power Spectra, Likelihoods and LCDM Parameters"
    author: Louis et al.
    url: https://arxiv.org/abs/2503.14452
    license: CC-BY-4.0
    note: "Abstract: spectral index 0.974 +/- 0.003 from ACT, Planck, CMB lensing and DESI DR1 distances."
  - title: "Lambda-CDM model"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lambda-CDM_model
    license: CC-BY-SA-4.0
    note: "Planck 2018 spectral index, 0.965 +/- 0.004."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A perfectly uniform inflaton would leave a perfectly uniform universe, with no galaxies in it. Quantum mechanics does not allow this. A field cannot be exactly uniform any more than a pendulum can hang exactly still: each of its modes has a zero-point motion. Normally these fluctuations are tiny, short-lived and confined to small scales. During inflation they are stretched. A ripple that begins much shorter than the Hubble radius $c/H$, roughly the distance over which anything can act coherently while the universe expands appreciably, grows in wavelength until it exceeds it. (During inflation this radius may have been as small as $10^{-30}\unit m$.) From then on it cannot oscillate and is left as a frozen pattern.

Where the pattern sets the field back along its slope, inflation ends a little later. Where it pushes the field ahead, inflation ends a little earlier. After inflation these delays have become differences in density, the seeds of all later structure. The same stretching acts on the gravitational field and leaves a background of gravitational waves. This page derives the size of both effects for a single slowly rolling field.

## Setting and assumptions

Natural units are used, $\hbar = c = 1$, with the reduced Planck mass $M = 2.435\times10^{18}\unit{GeV}$, as in [slow-roll inflation](slow-roll-inflation.md). We take over from that page

$$
\epsilon = \frac{\dot\phi^2}{2M^2H^2},\qquad \epsilon \approx \epsilon_V = \frac{M^2}{2}\left(\frac{V'}{V}\right)^2,\qquad \eta_V = M^2\,\frac{V''}{V} .
$$

The assumptions are one inflaton with an ordinary kinetic term, slow roll ($\epsilon_V, |\eta_V| \ll 1$), fluctuations small enough to be treated linearly, and modes that begin in their state of lowest energy.

Write the field as $\phi(t) + \delta\phi(\vec x, t)$ and expand $\delta\phi$ in waves $e^{i\vec k\cdot\vec x}$, with $\vec x$ comoving. The physical wavelength of a mode is $2\pi a/k$. It leaves the Hubble radius (briefly, the *horizon*) when $k = aH$. The size of the fluctuations is described by $\mathcal P(k)$, the contribution to the mean square from each unit interval of $\ln k$:

$$
\langle\delta\phi^2\rangle = \int\mathcal P_{\delta\phi}(k)\,\frac{\dd k}{k},\qquad \mathcal P_{\delta\phi}(k) = \frac{k^3}{2\pi^2}\,|\delta\phi_k|^2 .
$$

The second formula counts modes. In a unit volume there are $4\pi k^2\,\dd k/(2\pi)^3$ of them with wavenumber between $k$ and $k + \dd k$.

## A quantum oscillator in an expanding space

At leading order in slow roll the fluctuation behaves as a massless field in a space with constant $H$. Adding the gradient term to the field equation of the previous page,

$$
\ddot{\delta\phi}_k + 3H\dot{\delta\phi}_k + \frac{k^2}{a^2}\,\delta\phi_k = 0 .
$$

Use the *conformal time* $\tau$, with $\dd\tau = \dd t/a$. For $a = e^{Ht}$ it is $\tau = -1/(aH)$, which runs from $-\infty$ up to $0$. Set $u = a\,\delta\phi_k$. The friction term disappears, and

$$
u'' + \left(k^2 - \frac{a''}{a}\right)u = 0,\qquad \frac{a''}{a} = \frac{2}{\tau^2},
$$

where primes are derivatives in $\tau$, and the second relation follows from $a = -1/(H\tau)$. This is a harmonic oscillator whose frequency depends on time.

**Early times**, $k|\tau| \gg 1$. The wavelength is much shorter than $1/H$, expansion is irrelevant, and the frequency is $k$. The zero-point motion of an oscillator of unit mass and frequency $k$ has $|u|^2 = 1/2k$, so $u \to e^{-ik\tau}/\sqrt{2k}$.

**The full solution** with this starting point is

$$
u = \frac{e^{-ik\tau}}{\sqrt{2k}}\left(1 - \frac{i}{k\tau}\right).
$$

To check it, write $u = (f - if/k\tau)/\sqrt{2k}$ with $f = e^{-ik\tau}$. Differentiating twice gives $u'' = \left(-k^2f + ikf/\tau + 2f/\tau^2 - 2if/k\tau^3\right)/\sqrt{2k}$, and $(2/\tau^2 - k^2)u$ is the same expression.

Then $|\delta\phi_k|^2 = |u|^2/a^2 = H^2\tau^2\left(1 + 1/k^2\tau^2\right)/2k$, and

$$
\boxed{\;\mathcal P_{\delta\phi} = \left(\frac{H}{2\pi}\right)^2\left(1 + k^2\tau^2\right)\;}
$$

Since $k|\tau| = k/(aH)$, the second term is $\left(k/aH\right)^2$. Inside the horizon it dominates and the fluctuation falls as $1/a$, like any wave that loses energy to expansion. Outside it vanishes, and a constant remains: $\delta\phi \approx H/2\pi$, whatever $k$ is. The left panel shows three modes. They leave the horizon at different times and freeze at the same height.

![(a) Mean square fluctuation of a massless field per logarithmic interval of wavenumber, for wavenumbers k, 7.4 k and 55 k, in a space expanding at constant H. Dots mark horizon exit. Each falls while inside the horizon and then freezes at the same value. (b) Spectral index and tensor-to-scalar ratio predicted for three potentials, 50 (open) and 60 (filled) e-folds before the end of inflation. The shaded area is within two standard errors of the Planck spectral index, 0.957 to 0.973, and below the limit 0.036 on the ratio. Of the three, only the plateau model enters it.](../../../figures/cosmology/inflation/quantum-fluctuations-freeze-and-ns-r-plane.svg)

## From field to curvature

A field that is larger by $\delta\phi$ reaches the end of inflation at a slightly different time, shifted by $\delta t = \delta\phi/\dot\phi$ in magnitude. That region therefore expands by $H\,\delta t$ more or fewer e-folds. The local difference in e-folds is the **curvature perturbation**, written $\zeta$ (or $\mathcal R$; signs vary between authors):

$$
|\zeta| = \frac{H}{|\dot\phi|}\,|\delta\phi| .
$$

The gravitational treatment confirms this at leading order. It also shows why the result is useful. For a single field, $\zeta$ stays constant while the wavelength is larger than the horizon, even through reheating, about which we know almost nothing. Its spectrum is

$$
\mathcal P_\zeta = \left(\frac{H}{\dot\phi}\right)^2\left(\frac{H}{2\pi}\right)^2 = \frac{H^2}{8\pi^2M^2\epsilon} \approx \frac{V}{24\pi^2M^4\epsilon_V},
$$

evaluated when $k = aH$. The second form uses $\dot\phi^2 = 2M^2H^2\epsilon$, the third $H^2 \approx V/3M^2$. The small $\epsilon$ in the denominator says that the slower the field, the longer the delay caused by a given $\delta\phi$.

**The tilt.** $H$ and $\epsilon$ change slowly during inflation, so later modes freeze at slightly different heights. Observers fit

$$
\mathcal P_\zeta(k) = A_s\left(\frac{k}{k_0}\right)^{n_s - 1},\qquad k_0 = 0.05\unit{Mpc^{-1}} .
$$

At exit $k = aH$ and $H$ is almost constant, so $\dd\ln k \approx H\,\dd t$. In this variable $\dd\ln H^2/\dd\ln k = 2\dot H/H^2 = -2\epsilon$. The field moves by $\dd\phi/\dd\ln k = \dot\phi/H \approx -M^2V'/V$, hence

$$
\frac{\dd\ln\epsilon_V}{\dd\ln k} = 2\left(\frac{V''}{V'} - \frac{V'}{V}\right)\left(-M^2\frac{V'}{V}\right) = -2\eta_V + 4\epsilon_V .
$$

Subtracting the second from the first,

$$
n_s - 1 = -6\epsilon_V + 2\eta_V .
$$

A nearly **scale-invariant** spectrum, $n_s$ close to 1 but not equal to it, is a general expectation of slow roll. Exactly 1 would require a cancellation.

## Gravitational waves

A gravitational wave is a ripple in the metric, with two independent polarisations. In the FLRW background the amplitude of each obeys the same equation as a massless field. With the usual normalisation of the metric perturbation $h_{ij}$, one polarisation that contributes $h^2$ to the sum $h_{ij}h_{ij}$ corresponds to a field $Mh/2$. The variance of $h$ is then $4/M^2$ times that of the field, and the two polarisations together give $2\times(4/M^2)\times(H/2\pi)^2$:

$$
\mathcal P_t = \frac{2H^2}{\pi^2M^2} .
$$

There is no $\epsilon$ here, because gravitational waves need no conversion through $\dot\phi$. The **tensor-to-scalar ratio** is

$$
r = \frac{\mathcal P_t}{\mathcal P_\zeta} = 16\,\epsilon .
$$

The tensor tilt is $n_t = \dd\ln H^2/\dd\ln k = -2\epsilon$, so $r = -8n_t$. This *consistency relation* contains no property of the potential. Testing it would test the whole mechanism, but first the waves must be found.

## Worked examples

**How large is the seed?** For $V = \frac12m^2\phi^2$ and 60 e-folds before the end, the previous page found $H = 9.0\times10^{13}\unit{GeV}$ and $m = 1.42\times10^{13}\unit{GeV}$. The field fluctuates by $H/2\pi = 1.4\times10^{13}\unit{GeV}$. In one e-fold it rolls by $|\dot\phi|/H = 0.129\,M = 3.1\times10^{17}\unit{GeV}$. The ratio is $\zeta = 4.6\times10^{-5}$, and its square is the observed $A_s = 2.1\times10^{-9}$. The agreement is no success of the model, since $m$ was chosen to produce it. Inflation does not predict the amplitude.

**The energy scale of inflation.** Combining $r = \mathcal P_t/A_s$ with $\mathcal P_t = 2H^2/\pi^2M^2$,

$$
H = \pi M\sqrt{\frac{rA_s}{2}},\qquad V^{1/4} = \left(\frac{3\pi^2}{2}\,rA_s\right)^{1/4}M .
$$

A limit $r < 0.036$ means $H < 4.7\times10^{13}\unit{GeV}$ and $V^{1/4} < 1.4\times10^{16}\unit{GeV}$. The fourth root makes the energy insensitive to $r$: for $r = 0.003$ it is still $7.6\times10^{15}\unit{GeV}$.

**What the tilt does.** With $n_s = 0.965$, $\mathcal P_\zeta$ is smaller by the factor $10^{-0.035} = 0.92$ for each tenfold increase in $k$. Between the largest observable scale and scales ten thousand times smaller it falls to $0.72$.

## Comparison with observation

Four predictions can be compared with data, mostly those of the cosmic microwave background.

- **Nearly scale-invariant.** The Planck analysis published in 2018 gives $n_s = 0.965 \pm 0.004$ within the standard cosmological model: close to 1, and different from it. In 2025 an analysis that added the Atacama Cosmology Telescope, lensing of the background radiation and the galaxy distances of the DESI survey gave a higher value, $0.974 \pm 0.003$. A shift of this size matters when plateau models are compared, so their ranking is not settled.
- **Adiabatic.** One field produces one kind of perturbation, in which all components vary together. No other kind has been detected so far.
- **Nearly Gaussian.** Independent oscillators in their ground states have Gaussian amplitudes. No primordial deviation has been found.
- **Gravitational waves.** They would leave a swirling pattern in the polarisation of the background radiation. None has been identified as of 2026. The BICEP/Keck result of 2021, which includes data taken up to 2018, is $r < 0.036$ at $95\%$ confidence, and the collaboration was still preparing its next result, with data up to 2024, in August 2026. This limit excludes the quadratic and linear potentials in the right panel, and leaves the plateau.

These successes support inflation without proving it. Other mechanisms can give similar scalar perturbations, and many potentials fit.

## Checks

- **Dimensions.** $H/2\pi$ is an energy, like $\phi$. $H^2/(8\pi^2M^2\epsilon)$ is a pure number.
- **No expansion.** For $H \to 0$ at fixed $k/a$, $\mathcal P_{\delta\phi} \to (k/2\pi a)^2$, the zero-point fluctuation of a massless field in flat space.
- **Exact exponential expansion.** For $\epsilon \to 0$ the tensor spectrum stays finite but $\mathcal P_\zeta$ diverges. With no rolling field there is no clock to end inflation, and $\zeta$ loses its meaning.

## Common mistakes

- **Confusing $\mathcal P(k)$ with $|\delta\phi_k|^2$.** Scale invariance means that $\mathcal P$ is constant, so $|\delta\phi_k|^2 \propto k^{-3}$.
- **Thinking that inflation amplifies $\delta\phi$.** Its amplitude falls until exit and then stays constant. What grows is its size compared with the rapidly falling value it would have without freezing.
- **Saying that $r$ measures the scalar amplitude.** With $A_s$ known, $r$ measures $H$.
- **Taking "horizon" literally.** Here it means the Hubble radius, not the limit of past causal contact.
- **Expecting a prediction of where galaxies are.** Only the statistics are predicted.

## Connections

The page completes the programme of [slow-roll inflation](slow-roll-inflation.md) by deriving $n_s$ and $r$. Each mode is treated like the oscillators of a [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md). When the frozen modes re-enter the horizon, long after inflation, they start the growth described in *cosmological perturbations*. $\mathcal P_\zeta$ is the initial condition of the *matter power spectrum* and of the *CMB anisotropies*.
