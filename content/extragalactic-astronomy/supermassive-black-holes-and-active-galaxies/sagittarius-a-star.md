---
id: extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/sagittarius-a-star
title: Sagittarius A*
summary: The black hole at the centre of the Milky Way, the stellar orbits that weigh it and the image of its shadow.
prerequisites: [extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/supermassive-black-holes-in-galaxy-centres]
tags: [extragalactic-astronomy, black-holes, milky-way, galactic-centre, general-relativity]
aliases: [Sagittarius A*, buco nero centrale della Via Lattea, centro galattico]
references:
  - title: "The mass distribution in the Galactic Centre from interferometric astrometry of multiple stellar orbits"
    author: GRAVITY Collaboration
    url: https://arxiv.org/abs/2112.07478
    license: CC-BY-4.0
    note: Checked mass, distance, the elements of S2, S29, S38 and S55, the speed at pericentre, the redshift, the precession and the limit on extended mass.
  - title: "First Sagittarius A* Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole in the Center of the Milky Way"
    author: Event Horizon Telescope Collaboration
    url: https://arxiv.org/abs/2311.08680
    license: CC-BY-4.0
    note: Checked the array, the ring diameter, resolution, variability times, luminosity, accretion rates and the comparison with M87*.
  - title: "Astronomy 2e, The Center of the Galaxy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59951/index.cnxml
    license: CC-BY-4.0
    note: Checked the dimming of visible light by dust, the young stars near the centre and why a dark cluster would not last.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At the centre of the Milky Way, in the direction of the constellation Sagittarius, lies a compact radio source called **Sagittarius A\***, written Sgr A\* and pronounced "A-star". It is the nearest supermassive black hole, about 8.3 kiloparsecs away, and so the one place where astronomers can follow single stars as they fall towards such an object, swing around it and climb out again. The [page on black holes in galaxy centres](supermassive-black-holes-in-galaxy-centres.md) explains why most large galaxies have one. This page looks at ours: how its orbiting stars give both its mass and its distance, how two effects of general relativity were seen in one of them, and what the picture of its shadow does and does not show.

## Seeing the centre

Dust in the disc of the Galaxy dims visible light from the centre by a factor of about a trillion. Longer waves pass much more easily, so the stars are observed in the near infrared and Sgr A\* itself mainly at radio and millimetre wavelengths, with additional signals in the infrared and X-rays. Near the source the stars crowd together, and separating them needs the sharpest images available: first large telescopes with adaptive optics, and now the four 8-metre telescopes of the VLT in Chile joined as an interferometer. The latter locates a star to about 50 microarcseconds, the width of a hand seen on the Moon.

Positions on the sky are half of the information. Spectra supply the other half: the Doppler shift of a star's lines gives its speed along the line of sight in kilometres per second.

## Weighing and ranging with one orbit

The star S2 (also S0-2) goes round Sgr A\* in $P = 16.05$ years, and has been tracked since 1992, over more than one full turn. Images give the semi-major axis as an angle $\alpha$, not as a length. If the unknown distance is $R_0$, then $a = \alpha R_0$, and Kepler's third law gives

$$
M = \frac{4\pi^2a^3}{GP^2} = \frac{4\pi^2\alpha^3}{GP^2}\,R_0^3 .
$$

From positions alone the mass is therefore tied to the cube of the distance. The velocities break the tie. For an orbit with eccentricity $e$, inclined by an angle $i$ to the plane of the sky, the line-of-sight velocity varies between two extremes. Half the difference between them is

$$
K = \frac{2\pi a\sin i}{P\sqrt{1-e^2}} .
$$

This is the formula used for binary stars and planets. $K$ is measured in kilometres per second, and $e$, $i$ and $P$ follow from the shape and timing of the orbit on the sky, so $a$ comes out as a length. Dividing it by the angle $\alpha$ gives the distance: no standard candle is involved.

Sgr A\* does not sit at the focus of the ellipse seen on the sky. A tilted ellipse projects to another ellipse, but the focus of the first does not project to the focus of the second. The offset is what reveals the inclination.

![Left: orbits of three stars on the sky, computed from the published elements. Dots mark S2 at the start of each year from 2003 to 2018; they crowd where it is far away and slow. The cross is Sagittarius A*. Right: velocity of S2 along the line of sight, positive when it recedes. Around the closest approach in May 2018 it swings by almost 6,000 km/s within months.](../../../figures/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/s2-orbit-around-sagittarius-a-star.svg)

## Worked example: S2

The published elements are $\alpha = 0.12495$ arcseconds, $e = 0.8844$ and $i = 134.7^\circ$ (more than $90^\circ$ means that the star moves clockwise on the sky). The curve in the figure, computed from them, runs from $-1882$ to $+3965\unit{km/s}$.

**Distance.** $K = (3965+1882)/2 = 2923\unit{km/s}$. With $P = 5.065\times10^8\unit{s}$, $\sqrt{1-e^2} = 0.4667$ and $\sin i = 0.7108$,

$$
a = \frac{KP\sqrt{1-e^2}}{2\pi\sin i} = \frac{2.923\times10^6\times5.065\times10^8\times0.4667}{2\pi\times0.7108}\unit{m} = 1.547\times10^{14}\unit{m} = 1034\unit{AU} .
$$

One astronomical unit at one parsec covers one arcsecond, so $R_0 = 1034/0.12495 = 8277\unit{pc}$.

**Mass.** In years, astronomical units and solar masses $M = a^3/P^2 = 1034^3/16.05^2 = 4.29\times10^6\,M_\odot$. The full analysis of four stars together gives $(4.297\pm0.012)\times10^6\,M_\odot$ and $8277\pm9\unit{pc}$, with somewhat larger systematic uncertainties of about $4\times10^4\,M_\odot$ and $30\unit{pc}$. Our numbers agree by construction, since the curve was drawn from that solution; the example shows how the information flows.

**Closest approach.** $a(1-e) = 1034\times0.1156 = 120\unit{AU}$, four times the distance of Neptune from the Sun. Energy conservation gives the speed there,

$$
v_\text p = \sqrt{\frac{GM}{a}\,\frac{1+e}{1-e}} = 7.75\times10^3\unit{km/s},
$$

or 2.6 percent of the speed of light. At the far end of the orbit S2 moves at only $475\unit{km/s}$.

## Why it must be so compact

The orbit of S2 responds to the mass inside it, since a round shell of matter outside would exert no net pull. If the mass were spread out, a star would feel less of it when close in, and its ellipse would turn backwards from one revolution to the next. No such effect is found: ordinary matter spread within the orbit of S2 makes up at most about 0.1 percent of the total, some $3000\,M_\odot$. The star S29 comes closer still, to about 100 AU. A mass of $4.3\times10^6\,M_\odot$ inside that radius means a mean density of about $9\times10^{15}\,M_\odot$ per cubic parsec. A cluster of dark stars or stellar remnants packed as tightly as the observations require would collapse in far less time than the age of the Galaxy. Taken with the size of the radio source, only a few times the horizon, this leaves a black hole as the accepted explanation.

Its Schwarzschild radius is

$$
r_\text s = \frac{2GM}{c^2} = 1.27\times10^{10}\unit{m} = 0.085\unit{AU},
$$

about 18 times the radius of the Sun, and S2 at its closest is $1400\,r_\text s$ away.

## Relativity in the orbit of S2

**Redshift.** At closest approach light from S2 loses energy climbing out of the gravitational well, and the star's clock runs slow because of its speed. To lowest order the two shifts, expressed as velocities, are $GM/(r_\text pc) = 106\unit{km/s}$ and $v_\text p^2/(2c) = 100\unit{km/s}$. Their sum, about $200\unit{km/s}$, is what observers found in 2018 on top of the ordinary Doppler shift.

**Precession.** In the [Schwarzschild geometry](../../relativity/solutions/perihelion-precession.md) an ellipse advances per revolution by

$$
\Delta\omega = \frac{6\pi GM}{c^2a(1-e^2)} = 3.5\times10^{-3}\unit{rad} = 12.2' ,
$$

with $'$ for arcminutes. For Mercury the same formula gives 43 arcseconds per *century*. The published fit finds $0.99\pm0.15$ times the predicted effect.

## The picture of the shadow

Light passing a non-rotating black hole is captured if aimed closer than $\tfrac{3\sqrt3}2r_\text s$, so the hole should appear as a dark disc of angular diameter

$$
\theta = \frac{3\sqrt3\,r_\text s}{R_0} = \frac{5.196\times1.27\times10^{10}}{2.554\times10^{20}}\unit{rad} = 53\ \text{microarcseconds} .
$$

Rotation changes this by several percent at most. In April 2017 the Event Horizon Telescope, eight radio observatories linked across the Earth and working at a wavelength of 1.3 mm, resolved details of about 24 microarcseconds. The result, published in 2022, is a bright thick ring $51.8\pm2.3$ microarcseconds across with a dimmer interior. The ring is hot gas shining around the shadow, not the edge of the shadow itself, but simulations show that the two sizes should be close. The agreement links gravity at 1000 Schwarzschild radii, where the stars move, to gravity at a few.

The picture was harder to make than that of M87\*, although both look equally large from Earth. Sgr A\* is about 1500 times lighter, so gas near it circles in 4 to 30 minutes, and the source changes during a single night. The image is an average, and the bright spots around the ring are not reliable.

## A starving black hole

Sgr A\* radiates less than about $10^{29}\unit{W}$, at most a few hundred Suns. Its Eddington luminosity is $4.3\times10^6\times1.26\times10^{31} = 5.4\times10^{37}\unit{W}$, so it shines at some $10^{-9}$ of the limit. It is fed by the winds of young massive stars nearby. X-ray images suggest that $10^{-6}$ to $10^{-5}\,M_\odot$ per year is captured at $10^5\,r_\text s$. If all of that reached the hole and gave up a tenth of its rest energy, the power would be at least $6\times10^{32}\unit{W}$, thousands of times more than is seen. Two things reduce it: only about a hundredth or less of the gas arrives, and the thin hot flow radiates poorly. Roughly once a day a flare appears in the infrared or X-rays, from gas within some five Schwarzschild radii.

## Common misconceptions

- **"The Galaxy orbits Sgr A\*."** Its $4.3\times10^6\,M_\odot$ is a tiny part of the mass inside the Sun's orbit, about $10^{11}\,M_\odot$. It rules only the innermost few parsecs.
- **"Astronomers photographed the black hole."** They imaged radio waves from gas around it, reconstructed from a sparse set of antennas.
- **"Sgr A and Sgr A\* are the same."** Sagittarius A is a larger radio region that contains the compact source.
- **"S2 is about to fall in."** It returns every 16 years on almost the same path.

## Connections

The horizon, the capture of light and other black holes are treated in [astrophysical black holes](../../astrophysics/compact-objects/astrophysical-black-holes.md), and the surroundings in [the Milky Way](../../astrophysics/galaxies/milky-way.md). Beyond our Galaxy single stars cannot be followed, and [other methods](black-hole-mass-measurement.md) must replace orbits. At the opposite extreme of feeding stand the [active galactic nuclei](../../astrophysics/galaxies/active-galactic-nuclei.md).
