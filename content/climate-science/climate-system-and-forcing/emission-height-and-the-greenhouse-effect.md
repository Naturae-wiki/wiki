---
id: climate-science/climate-system-and-forcing/emission-height-and-the-greenhouse-effect
title: "Emission height and the greenhouse effect"
summary: "The layered radiative picture: adding absorbers raises the emission level to colder air, reducing outgoing radiation."
prerequisites: [climate-science/climate-system-and-forcing/greenhouse-gases-and-absorption-bands, astrophysics/radiative-processes/radiative-transfer]
tags: [greenhouse-effect, radiative-transfer, lapse-rate, optical-depth, climate]
aliases: ["Effetto serra", "Quota di emissione", "Livello efficace di emissione"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Greenhouse effect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Greenhouse_effect"
    license: "CC-BY-SA-4.0"
    note: "Emission temperature and altitude by wavelength, mean lapse rate 6.5 C/km, no greenhouse effect with zero lapse rate, 15 C surface and -18 C effective."
  - title: "Idealized greenhouse model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Idealized_greenhouse_model"
    license: "CC-BY-SA-4.0"
    note: "One-layer solution: 254.8 K effective, 303 K for a fully opaque layer, 3.71 W/m2 for doubled carbon dioxide."
  - title: "Infrared window"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Infrared_window"
    license: "CC-BY-SA-4.0"
    note: "Satellite spectra: about 320 K in the window and about 260 K outside it over the Atlas mountains; 265 K and 240 K over Ivory Coast."
---

Look down into murky water and you see only as far as the murk allows. Make the water murkier and what you see lies closer to you. A satellite that looks at the Earth in the infrared is in the same position. At a wavelength where the air absorbs strongly it does not see the ground, but a level high in the atmosphere, below which the radiation cannot get out. Add more absorbing gas and that level moves up.

In the lower atmosphere higher means colder, and colder air emits less. The planet then sends less energy to space than it receives from the Sun, and warms until the balance is restored. This is the greenhouse effect in terms of **emission height**. It explains two things that the picture of a "blanket" hides: why the effect depends on how temperature falls with height, and why it continues to grow when the air is already opaque.

## A stack of opaque layers

The simplest version extends the one-layer model of [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md). Put $N$ layers above the surface. Each is transparent to sunlight and completely opaque to infrared, and each emits $\sigma T_n^4$ upwards and the same downwards; $n=1$ is the top layer. Heat moves by radiation alone.

- **Seen from space.** Only the top layer is visible, so $\sigma T_1^4=\sigma T_\text{e}^4$, where $\sigma T_\text{e}^4\approx239\unit{W/m^2}$ is the absorbed sunlight and $T_\text{e}\approx255\unit{K}$ the effective temperature.
- **Top layer.** It loses $2\sigma T_1^4$ and gains $\sigma T_2^4$ from below, so $T_2^4=2T_\text{e}^4$.
- **Inner layers.** Each gains from both neighbours: $2T_n^4=T_{n-1}^4+T_{n+1}^4$. The fourth powers therefore increase by equal steps, and $T_n^4=n\,T_\text{e}^4$.

The surface follows the last layer in the sequence, as if it were number $N+1$:

$$
T_\text{s}=(N+1)^{1/4}\,T_\text{e}.
$$

For the surface this can be checked directly: it gains $\sigma T_\text{e}^4$ of sunlight and $N\sigma T_\text{e}^4$ from the lowest layer. One layer gives $303\unit{K}$ and two give $335\unit{K}$. The observed $288\unit{K}$ would need $N=(288/254.8)^4-1\approx0.63$, a sign that part of the spectrum is open and that convection also cools the surface. The useful result is qualitative. More layers leave the emission to space unchanged in equilibrium, and raise the temperature below.

## The level that space sees

Replace the layers with a continuous atmosphere. For a vertical ray, let $\tau(z)$ be the optical depth between height $z$ and space, as defined in [radiative transfer](../../astrophysics/radiative-processes/radiative-transfer.md). A slab of air between $z$ and $z+\dd z$ absorbs, and therefore emits, in proportion to $|\dd\tau|$, and the fraction $e^{-\tau}$ of its emission escapes. The intensity leaving the top, at one wavenumber and in local thermodynamic equilibrium, is

$$
I=B(T_\text{s})\,e^{-\tau_\text{s}}+\int_0^\infty B(T(z))\,w(z)\,\dd z,\qquad w(z)=e^{-\tau}\left|\frac{\dd\tau}{\dd z}\right| .
$$

Here $B$ is the Planck function, the surface is taken as black, and $\tau_\text{s}$ is the optical depth of the whole atmosphere. The function $w$ says how much each height contributes.

Suppose that the absorber thins out exponentially with a scale height $H$ and absorbs equally well, per kilogram, at every height, so that $\tau=\tau_\text{s}e^{-z/H}$. Then $|\dd\tau/\dd z|=\tau/H$ and $w=\tau e^{-\tau}/H$. Its derivative with respect to $\tau$ is proportional to $(1-\tau)e^{-\tau}$, so the maximum lies where

$$
\tau(z_\text{e})=1\quad\Longrightarrow\quad z_\text{e}=H\ln\tau_\text{s}\qquad(\tau_\text{s}>1).
$$

Above this level the air is too thin to emit much; below it, the emission is absorbed on the way out. If the amount of absorber doubles, $\tau_\text{s}$ doubles, and

$$
\Delta z_\text{e}=H\ln2 .
$$

The emission level rises by the same step at each doubling. Saturation of absorption near the ground does not stop it.

![Left: contribution of each height to the radiation leaving vertically, for an absorber with a scale height of 4 km and total optical depth 3.6 (solid) and twice as much (dashed); the peak rises by 2.8 km. Right: temperature falling at 6.5 K/km, with the mean emission level at 255 K. Raising that level at fixed effective temperature shifts the whole profile, and the surface, to warmer values; the shift is exaggerated.](../../../figures/climate-science/climate-system-and-forcing/emission-level-and-temperature-profile.svg)

## From height to temperature

In the troposphere, vertical mixing by [convection](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md) keeps the mean fall of temperature with height, the lapse rate, near $\Gamma=6.5\unit{K/km}$. Define the mean emission height as the height where the air has the temperature $T_\text{e}$. Then

$$
T_\text{s}=T_\text{e}+\Gamma z_\text{e}.
$$

With $T_\text{s}=288\unit{K}$, $z_\text{e}=33.2/6.5\approx5.1\unit{km}$. The absorbed sunlight fixes $T_\text{e}$, the opacity fixes $z_\text{e}$, and convection ties the surface to it.

Now add absorber, so that the emission height rises by $\Delta z$ before temperatures respond. The new level is colder by $\Gamma\Delta z$, and the outgoing flux falls by

$$
\Delta F=4\sigma T_\text{e}^3\,\Gamma\,\Delta z .
$$

The planet gains energy and warms until the new level has again the temperature $T_\text{e}$. If $\Gamma$ and the absorbed sunlight stay the same, the whole profile shifts by

$$
\Delta T_\text{s}=\Gamma\,\Delta z .
$$

**Worked example.** Doubling carbon dioxide reduces the outgoing flux by about $3.7\unit{W/m^2}$. With $4\sigma T_\text{e}^3=3.75\unit{W\,m^{-2}\,K^{-1}}$, the emission level is colder by $3.71/3.75\approx0.99\unit{K}$, which means that it has risen by $0.99/6.5\unit{km}\approx150\unit{m}$. The surface warms by about $1.0\unit{K}$ in the new balance.

**Check.** This agrees with the $1.1\unit{K}$ of the one-layer model. It contains no feedbacks. More water vapour raises the level further, while a change of $\Gamma$ alters the link between level and surface; see the [water vapour](../feedbacks-and-sensitivity/water-vapour-feedback.md) and [lapse-rate](../feedbacks-and-sensitivity/lapse-rate-feedback.md) feedbacks.

Why $150\unit{m}$, when $H\ln2$ for a well-mixed gas with $H\approx8\unit{km}$ would be $5.5\unit{km}$? The larger figure applies to single wavenumbers dominated by carbon dioxide, and even there it is an upper value: between line centres absorption also weakens as pressure falls, which makes the effective $H$ smaller. Over most of the spectrum the outgoing radiation comes from the surface, water vapour or clouds, and hardly changes. The mean emission height is an average over all of these, and an average cannot show the details. The spectral account, with its logarithm, is in [greenhouse gases and their absorption bands](greenhouse-gases-and-absorption-bands.md).

## What satellites see

The emission temperature at each wavenumber can be read from a spectrum: it is the temperature of the black body that would give the same intensity. Spectra taken over the Atlas mountains show about $320\unit{K}$ in the infrared window, the temperature of hot ground, and about $260\unit{K}$ outside it, that of air in the troposphere. Over the Ivory Coast the window shows cloud tops at $265\unit{K}$, and the rest about $240\unit{K}$. Near $667\unit{cm^{-1}}$ there is a deep dip, where carbon dioxide lets only high, cold air be seen. Different wavelengths do come from different heights, as the theory requires.

For the whole planet, a surface at $288\unit{K}$ emits $390\unit{W/m^2}$, while about $239\unit{W/m^2}$ leave the top. The difference, about $150\unit{W/m^2}$, is a measure of the present greenhouse effect.

## Limits of the picture

- **No lapse rate, no effect.** If the air had the temperature of the surface at every height, raising the emission level would change nothing. The formula gives $\Delta F=0$ for $\Gamma=0$.
- **The stratosphere behaves differently.** There temperature rises with height. At the centre of the carbon dioxide band the emission level is already in the stratosphere, and adding gas increases the emission from that region. The stratosphere cools while the troposphere warms. This pattern is a recognised fingerprint of carbon dioxide, since a brighter Sun would tend to warm both.
- **The lapse rate is an input here.** It is set by convection and moisture, and varies with place and season.

## Common mistakes

- **Taking the emission level as a surface.** Radiation leaves from a layer a few kilometres thick, different at each wavelength.
- **Thinking that added gas raises the outgoing radiation in the end.** In the new balance the outgoing infrared is again equal to the absorbed sunlight. The surface temperature has changed, not the total emission, unless the albedo changes too.
- **Explaining the surface temperature by downward radiation alone.** Convection and evaporation adjust the surface; the balance at the top of the atmosphere fixes the whole column.

## Where it leads

The change of flux before the temperatures respond is defined with care in [radiative forcing](radiative-forcing.md). Complete [climate models](../../geophysics/climate-and-energy/climate-models.md) solve the transfer equation at many wavelengths, with clouds and changing lapse rates.
