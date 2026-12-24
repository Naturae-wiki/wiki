---
id: astrophysics/radiative-processes/thermal-bremsstrahlung
title: Thermal bremsstrahlung
summary: Radiation emitted by free charges accelerated in the Coulomb field of other charges, as in hot ionized gas.
prerequisites:
  - astrophysics/radiative-processes/radiative-transfer
tags: [astrophysics, radiation, plasma, free-free-emission, galaxy-clusters, h-ii-regions]
aliases: [bremsstrahlung termica, radiazione di frenamento, emissione libero-libero]
references:
  - title: Bremsstrahlung
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Bremsstrahlung
    license: CC-BY-SA-4.0
    note: Checked that cluster gas at 1e7 to 1e8 K emits thermal bremsstrahlung in X-rays, that it dominates the radio emission of H II regions, and that thin plasmas cool by it. Its formulas were not used.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Heat a gas until its atoms come apart and it becomes a crowd of free electrons moving among bare nuclei. The electrons are light and fast, and every time one passes a nucleus its path bends. A bending path is an accelerated path, and an accelerated charge radiates. The German name *Bremsstrahlung* means "braking radiation", because the photon's energy is taken from the electron's motion. When the electrons have a thermal spread of speeds the result is **thermal bremsstrahlung**, also called **free–free emission**, since the electron is unbound both before and after. It makes nebulae glow in the radio and clusters of galaxies glow in X-rays.

## One electron, one ion

The electron does nearly all the radiating. In an encounter the forces on electron and ion are equal and opposite, so the accelerations are in inverse ratio to the masses, and the ion, thousands of times heavier, hardly moves. Two colliding electrons do not radiate at this level either: their accelerations are opposite and their charges equal, so the two waves cancel.

![Left: an electron passing an ion at impact parameter b is pulled off its straight path and emits a photon; the arrow shows the force at closest approach. Right: computed spectrum of a hydrogen cloud at 8000 K, 1 pc deep, with a billion electrons per cubic metre. Below the frequency where the optical depth is 1 it follows the blackbody (dashed); above, it is almost flat until the exponential cut-off near 10¹⁴ Hz](../../../figures/astrophysics/radiative-processes/bremsstrahlung-encounter-and-spectrum.svg)

A charge $e$ moving much slower than light with acceleration $a$ radiates the power given by Larmor's formula, $P = e^2a^2/(6\pi\varepsilon_0c^3)$. It is convenient to write $\kappa = e^2/4\pi\varepsilon_0 = 2.307\times10^{-28}\unit{J\,m}$, so that $P = 2\kappa a^2/3c^3$.

To find the spectrum, split $a(t)$ into frequencies with $\tilde a(\omega) = \int a(t)e^{i\omega t}\dd t$. Parseval's theorem says $\int a^2\,\dd t = \frac1\pi\int_0^\infty|\tilde a|^2\,\dd\omega$, so the energy radiated per unit angular frequency is

$$
\frac{\dd W}{\dd\omega} = \frac{2\kappa}{3\pi c^3}\,|\tilde a(\omega)|^2 .
$$

An electron of speed $v$ passing an ion of charge $Ze$ at impact parameter $b$ feels the force for a time of about $b/v$. For $\omega\ll v/b$ the exponential stays near 1 during the encounter, and $\tilde a$ is simply the total velocity change $\Delta v$. For $\omega\gg v/b$ the oscillations average to nothing. So a single encounter gives a *flat* spectrum up to $\omega\sim v/b$.

For a small deflection, integrate the transverse force along the straight path $x = vt$:

$$
\Delta v = \frac{Z\kappa}{m_e}\int_{-\infty}^{\infty}\frac{b\,\dd t}{(b^2+v^2t^2)^{3/2}} = \frac{2Z\kappa}{m_e b v},
$$

because $\int_{-\infty}^\infty(1+u^2)^{-3/2}\dd u = 2$ with $u = vt/b$.

## From one encounter to a hot gas

**Sum over impact parameters.** An electron meets $n_i\,v\,2\pi b\,\dd b$ ions per second in the ring between $b$ and $b+\dd b$. With $n_e$ electrons per unit volume, the power per unit volume and angular frequency is

$$
\frac{\dd P}{\dd V\,\dd\omega} = n_en_iv\int\frac{2\kappa}{3\pi c^3}\,\frac{4Z^2\kappa^2}{m_e^2b^2v^2}\,2\pi b\,\dd b = \frac{16Z^2\kappa^3}{3m_e^2c^3v}\,n_en_i\ln\frac{b_\text{max}}{b_\text{min}} .
$$

The upper limit is $b_\text{max}\sim v/\omega$, beyond which the encounter is too slow. The lower one is where the deflection stops being small, or where quantum uncertainty blurs the path, whichever is larger. The logarithm depends weakly on both, and the exact calculation is packed into the **Gaunt factor** $g = (\sqrt3/\pi)\ln(b_\text{max}/b_\text{min})$, a number of order 1 to 10.

**Average over speeds.** Multiply by $2\pi$ to pass from $\omega$ to $\nu$. The electrons have a Maxwell distribution at temperature $T$, and only those with $\tfrac12m_ev^2\ge h\nu$ can emit a photon $h\nu$. With $v_\text{min}^2 = 2h\nu/m_e$,

$$
\left\langle\frac1v\right\rangle = 4\pi\left(\frac{m_e}{2\pi k_BT}\right)^{3/2}\int_{v_\text{min}}^\infty v\,e^{-m_ev^2/2k_BT}\,\dd v = \sqrt{\frac{2m_e}{\pi k_BT}}\;e^{-h\nu/k_BT}.
$$

Collecting factors gives the **thermal bremsstrahlung emissivity**

$$
\varepsilon_\nu = \frac{32\pi\kappa^3}{3m_ec^3}\sqrt{\frac{2\pi}{3k_Bm_e}}\;\frac{Z^2n_en_i}{\sqrt T}\,e^{-h\nu/k_BT}\,\bar g = 6.84\times10^{-51}\,\frac{Z^2n_en_i}{\sqrt T}\,e^{-h\nu/k_BT}\,\bar g
$$

in $\mathrm{W\,m^{-3}\,Hz^{-1}}$, radiated in all directions, with densities in $\mathrm{m^{-3}}$, $T$ in kelvins and $\bar g$ the averaged Gaunt factor. The emission coefficient of the transfer equation is $j_\nu = \varepsilon_\nu/4\pi$.

**Total power.** Since $\int_0^\infty e^{-h\nu/k_BT}\dd\nu = k_BT/h$,

$$
\varepsilon = 1.43\times10^{-40}\,\sqrt T\,Z^2n_en_i\,\bar g\;\unit{W/m^3}.
$$

**Dimensional check.** $\kappa$ is in $\mathrm{J\,m}$ and $\kappa/m_ec^2$ is a length. The prefactor $\kappa^3/[m_ec^3\sqrt{k_BTm_e}]$ equals $(\kappa/m_ec^2)\,\kappa^2/(c\sqrt{k_BTm_e})$, in $\mathrm{m\cdot J^2\,m^2/(m\,s^{-1}\cdot kg\,m\,s^{-1})} = \mathrm{J\,m^3}$. Multiplying by $n_en_i$ in $\mathrm{m^{-6}}$ leaves $\mathrm{J/m^3} = \mathrm{W\,m^{-3}\,Hz^{-1}}$.

## Absorption, and the turnover to a blackbody

The inverse process, an electron absorbing a photon while near an ion, must accompany emission. The electrons are thermal, so Kirchhoff's law fixes the absorption coefficient, $\alpha_\nu = \varepsilon_\nu/4\pi B_\nu(T)$. At radio frequencies $B_\nu\approx2\nu^2k_BT/c^2$, and therefore

$$
\alpha_\nu \propto \frac{n_en_i\,\bar g}{T^{3/2}\,\nu^2}.
$$

Low frequencies are absorbed far more strongly. The optical depth of a cloud of depth $\ell$ is proportional to $\int n_e^2\,\dd\ell$, the **emission measure**. Below the frequency where $\tau_\nu = 1$ the cloud is a blackbody, $I_\nu\approx B_\nu\propto\nu^2$. Above it the cloud is transparent and $I_\nu\approx j_\nu\ell$ is nearly flat. The slow fall of the Gaunt factor makes it roughly $\nu^{-0.1}$ in the radio.

## Worked examples

**A nebula.** Take ionized hydrogen at $T = 8000\unit K$, $n_e = n_i = 10^9\unit{m^{-3}}$, depth $1\unit{pc} = 3.09\times10^{16}\unit m$. In the radio a good approximation is $\bar g = \frac{\sqrt3}{\pi}\left[\ln\frac{(2k_BT)^{3/2}}{\pi\kappa\sqrt{m_e}\,\nu}-1.44\right]$, which gives $\bar g = 5.6$ at $1.4\unit{GHz}$. The absorption formula then yields $\tau = 0.22$ there and $\tau = 1$ at $0.68\unit{GHz}$. This is the turnover in the figure. Measuring it, together with the brightness on the thick side, gives the temperature and the emission measure. The exponential cut-off sits at $k_BT/h = 1.7\times10^{14}\unit{Hz}$, in the near infrared.

**A cluster of galaxies.** The gas between the galaxies has $T\sim10^7$ to $10^8\unit K$. For $T = 8\times10^7\unit K$, $k_BT = 6.9\unit{keV}$: the cut-off lies in X-rays. With $n_e = n_i = 3\times10^3\unit{m^{-3}}$ (pure hydrogen, for simplicity) and $\bar g = 1.2$,

$$
\varepsilon = 1.43\times10^{-40}\times\sqrt{8\times10^7}\times(3\times10^3)^2\times1.2 = 1.4\times10^{-29}\unit{W/m^3}.
$$

A sphere of radius $0.3\unit{Mpc}$ of such gas emits $4.6\times10^{37}\unit W$, about $10^{11}$ times the Sun. The gas holds thermal energy $\tfrac32(n_e+n_i)k_BT = 3n_ek_BT$ per unit volume, so its cooling time is

$$
t_\text{cool} = \frac{3n_ek_BT}{\varepsilon} \approx 2.3\times10^{10}\unit{yr}\quad\propto\frac{\sqrt T}{n_e}.
$$

That is longer than the age of the Universe, so the gas stays hot. In a dense centre with $n_e = 10^5\unit{m^{-3}}$ and $T = 3\times10^7\unit K$ the same formula gives $4\times10^8$ years: such cores should cool, unless something heats them.

## Checks

- **No density, no light.** The emissivity is a product $n_en_i$: every photon needs a pair of particles, so halving the density of both quarters the output. The light of a whole cloud also depends on its volume: at fixed mass and temperature the total is proportional to $n^2V\propto n$, so a cloud fades as it expands.
- **Mass of the radiator.** The prefactor contains $m_e^{-3/2}$. Repeating the calculation with protons as the radiating particles, at the same temperature, would reduce the power by the factor $(m_p/m_e)^{3/2}\approx8\times10^4$, which confirms that the ions can be treated as fixed.
- **Thick limit.** For $\tau_\nu\gg1$ the density, the charge $Z$ and the Gaunt factor all cancel, and $I_\nu\to B_\nu(T)$, as equilibrium demands.

## Common mistakes and limits

- **Expecting a peak like a blackbody's.** Thin bremsstrahlung is flat, then cuts off at $h\nu\sim k_BT$. The *cut-off* gives the temperature and the *level* gives the density.
- **Forgetting that emission goes as density squared.** Clumpy gas shines more than smooth gas with the same mean density, so densities from brightness are biased high.
- **Using $h\nu/k_BT$ as if hotter meant fainter.** At fixed low frequency $\varepsilon_\nu\propto T^{-1/2}$ does fall slightly, but the total grows as $\sqrt T$ because the spectrum extends further.
- **Applying it to cool gas.** Below about $10^7\unit K$ spectral lines of heavier elements radiate more than free–free emission in gas of ordinary composition.
- **Ignoring relativity.** The derivation assumes $v\ll c$. At $8\times10^7\unit K$ the typical electron speed is already $0.2c$, and corrections grow from there.

## Connections

This page supplies the coefficients $j_\nu$ and $\alpha_\nu$ used in the cloud example of [radiative transfer](radiative-transfer.md). The averaging over speeds uses the [distribution of molecular speeds](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md), applied to the electrons of a [plasma](../../plasma-physics/basic-concepts/plasma-state.md). The thick limit is described in *Blackbody radiation in astrophysics*. When the electrons are relativistic and a magnetic field bends their paths instead of ions, the result is *synchrotron emission*, whose spectrum has no thermal cut-off. Among the [phases of the interstellar medium](../interstellar-medium-and-star-formation/interstellar-medium-phases.md), the warm ionized gas is seen in the radio by free–free emission; the hot phase, near $10^6\unit K$, is cool enough for spectral lines to dominate its X-rays.
