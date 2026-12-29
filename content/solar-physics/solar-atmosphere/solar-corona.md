---
id: solar-physics/solar-atmosphere/solar-corona
title: The solar corona
summary: "The million-degree outer atmosphere: its structure of loops, streamers and holes, and its observation in X-rays and eclipses."
prerequisites: [solar-physics/solar-atmosphere/chromosphere-and-transition-region]
tags: [solar-physics, sun, corona, coronal-loops, coronal-holes, x-rays]
aliases: [corona solare, buchi coronali]
references:
  - title: "Astronomy 2e, The Structure and Composition of the Sun"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Checked brightness against the full Moon, base density, the 530.3 nm line and coronium, coronagraphs, coronal holes, Parker Solar Probe in 2024.
  - title: "Solar UV and X-ray spectral diagnostics"
    author: G. Del Zanna, H. E. Mason
    url: https://doi.org/10.1007/s41116-018-0015-3
    license: CC-BY-4.0
    note: Checked K and F corona, coronal lines and Edlen 1942, temperatures of quiet Sun, holes and active regions, densities with height, plumes.
  - title: "Extended MHD modeling of the steady solar corona and the solar wind"
    author: T. I. Gombosi et al.
    url: https://doi.org/10.1007/s41116-018-0014-4
    license: CC-BY-4.0
    note: Checked the large-scale structure at solar minimum, with polar holes, a low-latitude streamer belt and a current sheet.
  - title: "Key aspects of coronal heating"
    author: J. A. Klimchuk
    url: https://doi.org/10.1098/rsta.2014.0256
    license: CC-BY-4.0
    note: Checked field strengths of 100 G and 10 G, low plasma beta, field lines acting as insulated pipes, loops against diffuse corona.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

During a total solar eclipse a pearly glow appears around the black disc of the Moon, with rays and plumes that reach out several solar radii. This is the **corona**, the outermost part of the Sun's atmosphere. It is always there, but it gives only about half as much light as the full Moon, and it is lost in the glare of the [photosphere](solar-photosphere.md).

It is a very odd gas. Its temperature is a million kelvin or more, while the surface below is at $5800\unit K$. Its density is that of a high vacuum in a laboratory. Its shape is decided not by gravity alone but by the Sun's magnetic field, which confines hot gas in some places and lets it escape in others.

## How we know that it is hot

The first clue was a set of emission lines seen at eclipses that matched no known element. The brightest, a green line at $530.3\unit{nm}$, was attributed to a new element, "coronium". In 1942 Bengt Edlén, following a suggestion by Walter Grotrian, showed that such lines come from ordinary iron stripped of many electrons: the red line at $637.5\unit{nm}$ from iron that has lost nine, the green one from iron that has lost thirteen. Collisions can remove so many electrons only in a gas at one to two million kelvin.

These are *forbidden* lines. The excited ion takes a long time to emit (for the green line about $1/60$ of a second), and in a denser gas a collision would remove its energy first. Their strength therefore shows that the corona is very thin as well as hot.

The white light tells the same story. Most of it, near the Sun, is sunlight scattered by free electrons, and is called the *K corona*. It shows no Fraunhofer lines. At $T=10^6\unit K$ the most probable electron speed is $\sqrt{2k_\text BT/m_e}=5.5\times10^6\unit{m/s}$, about $0.018\,c$. The Doppler effect then smears a line at $500\unit{nm}$ over about $9\unit{nm}$, and narrow lines disappear. Sunlight scattered by slow interplanetary dust along the same line of sight, the *F corona*, keeps its lines, and this allows the two to be separated.

## Why a million-degree gas looks faint

Hot gas shines brightly only if there is enough of it. At the base of the corona the electron density is about $n_e=10^{15}\unit{m^{-3}}$ in dense regions, and a few $10^{14}$ in the quiet Sun. A free electron scatters light with the Thomson cross-section $\sigma_\text T=6.65\times10^{-29}\unit{m^2}$, and the gas thins out over a distance $H\approx5\times10^7\unit m$, derived below. The fraction of sunlight that is scattered is of order

$$
\tau=\sigma_\text T\,n_eH\approx6.65\times10^{-29}\times(2\ \text{to}\ 10)\times10^{14}\times5\times10^7\approx(0.7\ \text{to}\ 3)\times10^{-6}.
$$

Compare this with the eclipse observation. The Sun is about 14 magnitudes brighter than the full Moon, a factor of $10^{0.4\times14}=4\times10^5$. Half a full Moon is thus about $1.3\times10^{-6}$ of the Sun, inside our range.

The thermal content is just as small. A cubic metre with $10^{15}$ electrons and as many protons at $10^6\unit K$ holds $\frac32(2n_e)k_\text BT=0.04\unit J$. The same volume of room air holds over a million times more.

## Gravity: an atmosphere as large as the Sun

For an ionised gas of solar composition the mean mass per particle is about $0.6\,m_\text u$, because the light electrons count as particles. The scale height at the solar surface, with $g=274\unit{m/s^2}$, is

$$
H=\frac{k_\text BT}{0.6\,m_\text ug}=5.05\times10^7\unit m\times\frac{T}{10^6\unit K},
$$

which is $50\,000\unit{km}$ at a million kelvin, compared with $158\unit{km}$ in the [chromosphere](chromosphere-and-transition-region.md). That is no longer negligible beside the solar radius $R=6.957\times10^8\unit m$, so the weakening of gravity, $g(r)=gR^2/r^2$, must be included. For uniform $T$, hydrostatic equilibrium reads

$$
\frac1n\frac{\dd n}{\dd r}=-\frac{R^2}{Hr^2}\quad\Rightarrow\quad n(r)=n_0\exp\left[-\frac RH\left(1-\frac Rr\right)\right].
$$

**Check.** Close to the surface, $r=R+z$ with $z\ll R$, the bracket becomes $-z/H$, the ordinary barometric law. At the other extreme, $r\to\infty$, the density does not go to zero but to $n_0e^{-R/H}$. A static hot corona would need a pressure at infinity that interstellar space cannot supply. The outer corona therefore flows away as the [solar wind](../../plasma-physics/fusion-and-space-plasmas/solar-wind.md).

## Worked example: a temperature from the density

The spacecraft SOHO measured electron densities above a coronal hole from pairs of spectral lines. They fell from about $10^8$ to $10^7$ per cubic centimetre at some $300$ arcseconds above the limb. Suppose that the gas is static and has a single temperature.

1. At the distance of the Sun one arcsecond is $725\unit{km}$, so $z=300\times725\unit{km}=2.18\times10^8\unit m$.
2. Then $r/R=1+2.18/6.957=1.313$ and $1-R/r=0.238$.
3. A drop by a factor of 10 requires $(R/H)\times0.238=\ln10=2.303$, so $R/H=9.67$ and $H=7.2\times10^7\unit m$.
4. From $H=5.05\times10^7\unit m$ per million kelvin, $T=1.4\times10^6\unit K$.

The result agrees in order of magnitude with the spectral lines, although only the density was used. It should not be trusted to the last digit: lines show coronal holes to be near $10^6\unit K$, and waves and outflow also help to support the gas.

![Left, a sketch of the corona near solar minimum: closed loops under a helmet streamer on each side, and open field lines from the coronal holes at the poles. Right, the density of a static corona at three temperatures, on a logarithmic scale. The dot is the measured drop by a factor of ten used in the worked example, which selects the dashed curve at 1.42 million kelvin.](../../../figures/solar-physics/solar-atmosphere/solar-corona-structure.svg)

## The magnetic field gives the shape

Compare the gas pressure $p=2n_ek_\text BT$ with the magnetic pressure $B^2/2\mu_0$. In an active region with $n_e=10^{15}\unit{m^{-3}}$, $T=3\times10^6\unit K$ and $B=0.01\unit T$, they are $0.083\unit{Pa}$ and $40\unit{Pa}$: a ratio (the *plasma beta*) of $0.002$. In the quiet corona, with $2\times10^{14}\unit{m^{-3}}$, $10^6\unit K$ and $10^{-3}\unit T$, the ratio is $0.014$. The field wins. Plasma and heat move easily along field lines and hardly at all across them, so each bundle of lines behaves like a separate, insulated pipe with its own density and temperature. The structures we see are these pipes.

**Coronal loops** are bundles rooted at both ends in the surface. The brightest are in active regions, whose cores are near $3\times10^6\unit K$, with cooler loops at about $10^6\unit K$ around them. Much of the coronal emission comes from a diffuse background between the distinct loops.

**Helmet streamers** are large systems of closed loops drawn out into a point, above which a thin sheet separates opposite magnetic polarities. **Coronal holes** are regions where the field opens into space. Their gas escapes, and their density is about half that of the quiet Sun. Faint rays called *plumes* trace their open lines. Around solar minimum the holes sit at the poles and the streamers form a belt at low latitudes, as in the figure. At other times smaller holes also appear at lower latitudes, and the arrangement is less orderly.

## Observing it without an eclipse

There are two main ways to escape the glare. A **coronagraph** makes an artificial eclipse with a disc inside the telescope or in front of it. It shows the scattered light of the outer corona, beyond the edge of the disc.

The other way is to choose wavelengths at which the photosphere is dark. A black body at $10^6\unit K$ would peak at $2.9\unit{nm}$, in soft X-rays. There the photosphere is suppressed by $e^{-hc/\lambda k_\text BT}=e^{-860}$, which is nothing at all. In X-rays and extreme ultraviolet the corona is seen directly against the disc, but only from space, since these wavelengths do not cross the Earth's atmosphere. Each such line is formed over a limited temperature range, so filters on different lines map gas at different temperatures. The brightness goes as $n_e^2$, because each photon needs a collision between an electron and an ion. This is why loops stand out and holes look black although their density differs only by moderate factors.

Direct sampling is possible too: in December 2024 Parker Solar Probe passed some $6$ million kilometres above the photosphere, less than nine solar radii.

## Common misconceptions

- **"The corona is hot, so it would burn a spacecraft at once."** Temperature measures energy per particle, and there are few particles. The main heat load on a probe is sunlight.
- **"The corona is a black body at a million kelvin."** It is almost transparent. If it were opaque it would outshine the photosphere by a factor of $(10^6/5800)^4\approx9\times10^8$.
- **"Coronal holes are gaps with no gas."** They hold thinner and somewhat cooler gas, and are dark largely because emission depends on density squared.

## Connections

The sharp lower boundary of the corona is the [transition region](chromosphere-and-transition-region.md). Why the gas is so hot is a question of its own, the *coronal heating problem*. Cool clouds held up in the corona are *prominences*, its eruptions are *coronal mass ejections*, and the flow from holes and streamers is taken up in the page on the *fast and slow solar wind*.
