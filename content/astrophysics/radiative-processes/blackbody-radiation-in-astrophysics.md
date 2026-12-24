---
id: astrophysics/radiative-processes/blackbody-radiation-in-astrophysics
title: Blackbody radiation in astrophysics
summary: Thermal emission of stars and other bodies, characterized by the Planck law and effective temperature.
prerequisites:
  - astrophysics/radiative-processes/radiative-transfer
tags: [astrophysics, radiation, planck-law, effective-temperature, stars]
aliases: [radiazione di corpo nero in astrofisica, temperatura efficace]
references:
  - title: Effective temperature
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Effective_temperature
    license: CC-BY-SA-4.0
    note: Checked the definition of effective temperature, its relation to luminosity and radius, the solar value of about 5780 K, and the bands in which cool and hot stars mostly radiate.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Nobody can put a thermometer in a star: almost all we receive from it is light. Yet astronomers quote stellar temperatures to within a few tens of kelvins. They can do it because matter that is thick enough to trap its own light, and hot enough to be in thermal balance with it, shines with a spectrum that depends on one number only, the temperature. What the body is made of drops out. This universal spectrum is that of a **blackbody**, and it is the reference against which almost every astronomical source is compared: stars follow it roughly, planets follow it in the infrared, and the cosmic background follows it superbly.

## Why thick matter forgets its composition

The page on [radiative transfer](radiative-transfer.md) showed that a beam crossing a uniform slab leaves with intensity $I_\nu = I_\nu(0)e^{-\tau_\nu} + S_\nu(1-e^{-\tau_\nu})$. If the slab is in local thermodynamic equilibrium, $S_\nu = B_\nu(T)$; if it is also optically thick, $\tau_\nu\gg1$, what emerges is $I_\nu = B_\nu(T)$. The atoms still decide *how* the light is absorbed and emitted, but their emission and absorption coefficients enter only through the ratio $j_\nu/\alpha_\nu$, which equilibrium fixes. So two conditions make a blackbody: LTE at a single temperature, and large optical depth at every frequency of interest.

A star satisfies the second but not quite the first. Its gas is hugely opaque, but the light we see comes from layers at slightly different temperatures, so a stellar spectrum is a blackbody with corrections.

## The Planck law

The specific intensity of blackbody radiation at temperature $T$ is

$$
B_\nu(T) = \frac{2h\nu^3}{c^2}\,\frac{1}{e^{h\nu/k_BT}-1}
$$

in $\mathrm{W\,m^{-2}\,sr^{-1}\,Hz^{-1}}$, where $\nu$ is the frequency, $h = 6.626\times10^{-34}\unit{J\,s}$ Planck's constant, $k_B = 1.381\times10^{-23}\unit{J/K}$ Boltzmann's constant and $c$ the speed of light.

**Derivation.** Count the standing waves in a large cubic box of side $L$. Each is labelled by three positive integers with $\nu = (c/2L)\sqrt{n_x^2+n_y^2+n_z^2}$. The number with frequency below $\nu$ is one eighth of a sphere of radius $2L\nu/c$, times two polarizations: $2\cdot\tfrac18\cdot\tfrac43\pi(2L\nu/c)^3 = 8\pi L^3\nu^3/3c^3$. Differentiating and dividing by $L^3$, there are $8\pi\nu^2/c^3$ modes per unit volume and unit frequency.

The energy of a mode comes in steps of $h\nu$, and the state with $n$ photons has probability proportional to $q^n$ with $q = e^{-h\nu/k_BT}$. Using $\sum q^n = 1/(1-q)$ and $\sum nq^n = q/(1-q)^2$, the mean energy is

$$
\bar E = h\nu\,\frac{\sum nq^n}{\sum q^n} = \frac{h\nu\,q}{1-q} = \frac{h\nu}{e^{h\nu/k_BT}-1}.
$$

Multiplying gives the energy density $u_\nu = 8\pi h\nu^3/[c^3(e^{h\nu/k_BT}-1)]$. Radiation of intensity $B_\nu$ in every direction carries energy density $u_\nu = 4\pi B_\nu/c$, since each beam travels at speed $c$ and there are $4\pi$ steradians. Solving for $B_\nu$ gives the Planck law.

![Planck spectra of five bodies on logarithmic axes. The curves have the same shape and never cross: a hotter body is brighter at every frequency. Dots mark the peaks, which lie on a dotted line of slope 3. The shaded strip is visible light, which falls on the steep exponential cut-off for the Earth, near the peak for the Sun, and on the straight Rayleigh–Jeans side for a neutron star](../../../figures/astrophysics/radiative-processes/planck-spectra-of-astronomical-bodies.svg)

## Limits, peak and total

**Low frequency.** For $h\nu\ll k_BT$, $e^x-1\approx x$ and $B_\nu\approx2\nu^2k_BT/c^2$: the Rayleigh–Jeans law, linear in $T$, which is the basis of the radio astronomer's brightness temperature.

**High frequency.** For $h\nu\gg k_BT$, $B_\nu\approx(2h\nu^3/c^2)e^{-h\nu/k_BT}$: an exponential cut-off (the Wien limit). Here brightness is extremely sensitive to temperature.

**Peak.** Write $x = h\nu/k_BT$. Setting the derivative of $x^3/(e^x-1)$ to zero gives $3(1-e^{-x}) = x$, solved numerically by $x = 2.821$, so $\nu_\text{peak} = 5.88\times10^{10}\,T\unit{Hz}$ with $T$ in kelvins. Per unit *wavelength* the intensity is $B_\lambda = B_\nu|\dd\nu/\dd\lambda| = B_\nu c/\lambda^2$, which is proportional to $x^5/(e^x-1)$; the condition becomes $5(1-e^{-x}) = x$, with $x = 4.965$ and $\lambda_\text{peak} = 2.898\times10^{-3}\unit{m\,K}/T$, the Wien law of [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md).

**Total.** The flux leaving a surface is the intensity weighted by $\cos\theta$ and integrated over the outward hemisphere: $\int_0^{2\pi}\dd\phi\int_0^{\pi/2}B_\nu\cos\theta\sin\theta\,\dd\theta = \pi B_\nu$. Over all frequencies, with $\int_0^\infty x^3/(e^x-1)\,\dd x = \pi^4/15$,

$$
F = \pi\int_0^\infty B_\nu\,\dd\nu = \frac{2\pi k_B^4T^4}{h^3c^2}\cdot\frac{\pi^4}{15} = \sigma T^4,\qquad \sigma = \frac{2\pi^5k_B^4}{15h^3c^2} = 5.670\times10^{-8}\unit{W\,m^{-2}\,K^{-4}}.
$$

**Dimensional check.** $h\nu^3/c^2$ has units $\mathrm{J\,s\cdot s^{-3}/(m^2\,s^{-2})} = \mathrm{J\,m^{-2}}$, the same as $\mathrm{W\,m^{-2}\,Hz^{-1}}$.

## Effective temperature

No star is an exact blackbody, so we define a temperature that is right for the total. The **effective temperature** $T_\text{eff}$ is the temperature of a blackbody of the same size that would radiate the same total power:

$$
L = 4\pi R^2\sigma T_\text{eff}^4
$$

with $L$ the luminosity (W) and $R$ the radius (m). At distance $d$ the flux received is $F_d = L/4\pi d^2 = \sigma T_\text{eff}^4\,\theta^2$, where $\theta = R/d$ is the angular radius in radians. So the flux and the angular size, two things measured directly, give $T_\text{eff}$ without knowing the distance.

Other temperatures answer other questions. The **colour temperature** is that of the blackbody whose spectrum has the same shape over some band; the **brightness temperature** is that whose intensity matches at one frequency. For a true blackbody all three agree, and their disagreement measures how far a source departs from one.

## Worked examples

**The Sun.** The flux at the Earth is $F_d = 1361\unit{W/m^2}$ and the Sun's angular radius is $\theta = 4.650\times10^{-3}\unit{rad}$. The flux at its surface is $F_d/\theta^2 = 6.29\times10^7\unit{W/m^2}$, so

$$
T_\text{eff} = \left(\frac{6.29\times10^7}{5.670\times10^{-8}}\right)^{1/4}\unit K = 5.77\times10^3\unit K.
$$

The peak lies at $502\unit{nm}$ in $B_\lambda$, and integrating the Planck law from $400$ to $750\unit{nm}$ gives 42 percent of the power as visible light. For $3500\unit K$ the figure is 18 percent and for $30\,000\unit K$ only 4 percent: cool stars radiate mostly in the infrared, hot ones in the ultraviolet.

**A luminous red star.** A star has $L = 10^5L_\odot$ and $T_\text{eff} = 3500\unit K$. In solar units, $R/R_\odot = \sqrt{L/L_\odot}\,(T_\odot/T_\text{eff})^2 = 316\times(5772/3500)^2 = 860$, or $4.0$ astronomical units: placed at the Sun, it would swallow the orbit of Mars. A star that is cool yet luminous has to be enormous.

**The Earth.** A planet absorbs sunlight over its cross-section $\pi R^2$ and radiates from its whole surface $4\pi R^2$. With a fraction $A = 0.30$ reflected, balance requires $(1-A)F_d/4 = \sigma T^4$, so $T = 255\unit K$, with a peak near $11\unit{\mu m}$. This is an effective temperature as seen from space; the ground is warmer because infrared light escapes from higher, colder air.

## Redshifted blackbodies stay blackbodies

When the Universe expands, or a source recedes, every frequency falls by the same factor, $\nu_\text{obs} = \nu/(1+z)$. The number of photons per mode is unchanged by the shift, and for a blackbody it is $1/(e^{h\nu/k_BT}-1)$, a function of $\nu/T$ alone. Lowering $\nu$ by $1+z$ is therefore the same as lowering $T$ by $1+z$: the spectrum is still exactly Planckian, with $T_\text{obs} = T/(1+z)$. This is why the cosmic background, released by gas at about $3000\unit K$, appears today as a nearly perfect blackbody at $2.725\unit K$.

## Common mistakes and limits

- **Taking $c/\nu_\text{peak}$ as the peak wavelength.** For the Sun that gives $883\unit{nm}$, not $502\unit{nm}$. The two peaks belong to different densities, per hertz and per metre.
- **Thinking a cooler blackbody can win somewhere.** $B_\nu$ increases with $T$ at every frequency. A cool star outshines a hot one in the infrared only if its surface is larger.
- **Reading $T_\text{eff}$ as the temperature of the star.** It describes the light-emitting layer; the Sun's centre is nearly three thousand times hotter.
- **Applying the Planck law to thin gas.** An optically thin nebula at $8000\unit K$ emits far less than $B_\nu$ at most frequencies, whatever its temperature.
- **Forgetting the factor $\pi$.** Intensity is $B_\nu$; the flux from a surface is $\pi B_\nu$, not $2\pi B_\nu$ or $4\pi B_\nu$.

## Connections

This page is the thick, equilibrium limit of [radiative transfer](radiative-transfer.md) and adds the spectrum to the laws of [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md). *Thermal bremsstrahlung* shows how a hot plasma passes from thin emission to the blackbody limit as the frequency falls. *Stellar atmospheres* explains why the spectrum of a star departs from Planck's, and the *Hertzsprung–Russell diagram* plots $L$ against $T_\text{eff}$, so that lines of constant radius follow from the formula above. The [magnitudes](../observational-foundations/magnitudes.md) used by observers measure the same fluxes on a logarithmic scale.
