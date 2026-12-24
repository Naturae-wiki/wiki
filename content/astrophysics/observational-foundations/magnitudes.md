---
id: astrophysics/observational-foundations/magnitudes
title: Magnitudes
summary: The logarithmic scale of apparent and absolute brightness used in astronomy, including color indices.
prerequisites: [astrophysics/observational-foundations/celestial-coordinates]
tags: [astrophysics, photometry, apparent-magnitude, absolute-magnitude, color-index, distance-modulus]
aliases: [magnitudine, magnitudine apparente e assoluta, indice di colore]
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
references:
  - title: Apparent magnitude
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Apparent_magnitude
    license: CC-BY-SA-4.0
    note: "Pogson's ratio, history, Vega zero point, U B V bands, magnitudes of the Moon, Venus, Sirius, the naked-eye and Hubble limits, bolometric zero-point irradiance."
  - title: Absolute magnitude
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Absolute_magnitude
    license: CC-BY-SA-4.0
    note: "Definition at 10 parsecs, solar absolute magnitudes (visual 4.83, bolometric 4.74), IAU 2015 zero-point luminosity and nominal solar luminosity."
  - title: Color index
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Color_index
    license: CC-BY-SA-4.0
    note: "Definition of colour index and colour excess; B-V of the Sun and of Rigel; lower index means bluer and hotter."
  - title: Distance modulus
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Distance_modulus
    license: CC-BY-SA-4.0
    note: "Definition, the correction for interstellar absorption, and the distance moduli of the Large Magellanic Cloud and the Andromeda Galaxy."
  - title: Sirius
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Sirius
    license: CC-BY-SA-4.0
    note: "Apparent and absolute magnitudes, colour index, distance and parallax of Sirius A; apparent magnitude of Sirius B."
  - title: Betelgeuse
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Betelgeuse
    license: CC-BY-SA-4.0
    note: "B-V colour index and effective temperature from the infobox."
---

[Celestial coordinates](celestial-coordinates.md) say *where* an object is in the sky. The next thing an observer records is *how bright* it looks, and astronomy does this with **magnitudes**: a logarithmic scale that runs backwards, so that brighter objects have smaller, even negative, numbers. A logarithmic scale is natural because the range to be covered is immense (the Sun delivers about $10^{23}$ times more light than the faintest galaxies photographed) and because the eye itself judges brightness by ratios. From one definition follow three tools used all over astrophysics: the **apparent magnitude** (how bright an object looks), the **absolute magnitude** (how bright it really is) and the **colour index** (how its light is shared between blue and red).

## Definition

The scale goes back to Greek astronomy: the star catalogue in Ptolemy's *Almagest*, probably following Hipparchus, sorted the naked-eye stars into six classes, from the "first magnitude" (the brightest) to the sixth (barely visible). In 1856 Norman Pogson made this quantitative by *defining* a difference of five magnitudes as a factor of exactly $100$ in the light received.

The measured quantity is the **flux** $F$, the energy received per unit time and per unit area of the detector, in $\mathrm{W/m^2}$. Two sources with fluxes $F_1$ and $F_2$ have **apparent magnitudes** $m_1$ and $m_2$ related by

$$
m_1 - m_2 = -2.5\,\log_{10}\frac{F_1}{F_2}
\qquad\Longleftrightarrow\qquad
\frac{F_1}{F_2} = 10^{-0.4\,(m_1 - m_2)} .
$$

Magnitudes are pure numbers. One magnitude corresponds to a flux ratio $100^{1/5} = 10^{0.4} \approx 2.512$ (Pogson's ratio), five magnitudes to $100$, and $2.5$ magnitudes to $10$. The minus sign keeps the ancient ordering: brighter means smaller $m$.

The formula fixes only differences. A single object's magnitude needs a **zero point**, a reference flux $F_0$ assigned $m = 0$:

$$
m = -2.5\,\log_{10}\frac{F}{F_0}.
$$

Traditionally the zero point is set by the star Vega, whose magnitude is close to $0$ in every colour (in the visual band $+0.03$). The figure shows the resulting scale: on a logarithmic flux axis it is a straight line, on which the Sun, the faintest stars visible to the naked eye (about $+6.5$) and the deepest images of the Hubble Space Telescope (about $+31.5$) span nearly $60$ magnitudes.

![The magnitude scale. Logarithm of the flux relative to the zero point against apparent visual magnitude: a straight line of slope $-0.4$ per magnitude, with some familiar objects marked. The dashed step shows that five magnitudes correspond to a factor of 100 in flux.](../../../figures/astrophysics/observational-foundations/magnitude-scale.svg)

**Bands.** A detector never collects all wavelengths, so a magnitude always refers to a **band**, set by a filter. The classic ones are $U$ (ultraviolet, centred near $360\unit{nm}$), $B$ (blue, near $440\unit{nm}$) and $V$ ("visual", green-yellow, near $550\unit{nm}$, close to the response of the eye). Magnitudes in these bands are written $U$, $B$, $V$ or $m_U$, $m_B$, $m_V$, and each band has its own zero-point flux. The magnitude that would be measured by collecting all wavelengths is called **bolometric**.

## Absolute magnitude and distance modulus

Apparent magnitude mixes two things: how much light the object emits and how far away it is. For a source that emits a total power $L$ (its **luminosity**, in watts) equally in all directions, the light crossing a sphere of radius $d$ centred on the source is spread over the area $4\pi d^2$, so, if nothing absorbs it on the way,

$$
F = \frac{L}{4\pi d^2}.
$$

To compare objects, astronomers ask how bright each would look from one standard distance, chosen as $10$ parsecs. The parsec is the usual unit of distance outside the Solar System, $1\unit{pc} = 3.086\times10^{16}\unit{m} \approx 3.26$ light-years. The **absolute magnitude** $M$ is the apparent magnitude the object would have at $d = 10\unit{pc}$.

Moving the same source from $10\unit{pc}$ to $d$ changes the flux by $F(d)/F(10\unit{pc}) = (10\unit{pc}/d)^2$. Inserting this ratio in the definition,

$$
m - M = -2.5\,\log_{10}\left(\frac{10\unit{pc}}{d}\right)^{2}
= 5\,\log_{10}\frac{d}{10\unit{pc}} .
$$

The difference $\mu = m - M$ is the **distance modulus**. It depends on distance alone, so it is a distance expressed in magnitudes: $\mu = 0$ at $10\unit{pc}$, and every factor of $10$ in distance adds $5$. Inverted, $d = 10^{1 + \mu/5}\unit{pc}$. If the absolute magnitude of an object is known from its type, measuring $m$ gives its distance; this is the principle behind most of the methods described under *astronomical distances*.

Comparing two sources at the same distance, the fluxes are in the ratio of the luminosities, so $M_1 - M_2 = -2.5\log_{10}(L_1/L_2)$. For bolometric magnitudes the International Astronomical Union fixed the zero point in 2015 by defining

$$
M_\text{bol} = -2.5\,\log_{10}\frac{L}{L_0}, \qquad L_0 = 3.0128\times10^{28}\unit{W}.
$$

## Colour index

A **colour index** is the difference between the magnitudes of the same object in two bands, most commonly

$$
B - V = m_B - m_V = -2.5\,\log_{10}\frac{F_B}{F_V} + \text{const},
$$

where the constant comes from the two zero points and is chosen so that a star like Vega has $B - V \approx 0$. Both fluxes fall with distance in the same way, so the ratio $F_B/F_V$, and with it the colour index, does **not** depend on distance: $B - V$ equals $M_B - M_V$. It measures the slope of the spectrum, and for stars that is set mainly by the surface temperature. A hot star emits relatively more blue light, so its $B$ magnitude is *smaller* than its $V$ magnitude and $B-V$ is small or negative; a cool star has a large positive $B-V$. Examples: the blue supergiant Rigel has $B-V = -0.03$, Sirius $0.00$, the Sun $0.66$, and the red supergiant Betelgeuse, with a surface near $3600\unit{K}$, has $B-V = 1.85$. A colour index is therefore a quick thermometer, obtained from two images where *astronomical spectroscopy* needs the light spread out into a full spectrum.

## Worked examples

**Sirius.** Sirius has $m_V = -1.46$ and lies at $d = 2.639\unit{pc}$. Its distance modulus is $\mu = 5\log_{10}(0.2639) = -2.89$, negative because it is closer than $10\unit{pc}$, and its absolute magnitude is $M_V = -1.46 + 2.89 = +1.43$. The Sun has $M_V = +4.83$, so in the visual band Sirius is $10^{0.4\,(4.83 - 1.43)} = 10^{1.36} \approx 23$ times more luminous than the Sun.

**Its companion.** The white dwarf Sirius B, at the same distance, has $m_V = 8.44$. The difference of $8.44 - (-1.46) = 9.90$ magnitudes means a flux ratio $10^{0.4\times 9.90} = 10^{3.96} \approx 9100$. The combined magnitude of the pair is *not* the sum $6.98$: fluxes add, magnitudes do not. Adding the fluxes, $m = -2.5\log_{10}\!\big(10^{0.584} + 10^{-3.376}\big) = -1.4601$; the companion changes the total by one part in $9100$.

**The Sun.** The Earth is at $1$ astronomical unit $= 4.848\times10^{-6}\unit{pc}$ from the Sun, so $\mu = 5\log_{10}(4.848\times10^{-7}) = -31.57$ and the Sun's apparent visual magnitude is $4.83 - 31.57 = -26.74$. Compared with Sirius, the brightest star of the night sky, the difference is $25.28$ magnitudes: a flux ratio of $10^{10.1} \approx 1.3\times10^{10}$.

**A galaxy.** The Large Magellanic Cloud has a distance modulus of $18.5$, hence $d = 10^{1 + 18.5/5}\unit{pc} = 10^{4.7}\unit{pc} \approx 50\,000\unit{pc}$. A star like the Sun there would appear at $m_V = 4.83 + 18.5 = 23.3$.

## Checks

- **Zero-point consistency.** The nominal solar luminosity $L_\odot = 3.828\times10^{26}\unit{W}$ gives $M_\text{bol} = -2.5\log_{10}(3.828\times10^{26}/3.0128\times10^{28}) = 4.74$, the adopted solar value. A source of luminosity $L_0$ at $10\unit{pc}$ gives the flux $L_0/[4\pi(3.086\times10^{17}\unit{m})^2] = 2.518\times10^{-8}\unit{W/m^2}$, which is indeed the flux the same resolution assigns to apparent bolometric magnitude $0$.
- **Limiting cases.** $d = 10\unit{pc}$ gives $m = M$. Doubling the distance divides the flux by $4$ and adds $5\log_{10}2 = 1.505$ magnitudes.
- **Small differences.** For $F_1 = F_2(1+\epsilon)$ with $\epsilon \ll 1$, $m_2 - m_1 = 2.5\log_{10}(1+\epsilon) \approx (2.5/\ln 10)\,\epsilon = 1.086\,\epsilon$. A magnitude difference of $0.01$ is a flux difference of about $1$ per cent, a handy rule for measurement errors.
- **Dimensions.** Only ratios of fluxes, luminosities or distances appear inside the logarithms, as they must.

## Common mistakes

- **Reading the scale the wrong way.** A star of magnitude $1$ is brighter than one of magnitude $6$, and magnitude $-1$ is brighter still.
- **Adding magnitudes.** Two equal stars seen as one are $2.5\log_{10}2 = 0.75$ magnitudes brighter than each alone, not twice the magnitude.
- **Confusing the factors $2.5$ and $5$.** Flux ratios enter with $2.5$; distance ratios enter with $5$ because flux goes as the inverse square of distance.
- **Taking "one magnitude" as a factor of $2.5$.** The factor is $10^{0.4} = 2.512$; the $2.5$ in the formula is exact and is a different number.
- **Forgetting the band.** $M_V = 4.83$ and $M_\text{bol} = 4.74$ for the Sun are different quantities; a magnitude without its band is incomplete.
- **Ignoring absorption.** Interstellar dust dims starlight by some $A$ magnitudes, so in general $m - M = 5\log_{10}(d/10\unit{pc}) + A$; neglecting $A$ overestimates the distance. Dust dims blue light more than red, so it also increases $B-V$: the increase $E(B-V)$, the *colour excess*, is the observed index minus the intrinsic one. A reddened star looks cooler than it is.

## Connections

Magnitudes complete the basic description of a source started with its [celestial coordinates](celestial-coordinates.md): position, brightness and colour are what a catalogue lists first. The distance modulus is the working tool of the *astronomical distances* page, where objects of known absolute magnitude serve as standard candles. Colour indices are the coarsest form of *astronomical spectroscopy*; plotting absolute magnitude against colour index for many stars produces the Hertzsprung-Russell diagram, the starting point for the study of stellar structure and evolution. An example of a star that is hot but has a very faint absolute magnitude, and therefore must be tiny, is a *white dwarf* such as Sirius B.
