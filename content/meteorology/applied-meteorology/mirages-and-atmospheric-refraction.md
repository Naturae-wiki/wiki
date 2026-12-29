---
id: meteorology/applied-meteorology/mirages-and-atmospheric-refraction
title: "Mirages and atmospheric refraction"
summary: "Bending of light in air with a temperature gradient, inferior and superior mirages, and astronomical refraction."
prerequisites: [optics/geometrical-optics/reflection-and-refraction, meteorology/atmosphere/vertical-structure-of-the-atmosphere]
tags: [atmospheric-optics, refraction, mirage, temperature-inversion]
aliases: ["miraggi", "rifrazione atmosferica", "rifrazione astronomica"]
references:
  - title: "Atmospheric refraction"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Atmospheric_refraction
    license: CC-BY-SA-4.0
    note: "Checked: curvature formula and coefficient k, refraction at several altitudes, cotangent and Bennett formulas, sunset convention, flattened Sun, Shackleton's 2 deg 37 min."
  - title: "Mirage"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Mirage
    license: CC-BY-SA-4.0
    note: "Checked: inferior and superior mirages, half-degree limit, 12.9 K per 100 m for rays that follow the Earth, Novaya Zemlya observation."
  - title: "Fata Morgana (mirage)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Fata_Morgana_(mirage)
    license: CC-BY-SA-4.0
    note: "Checked: need for a strong inversion and a duct, changing stacked images, Strait of Messina."
  - title: "Looming and similar refraction phenomena"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Looming_and_similar_refraction_phenomena
    license: CC-BY-SA-4.0
    note: "Checked: looming, sinking, towering and stooping change position or shape but give no extra image."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

On a hot day the road ahead seems wet. Drive on, and the water retreats. Nothing is wrong with your eyes: a camera records the same thing. What looks like water is light from the sky that was heading for the road and was bent back up by the hot air just above it. Air bends light because its refractive index, though very close to $1$, depends on its density. Where the density changes with height, rays curve towards the denser air. The eye assumes that light arrives in a straight line, and so it puts things where they are not.

The same effect lifts the setting Sun, lets sailors see beyond the geometric horizon, and must be corrected for in astronomy and surveying.

## How strongly air bends light

For visible light the excess of the index $n$ of air over $1$ is nearly proportional to density. By the ideal gas law it is

$$
n - 1 = K\frac pT,\qquad K \approx 7.9\times10^{-5}\unit{K/hPa},
$$

with $p$ the pressure and $T$ the absolute temperature. At $1013\unit{hPa}$ and $10\unit{^\circ C}$, $n - 1 = 2.83\times10^{-4}$.

Take air in flat horizontal layers and call $\alpha$ the angle of a ray above the horizontal. [Snell's law](../../optics/geometrical-optics/reflection-and-refraction.md) across the layers says that $n\cos\alpha$ is constant along the ray. Differentiate along the path $s$, using $\dd n/\dd s = (\dd n/\dd y)\sin\alpha$ with $y$ the height:

$$
\frac{\dd n}{\dd y}\sin\alpha\cos\alpha - n\sin\alpha\frac{\dd\alpha}{\dd s} = 0
\quad\Rightarrow\quad
\frac{\dd\alpha}{\dd s} = \frac{\cos\alpha}{n}\frac{\dd n}{\dd y} \approx \frac{\dd n}{\dd y},
$$

the last step for nearly horizontal rays. The index changes with height because pressure falls, at the hydrostatic rate $\dd p/\dd y = -pg/(R_dT)$, and because temperature varies:

$$
\frac{\dd n}{\dd y} = -\frac{n-1}{T}\left(\frac{g}{R_d} + \frac{\dd T}{\dd y}\right),\qquad \frac{g}{R_d} = 0.0342\unit{K/m},
$$

where $R_d = 287\unit{J/(kg\,K)}$ is the gas constant of dry air. The sign of the bracket decides everything.

- **Usual air**, $\dd T/\dd y = -0.0065\unit{K/m}$: the index falls with height and rays bend gently down. At $1013\unit{hPa}$ and $15\unit{^\circ C}$ their curvature is $0.17$ of the Earth's, a radius of about six Earth radii. An eye $10\unit{m}$ above the sea has its horizon at $12.4\unit{km}$ instead of $11.3\unit{km}$.
- **Temperature falling faster than $0.0342\unit{K/m}$**: density increases with height and rays bend *up*. This happens close to hot ground.
- **Temperature rising by $0.129\unit{K/m}$**, or $12.9\unit{K}$ per $100\unit{m}$: rays curve as much as the Earth does. A horizontal ray follows the surface. A stronger [inversion](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md) turns rays back towards the ground.

## Inferior mirages: hot ground

Sunlit asphalt or sand can be well over $10\unit{K}$ hotter than the air a metre above, with most of the drop in the lowest centimetres. A shallow descending ray gradually becomes horizontal and then rises again. An observer who looks down at the road receives light from the sky. The image appears *below* the real object, which is what *inferior* means here. A lower line of sight ends at a higher point, so the image is upside down, as in a reflection from a pool.

**Worked example.** How shallow must the line of sight be? Let the air at eye level be at $T_0 = 303\unit{K}$ and the air touching the road at $T_s = 323\unit{K}$, at the same pressure. A ray that just turns at the road is horizontal there, so $n_0\cos\alpha = n_s$. For small angles $\cos\alpha \approx 1 - \alpha^2/2$, and

$$
\alpha_\text{max} \approx \sqrt{2(n_0 - n_s)} = \sqrt{2(n_0 - 1)\left(1 - \frac{T_0}{T_s}\right)}.
$$

With $n_0 - 1 = 2.64\times10^{-4}$, $n_0 - n_s = 1.64\times10^{-5}$ and $\alpha_\text{max} = 5.7\times10^{-3}\unit{rad} = 0.33^\circ$. From an eye $1.5\unit{m}$ high, the "water" starts about $1.5/0.0057 \approx 260\unit{m}$ away. As you advance, so does this distance: that is why the pool retreats. The result also explains why such mirages are thin strips, usually no more than about half a degree high. Notice that only the temperature *difference* matters here, not how it is spread over height.

![Computed light rays with the vertical scale greatly stretched. (a) Eye 1.5 m above a road 20 K hotter than the air: shallow rays (red) turn up towards the sky, a steeper one (dashed) reaches the road, the top one (blue) is direct. (b) Eye 8 m above a cold sea with air 6 K warmer above the shaded layer; heights are measured from the curved sea surface, and the inversion turns several rays back down. (c) Refraction of a star against its apparent altitude at 10 degrees Celsius (solid) and the flat-layer formula (dashed); the shaded band marks the Sun's width, 32 arcminutes. Temperature profiles are illustrative](../../../figures/meteorology/applied-meteorology/mirage-rays-and-astronomical-refraction.svg)

## Superior mirages: cold ground

Over ice or cold sea the lowest air is colder than the air above. Rays bend down, and an image appears *above* the true object, or an object behind the horizon comes into view. The air is stable, so these images can be steadier than those over a hot road. They may be upright or inverted. In panel (b), $25\unit{km}$ away, the four lowest lines of sight end lower the higher one looks, an inverted image; the next one up passes above the inversion.

If the inversion bends rays more strongly than the Earth curves, light can be trapped in a **duct**. An observer inside or below it may see a **Fata Morgana**: a rapidly changing stack of upright and inverted, stretched and squeezed images. The name, from the fairy Morgan le Fay, is attached to the Strait of Messina, between Calabria and Sicily.

Over a long enough distance a duct can carry the image of the Sun round the Earth. An expedition that left in 1596 and was trapped by ice at Novaya Zemlya saw the Sun return about two weeks early. For each $111\unit{km}$ that light runs parallel to the surface, the Sun appears $1^\circ$ higher.

Not every distortion is a mirage. In **looming** and **sinking** an object appears raised or lowered, and in **towering** and **stooping** stretched or shortened, but there is only one image. A mirage needs an additional one.

## Astronomical refraction

Starlight crosses the whole atmosphere. If the layers were flat, Snell's law would link the vacuum outside directly with the air at the observer, whatever lies between. Let $h$ be the apparent altitude and $h - R$ the true one, with $R$ the **refraction**. Then $\cos(h - R) = n_0\cos h$. For small $R$ the left side is $\cos h + R\sin h$, so

$$
R \approx (n_0 - 1)\cot h .
$$

At $45^\circ$ and $10\unit{^\circ C}$ this is $2.83\times10^{-4}\unit{rad}$, or $58''$, just under one arcminute; at the zenith it vanishes. At low altitude the Earth's curvature matters and the formula fails, since it goes to infinity at the horizon. Bennett's empirical formula covers the full range, with $h$ in degrees and $R$ in arcminutes:

$$
R = \cot\left(h + \frac{7.31}{h + 4.4}\right).
$$

It gives $5.4'$ at $10^\circ$, $9.9'$ at $5^\circ$ and $34.5'$ at the horizon. The Sun is only about $32'$ wide. When its lower edge seems to touch the horizon, the whole disc is geometrically below it.

By convention sunset is when the upper edge disappears with $34'$ of refraction and a solar radius of $16'$, so the Sun's centre is $50'$ below the horizon. At the equator at an equinox the sky turns by $15'$ per minute, so sunset comes $3.3$ minutes later and sunrise $3.3$ minutes earlier than for a point-like Sun without air. Refraction also falls from $34'$ to $29'$ within the first half degree. The lower edge is therefore lifted more than the upper one, and the setting Sun looks flattened by about a sixth.

## Common mistakes and limits

- **"The road reflects the sky."** There is no mirror. The ray is bent continuously, and it need not touch the surface.
- **"Hot air bends light away because it is hot."** What counts is the *gradient*. Air that is hot but equally hot at all heights bends light only slightly, and downwards, because its pressure falls with height.
- **Taking tables as exact near the horizon.** Refraction there depends on the unknown temperature profile. Shackleton's expedition recorded $2^\circ37'$, over four times the normal value, and sunset times can vary by minutes.
- **Confusing refraction with twinkling.** Mean gradients shift images; turbulent fluctuations make them shimmer and stars twinkle.
- **Limits of the model.** Flat, steady layers are an idealisation. Water vapour changes $n$ slightly for visible light but strongly for radio waves, whose ducts affect [weather radar](../observation-and-forecasting/weather-radar.md).

## Connections

The constancy of $n\cos\alpha$ is also a consequence of [Fermat's principle](../../optics/geometrical-optics/fermats-principle.md). The gradients come from the [vertical structure of the atmosphere](../atmosphere/vertical-structure-of-the-atmosphere.md) and from the heating and cooling of the ground in the [surface energy balance](../atmosphere/surface-energy-balance.md). Because blue is refracted slightly more than red, a low star is drawn out into a tiny spectrum, an effect of [dispersion](../../optics/optics-of-media/optical-dispersion.md).
