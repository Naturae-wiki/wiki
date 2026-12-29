---
id: observational-astronomy/spherical-astronomy/atmospheric-refraction-and-extinction
title: Atmospheric refraction and extinction
summary: How the atmosphere bends starlight towards the zenith and dims it in proportion to the airmass, the simple laws that describe both near the zenith, and how observers measure and remove them.
prerequisites: [observational-astronomy/spherical-astronomy/diurnal-motion, optics/geometrical-optics/reflection-and-refraction]
tags: [astronomy, spherical-astronomy, photometry, atmosphere]
aliases: [rifrazione atmosferica, estinzione atmosferica, massa d'aria]
references:
  - title: "Physics, Refraction"
    author: OpenStax
    url: https://github.com/openstax/osbooks-physics/blob/56e71824e73e371c0d20eb68a77611aa438b5f89/modules/m54365/index.cnxml
    license: CC-BY-4.0
    note: Took the refractive index of air, 1.000293, and checked Snell's law.
  - title: "Radiative transfer"
    author: Brian E. J. Rose (The Climate Laboratory)
    url: https://github.com/brian-rose/ClimateLaboratoryBook/blob/main/courseware/radiative-transfer.ipynb
    license: CC-BY-4.0
    note: Checked the definition of optical depth and that a layer transmits the fraction exp(minus optical thickness) of a beam.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Before starlight reaches a telescope on the ground it crosses the whole atmosphere, and the air does two things to it. It bends the light, because air is a little denser optically than vacuum and gets denser towards the ground, so every star appears slightly higher in the sky than it really is. And it removes some of the light, by scattering and absorption, so every star appears fainter than it would from space. Both effects grow as a star sinks towards the horizon, because its light then crosses the atmosphere at a slant and meets more air. Near the zenith they are small and follow two strikingly simple laws: the bending grows as the tangent of the zenith angle and the dimming as its secant. This page derives those laws, shows how observers measure the dimming and correct for it, and marks where the simple laws fail.

## Refraction in a layered atmosphere

Model the atmosphere as a stack of thin horizontal layers, each with a uniform refractive index, decreasing upwards from $n_0$ at the ground to exactly 1 in space. At every boundary [Snell's law](../../optics/geometrical-optics/reflection-and-refraction.md) holds, $n_i \sin\theta_i = n_{i+1}\sin\theta_{i+1}$, and since the boundaries are parallel, the angle a ray makes with the vertical as it leaves one layer is the angle it has entering the next. The product $n\sin\theta$ is therefore the same in every layer. Comparing the top of the atmosphere, where $n = 1$ and the ray has the true zenith angle $z_\text{t}$, with the ground, where the observer sees the apparent zenith angle $z$, gives

$$
\sin z_\text{t} = n_0 \sin z .
$$

Everything about the layers in between has dropped out: only the index at the observer matters. The refraction $R = z_\text{t} - z$ is small, so $\sin(z + R) \approx \sin z + R\cos z$, and

$$
R \approx (n_0 - 1)\tan z ,
$$

with $R$ in radians. The light is bent towards the zenith, so refraction raises objects; it does not change their azimuth. Since $n_0 - 1$ is proportional to the density of the air at the telescope, refraction is smaller at a high, cold, low-pressure site and depends on the weather, and because $n_0$ is slightly larger for blue light than for red, the image of a star near the horizon is drawn out into a short vertical spectrum, blue end uppermost.

Taking $n_0 = 1.000293$, the index of air near sea level, $n_0 - 1 = 2.93\times10^{-4}\unit{rad} = 60.4$ seconds of arc. At $z = 45^\circ$ the refraction is about one arcminute; at $60^\circ$ it is $1.7$ arcminutes. That is far below what the eye notices but far above the precision of modern astrometry, so every pointing model and position measurement from the ground corrects for it.

## Extinction and airmass

Along a path through an absorbing and scattering medium, a beam loses in each thin slab a fraction of its intensity equal to the slab's optical thickness $\dd\tau$, so $\dd I = -I\,\dd\tau$ and a finite layer transmits $I = I_0 e^{-\tau}$. Let $\tau_0$ be the optical thickness of the whole atmosphere measured straight up. In flat layers a ray at zenith angle $z$ travels a path longer by $1/\cos z$ through every layer, so its optical thickness is $\tau_0\sec z$. The ratio of the actual path to the vertical one is the **airmass**, $X$; in the flat-layer approximation $X = \sec z$, with $X = 1$ at the zenith.

Astronomers measure brightness in magnitudes, $m = -2.5\log_{10}I + \text{const}$. Substituting the transmitted intensity,

$$
m = m_0 + 2.5\log_{10}(e)\,\tau_0 X = m_0 + k X ,
$$

where $m_0$ is the magnitude above the atmosphere and $k = 1.086\,\tau_0$ is the **extinction coefficient**, in magnitudes per airmass. The dimming in magnitudes is linear in airmass. Extinction depends strongly on wavelength: molecules scatter blue light much more than red, aerosols add a smaller and less wavelength-dependent share, and there are absorption bands of ozone, water vapour and oxygen. So $k$ is larger in a blue filter than in a red one, and stars low in the sky look redder as well as fainter.

![Left: refraction against apparent zenith angle from the tangent law with n0 = 1.000293, reaching about one arcminute at 45 degrees and rising steeply towards the horizon. Right: airmass against zenith angle for flat layers (dashed, sec z) and for a homogeneous spherical shell of thickness 8.4 km around an Earth of radius 6371 km (solid); the two agree closely to about 80 degrees, but the shell reaches only about 39 at the horizon, while sec z, drawn up to 88 degrees, grows without limit.](../../../figures/observational-astronomy/spherical-astronomy/refraction-airmass.svg)

## Measuring the extinction

The linear law suggests the method. Observe the same star several times during a night as [diurnal motion](diurnal-motion.md) carries it from high to low in the sky, compute the airmass of each observation from its zenith angle, and plot the measured magnitude against $X$. The points fall on a straight line, often called a Bouguer line: its slope is $k$, and its extrapolation to $X = 0$ gives $m_0$, the brightness outside the atmosphere, even though no observation was made there. In practice standard stars of known magnitude are observed at a range of airmasses through the night, $k$ is fitted for each filter, and every science observation is then corrected by subtracting $kX$. The method assumes that $k$ stays constant while the measurements are made; a night on which it does not, because of thin cloud or changing dust, is called non-photometric.

## Worked example

Suppose a star (the numbers are invented for illustration) is measured at $m = 10.32$ in a visual filter at $z = 30^\circ$, and later at $m = 10.58$ at $z = 60^\circ$. The airmasses are $\sec 30^\circ = 1.155$ and $\sec 60^\circ = 2.000$. The slope is

$$
k = \frac{10.58 - 10.32}{2.000 - 1.155} = \frac{0.26}{0.845} = 0.31\ \text{mag per airmass},
$$

and the magnitude above the atmosphere is $m_0 = 10.32 - 0.308\times1.155 = 9.96$. The vertical optical thickness is $\tau_0 = k/1.086 = 0.28$, so at the zenith the atmosphere transmits $e^{-0.28} = 75$ per cent of the light in this band, and at $z = 60^\circ$ only $e^{-0.57} = 57$ per cent. In the same two positions refraction lifts the star by $60.4''\tan 30^\circ = 35''$ and $60.4''\tan 60^\circ = 105''$, that is $0.6$ and $1.7$ arcminutes, if the index at the site equals the sea-level value used here.

## Where the simple laws fail

Both laws come from flat layers, and both diverge at the horizon, where $\tan z$ and $\sec z$ go to infinity. Real paths stay finite because the atmosphere is curved. For a homogeneous shell of thickness $H$ around a sphere of radius $R_\oplus$, the slant path follows from the triangle formed by Earth's centre, the observer and the exit point, and gives

$$
X = \sqrt{\left(\frac{R_\oplus}{H}\cos z\right)^2 + \frac{2R_\oplus}{H} + 1} - \frac{R_\oplus}{H}\cos z .
$$

At $z = 0$ this is exactly 1. Taking $H = RT/(Mg) = 8.4\unit{km}$ for an assumed $T = 288\unit{K}$, $M = 0.029\unit{kg/mol}$ and $g = 9.81\unit{m/s^2}$, with $R_\oplus = 6371\unit{km}$, it agrees with $\sec z$ to 0.2 per cent at $z = 60^\circ$ and to 2 per cent at $80^\circ$, then falls far below it, reaching $\sqrt{2R_\oplus/H + 1} \approx 39$ at the horizon instead of infinity. The real atmosphere is not homogeneous, so this is a model, but it shows why $\sec z$ is used freely above about 30 degrees elevation and replaced by tabulated formulae below. Refraction near the horizon likewise exceeds the tangent law's validity and depends on the temperature structure near the ground, which is one reason why predicted times of rising and setting carry an uncertainty that no simple formula removes.

## Misconceptions

Refraction does not make stars twinkle; twinkling comes from small, fast-moving turbulent cells, while refraction is the steady average bending by the whole column. Refraction is not the same for all colours, so it cannot be fully removed with a single correction for broad-band light near the horizon. Extinction is not a fixed property of a site: $k$ changes with wavelength, with the dust and water in the air, and from night to night. And the magnitude correction $kX$ is linear only in magnitudes; in intensity it is an exponential factor.

## Connections

This page applies [reflection and refraction](../../optics/geometrical-optics/reflection-and-refraction.md) to a layered medium and uses the zenith angles produced by [diurnal motion](diurnal-motion.md). Its refraction correction belongs to the chain that turns catalogue positions into the pointing of a telescope, alongside [sidereal time](sidereal-time.md) and [transformations between celestial coordinate systems](coordinate-transformations-on-the-sky.md). The extinction correction is a basic step of [photometric systems](../photometry-astrometry-and-spectroscopy/photometric-systems.md), and the optical-depth idea behind it is the same one used in the radiative transfer of stellar and planetary atmospheres.
