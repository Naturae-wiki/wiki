---
id: extragalactic-astronomy/local-group/satellite-galaxies-and-small-scale-problems
title: Satellite galaxies and small-scale problems
summary: Missing satellites, too-big-to-fail, cusp-core and planes of satellites as tests of cold dark matter on small scales, and what ordinary matter does to each of them.
prerequisites: [extragalactic-astronomy/local-group/local-group, cosmology/dark-matter-and-dark-energy/dark-matter-candidates]
tags: [extragalactic-astronomy, dwarf-galaxies, dark-matter, local-group]
aliases: [galassie satellite, problema dei satelliti mancanti, problema core-cusp]
references:
  - title: "Baryonic solutions and challenges for cosmological models of dwarf galaxies"
    author: Sales, Wetzel and Fattahi
    url: https://arxiv.org/abs/2206.05295
    license: CC-BY-4.0
    note: "Checked the four problems, their status after baryonic simulations, tidal stripping, core formation by feedback, the SAGA quiescent fractions and the role of the LMC."
  - title: "DELVE Milky Way Satellite Galaxy Census I"
    author: Tan et al.
    url: https://arxiv.org/abs/2509.12313
    license: CC-BY-4.0
    note: "Checked 49 of 62 known satellites recovered, the total of 265 (+79, -47) and its limits, and the luminosity function index 0.16."
  - title: "The Local Volume Database: a library of the observed properties of nearby dwarf galaxies and star clusters"
    author: Pace
    url: https://arxiv.org/abs/2411.07424
    license: CC-BY-4.0
    note: "Positions, distances, half-light radii, magnitudes and velocity dispersions of the classical satellites (from its table dwarf_mw.csv), and the 4/3 factor between radii."
  - title: "Phase-Space Correlations among Systems of Satellite Galaxies"
    author: Pawlowski
    url: https://www.mdpi.com/2075-4434/9/3/66
    license: CC-BY-4.0
    note: "Checked the plane of the 11 classical satellites (axis ratio 0.182, thickness 19.6 kpc), 8 of 11 aligned orbits, the planes of M31 and Centaurus A, and the rate in simulations."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Cold dark matter makes a definite prediction about small things. Haloes grow by swallowing smaller haloes, and many of the swallowed ones survive for billions of years as **subhaloes**, orbiting inside the larger one. A galaxy like the Milky Way should therefore sit in a swarm of dark clumps of all masses, and the clumps that managed to form stars should be visible as satellite galaxies. The satellites of the [Local Group](local-group.md) are the best place to check, because only nearby can one count galaxies with a few thousand stars and measure the speeds of individual stars inside them.

Simulations that contain dark matter alone fail this check in four ways: too many clumps, clumps that are too dense, centres of the wrong shape, and satellites too disordered on the sky. These are the *small-scale problems*. The question behind each is the same: is the dark matter different from what we assumed, or did the simulation leave out the effect of gas and stars?

## Missing satellites: a count

In simulations the number of subhaloes rises steeply towards low mass, roughly as $\dd N/\dd m\propto m^{-1.8}$. Integrating from $m$ upwards, the number more massive than $m$ is $N(>m)\propto m^{-0.8}$: ten times less mass, $6.3$ times as many clumps. At the end of the 1990s eleven satellites of the Milky Way were known, against hundreds of clumps in the simulations. This was the **missing satellites problem**.

Part of the answer was that satellites were being missed. A faint dwarf is a slight excess of stars scattered among those of our own Galaxy, and digital surveys have found dozens. A census published with data from three surveys recovers 49 of the 62 satellites known in its area. By inserting artificial galaxies in the images one learns which fraction would be noticed at each luminosity, size and distance. Correcting for the rest gives an estimated total of $265^{+79}_{-47}$ satellites brighter than absolute magnitude $0$, larger than $15\unit{pc}$ in half-light radius and between $10$ and $300\unit{kpc}$ from the Galactic centre.

The other part is that light does not follow mass. In the same census the number of satellites per magnitude grows as $10^{0.16M_V}$, with $M_V$ the absolute magnitude. Since luminosity is $L\propto10^{-0.4M_V}$, this means $N(>L)\propto L^{-0.4}$. If the most luminous satellites occupy the most massive clumps, and so on down in order, we may equate the two counts:

$$
L^{-0.4}\propto m^{-0.8}\quad\Longrightarrow\quad L\propto m^{2}.
$$

A clump of a tenth of the mass gives a hundredth of the light, so small haloes must be very poor at making stars. There are good reasons for it. Their gravity is weak, so supernovae and young stars blow the gas out, and the ultraviolet light that reionised the universe heated the gas and kept it from falling in. Below some mass most clumps should have no stars at all. Simulations with these processes now agree with the observed numbers within the uncertainties, and this problem is widely regarded as solved.

## Too big to fail: a weight

The matching above says more than it seems to. It puts the brightest dwarfs in the heaviest clumps, and that can be tested by weighing them. For a galaxy supported by random motions, the mass inside the three-dimensional half-light radius $r_{1/2}$ depends very little on the unknown shape of the stellar orbits:

$$
M(<r_{1/2}) \simeq \frac{3\sigma^2r_{1/2}}{G},\qquad r_{1/2}\simeq\tfrac43R_{1/2},
$$

where $\sigma$ is the velocity dispersion along the line of sight and $R_{1/2}$ the half-light radius seen on the sky. The corresponding circular speed is $V_{1/2} = \sqrt{GM/r_{1/2}} = \sqrt3\,\sigma$.

**Worked example.** Draco has $\sigma = 9.55\unit{km/s}$ and $R_{1/2} = 220\unit{pc}$, so $r_{1/2} = 294\unit{pc}$. With $G = 4.301\times10^{-3}\unit{pc\,(km/s)^2}/M_\odot$,

$$
M = \frac{3\times9.55^2\times294}{4.301\times10^{-3}} = 1.9\times10^7\,M_\odot,\qquad V_{1/2} = 16.5\unit{km/s}.
$$

Its magnitude $M_V = -8.87$ means $3.0\times10^5$ solar luminosities, half of them inside $r_{1/2}$. The mass-to-light ratio there is about $120$ in solar units, so nearly all the mass is dark.

Fornax is sixty times more luminous: $\sigma = 12.1\unit{km/s}$ and $R_{1/2} = 695\unit{pc}$ give $r_{1/2} = 927\unit{pc}$, $V_{1/2} = 21.0\unit{km/s}$ and $M = 9.5\times10^7\,M_\odot$. A model halo of $10^{10}\,M_\odot$ with the usual cusped profile (we assume a concentration of 13) has $26\unit{km/s}$ at that radius, that is, $1.6$ times the mass.

![(a) The eleven classical satellites of the Milky Way, computed from their positions and distances and seen from within their best-fitting plane, so that the plane (dashed) appears as a line; the dotted lines are one rms thickness, 19 kpc, away. The Galactic disc is the short bar. (b) Circular speed at the half-light radius for the eight classical dwarf spheroidals (squares), against model haloes of dark matter only, labelled by mass in solar masses. Fornax, the most luminous of the eight, lies well below the curve for ten billion solar masses.](../../../figures/extragalactic-astronomy/local-group/satellite-plane-and-inner-masses.svg)

Panel (b) shows the pattern for all eight. The simulations of dark matter alone contain several subhaloes whose peak circular speed exceeded about $30\unit{km/s}$ and whose centres are denser than those of the observed dwarfs. Such clumps are massive enough to have held and cooled their gas. If they exist without stars, they failed although they were **too big to fail**.

Three effects reduce the discrepancy. The number of large subhaloes is smaller if the Milky Way's halo is on the light side of the measured range. The disc of the Galaxy, absent from the early simulations, adds tides that strip and destroy subhaloes passing near it. And gas flows can lower the central density, as the next section explains. Simulations with all of this no longer show the problem for satellites. For isolated dwarfs, where tides cannot help, the situation is less clear.

## Cusp or core: a shape

In a simulation of cold dark matter alone the density near the centre rises inwards roughly as $\rho\propto1/r$, a **cusp**. The mass inside $r$ is then

$$
M(<r) = \int_0^r4\pi r'^2\rho\,\dd r'\propto r^2,\qquad V=\sqrt{\frac{GM}{r}}\propto r^{1/2}.
$$

With a constant density, a **core**, $M\propto r^3$ and $V\propto r$. The two cases differ in the rise of the rotation curve, and several gas-rich dwarfs show the slow, straight rise of a core.

Ordinary matter can turn one into the other, provided it moves fast. As a simplified model, let a dark particle circle a central mass $M$ at radius $r$, and let a fraction $f<\tfrac12$ of that mass be blown away by supernovae in much less than one orbit. The speed is still $v^2 = GM/r$, so the energy per unit mass becomes

$$
E = \frac{GM}{2r}-\frac{GM(1-f)}{r} = -\frac{GM(1-2f)}{2r}.
$$

An orbit around the remaining mass has $E=-GM(1-f)/2a$, hence semi-major axis $a = r(1-f)/(1-2f)$. (With $f\ge\tfrac12$ the energy would not be negative and the particle would escape.) Now let the gas come back slowly. In a slow change the product (mass) $\times a$ stays constant, so the final value is

$$
a_\text{f} = a(1-f) = r\,\frac{(1-f)^2}{1-2f} = r\left(1+\frac{f^2}{1-2f}\right) > r .
$$

For $f = 0.2$ the orbit ends $6.7\%$ larger although the mass is the same as before. If the loss had been slow too, the orbit would have returned to $r$. Each burst of star formation thus pushes dark matter outwards, and many bursts can flatten the cusp. The process works best in dwarfs with about $10^9\,M_\odot$ of stars and becomes inefficient in the faintest ones. What remains puzzling is the *diversity*: dwarfs with the same outer rotation speed show very different inner curves, some with cores and some steeper than the standard cusp, and simulations have trouble producing both.

## Planes of satellites: an arrangement

The eleven classical satellites lie near a plane almost perpendicular to the Galactic disc. From the positions in panel (a) one finds an rms thickness of $19\unit{kpc}$ and a ratio of shortest to longest axis of $c/a = 0.18$, in agreement with published values. If each satellite keeps its distance and is moved to a random direction, the median ratio is $0.38$, and only about $1\%$ of 20,000 random trials come out as flat as the real system. The motions strengthen the case: eight of the eleven orbit close to this plane. Some 40 to 55 per cent of the satellites of [Andromeda](andromeda-galaxy.md), depending on the sample, also form a thin plane, and a similar structure is reported around Centaurus A.

Subhaloes are not expected to be isotropic, since they fall in along filaments and in groups. Even so, a review of 2021 finds that of the order of one simulated system in a thousand is as flat and as ordered in its motions as these. The meaning of such figures is debated, because the plane was noticed first and the test designed afterwards, and because a massive companion such as the [Large Magellanic Cloud](magellanic-clouds.md) brings its own satellites along on similar orbits. Gas and stars offer no obvious remedy here, and this remains one of the stronger tensions.

## Common misconceptions

- **"Missing satellites disprove cold dark matter."** The comparison was between dark clumps and luminous galaxies, which are different things.
- **"The problems are one problem."** They concern number, mass, density profile and arrangement. A change that fixes one may worsen another: warm dark matter removes small clumps but does nothing for the planes.
- **"The mass of a dwarf is measured."** What is measured is the mass inside $r_{1/2}$. The total halo mass is an extrapolation with an assumed profile, as in panel (b).
- **"The Milky Way is typical."** Most of its satellites have no gas, while a survey of 36 similar galaxies found most satellites of comparable mass still forming stars.

## Connections

The objects themselves are described in [dwarf galaxies](../galaxy-types/dwarf-galaxies.md), and the alternatives mentioned here, warm, fuzzy and self-interacting, in [dark matter candidates](../../cosmology/dark-matter-and-dark-energy/dark-matter-candidates.md). The heaviest satellites sink towards their host by [dynamical friction](../interactions-and-mergers/dynamical-friction.md), which removes them from the count. Systems with more than one large galaxy are the subject of *galaxy groups*.
