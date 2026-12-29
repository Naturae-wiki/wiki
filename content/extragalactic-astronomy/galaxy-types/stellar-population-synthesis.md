---
id: extragalactic-astronomy/galaxy-types/stellar-population-synthesis
title: Stellar population synthesis and galaxy colours
summary: Modelling the integrated light of galaxies from stellar tracks and the initial mass function to infer ages, metallicities and masses.
prerequisites: [stellar-astronomy/clusters-and-populations/stellar-populations, stellar-astronomy/clusters-and-populations/initial-mass-function]
tags: [extragalactic-astronomy, galaxies, stellar-populations, colours, mass-to-light-ratio]
aliases: [sintesi di popolazioni stellari, sintesi evolutiva delle popolazioni stellari, colori delle galassie]
references:
  - title: The Spectral Energy Distributions of Galaxies
    author: K. G. Iyer, C. Pacifici, G. Calistro-Rivera, C. C. Lovell
    url: https://arxiv.org/abs/2502.17680
    license: CC-BY-4.0
    note: Checked model ingredients, composite integral, mass errors of 0.2 to 0.3 dex, outshining, degeneracies, IMF factors (its footnote words them the other way round) and Tinsley's role.
  - title: "Astronomy 2e, Observations of Distant Galaxies"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59970/index.cnxml
    license: CC-BY-4.0
    note: Checked that blue colours signal recent star formation, that old populations are yellowish red, and that colours serve where spectra are out of reach.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Except in the nearest galaxies, we cannot take a census of the stars. Huge numbers of them fall into each pixel of the image, and what reaches the detector is their sum. **Stellar population synthesis** works forwards: it assumes a history of star formation, uses the theory of stellar evolution to say which stars are alive today, adds up their light, and compares the total with the observed colours or spectrum. The history that fits best gives estimates of the galaxy's age, metal content and stellar mass.

The method works because stellar mass, temperature and lifetime go together. Massive stars are hot, blue and luminous, and they die first. A population that has stopped forming stars therefore loses its blue light, reddens and fades.

## The simple stellar population

The building block is the **simple stellar population** (SSP): stars born together with one chemical composition. Three ingredients define it.

- The [initial mass function](../../stellar-astronomy/clusters-and-populations/initial-mass-function.md) $\phi(m)$, the number of stars born per unit mass interval. We normalise it to one solar mass of stars formed.
- Stellar tracks, which give the luminosity and temperature of a star of mass $m$ at each age. Joining all masses at one age gives an *isochrone*, a line in the [Hertzsprung-Russell diagram](../../astrophysics/stars/hertzsprung-russell-diagram.md).
- A library of stellar spectra, observed or computed, that assigns a spectrum $L_\lambda^\star$ to each point of the isochrone.

At age $a$ and metallicity $Z$ the luminosity per unit wavelength and per unit mass formed is

$$
S_\lambda(a,Z) = \int_{m_\text{min}}^{m_\text{up}(a)} \phi(m)\,L_\lambda^\star(m,a,Z)\,\dd m ,
$$

where $m_\text{up}(a)$ is the mass of the heaviest stars still shining.

## How a population fades

Rough power laws show what the integral does. Let $m$ and $L$ be in solar units and take $L = m^{3.5}$ on the main sequence. The fuel is proportional to $m$, so the lifetime is $t = 10\,m^{-2.5}$ in Gyr, and stars at the turn-off have $m_\text{to} = (t/10)^{-0.4}$. For the Salpeter function between $0.1$ and $100\,M_\odot$, $\phi = 0.172\,m^{-2.35}$. The main sequence then emits

$$
L_\text{MS} = 0.172\int_{0.1}^{m_\text{to}} m^{1.15}\,\dd m \approx \frac{0.172}{2.15}\,m_\text{to}^{2.15} \propto t^{-0.86}.
$$

Stars leave the main sequence at the rate $\phi(m_\text{to})\,|\dd m_\text{to}/\dd t|$, with $|\dd m_\text{to}/\dd t| = 0.4\,m_\text{to}/t$. Suppose that each then radiates a fixed energy $E_\text g$ as a red giant. Giants live briefly compared with $t$, so their total luminosity is the rate times the energy:

$$
L_\text g = 0.172\,m_\text{to}^{-2.35}\;\frac{0.4\,m_\text{to}}{t}\;E_\text g \propto t^{0.54}\,t^{-1} = t^{-0.46}.
$$

The Sun gets its $10\,L_\odot\unit{Gyr}$ on the main sequence from about $0.1\,M_\odot$ of hydrogen. If a giant burns $0.25\,M_\odot$, then $E_\text g \approx 25\,L_\odot\unit{Gyr}$. At $10\unit{Gyr}$, where $m_\text{to} = 1$, the two terms are $0.08$ and $0.17\,L_\odot$ per solar mass formed: in an old population most of the light comes from giants. At $1\unit{Gyr}$ they are about equal, and earlier the main sequence wins.

## A toy synthesis code

To obtain colours we need temperatures. The code below treats stars as blackbodies, gives the main sequence $T = 5772\,m^{0.475}$ in kelvin, gives all giants $4300\unit K$, and fixes both bands so that the Sun has $B-V = 0.65$.

```python
import numpy as np

def band(T, lam):          # share of a blackbody's light emitted near lam
    return 1 / (np.expm1(1.4388e-2 / (lam * T)) * T**4)

def ssp(t):                # B and V light per solar mass formed, t in Gyr
    m = np.geomspace(0.1, min(100, (t / 10)**-0.4), 2000)
    phi = m**-2.35 * 0.35 / (0.1**-0.35 - 100**-0.35)
    giants = phi[-1] * 0.4 * m[-1] / t * 25
    light = []
    for lam in (440e-9, 550e-9):
        dwarfs = np.trapezoid(phi * m**3.5 * band(5772 * m**0.475, lam), m)
        light.append((dwarfs + giants * band(4300, lam)) / band(5772, lam))
    return light

for t in (0.1, 1, 3, 10):
    b, v = ssp(t)
    print(f"{t:4} Gyr  B-V = {0.65 - 2.5 * np.log10(b / v):.2f}  M/L_V = {1 / v:.2f}")
```
```output
 0.1 Gyr  B-V = 0.31  M/L_V = 0.26
   1 Gyr  B-V = 0.61  M/L_V = 1.12
   3 Gyr  B-V = 0.80  M/L_V = 2.41
  10 Gyr  B-V = 0.98  M/L_V = 5.60
```

Here $M/L_V$ is the mass *formed* divided by the V light, in solar units. The trend is right, but the numbers are only illustrative. Real models include absorption lines, helium-burning and asymptotic giant branch stars, and the gas that dying stars return.

![Colour (left) and mass-to-light ratio (right) of the toy population against age. After a single burst (solid) the light reddens, by ever smaller steps per billion years, while the mass per unit of light keeps growing. With constant star formation (dashed) new blue stars keep the galaxy bluer and the ratio lower at every age shown.](../../../figures/extragalactic-astronomy/galaxy-types/population-colour-and-mass-to-light.svg)

## From one burst to a galaxy

A galaxy is a sum of simple populations. If $\psi(t')$ is the star formation rate at time $t'$, the light at time $t$ is

$$
L_\lambda(t) = \int_0^t \psi(t')\,S_\lambda\big(t-t',Z(t')\big)\,e^{-\tau_\lambda}\,\dd t' ,
$$

where $\tau_\lambda$ is the optical depth of [interstellar dust](../../astrophysics/interstellar-medium-and-star-formation/interstellar-dust-and-extinction.md), which may differ between young and old stars. Gas ionised by young stars adds emission lines and a continuum that is faint except in very young populations. Fitting means computing this sum for many histories, metallicities and dust contents, and finding which reproduce the data. Modern codes report a probability distribution instead of a single best model.

## Worked example: one percent of young stars

Take $10^{11}\,M_\odot$ formed 10 Gyr ago and add $10^9\,M_\odot$ formed $0.1\unit{Gyr}$ ago, one percent as much. From the printed table, the V luminosities are

$$
\frac{10^{11}}{5.60} = 1.79\times10^{10}\,L_\odot, \qquad \frac{10^{9}}{0.26} = 0.38\times10^{10}\,L_\odot .
$$

The young stars supply $18$ percent of the light. For the colour, convert to B. In solar units $L_B/L_V = 10^{-0.4(B-V-0.65)}$, which is $0.74$ for the old stars and $1.37$ for the young. The B luminosity is $1.32 + 0.52 = 1.84$ and the V luminosity $2.17$, both in $10^{10}\,L_\odot$. Hence

$$
B-V = 0.65-2.5\log_{10}\frac{1.84}{2.17} = 0.83 .
$$

One percent of the mass has made the galaxy $0.15$ magnitudes bluer. Suppose an observer interprets $0.83$ as a single burst. The code gives this colour at an age of $3.6\unit{Gyr}$, where $M/L_V = 2.7$, so the inferred mass is $2.7\times2.17\times10^{10} = 5.9\times10^{10}\,M_\odot$. The true mass formed is $10.1\times10^{10}$. The age is wrong by a factor of almost three and the mass by 40 percent. This is **outshining**: bright young stars hide the faint old ones that hold most of the mass.

## What can be inferred, and how well

The age from an integrated colour is weighted by light, and it is younger than the average age by mass whenever young stars are present. Colour also has more than one cause. Metal-rich stars are cooler and have stronger absorption lines, so a higher metallicity reddens a population much as a greater age does, and dust reddens it too. These are the *age-metallicity* and *age-dust* degeneracies. A single optical colour cannot separate them. Absorption lines help, because hydrogen lines respond mainly to the temperature of the turn-off and iron or magnesium lines more to composition, and infrared data help to recognise dust.

The stellar mass is more secure, because changes that redden the light usually also raise $M/L$. Typical errors are still $0.2$ to $0.3$ dex, a factor of $1.6$ to $2$, and are mostly systematic. One source is the initial mass function. In the toy model, stars below $0.5\,M_\odot$ hold $47$ percent of the mass formed but give only $7$ percent of the total light at 10 Gyr, summed over all wavelengths. Their number is assumed, not seen. A Salpeter function, which has many such stars, gives masses about $1.5$ to $1.7$ times those from the Kroupa or Chabrier functions for the same light.

## Checks and common misconceptions

A limiting case tests the composite integral. If $\psi$ is a single spike, it returns the SSP times the mass formed. If $\psi$ is constant, the mass grows in proportion to time but the light grows more slowly, because each generation fades. In the toy model the V light rises $2.4$ times between 1 and 10 Gyr while the mass rises tenfold. So $M/L$ increases, as in a burst, but the galaxy stays bluer than a burst of the same age.

- **"A red galaxy is old."** It may be dusty or metal-rich.
- **"A blue galaxy is young."** It has formed stars recently. Most of its mass can still be old, as in the example.
- **"The colour is that of a typical star."** Most stars are faint red dwarfs, but most light comes from stars near and above the turn-off.
- **"The stellar mass is the galaxy's mass."** Gas and dark matter are not included.

## Connections

Beatrice Tinsley laid the foundations of these models from the late 1960s, building on the [stellar populations](../../stellar-astronomy/clusters-and-populations/stellar-populations.md) known from the Milky Way. The next step is to look at the colours of many galaxies together, which fall into *the red sequence and blue cloud*. The same model spectra, shifted in wavelength, are the templates behind *photometric redshifts*.
