---
id: optics/lasers/optical-resonators
title: Optical resonators
summary: Cavities of mirrors providing feedback for lasing, with longitudinal modes and stability conditions.
prerequisites: [optics/lasers/population-inversion, optics/wave-optics/fabry-perot-interferometer]
tags: [optics, lasers, optical-cavity, longitudinal-modes, laser-threshold, resonator-stability]
aliases: [risonatori ottici, cavità ottica, cavità laser]
references:
  - title: "Optical cavity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Optical_cavity"
    license: "CC-BY-SA-4.0"
    note: "Stable region bounded by the axes and g1 g2 = 1; plane, confocal (R = L) and concentric (R = L/2) cavities; Gaussian fundamental mode; beam growth in unstable cavities."
  - title: "Longitudinal mode"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Longitudinal_mode"
    license: "CC-BY-SA-4.0"
    note: "Whole number of half wavelengths between the mirrors, large mode order, number of modes as gain width over spacing."
  - title: "Lasing threshold"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lasing_threshold"
    license: "CC-BY-SA-4.0"
    note: "Threshold where the gain balances all the losses of a round trip. The formula was not compared."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An inverted material amplifies light, but usually by little: a few per cent in a rod as long as a finger. A laser makes a strong beam out of this weak gain by sending the light through the same material again and again, between two mirrors that face each other. On each round trip the light grows by a small factor. If that factor exceeds what is lost at the mirrors and elsewhere, the light builds up from the first spontaneous photons until the gain saturates.

The mirrors do more than return the light. They choose its colour, because only waves that fit between them reinforce themselves from one trip to the next. They choose its direction, because light that travels obliquely walks off the mirrors. And if they are curved, they work like a row of lenses that keeps bringing the light back to the axis. Three questions therefore organise this page: how much gain is needed, which frequencies are allowed, and which shapes of cavity hold the light.

## The cavity and its losses

Two mirrors stand a distance $L$ apart, in metres, on a common axis. Their power reflectances are $\mathcal R_1$ and $\mathcal R_2$. (The script letter avoids confusion with the radii of curvature $R_1$, $R_2$ used below; the page on the [Fabry-Perot interferometer](../wave-optics/fabry-perot-interferometer.md) wrote $R$ for the reflectance.) Between them is an amplifying medium of length $\ell \le L$, with gain coefficient $\gamma$. Let $\alpha$ be the coefficient of the losses distributed in the medium, such as scattering; both are in $\mathrm{m^{-1}}$. For simplicity take the refractive index $n$ to be the same all along the cavity.

Without gain, the fraction of the energy that survives a round trip is

$$
S = \mathcal R_1\mathcal R_2\,e^{-2\alpha\ell} .
$$

A round trip takes the time $2nL/c$. After $j$ round trips the energy is $S^j = e^{j\ln S}$, and $j = ct/(2nL)$, so the energy decays as $e^{-t/\tau_c}$ with

$$
\tau_c = \frac{2nL}{c\,\ln(1/S)} .
$$

This is the **photon lifetime** of the cavity, in seconds. A field whose energy decays in this way is not perfectly monochromatic. Its spectrum is a Lorentzian of full width $\delta\nu = 1/(2\pi\tau_c)$, the width of the Fabry-Perot peaks. The [quality factor](../../mechanics/oscillations/quality-factor.md) of the resonance is $Q = \nu/\delta\nu = 2\pi\nu\tau_c$.

## The threshold

With gain, a round trip multiplies the power by $S\,e^{2\gamma\ell}$. The light grows only if this exceeds 1. The limiting value, the **threshold gain**, follows from $S\,e^{2\gamma_\text{th}\ell} = 1$:

$$
\gamma_\text{th} = \alpha + \frac{1}{2\ell}\ln\frac{1}{\mathcal R_1\mathcal R_2} .
$$

Since $\gamma = \sigma\,\Delta N$ (see [population inversion](population-inversion.md)), a laser needs not just an inversion, but one of at least $\Delta N_\text{th} = \gamma_\text{th}/\sigma$.

Above threshold the light cannot grow for ever. In the steady state the gain, reduced by saturation, equals the threshold value exactly. If all the atoms saturate in the same way, and the intensity $I$ is taken as uniform along the medium, then $\gamma_0/(1 + I/I_\text{sat}) = \gamma_\text{th}$ gives

$$
I = I_\text{sat}\left(\frac{\gamma_0}{\gamma_\text{th}} - 1\right) ,
$$

where $\gamma_0$ is the gain for weak light and $I$ the total intensity in the two directions. Pumping harder does not raise the gain of a running laser; it raises the light.

## Longitudinal modes

A wave reinforces itself if a round trip changes its phase by a multiple of $2\pi$. For plane waves this is the resonance condition of the Fabry-Perot, a whole number $q$ of half wavelengths between the mirrors:

$$
\nu_q = q\,\frac{c}{2nL}, \qquad \Delta\nu = \nu_{q+1} - \nu_q = \frac{c}{2nL} .
$$

These patterns are the **longitudinal modes**. The number $q$ is huge, and nobody counts it. What matters is the spacing $\Delta\nu$ compared with the width of the gain curve: modes whose gain exceeds the threshold can oscillate, the others cannot.

How many of them really do depends on the medium. If each atom responds only to its own narrow band, as with the Doppler effect in a gas, distant modes use different atoms and can run together. If all atoms respond alike, the modes compete, and the one with the highest gain tends to suppress the others.

![Left: the plane of the two mirror parameters. Cavities in the shaded region, between the axes and the hyperbola, trap rays near the axis. Dots mark the symmetric cavities; the dashed line is the path of a cavity with radii 0.5 m and 1 m as its length grows from zero, leaving the stable region at 0.5 m, entering it again at 1.0 m and leaving for good at 1.5 m. Right: modes of a cavity 30 cm long under a gain curve 1.5 GHz wide with a peak twice the losses; only three modes exceed the losses.](../../../figures/optics/lasers/resonator-stability-and-modes.svg)

## Which cavities hold the light

Two flat mirrors must be parallel to extreme precision: with a small tilt a ray walks steadily sideways and escapes. Curved mirrors correct it at each reflection. Let $R_1$ and $R_2$ be the radii of curvature, positive for a mirror that is concave towards the inside and infinite for a flat one. Define the two pure numbers

$$
g_1 = 1 - \frac{L}{R_1}, \qquad g_2 = 1 - \frac{L}{R_2} .
$$

Rays that start close to the axis stay close to it if

$$
0 < g_1g_2 < 1 .
$$

Such a cavity is called **stable**.

**Derivation.** Consider a ray in a plane containing the axis, always at small angles to it. Let $y_j$ be its height above the axis at the $j$-th reflection. Unfold the path, so that the light always travels to the right. The slope before reflection $j$ is $(y_j - y_{j-1})/L$, and after it $(y_{j+1} - y_j)/L$. A mirror of radius $R$ has the focal length $R/2$. Like a thin lens, it lowers the slope of a ray that strikes it at height $y_j$ by $y_j/(R/2) = 2y_j/R$. So

$$
\frac{y_{j+1} - y_j}{L} = \frac{y_j - y_{j-1}}{L} - \frac{2y_j}{R} \quad\Rightarrow\quad y_{j+1} + y_{j-1} = 2\left(1 - \frac LR\right)y_j = 2g\,y_j .
$$

The reflections alternate between the two mirrors. Call $a_m$ the heights at mirror 1 and $b_m$ those at mirror 2, in the order $a_m, b_m, a_{m+1}, b_{m+1}, \dots$ The rule gives

$$
b_m + b_{m-1} = 2g_1a_m, \qquad a_{m+1} + a_m = 2g_2b_m, \qquad a_m + a_{m-1} = 2g_2b_{m-1} .
$$

Add the last two and use the first:

$$
a_{m+1} + 2a_m + a_{m-1} = 2g_2(b_m + b_{m-1}) = 4g_1g_2\,a_m ,
$$

$$
a_{m+1} + a_{m-1} = 2(2g_1g_2 - 1)\,a_m .
$$

Try $a_m = \mu^m$. Then $\mu + 1/\mu = 2(2g_1g_2 - 1)$.

- If $|2g_1g_2 - 1| < 1$, that is $0 < g_1g_2 < 1$, the solutions are $\mu = e^{\pm i\varphi}$ with $\cos\varphi = 2g_1g_2 - 1$. The height oscillates as $\cos(m\varphi + \text{const})$ and stays bounded.
- If $g_1g_2 < 0$ or $g_1g_2 > 1$, the roots are real with product 1, so one has modulus greater than 1. Almost every ray moves away from the axis exponentially.

At the boundary the heights in general grow in proportion to the number of trips. The symmetric cavities show the limits: **plane** ($g_1 = g_2 = 1$), **confocal** ($L = R$, $g_1 = g_2 = 0$) and **concentric** ($L = 2R$, $g_1 = g_2 = -1$). The confocal one is special. Since $y_{j+1} = -y_{j-1}$, every paraxial ray repeats itself after two round trips, although the point lies on the boundary.

## Transverse modes

Rays say whether the light is held, not what shape it has. A wave between finite mirrors must reproduce not only its phase but its whole transverse profile after a round trip. The profiles that do so are the **transverse modes**. In a stable cavity whose mirrors are much larger than the beam, the simplest is a single bright spot with a Gaussian profile; others have two or more spots. Each has slightly different frequencies.

Light also spreads by diffraction. For mirrors of radius $a$ the relevant number is the **Fresnel number** $a^2/(\lambda L)$. If it is well above 1, the fundamental mode of a stable cavity, away from the edges of the diagram, loses very little light past the mirrors. Wider modes lose more, so a small aperture can leave the fundamental one alone.

## Worked examples

**A helium-neon laser.** Take $L = 0.30\unit{m}$, $n \approx 1$, $\lambda = 632.8\unit{nm}$, so $\nu = 4.74\times10^{14}\unit{Hz}$. The mirrors have $\mathcal R_1 = 0.999$ and $\mathcal R_2 = 0.990$, and other losses are neglected.

- Mode spacing: $c/(2L) = 500\unit{MHz}$. The order is $q = 2L/\lambda \approx 948\,000$.
- The gain curve, broadened by the Doppler effect, is about $1.5\unit{GHz}$ wide. If its peak is twice the threshold, the modes within that width can oscillate: about three.
- Loss per round trip: $\ln(1/S) = 0.01105$. Photon lifetime: $\tau_c = 0.18\unit{\mu s}$, a path of $54\unit{m}$.
- Resonance width: $\delta\nu = 0.88\unit{MHz}$, and $Q = 5.4\times10^8$.

**Threshold of a neodymium laser.** A rod with $\ell = 5.0\unit{cm}$ and $\alpha = 0.5\unit{m^{-1}}$ stands between mirrors with $\mathcal R_1 = 1$ and $\mathcal R_2 = 0.90$. Then $\gamma_\text{th} = 0.5 + \ln(1/0.90)/0.10 = 1.55\unit{m^{-1}}$. With $\sigma = 2.8\times10^{-23}\unit{m^2}$, $\Delta N_\text{th} = 5.5\times10^{22}\unit{m^{-3}}$, only $0.04\%$ of the $1.38\times10^{26}$ ions per cubic metre.

**A cavity with a forbidden range.** Let $R_1 = 0.5\unit{m}$ and $R_2 = 1.0\unit{m}$. At $L = 0.4\unit{m}$, $g_1g_2 = 0.2\times0.6 = 0.12$: stable, with $\varphi = 139^\circ$ per round trip. At $L = 0.75\unit{m}$, $g_1g_2 = -0.5\times0.25 = -0.125$. Then $\mu + 1/\mu = -2.5$, with the roots $\mu = -2$ and $\mu = -\tfrac12$. For almost every ray the first soon dominates: the height changes side and doubles at every round trip. At $L = 1.2\unit{m}$, $g_1g_2 = (-1.4)(-0.2) = 0.28$, stable again. Making a cavity longer can restore it.

## Checks and limiting cases

- **Dimensions.** $\ln(1/\mathcal R_1\mathcal R_2)/\ell$ is an inverse length, $nL/c$ a time, $L/R$ a pure number.
- **Good identical mirrors.** For $\alpha = 0$ and $\mathcal R_1 = \mathcal R_2 = \mathcal R \to 1$, $\ln(1/S) \approx 2(1-\mathcal R)$ and $\tau_c = nL/[c(1-\mathcal R)]$, the storage time of the Fabry-Perot.
- **One flat mirror.** With $g_1 = 1$, stability requires $0 < L < R_2$: the centre of curvature must lie behind the flat mirror.
- **Convex mirrors.** With two convex mirrors, $R_1, R_2 < 0$, both $g$ exceed 1, and the cavity is never stable. One convex mirror can be compensated by a concave one.

## Common mistakes and limits

- **Thinking that an unstable cavity cannot lase.** "Unstable" means that rays leave after a few trips. With high gain a few trips are enough, and powerful lasers use such cavities on purpose, taking as output the light that spills round a mirror.
- **Confusing stability with alignment or vibration.** The condition concerns the geometry of a perfectly aligned cavity.
- **Taking $\delta\nu$ as the line width of the laser.** It is the width of the *empty* cavity. In a running laser gain compensates the losses, and the line can be much narrower.
- **Expecting equal mode spacing always.** Dispersion replaces $n$ by the group index and makes the spacing vary slightly with frequency.
- **Forgetting the conditions.** The derivation assumes small angles, a common axis and an empty or uniform cavity. A lens or a pumped rod that acts like one changes the stability.

## Connections

The page completes the laser: gain from [population inversion](population-inversion.md), feedback from the [Fabry-Perot](../wave-optics/fabry-perot-interferometer.md), light copied by [stimulated emission](stimulated-emission.md). *Gaussian beams* finds the fundamental transverse mode of the stable cavities. *Q-switching* changes the losses $\ln(1/S)$ suddenly, *mode-locking* fixes the phases of the longitudinal modes, and *cavity quantum electrodynamics* places single atoms in cavities with very long $\tau_c$.
