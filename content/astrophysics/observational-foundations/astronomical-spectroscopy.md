---
id: astrophysics/observational-foundations/astronomical-spectroscopy
title: Astronomical spectroscopy
summary: Dispersing light into spectra to infer composition, temperature, density and radial velocity of celestial sources.
prerequisites: [astrophysics/observational-foundations/magnitudes]
tags: [astrophysics, spectroscopy, spectral-lines, doppler-shift, radial-velocity, chemical-composition]
aliases: [spettroscopia astronomica, spettroscopia stellare]
references:
  - title: Astronomical spectroscopy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Astronomical_spectroscopy
    license: CC-BY-SA-4.0
    note: Checked Fraunhofer's 574 lines, Kirchhoff and Bunsen's rules, helium and nebulium history, H-alpha and Na D1 wavelengths, the redshift definition and Slipher's galaxies.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A magnitude says how much light arrives from a star. A spectrum says how that light is shared among wavelengths, and there the star has left its signature. Atoms of each element absorb and emit at their own fixed set of wavelengths, so a pattern of dark or bright lines names the element, wherever in the universe it is. The strengths of the lines tell how hot and how dense the gas is, and a small displacement of the whole pattern tells how fast the source moves along the line of sight. Nearly everything known about the composition and the motion of celestial bodies comes from this one measurement.

## Splitting the light

A **spectrograph** passes the light of the source through a narrow slit and then through a prism or, more often, a grating. A grating with line spacing $D$ sends wavelength $\lambda$ to the angles $\theta$ for which

$$
D\sin\theta = m\lambda ,\qquad m = 1, 2, \dots
$$

(for light falling perpendicularly on it), so each wavelength lands at a different place on the detector. The result is the **flux per unit wavelength** $F_\lambda$, in $\mathrm{W\,m^{-2}\,nm^{-1}}$.

If $\Delta\lambda$ is the smallest wavelength difference that can be separated, the **resolving power** is $R = \lambda/\Delta\lambda$, a pure number. $R\approx1000$ is enough to classify a star or measure the redshift of a galaxy. $R\approx50\,000$ separates details of $0.013\unit{nm}$ at $656\unit{nm}$ and shows the shapes of the lines. High resolution has a price: the light is divided among more detector elements, so it needs bright objects or large telescopes. A [colour index](magnitudes.md) is the opposite extreme, a spectrum with only two points.

## Three kinds of spectrum

Early in the nineteenth century Joseph von Fraunhofer catalogued 574 dark lines in the spectrum of the Sun. Around 1860 Gustav Kirchhoff and Robert Bunsen explained them with laboratory flames. Their rules are:

- a hot, dense, opaque body emits a **continuous spectrum**;
- a hot, thin gas emits **bright lines** at the wavelengths of its atoms;
- a cooler gas in front of a hotter continuous source gives **dark lines** at those same wavelengths.

![Left: a hot opaque source and a cooler cloud, seen along three directions. Right: spectra computed for the three directions, with exaggerated line widths. Direction A gives a continuum, B gives dark lines and C bright lines at the same wavelengths. The bottom curve is spectrum B from a source with redshift 0.05: each line moves by 5 percent of its own wavelength, so the red lines move farther than the blue ones](../../../figures/astrophysics/observational-foundations/continuum-absorption-emission.svg)

All three follow from one formula. Let the cloud have **optical depth** $\tau_\lambda$, so that the fraction of light crossing it unabsorbed is $e^{-\tau_\lambda}$, and suppose the gas is in thermal equilibrium at temperature $T_\text{g}$, so that it emits as much as it absorbs of Planck's function $B_\lambda(T_\text{g})$. With a background source of intensity $B_\lambda(T_\text{s})$ behind it, [radiative transfer](../radiative-processes/radiative-transfer.md) gives

$$
I_\lambda = B_\lambda(T_\text{s})\,e^{-\tau_\lambda} + B_\lambda(T_\text{g})\left(1-e^{-\tau_\lambda}\right)
= B_\lambda(T_\text{s}) - \left[B_\lambda(T_\text{s})-B_\lambda(T_\text{g})\right]\left(1-e^{-\tau_\lambda}\right).
$$

Between lines $\tau_\lambda = 0$ and the background is seen unchanged. In a line $\tau_\lambda>0$, and the intensity drops if $T_\text{g}<T_\text{s}$: a dark line. With no background the first term disappears and only $B_\lambda(T_\text{g})(1-e^{-\tau_\lambda})$ is left, which is large only in the lines: a bright-line spectrum. Notice that the "dark" lines are not black. A star does the same thing by itself, because its outer layers are cooler than the deeper ones, as *stellar atmospheres* explains.

## Radial velocity from the Doppler shift

Let a source emit light of wavelength $\lambda_0$ and period $T_0 = \lambda_0/c$ while moving away from us with **radial velocity** $v_r$ much smaller than $c$. During one period the first crest travels a distance $cT_0$ and the source moves back by $v_rT_0$, so the next crest starts that much farther away. The distance between crests is

$$
\lambda = cT_0+v_rT_0 = \lambda_0\left(1+\frac{v_r}{c}\right)
\quad\Longrightarrow\quad
z \equiv \frac{\lambda-\lambda_0}{\lambda_0} = \frac{v_r}{c}.
$$

Positive $z$ is a **redshift** (recession), negative $z$ a **blueshift**. For fast sources the emitting clock also runs slow, and for motion exactly along the line of sight $1+z = \sqrt{(1+\beta)/(1-\beta)}$ with $\beta = v_r/c$; expanding for small $\beta$ gives $z\approx\beta$ again. Only the component along the line of sight appears at first order.

**Example 1, a star.** The sodium line D1 has $\lambda_0 = 589.592\unit{nm}$ and is observed at $589.710\unit{nm}$. Then $z = 0.118/589.592 = 2.00\times10^{-4}$ and $v_r = 2.00\times10^{-4}\times2.998\times10^5\unit{km/s} = 60\unit{km/s}$, receding.

**Example 2, a galaxy.** H$\alpha$, at $656.28\unit{nm}$ in the laboratory, appears at $689.1\unit{nm}$: $z = 0.050$ and $cz = 15\,000\unit{km/s}$. Shifts like this one reflect the expansion of space, so $cz$ here is a convenient number and not the speed of an object through space. Vesto Slipher found the first such shifts in the 1910s: most of the galaxies he observed were redshifted, while Andromeda is approaching us.

One line is never enough: a single line at $689.1\unit{nm}$ could be anything. The identification comes from several lines sharing the same ratio $\lambda/\lambda_0$.

## Width of a line

Atoms in a gas move, and each absorbs at its own Doppler-shifted wavelength. For atoms of mass $m_\text{a}$ at temperature $T$, the velocity along one direction has the distribution $e^{-m_\text{a}v^2/2k_BT}$, with $k_B$ Boltzmann's constant. It falls to one half at $v = \sqrt{2\ln2\,k_BT/m_\text{a}}$, so the full width at half maximum of the line is

$$
\frac{\Delta\lambda}{\lambda_0} = \frac{2}{c}\sqrt{\frac{2\ln2\,k_BT}{m_\text{a}}} .
$$

At $T = 5772\unit K$ this is $16\unit{km/s}$ for hydrogen and $2.2\unit{km/s}$ for iron. Real lines are wider: turbulence adds in, the rotation of the star smears them, and in dense gas collisions between atoms broaden them further. This last effect lets astronomers tell a compact dwarf from a giant of the same temperature.

## Composition, temperature and density

**How many atoms.** The strength of a line is measured by its **equivalent width** $W = \int(1-F_\lambda/F_\text{c})\,\dd\lambda$, where $F_\text{c}$ is the neighbouring continuum: the width of a completely black strip that removes the same light. For a weak line in a cold cloud, $1-e^{-\tau_\lambda}\approx\tau_\lambda = N\sigma_\lambda$, where $N$ is the **column density**, the number of absorbing atoms per unit area along the line of sight, and $\sigma_\lambda$ the cross-section. Its integral over frequency $\nu$ is a constant of nature times the *oscillator strength* $f$, a pure number tabulated for each transition: $\int\sigma\,\dd\nu = e^2f/(4\varepsilon_0m_ec)$. With $\dd\lambda = (\lambda^2/c)\,\dd\nu$ in magnitude,

$$
W = \frac{e^2}{4\varepsilon_0m_ec^2}\,N f\lambda^2 = \left(8.85\times10^{-15}\unit{m}\right)N f\lambda^2 .
$$

**Example 3.** An interstellar cloud imprints a sodium D1 line ($f = 0.32$) with $W = 2.0\unit{pm}$ on the light of a star. Then

$$
N = \frac{2.0\times10^{-12}}{8.85\times10^{-15}\times0.32\times(589.6\times10^{-9})^2} = 2.0\times10^{15}\unit{m^{-2}}.
$$

The rule fails once $\tau$ reaches about 1 in the line centre: the centre is then nearly dark, and extra atoms add little.

**How hot.** Atoms absorbing from an excited level need collisions to put them there, so ratios of lines from different levels act as thermometers. In nebulae, the ion $\mathrm{O^{2+}}$ emits at $495.9$ and $500.7\unit{nm}$ from one level and at $436.3\unit{nm}$ in a drop from a higher one down to it. The energy between the two is $hc/(436.3\unit{nm}) = 2.84\unit{eV} = k_B\times33\,000\unit K$. In gas so thin that every collisional excitation ends in a photon, the ratio is

$$
\frac{I_{495.9}+I_{500.7}}{I_{436.3}} \approx 7.9\,e^{33\,000\unit K/T},
$$

with a prefactor set by atomic data. A measured ratio of $340$ gives $T = 33\,000/\ln(340/7.9) \approx 8800\unit K$.

**How dense.** Some levels are so slow to radiate that, in denser gas, a second collision removes the energy first. The ratio of two lines, one slow and one faster, therefore measures the electron density. Lines this slow are called *forbidden*. They are practically absent in the laboratory, and the $500.7\unit{nm}$ line was long attributed to an unknown element, "nebulium", until Ira Bowen explained it in 1927. Helium had the opposite fate: its line was seen in the Sun in 1868, and the element was found on Earth in 1895.

## Checks and common mistakes

- **Dimensions.** $e^2/(\varepsilon_0m_ec^2)$ is a length, $N\lambda^2$ is a pure number, so $W$ is a length.
- **Limit $T_\text{g} = T_\text{s}$.** The bracket in the transfer formula vanishes and no lines appear, whatever $\tau$. A line needs a temperature contrast.
- **Strong line, abundant element?** Not necessarily. In the Sun two lines of ionized calcium are stronger than any visible line of hydrogen, although hydrogen atoms are several hundred thousand times more numerous. Very few of them are in the excited level that absorbs visible light.
- **Forgetting the observer's motion.** The Earth's orbital velocity shifts lines by up to $\pm30\unit{km/s}$ through the year and must be subtracted.
- **Mixing air and vacuum wavelengths.** They differ by about $0.028$ percent, equivalent to $83\unit{km/s}$.
- **Assuming equilibrium.** The formula for $I_\lambda$ takes a uniform gas in local thermal equilibrium. Nebular gas is far from it, and needs the rates of each process.

## Connections

Spectroscopy refines the colours of [magnitudes](magnitudes.md). It supplies the velocities for the last rung of *astronomical distances* and the spectral types on the axis of the *Hertzsprung–Russell diagram*. The same Doppler shifts reveal *exoplanets* and the *rotation curves of galaxies*, and the forbidden lines return in *HII regions*. The instruments are described in *telescopes and multi-messenger astronomy*.
