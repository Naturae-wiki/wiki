---
id: astrophysics/planetary-systems-and-exoplanets/exoplanet-atmospheres-and-habitability
title: Exoplanet atmospheres and habitability
summary: Characterization of exoplanet atmospheres and the conditions allowing liquid water on a planetary surface.
prerequisites: [astrophysics/planetary-systems-and-exoplanets/exoplanet-detection-methods]
tags: [astrophysics, exoplanets, planetary-atmospheres, transmission-spectroscopy, habitable-zone, greenhouse-effect]
aliases: [atmosfere degli esopianeti, abitabilità planetaria, zona abitabile]
references:
  - title: "Identification of carbon dioxide in an exoplanet atmosphere"
    author: JWST Transiting Exoplanet Community Early Release Science Team
    url: https://arxiv.org/abs/2208.11692
    license: CC-BY-4.0
    note: Checked the detection of carbon dioxide in WASP-39 b by transmission spectroscopy with the Webb telescope, 2022.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Venus and the Earth have similar size, mass and density. An astronomer near another star, knowing only what transits and Doppler shifts reveal, would call them twins. Yet one has oceans and the other a surface hot enough to melt lead. The difference is in the thin skin of gas around them. To know what a distant world is like we must therefore study its **atmosphere**: what it is made of, how hot it is, whether it exists at all. This page explains how that can be done for planets that nobody can see as more than a point, and then what is needed for liquid water, the usual working definition of a **habitable** surface.

We use the symbols of [exoplanet detection methods](exoplanet-detection-methods.md): $M_*$, $R_*$ for the star, $m$, $R_p$ for the planet, $a$ for the distance between them, $\delta = (R_p/R_*)^2$ for the depth of a transit.

## How thick is an atmosphere?

In a gas at rest, pressure $P$ falls with height $z$ as $\dd P/\dd z = -\rho g$, where $\rho$ is the density and $g$ the gravitational acceleration. For an ideal gas $\rho = \mu m_\mathrm HP/(k_BT)$, with $T$ the temperature, $k_B$ Boltzmann's constant and $\mu$ the mean mass of a molecule in units of the hydrogen mass $m_\mathrm H$. If $T$, $g$ and $\mu$ are constant,

$$
\frac{\dd P}{P} = -\frac{\dd z}{H}\quad\Longrightarrow\quad P = P_0e^{-z/H},\qquad H = \frac{k_BT}{\mu m_\mathrm Hg} .
$$

$H$ is the **scale height**. For the Earth's air ($\mu = 28.8$, $T = 288\unit K$) it is $8.4\unit{km}$. Hot, light gas on a planet of low gravity makes a deep atmosphere; cold, heavy gas a shallow one.

## Starlight through the rim

During a transit some starlight grazes the planet and passes through its atmosphere. At a wavelength that the gas absorbs, the atmosphere is opaque up to a greater height, the planet looks larger, and the transit is deeper. Measuring $\delta$ at many wavelengths gives a **transmission spectrum**.

**Size of the effect.** If the opaque radius grows by $\Delta z\ll R_p$, then

$$
\Delta\delta = \frac{(R_p+\Delta z)^2-R_p^2}{R_*^2}\approx\frac{2R_p\,\Delta z}{R_*^2} .
$$

**How large is $\Delta z$?** A ray that passes at lowest height $z$ crosses, at horizontal distance $x$ from that point, layers at height $z+x^2/2R_p$. If $n(z)$ is the number density of absorbers and $\sigma_\lambda$ their cross-section, the optical depth along the ray is

$$
\tau = \sigma_\lambda n(z)\int_{-\infty}^\infty e^{-x^2/2R_pH}\,\dd x = \sigma_\lambda\,n_0\,e^{-z/H}\sqrt{2\pi R_pH} .
$$

The rim looks opaque where $\tau$ is around 1. Setting $\tau$ to a fixed value and solving for $z$ gives $z = H\ln\sigma_\lambda+\text{constant}$. If the absorption in a line is 100 times that beside it, then $\Delta z = H\ln100 = 4.6\,H$. So a spectrum typically varies by a few scale heights, and the expected signal is about $2R_pH/R_*^2$ per scale height.

**Example 1: a hot giant.** HD 209458 b has $m = 0.68$ and $R_p = 1.39$ in units of Jupiter, so $g = 8.7\unit{m/s^2}$. At $T = 1450\unit K$ with hydrogen and helium ($\mu = 2.35$), $H = 580\unit{km}$. With $R_* = 1.16\,R_\odot$ one scale height changes $\delta$ by $1.8\times10^{-4}$, and five by $9\times10^{-4}$. Sodium was found in this way, in a study published in 2002, the first atmosphere detected on an exoplanet.

**Example 2: an Earth.** For the Earth before the Sun, with $H = 7.4\unit{km}$ at $255\unit K$, one scale height gives $2\times10^{-7}$, hopeless at present. Before a small red star of $0.12\,R_\odot$ it is $1.4\times10^{-5}$: extremely hard, but no longer absurd. That is why small stars are preferred targets.

![Left: at a wavelength absorbed by the atmosphere the planet blocks a larger disk (above), and the transit is deeper (below, invented line). The dashed line is the depth due to the solid planet alone. Right: band of distances where a planet receives between 1.1 and 0.36 times the starlight that the Earth receives, for stars of different luminosity](../../../figures/astrophysics/planetary-systems-and-exoplanets/transmission-and-habitable-zone.svg)

**Other methods.** Just before the planet passes *behind* the star we see the light of both, and then the star's alone. The difference is the light of the planet's day side. For HD 209458 b, treated as a blackbody at $1450\unit K$ with a star at $6070\unit K$, it is $0.13$ percent at $4.5\unit{\mu m}$. With high resolving power one can also follow the planet's own lines as their Doppler shift swings with the orbit. Directly imaged planets give a spectrum at once. The *James Webb Space Telescope*, at work since 2022, has made infrared spectra of this kind much more precise. An early result, in 2022, was carbon dioxide in the hot giant WASP-39 b.

## Temperature without a greenhouse

A planet absorbs starlight and radiates heat. Let the star be a blackbody of temperature $T_*$, with luminosity $L = 4\pi R_*^2\sigma T_*^4$, where $\sigma$ is the Stefan–Boltzmann constant. At distance $a$ the flux is $L/4\pi a^2$. The planet intercepts it over the area $\pi R_p^2$ and reflects a fraction $A$, its **albedo**. If the absorbed heat is spread over the whole surface and radiated as by a blackbody,

$$
(1-A)\frac{L}{4\pi a^2}\,\pi R_p^2 = 4\pi R_p^2\sigma T_\text{eq}^4\quad\Longrightarrow\quad
T_\text{eq} = T_*\sqrt{\frac{R_*}{2a}}\,(1-A)^{1/4} .
$$

The planet's size cancels. This **equilibrium temperature** is $255\unit K$ for the Earth ($A = 0.30$) and $229\unit K$ for Venus ($A = 0.76$). Venus reflects so much that it absorbs *less* sunlight than the Earth.

**The greenhouse.** The mean surface temperatures are $288\unit K$ and about $735\unit K$. The gas lets visible light in but absorbs infrared. Model it by one layer that absorbs a fraction $\epsilon$ of the surface's infrared and radiates $\epsilon\sigma T_a^4$ both up and down. The layer's balance gives $\epsilon\sigma T_s^4 = 2\epsilon\sigma T_a^4$. Seen from space, $\sigma T_\text{eq}^4 = (1-\epsilon)\sigma T_s^4+\epsilon\sigma T_a^4$, so

$$
T_s = T_\text{eq}\left(1-\frac\epsilon2\right)^{-1/4} .
$$

The Earth's $288\unit K$ needs $\epsilon = 0.77$. A single layer can never exceed $2^{1/4}T_\text{eq} = 1.19\,T_\text{eq}$. Venus, at $3.2\,T_\text{eq}$, needs a deep atmosphere, equivalent to very many layers.

**A test for air.** A planet so close to its star that it always shows it the same face, without air to carry heat to the night side, has a day side hotter than $T_\text{eq}$. Averaged for a distant observer facing it, this gives $(8/3)^{1/4} = 1.28$ times as much for a black surface. For the rocky planet TRAPPIST-1 b this means $508\unit K$ instead of $397\unit K$. The heat measured with the Webb telescope (published in 2023) fits a day side that keeps its heat to itself, which speaks against a thick atmosphere.

## The habitable zone

Liquid water needs a temperature between freezing and boiling and enough pressure. (Below $611\unit{Pa}$ ice turns directly to vapour.) The **habitable zone** is the range of distances at which a rocky planet with a suitable atmosphere can keep water liquid on its surface.

- **Inner edge.** More sunlight means more water vapour, itself a strong greenhouse gas. Beyond a certain flux the moist atmosphere can radiate no more heat, however hot the surface becomes. The oceans evaporate: a *runaway greenhouse*.
- **Outer edge.** On a planet with volcanoes and weathering, cold slows the removal of $\mathrm{CO_2}$ from the air, so the gas builds up and warms the surface. But very dense $\mathrm{CO_2}$ also reflects light and condenses. The greatest warming it can give marks the edge.

Models published by Ravi Kopparapu and colleagues in 2013 put these limits at about $0.99$ and $1.70\unit{AU}$ for the present Sun, and later models moved the inner one slightly inwards. In terms of the flux received, in units of the Earth's, the figure takes the rounded values $1.1$ and $0.36$. Flux is $L/a^2$, so

$$
\frac{a}{\unit{AU}} = \sqrt{\frac{L/L_\odot}{S}},\qquad S = 1.1\ \text{(inner)},\ 0.36\ \text{(outer)} .
$$

For the Sun this gives $0.95$ and $1.7\unit{AU}$. (For red stars the limits shift somewhat to lower $S$, because planets absorb infrared starlight better.)

**Example 3: a red dwarf.** TRAPPIST-1 has $L = 5.5\times10^{-4}L_\odot$, so its zone runs from $0.022$ to $0.039\unit{AU}$. Planet e, at $0.029\unit{AU}$, receives $5.5\times10^{-4}/0.029^2 = 0.65$ of the Earth's flux. With $A = 0.3$ its $T_\text{eq}$ is about $230\unit K$. Whether it is habitable depends on an air of which we know very little. So close to the star, tides probably make the planet always show the same face, and the flares of young red dwarfs may strip its gas.

## Keeping an atmosphere

A molecule of mass $\mu m_\mathrm H$ typically moves at $\sqrt{2k_BT/(\mu m_\mathrm H)}$. If this is not far below the [escape velocity](../../mechanics/gravitation-and-central-forces/escape-velocity.md), the fast tail of the gas leaks away. The Earth's upper atmosphere is near $1000\unit K$. There hydrogen atoms have $4.1\unit{km/s}$, a third of the $11.2\unit{km/s}$ needed, and escape steadily. For oxygen atoms ($1.0\unit{km/s}$) this loss is negligible. This is one reason why the Earth holds so little hydrogen gas. Ultraviolet light and particles from the star add stronger, collective kinds of escape, which can strip whole envelopes from close planets.

## Common mistakes and limits

- **"In the habitable zone" is not "habitable", still less "inhabited".** Mars lies inside our limits. The zone says that liquid water is *possible* given the right atmosphere.
- **Reading $T_\text{eq}$ as the surface temperature.** It leaves out the greenhouse; for Venus the error is $500\unit K$.
- **"Oxygen proves life."** Water split by ultraviolet light can leave oxygen behind. Several gases that should destroy each other, such as oxygen with methane, are a stronger hint, but never without knowing the planet and star.
- **A flat spectrum is ambiguous.** It may mean no atmosphere, a heavy one with small $H$, or high clouds.
- **The star is not uniform.** Spots contain molecules and can imitate a planet's lines, above all in red dwarfs.
- **Life elsewhere.** Oceans under ice, as in Europa, lie far outside the zone and cannot be seen from afar.

## Connections

The method extends the [transits](exoplanet-detection-methods.md) of the previous page, and the composition found tests theories of [planet formation](planet-formation.md). Lines and optical depth are explained in *astronomical spectroscopy* and [radiative transfer](../radiative-processes/radiative-transfer.md); the heat balance and the greenhouse return, for the Earth, in *climate models*.
