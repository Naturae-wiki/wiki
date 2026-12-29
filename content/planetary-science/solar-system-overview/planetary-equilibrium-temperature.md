---
id: planetary-science/solar-system-overview/planetary-equilibrium-temperature
title: Planetary equilibrium temperature
summary: The temperature a planet settles at when the sunlight it absorbs balances the heat it radiates, how albedo, distance and rotation set it, and how it compares with measured temperatures.
prerequisites: [astrophysics/radiative-processes/blackbody-radiation-in-astrophysics]
tags: [planetary-science, radiation, energy-balance, albedo]
aliases: [temperatura di equilibrio, temperatura di equilibrio radiativo]
references:
  - title: "Physical and Astronomical Constants (Astronomy 2e, appendix)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59997/index.cnxml
    license: CC-BY-4.0
    note: Took the solar constant of 1368 W per square metre, the Stefan-Boltzmann constant and the astronomical unit used in every calculation.
  - title: "Titan and Triton (Astronomy 2e, 12.3)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59863/index.cnxml
    license: CC-BY-4.0
    note: Checked Triton's reflectivity of about 80 percent and its measured surface temperature of 35 to 40 K, used as the test case.
  - title: "The Nearest Planets: An Overview (Astronomy 2e, 10.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59845/index.cnxml
    license: CC-BY-4.0
    note: Checked that the clouds of Venus reflect about 70 percent of the sunlight that falls on them.
  - title: "Asteroids (Astronomy 2e, 13.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59866/index.cnxml
    license: CC-BY-4.0
    note: Checked the reflectivity of 3 to 4 percent of most asteroids and about 15 percent for another large group.
  - title: "Physical and Orbital Data for the Planets (Astronomy 2e, appendix)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59998/index.cnxml
    license: CC-BY-4.0
    note: Checked the semi-major axes of Venus (0.72 AU), Ceres (2.77 AU) and Neptune (30.06 AU) used in the example.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Leave a stone in the sun and it warms until it loses heat as fast as it gains it. A planet does the same, except that in space the only way to lose heat is to radiate it. Sunlight comes in, some of it is reflected straight back, the rest is absorbed, and the planet glows in the infrared until the outgoing power equals the absorbed power. The temperature at which this happens is the **equilibrium temperature**. It ignores the atmosphere, the oceans and the planet's internal heat, and so it is rarely the temperature a thermometer would read. It is the baseline against which all of those effects are measured, and two numbers set it: how far the planet is from the Sun and how much light it reflects.

## The energy balance

Let the Sun deliver a flux $S$ (power per unit area, in $\mathrm{W/m^2}$) at the planet's distance. Sunlight arrives as a nearly parallel beam, so a sphere of radius $R$ intercepts it over its cross-section, a disc of area $\pi R^2$. A fraction $A$, the **Bond albedo**, is reflected or scattered back to space over all wavelengths and directions; the rest is absorbed:

$$
P_\text{in} = (1-A)\,S\,\pi R^2 .
$$

If the planet radiates as a blackbody at a single temperature $T$ from its whole surface, the [Stefan–Boltzmann law](../../astrophysics/radiative-processes/blackbody-radiation-in-astrophysics.md) gives

$$
P_\text{out} = 4\pi R^2\,\sigma T^4 ,
$$

with $\sigma = 5.670\times10^{-8}\unit{W\,m^{-2}\,K^{-4}}$. Setting $P_\text{in} = P_\text{out}$, the radius cancels:

$$
T_\text{eq} = \left[\frac{(1-A)\,S}{4\sigma}\right]^{1/4} .
$$

The factor $4$ is the ratio of the emitting area to the intercepting area. The flux falls with the inverse square of distance, $S = S_\oplus\,(1\,\mathrm{au}/d)^2$, where $S_\oplus = 1368\unit{W/m^2}$ is the solar constant at the Earth's mean distance. Substituting,

$$
T_\text{eq} = 278.7\unit K\;(1-A)^{1/4}\left(\frac{1\,\mathrm{au}}{d}\right)^{1/2} .
$$

The constant $278.7\unit K$ is the temperature of a perfectly black, fast-rotating body at $1\unit{au}$. The dimensions check: $S/\sigma$ has units of $\mathrm{K^4}$, so its fourth root is a temperature.

## Albedo, distance and rotation

The two dependences are very different in strength. Distance enters as $d^{-1/2}$: moving from $1$ to $30\unit{au}$ lowers the temperature by a factor $\sqrt{30} = 5.5$. Albedo enters as $(1-A)^{1/4}$, which is gentle at first and steep only near $A = 1$. Raising $A$ from $0$ to $0.3$ costs only $9\%$ of the temperature; raising it from $0.8$ to $0.97$ costs a further $38\%$.

The factor $4$ assumes that the absorbed energy is shared over the whole sphere, which is a fair picture for a fast-rotating planet or one with a thick atmosphere that carries heat to the night side. A slowly rotating body without air behaves differently. At the point directly below the Sun, each square metre absorbs $(1-A)S$ and can only radiate it from the same square metre, so

$$
T_\text{subsolar} = \left[\frac{(1-A)\,S}{\sigma}\right]^{1/4} = \sqrt2\;T_\text{eq} ,
$$

about $41\%$ above the equilibrium value. Real airless bodies lie between the two limits, with hot afternoons and very cold nights. Which limit applies is set by how long the surface takes to cool compared with the length of the day.

![Equilibrium temperature against distance from the Sun on logarithmic axes, for Bond albedos 0, 0.3 and 0.8. Each curve is a straight line falling as the inverse square root of distance; vertical lines mark Venus, Earth, Ceres, Jupiter and Neptune, and a bar at Neptune's distance shows Triton's measured surface temperature of 35 to 40 K, which falls just above the albedo 0.8 curve.](../../../figures/planetary-science/solar-system-overview/equilibrium-temperature-vs-distance.svg)

## How it is tested

Two measurements enter. The albedo is found by comparing the reflected sunlight, integrated over all phase angles and wavelengths, with the sunlight received. The temperature is found from the planet's thermal emission, usually at infrared wavelengths, by fitting a Planck curve or by converting the total infrared power into an *effective temperature*. For a body with no internal heat source, in steady state, the effective temperature and the equilibrium temperature must agree, because the infrared output is then exactly the re-emitted sunlight. A planet whose effective temperature is higher than its equilibrium temperature is emitting more than it absorbs, and therefore has a source of heat inside. This comparison is how an internal heat source, such as the slow cooling of a giant planet, shows itself.

## Worked example: Triton and Venus

Neptune's moon Triton orbits at Neptune's distance from the Sun, $30.06\unit{au}$, and reflects about $80\%$ of the light falling on it. Venus orbits at $0.72\unit{au}$, and its clouds reflect about $70\%$. A dark asteroid at Ceres's distance of $2.77\unit{au}$ reflects only $3$ to $4\%$; take $A = 0.035$.

```python
S, sigma = 1368.0, 5.670e-8                 # W/m^2 at 1 au, W m^-2 K^-4
T1 = (S / (4 * sigma)) ** 0.25              # black body at 1 au
print(f"black body at 1 au: {T1:.1f} K")
for name, A, d in [("Triton", 0.80, 30.06), ("Venus", 0.70, 0.72), ("dark asteroid", 0.035, 2.77)]:
    T = T1 * (1 - A) ** 0.25 / d ** 0.5
    print(f"{name:14s} T_eq = {T:5.1f} K   subsolar = {2**0.5 * T:5.1f} K")
```

```output
black body at 1 au: 278.7 K
Triton         T_eq =  34.0 K   subsolar =  48.1 K
Venus          T_eq = 243.1 K   subsolar = 343.7 K
dark asteroid  T_eq = 166.0 K   subsolar = 234.7 K
```

Triton's measured surface temperature is $35$ to $40\unit K$, among the coldest of any world a spacecraft has visited. The simple balance, with no adjustable parameter, gives $34\unit K$. That is about as close as the model deserves, since the albedo is quoted only as about $80\%$ and the surface is not a perfect emitter. Venus is the opposite case. Its high albedo puts its equilibrium temperature below that of a black body at the Earth's distance, yet its surface is several hundred kelvins hotter. The difference is the greenhouse effect of its deep atmosphere, treated in the page on [exoplanet atmospheres and habitability](../../astrophysics/planetary-systems-and-exoplanets/exoplanet-atmospheres-and-habitability.md) and in later pages on terrestrial greenhouses.

## Limiting cases and checks

At $A = 1$ the planet absorbs nothing and $T_\text{eq} = 0$, as it should; in reality the cosmic background would keep it at about $3\unit K$. At $A = 0$ and $d = 1\unit{au}$ the formula gives the $278.7\unit K$ of a black sphere. Doubling the distance should lower the temperature by $\sqrt2$: from $278.7$ to $197\unit K$, which the curves in the figure show as a straight line of slope $-1/2$ on logarithmic axes. The radius dropped out, so a pebble and a planet at the same distance and albedo have the same equilibrium temperature, which is true as long as both are large compared with the infrared wavelengths they emit.

## Common misconceptions

The equilibrium temperature is not the surface temperature. It is the temperature that the outgoing infrared would have if it came from a blackbody, and on a planet with an atmosphere it is roughly the temperature of the layer from which most infrared escapes to space, high above the ground. Nor is a higher albedo always cooler at the surface: Venus reflects more than the Earth and is far hotter below its clouds. The Bond albedo is also different from the *geometric albedo* quoted for brightness at full phase, which can differ substantially from the Bond value for bodies that scatter light strongly backwards, so using the wrong one biases the result. Finally, the formula assumes steady state; a planet still cooling from its formation, as the giant planets are, radiates more than it absorbs.

## Connections

The balance rests on the [blackbody spectrum and effective temperature](../../astrophysics/radiative-processes/blackbody-radiation-in-astrophysics.md). The run of temperature with distance underlies the split between rocky inner planets and icy outer bodies described in [the architecture of the solar system](architecture-of-the-solar-system.md). Later pages build on it: the greenhouse effect on Venus, Earth and Mars measures how far surfaces exceed $T_\text{eq}$, atmospheric escape compares thermal speeds at this temperature with escape speeds, and the habitable zone is drawn where $T_\text{eq}$ allows liquid water under a suitable atmosphere.
