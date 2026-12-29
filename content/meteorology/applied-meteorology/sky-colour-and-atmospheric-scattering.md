---
id: meteorology/applied-meteorology/sky-colour-and-atmospheric-scattering
title: Sky colour and atmospheric scattering
summary: Why the clear sky is blue and pale near the horizon, why the low Sun turns red, how skylight is polarised, and how haze and aerosols whiten the sky and limit how far we can see.
prerequisites: [electromagnetism/radiation/rayleigh-scattering]
tags: [meteorology, atmospheric-optics, scattering, polarisation, visibility]
aliases: [colore del cielo, diffusione atmosferica]
references:
  - title: "Colors of Stars (Astronomy 2e, section 17.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59891/index.cnxml
    license: CC-BY-4.0
    note: Checked that the blue sky is sunlight scattered by air molecules and that this scattering makes the Sun look yellower from the ground than from space.
  - title: "Refraction (Physics, chapter 16)"
    author: OpenStax
    url: https://github.com/openstax/osbooks-physics/blob/56e71824e73e371c0d20eb68a77611aa438b5f89/modules/m54365/index.cnxml
    license: CC-BY-4.0
    note: Took the refractive index of air at 0 degrees C and 1 atm, 1.000293, used in the worked example.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

On a clear day the sky is blue overhead, paler and whiter towards the horizon, and the Sun itself looks slightly yellow. At sunset the Sun turns orange or red while the sky above stays blue. All of this is sunlight that air has redirected. Molecules scatter short wavelengths far more strongly than long ones, so the light removed from the direct beam and spread across the sky is rich in blue, and what is left in the beam is rich in red. Larger particles, such as haze droplets, dust and smoke, scatter all colours more evenly; they whiten the sky and set how far one can see. The [Rayleigh scattering](../../electromagnetism/radiation/rayleigh-scattering.md) page derives the cross section of a single molecule. This page follows what that cross section does to the sky as a whole.

## Scattering by molecules and by aerosols

A molecule much smaller than the wavelength scatters with a cross section proportional to $\lambda^{-4}$. For a gas of $N$ molecules per unit volume and refractive index $n$, with $n - 1 \ll 1$,

$$
\sigma(\lambda) = \frac{32\pi^3 (n-1)^2}{3 N^2 \lambda^4},
$$

and the *extinction coefficient* of the gas, the fraction of a beam removed per metre of path, is $\beta_\text{m} = N\sigma$. Light of $450\unit{nm}$ is therefore scattered $(650/450)^4 \approx 4.4$ times more strongly than light of $650\unit{nm}$.

Atmospheric *aerosols* are particles suspended in air: sea salt, mineral dust, sulfate and smoke particles, and tiny water droplets in haze, ranging from much smaller than the wavelength of visible light to several times larger. Once a particle is comparable to the wavelength, the simple dipole picture fails and the full Mie theory is needed. Its result for typical haze is a much weaker dependence on wavelength, often described empirically by $\beta_\text{a} \propto \lambda^{-\alpha}$ with an exponent $\alpha$ well below the molecular value of 4, smaller for larger particles. Cloud droplets, many times larger than the wavelength, scatter all visible wavelengths almost equally, which is why clouds are white or grey rather than blue.

## Why blue overhead, white at the horizon and red at sunset

Looking at a patch of clear sky away from the Sun, we see light that has been scattered once (mostly) into our direction by the air along the line of sight. If the air along that line is thin enough that little of the light is lost on the way, the brightness is proportional to $\beta_\text{m}$ and so to $\lambda^{-4}$: the scattered spectrum is sunlight tilted strongly towards blue. Sunlight contains less violet than blue and the eye responds weakly to violet, so the mixture we perceive is a pale blue rather than violet.

Towards the horizon the line of sight passes through many times more air. Now the blue light scattered from distant air is itself scattered out again before it arrives, while more red light survives. When the path becomes long enough, the extra scattering of blue and its extra loss nearly balance, and the horizon sky tends towards the colour of the sunlight that feeds it, a whitish glow. Multiple scattering and haze strengthen the effect.

The direct beam of the Sun is the complement. Over a path through air containing a column of $\mathcal{N}$ molecules per square metre, the transmitted fraction is $e^{-\sigma\mathcal{N}}$. When the Sun is low, the path through the atmosphere is tens of times longer than when it is overhead, the blue end of the beam is almost entirely removed and the Sun looks orange or red. Aerosols add their own, less selective, extinction. Volcanic sulfate in the stratosphere or smoke from large fires can make sunsets unusually deep red or purple, partly because a high aerosol layer is still lit by reddened sunlight after the ground is in shadow, and scatters that light down to the observer.

## Polarisation of skylight

Light scattered by a small dipole is polarised. For unpolarised incident light, the scattered intensity at scattering angle $\theta$ from the incident direction is proportional to $(1 + \cos^2\theta)/2$. Of this, the part with its electric field perpendicular to the scattering plane contributes 1/2 for every angle, and the part in the plane contributes $\cos^2\theta/2$. The degree of linear polarisation is the difference of the two divided by their sum:

$$
P(\theta) = \frac{1 - \cos^2\theta}{1 + \cos^2\theta} = \frac{\sin^2\theta}{1 + \cos^2\theta}.
$$

It is zero looking towards or away from the Sun and complete at $\theta = 90^\circ$, so the most strongly polarised sky lies on a great circle $90^\circ$ from the Sun, with the electric field perpendicular to the plane containing the Sun, the observer and the patch of sky. A polarising filter on a camera, turned to block that field direction, darkens that band of sky.

![Relative brightness (dashed) and degree of linear polarisation (solid) of light scattered once by small molecules, against the angle between the Sun and the direction of view, computed from the dipole formulas. The brightness is smallest and the polarisation complete at 90 degrees; in the real sky the polarisation stays below this ideal curve.](../../../figures/meteorology/applied-meteorology/skylight-brightness-and-polarisation.svg)

The real sky never reaches 100 per cent. Light scattered twice or more arrives from many directions with mixed polarisation, sunlight reflected from the ground adds an unpolarised component, aerosols scatter with a different pattern, and air molecules are not perfectly isotropic, so even single scattering at $90^\circ$ is slightly depolarised. The same mixing produces a few *neutral points*, directions near the Sun and the antisolar point where the polarisation vanishes, which do not appear in the single-scattering formula at all.

## Worked example: the colour of the beam and the limit of visibility

Take air at $0\,^\circ\mathrm{C}$ and $101\,325\unit{Pa}$, with $n - 1 = 2.93\times10^{-4}$. The number density is $N = p/k_B T = 101\,325/(1.381\times10^{-23}\times273.15) = 2.69\times10^{25}\unit{m^{-3}}$. At $550\unit{nm}$ the formula gives $\sigma = 4.3\times10^{-31}\unit{m^2}$ and $\beta_\text{m} = N\sigma = 1.16\times10^{-5}\unit{m^{-1}}$, a mean free path for the light of $86\unit{km}$. At $450\unit{nm}$ the mean free path is $39\unit{km}$ and at $650\unit{nm}$ it is $169\unit{km}$.

The whole atmosphere above a square metre weighs $101\,325\unit{N}$, so it holds $\mathcal{N} = p/(m g) = 101\,325/(9.81\times4.81\times10^{-26}) = 2.15\times10^{29}$ molecules, using $4.81\times10^{-26}\unit{kg}$ for the mean molecular mass of air (a molar mass of $29.0\unit{g/mol}$ divided by the Avogadro constant). With the Sun overhead the transmitted fractions are $e^{-\sigma\mathcal{N}}$: $0.81$ at $450\unit{nm}$, $0.91$ at $550\unit{nm}$ and $0.95$ at $650\unit{nm}$. Even at noon the beam loses about a fifth of its blue to the sky.

How far can one see? A dark object seen against the horizon sky appears brighter and brighter with distance, because the air in front of it scatters light into the line of sight. Its contrast $C$ with the sky decays as $C = C_0 e^{-\beta x}$, where $\beta$ is the total extinction coefficient. Defining the visual range $V$ as the distance where a black object ($C_0 = -1$) falls to a contrast of $2$ per cent, a common convention, gives $V = \ln(50)/\beta = 3.91/\beta$. For perfectly clean air at $550\unit{nm}$ this is $3.91\times86.6\unit{km} \approx 339\unit{km}$. Add a modest haze with $\beta_\text{a} = 1\times10^{-4}\unit{m^{-1}}$, an illustrative value, and $\beta$ rises to $1.12\times10^{-4}\unit{m^{-1}}$: the visual range drops to $35\unit{km}$. Aerosols, not molecules, set everyday visibility.

```python
import numpy as np
N, dn = 101325 / (1.381e-23 * 273.15), 2.93e-4
sigma = 32 * np.pi**3 * dn**2 / (3 * N**2 * (550e-9)**4)
for beta_a in (0.0, 1e-4, 1e-3):
    V = np.log(50) / (N * sigma + beta_a)
    print(f"aerosol extinction {beta_a:.0e} 1/m: visual range {V/1e3:.0f} km")
```

```output
aerosol extinction 0e+00 1/m: visual range 339 km
aerosol extinction 1e-04 1/m: visual range 35 km
aerosol extinction 1e-03 1/m: visual range 4 km
```

## Checks and limiting cases

The units of $\sigma$ are $\mathrm{m^6}\cdot\mathrm{m^{-4}} = \mathrm{m^2}$, since $N^{-2}$ carries $\mathrm{m^6}$; multiplied by $N$ it gives an inverse length, as an extinction coefficient must. If $n \to 1$ the air would be optically identical to vacuum and $\sigma \to 0$: no sky colour at all, which is what the Moon, with no atmosphere, shows in its black daytime sky. In the limit of no aerosol the visibility formula returns the Rayleigh value of a few hundred kilometres; in practice the curvature of the Earth hides distant ground long before that, so the limit is reached only for mountain peaks.

## Common misconceptions

The sky is not blue because air or water vapour is blue in the sense of absorbing red; scattering redirects light without absorbing it. Nor is the blue the reflection of the oceans. Dust is not needed for a blue sky: molecules alone produce it, and aerosols make it paler, not bluer. The red of sunset is not added colour; it is what remains of white sunlight after blue has been scattered away. And the brightest polarisation is not towards the Sun but $90^\circ$ from it.

## Connections

The molecular cross section comes from [Rayleigh scattering](../../electromagnetism/radiation/rayleigh-scattering.md), and the polarisation states are described in [polarization of light](../../optics/wave-optics/polarization-of-light.md). Droplets much larger than the wavelength refract instead of scattering as dipoles, which gives [rainbows](rainbows.md), and ice crystals give the arcs of *halos and ice-crystal optics*. The same extinction and contrast ideas reappear in *air pollution meteorology*, where aerosol loads and inversions control how hazy a city becomes.
