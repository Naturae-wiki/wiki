---
id: cosmology/large-scale-structure/matter-power-spectrum
title: Matter power spectrum
summary: The statistical description of density fluctuations in Fourier space, shaped by primordial spectrum and transfer function.
prerequisites: [cosmology/large-scale-structure/cosmological-perturbations]
tags: [cosmology, large-scale-structure, power-spectrum, transfer-function, correlation-function, baryon-acoustic-oscillations]
aliases: [spettro di potenza della materia, spettro di potenza]
references:
  - title: "Lambda-CDM model"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lambda-CDM_model
    license: CC-BY-SA-4.0
    note: "Planck 2018 value of sigma_8, 0.811 +/- 0.006, and of the spectral index."
  - title: "Matter power spectrum"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Matter_power_spectrum
    license: CC-BY-SA-4.0
    note: "Definition as transform of the correlation function; peak set by the horizon at matter-radiation equality; nonlinear small scales."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

No theory can say that there should be a cluster of galaxies here and a void there. The initial irregularities were random, and a theory of random things predicts statistics. The question to ask of a map of the universe is therefore how strong the fluctuations are, on average, on each length scale. The **matter power spectrum** $P(k)$ answers it. It does for the cosmic density what the spectrum of a sound does for a noise: it tells how much of each wavelength is present and ignores where the crests happen to lie.

One curve then carries a history. Its overall height records how much the fluctuations have grown. Its slope at long wavelengths is inherited from the first instants. Its bend marks the moment when matter overtook radiation. Small wiggles on it are the traces of sound waves.

## Definition

Let $\delta(\vec x)$ be the density contrast at a given time, with $\vec x$ comoving, as in [cosmological perturbations](cosmological-perturbations.md). Write it as a [Fourier](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) integral,

$$
\delta(\vec x) = \int\frac{\dd^3k}{(2\pi)^3}\,\delta_{\vec k}\,e^{i\vec k\cdot\vec x} .
$$

Averages $\langle\dots\rangle$ are over the possible outcomes of the random process that produced the fluctuations. We assume that this process prefers no place and no direction. The **correlation function**

$$
\xi(r) = \langle\delta(\vec x)\,\delta(\vec x + \vec r)\rangle
$$

then depends only on the distance $r = |\vec r|$. It measures the excess probability of finding matter at distance $r$ from matter. The power spectrum is its Fourier transform:

$$
P(k) = \int\xi(r)\,e^{-i\vec k\cdot\vec r}\,\dd^3r,\qquad
\langle\delta_{\vec k}\,\delta^*_{\vec k'}\rangle = (2\pi)^3\,\delta_\text{D}(\vec k - \vec k')\,P(k) .
$$

The second relation follows from the first. Insert the inverse transform $\delta_{\vec k} = \int\delta(\vec x)e^{-i\vec k\cdot\vec x}\dd^3x$ twice and set $\vec x = \vec x' + \vec r$. The average is $\xi(r)$, and the remaining integral over $\vec x'$ of $e^{-i(\vec k - \vec k')\cdot\vec x'}$ is $(2\pi)^3$ times the Dirac delta $\delta_\text{D}$. Different waves are uncorrelated, and $P(k)$ is the mean square strength of each. As $\delta$ is a pure number, $P$ is a volume, in $\mathrm{Mpc^3}$.

**The dimensionless spectrum.** Inverting the transform at $r = 0$ and using $\dd^3k = 4\pi k^2\,\dd k$ gives the variance

$$
\langle\delta^2\rangle = \xi(0) = \int\frac{\dd^3k}{(2\pi)^3}P(k) = \int\Delta^2(k)\,\frac{\dd k}{k},\qquad
\Delta^2(k) = \frac{k^3P(k)}{2\pi^2} .
$$

$\Delta^2(k)$ is the contribution of each unit interval of $\ln k$. It is easier to read than $P$: where $\Delta^2 \ll 1$, fluctuations are small and linear theory holds.

If the initial fluctuations are Gaussian, as simple inflation predicts, $P(k)$ contains all the information about the linear density field. Gravity later adds correlations that it does not describe.

## The shape: a race against radiation

Inflation, or whatever set the initial conditions, gives perturbations of the curvature $\zeta$ whose dimensionless spectrum hardly depends on scale: $\mathcal P_\zeta = A_s(k/k_0)^{n_s - 1}$ with $n_s \approx 0.965$ and $k_0 = 0.05\unit{Mpc^{-1}}$. The matter spectrum is far from flat, because waves of different length begin to grow at different times.

A wave can respond to gravity only after it has *entered the horizon*, that is, once the Hubble radius $c/H$ exceeds its physical size, $aH/c = k$. At that moment its contrast is of order $\zeta$, whatever $k$ is (the factor of order one depends on which component dominates). The growth afterwards decides the rest.

**Long waves enter in the matter era.** There $H \propto a^{-3/2}$, so $aH \propto a^{-1/2}$ and entry occurs at $a_\text{enter} \propto k^{-2}$. From then on $\delta \propto a$. The contrast now is $\delta_{\vec k} \propto \zeta_{\vec k}/a_\text{enter} \propto k^2\zeta_{\vec k}$, and

$$
\Delta^2 \propto k^4\,k^{n_s - 1}\quad\Longrightarrow\quad P(k) \propto k^{n_s} .
$$

**Short waves enter in the radiation era.** They find that growth is stalled. Radiation makes the expansion too fast for matter to gather, and $\delta$ increases only logarithmically until matter and radiation have equal densities. All short waves then start growing together, whatever their entry time. Apart from the logarithm there is no factor $k^2$:

$$
\Delta^2 \propto k^{n_s - 1}\ln^2k\quad\Longrightarrow\quad P(k) \propto k^{n_s - 4}\ln^2k .
$$

**The turnover** lies at the wavenumber that entered at equality, $a_\text{eq} = \Omega_r/\Omega_m$. The two densities are then equal, so $H_\text{eq}^2 = 2H_0^2\Omega_ma_\text{eq}^{-3}$, and

$$
k_\text{eq} = \frac{a_\text{eq}H_\text{eq}}{c} = \frac{H_0}{c}\sqrt{\frac{2\Omega_m}{a_\text{eq}}} .
$$

## The transfer function

These two regimes are joined by the **transfer function** $T(k)$, normalised to 1 for $k \to 0$, which collects everything that depends on scale. To fix the amplitude we need one result from general relativity. In the matter era the gravitational potential of a long wave has magnitude $\phi = \frac35c^2\zeta$. Poisson's equation $k^2\phi = 4\pi G\bar\rho a^2\delta$, with $4\pi G\bar\rho = \frac32\Omega_mH_0^2a^{-3}$, gives $\delta = \frac25(ck/H_0)^2(a/\Omega_m)\,\zeta$. Replacing $a$ by the linear growth factor $D(a)$, which equals $a$ early in the matter era and slows down when dark energy matters, and including $T$,

$$
\boxed{\;\Delta^2(k) = \frac{4}{25}\left(\frac{ck}{H_0}\right)^4\frac{D^2(a)}{\Omega_m^2}\,T^2(k)\,A_s\left(\frac{k}{k_0}\right)^{n_s - 1}\;}
$$

This holds for linear fluctuations of cold matter well inside the horizon today, in a flat universe with a cosmological constant. $T(k)$ comes from solving the equations for photons, neutrinos, baryons and dark matter. Programs do it numerically, and Eisenstein and Hu published accurate fitting formulas in 1998, used for the figure.

![(a) Linear matter power spectrum today (solid), and the shape it would have if every wave had grown as the longest ones do (dashed). The two separate near the wavenumber that entered the horizon when matter and radiation had equal densities (dotted line). Small wiggles are visible to its right. (b) Correlation function multiplied by the squared separation. The wiggles add up to a single bump near 146 megaparsecs, close to the distance travelled by sound in the early plasma.](../../../figures/cosmology/large-scale-structure/power-spectrum-and-correlation-function.svg)

**The wiggles.** Before the light was released, baryons were bound to photons and carried sound waves. Dark matter was not. When the light decoupled, the waves stopped, leaving a slight excess of baryons at the distance that sound had covered. In $\xi(r)$ this is a bump, and in $P(k)$ a series of small oscillations, the **baryon acoustic oscillations**. The bump is weak because baryons are only about a sixth of the matter. The length is known from physics before decoupling, so it serves as a standard ruler.

## Worked examples

The values are $H_0 = 70\unit{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_m = 0.31$, $\Omega_r = 8.5\times10^{-5}$, $A_s = 2.1\times10^{-9}$. The growth factor today is $D = 0.785$.

**Where is the turnover?** $a_\text{eq} = 2.7\times10^{-4}$ and $c/H_0 = 4283\unit{Mpc}$, so $k_\text{eq} = \sqrt{0.62/2.75\times10^{-4}}/4283\unit{Mpc} = 0.0111\unit{Mpc^{-1}}$. The wavelength is $2\pi/k_\text{eq} = 570\unit{Mpc}$. The maximum of the computed spectrum is at $0.012\unit{Mpc^{-1}}$.

**How strong are the fluctuations?** At $k = 0.01\unit{Mpc^{-1}}$ (wavelength $630\unit{Mpc}$) the formula with $T = 0.70$ gives $\Delta^2 = 0.0037$, a typical contrast of $6\%$. At $k = 0.1\unit{Mpc^{-1}}$ ($63\unit{Mpc}$), $T = 0.092$ and $\Delta^2 = 0.60$. Without the stalled growth it would be about $120$ times larger. The linear $\Delta^2$ reaches 1 at $k \approx 0.15\unit{Mpc^{-1}}$, about $40\unit{Mpc}$. The universe is smooth on much larger scales and clumpy on smaller ones.

**Fluctuations in spheres.** Average the density in a ball of radius $R$. The average is a convolution, so each wave is multiplied by the transform of the ball, $W(x) = 3(\sin x - x\cos x)/x^3$ with $x = kR$, and

$$
\sigma_R^2 = \int\Delta^2(k)\,W^2(kR)\,\frac{\dd k}{k} .
$$

By convention the amplitude is quoted at $R = 8\,h^{-1}\unit{Mpc}$, where $h = 0.70$ is $H_0$ in units of $100\unit{km\,s^{-1}\,Mpc^{-1}}$. This is $11.4\unit{Mpc}$, a ball that contains $2.6\times10^{14}$ solar masses on average, enough for a cluster of galaxies. The integral gives $\sigma_8 \approx 0.87$. The Planck analysis found $0.811 \pm 0.006$. The difference comes from our rounded parameters. $\Omega_mh^2 = 0.152$ instead of $0.143$ makes equality earlier and growth longer, and $h = 0.70$ instead of $0.674$ makes the ball smaller. For $R = 100\unit{Mpc}$, $\sigma_R$ is only $0.11$.

## Measuring it

Matter is mostly dark, so $P(k)$ is reached through tracers.

- **Galaxy surveys** give the clustering of galaxies. Galaxies form preferentially in dense regions, and on large scales $\delta_\text{gal} \approx b\,\delta$ with a **bias** $b$ that must be determined, so $P_\text{gal} \approx b^2P$. Finite numbers of galaxies add a constant noise, $1/n$ for a mean density $n$.
- **Gravitational lensing** responds to all matter, without bias, but sees it projected along the line of sight.
- **The Lyman-alpha forest**, absorption by hydrogen in front of quasars, reaches scales of a few megaparsecs and below at high redshift.
- **The microwave background** fixes the spectrum at the time of decoupling on the longest scales.

Only one universe can be observed. A survey of volume $\mathcal V$ contains about $4\pi k^2\Delta k\,\mathcal V/(2\pi)^3$ waves in an interval $\Delta k$. The random error decreases as the square root of that number, and the longest waves are always poorly known.

## Checks and limits

- **Dimensions.** $ck/H_0$ is a pure number, so $\Delta^2$ is one too, and $P = 2\pi^2\Delta^2/k^3$ is a volume.
- **Uncorrelated points.** If $\xi$ is non-zero only at $r = 0$, $P$ is a constant: white noise.
- **Large scales.** $P \propto k^{n_s} \to 0$ as $k \to 0$. The universe approaches homogeneity faster than a random scatter of particles would.
- **Hot dark matter.** Fast particles stream out of small clumps, and $P$ falls sharply at large $k$. That no such fall is observed limits the mass of neutrinos and excludes them as the main component.
- **Nonlinear scales.** For $\Delta^2 \gtrsim 1$ waves no longer evolve independently. Collapsed objects raise $P$ above the linear curve at large $k$, and the acoustic bump is broadened. Simulations are needed there.

## Common mistakes

- **Reading the peak of $P(k)$ as the scale of strongest clumping.** $\Delta^2$ keeps increasing beyond it.
- **Mixing units.** Many papers give $k$ in $h\,\mathrm{Mpc^{-1}}$ and $P$ in $h^{-3}\,\mathrm{Mpc^3}$.
- **Looking for a wave of $146\unit{Mpc}$ in $P(k)$.** The ruler $r_s$ produces oscillations of period about $2\pi/r_s$ in $k$, not a peak at one $k$.
- **Forgetting that short waves did not start weaker.** The suppression is lost growth, not a lack of initial power.

## Connections

The growth factor $D$ and the stalled growth in the radiation era are derived in [cosmological perturbations](cosmological-perturbations.md). The primordial spectrum is the subject of *primordial perturbations from inflation*. *CMB anisotropies* shows the same sound waves in the light itself. *Gravitational lensing* measures projected matter fluctuations.
