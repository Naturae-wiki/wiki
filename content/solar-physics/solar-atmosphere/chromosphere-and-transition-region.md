---
id: solar-physics/solar-atmosphere/chromosphere-and-transition-region
title: The chromosphere and transition region
summary: The layer above the photosphere where temperature rises again, its spicules and emission lines, and the steep transition to the corona.
prerequisites: [solar-physics/solar-atmosphere/solar-photosphere]
tags: [solar-physics, sun, chromosphere, transition-region, spicules, emission-lines]
aliases: [cromosfera, regione di transizione solare, spicole]
references:
  - title: "Astronomy 2e, The Structure and Composition of the Sun"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Checked thickness, eclipse history, red colour, helium line of 1868, temperatures, transition region, cool CO clouds, IRIS.
  - title: "Chromosphere"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Chromosphere
    license: CC-BY-SA-4.0
    note: Checked densities at the bottom and top, temperature minimum, H-alpha and Ca II K wavelengths, network, spicule heights and lifetimes.
  - title: "A new view of the solar interface region from the Interface Region Imaging Spectrograph (IRIS)"
    author: B. De Pontieu et al.
    url: https://arxiv.org/abs/2103.16109
    license: CC-BY-4.0
    note: Checked partial ionisation, optically thick non-LTE lines, plasma beta of one near 1000 km, shocks, spicules heated to transition region temperatures.
  - title: "Solar UV and X-ray spectral diagnostics"
    author: G. Del Zanna, H. E. Mason
    url: https://doi.org/10.1007/s41116-018-0015-3
    license: CC-BY-4.0
    note: Checked the gradient of about 2000 K/km, the density of 1e10 per cubic centimetre, the emission measure minimum and the filling factor.
  - title: "Coronal heating by MHD waves"
    author: T. Van Doorsselaere et al.
    url: https://arxiv.org/abs/2012.01371
    license: CC-BY-4.0
    note: Checked the energy need of the chromosphere, 1e3 to 1e4 W/m2, and the conductivity coefficient 1e-11 in SI units.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

For a few seconds at the start and end of a total solar eclipse, when the Moon has just covered the bright disc, a thin red rim shines along its edge. Observers described it in the seventeenth century, and it was later named the **chromosphere**, the "sphere of colour". It is the gas directly above the [photosphere](solar-photosphere.md), normally drowned in the glare from below.

Its colour is less strange than its temperature. Going outwards from the photosphere the gas first cools, as one expects when moving away from a source of heat, to a minimum near $4000\unit K$. Then it warms again, to about $10^4\unit K$ in the chromosphere. Above that, in the **transition region**, the temperature climbs towards a million kelvin, and the first few hundred thousand are gained within a distance that is tiny on the scale of the Sun. The picture to keep in mind is a dense, cool gas and a thin, hot one in contact along a very sharp boundary.

## Density falls while temperature rises

The chromosphere has a definite thickness because it is held by gravity. In [hydrostatic equilibrium](../../astrophysics/stars/stellar-structure.md) $\dd p/\dd z=-\rho g$, where $z$ is height, $p$ pressure, $\rho$ density and $g=274\unit{m/s^2}$ the solar surface gravity. For an ideal gas $p=\rho k_\text BT/(\mu m_\text u)$, with $\mu$ the mean mass per particle in atomic mass units $m_\text u$. If $T$ is roughly uniform, substituting gives

$$
\frac{\dd\rho}{\dd z}=-\frac{\rho}{H},\qquad H=\frac{k_\text BT}{\mu m_\text ug},\qquad \rho=\rho_0e^{-z/H}.
$$

Take $T=6500\unit K$ and $\mu=1.25$, suitable for neutral hydrogen and helium in solar proportions. Then

$$
H=\frac{1.381\times10^{-23}\times6500}{1.25\times1.661\times10^{-27}\times274}=1.58\times10^5\unit m=158\unit{km}.
$$

Tabulated densities fall from about $2\times10^{-4}\unit{kg/m^3}$ at the bottom to $1.6\times10^{-11}\unit{kg/m^3}$ at the top, a factor of $1.25\times10^7$. That is $\ln(1.25\times10^7)=16.3$ scale heights, or $16.3\times158=2580\unit{km}$. Eclipse observations give a thickness of $2000$ to $3000\unit{km}$, so the simple estimate works. Some sources quote $3000$ to $5000\unit{km}$: the upper edge is ragged, and there is no single agreed place to put it.

![Left, the density of a chromosphere at a uniform 6500 K, which drops by a factor of ten million in about 2600 km. Right, the temperature in the transition region computed for a constant downward heat flow of 100 watts per square metre: it passes 100 000 K within 9 km of the base and then rises more and more gently. Heights on the right are counted from the base of the transition region, and the two horizontal scales are different.](../../../figures/solar-physics/solar-atmosphere/chromosphere-transition-region-profile.svg)

## Why the gas can warm up

Heat does not flow by itself from a cooler layer to a hotter one, so the rise needs energy that travels in some other form: waves, or stressed magnetic fields, driven by the convection underneath. The chromosphere needs roughly $10^3$ to $10^4\unit{W/m^2}$. Sunlight leaves the photosphere at $\sigma T_\text{eff}^4=6.3\times10^7\unit{W/m^2}$, so this is at most about one part in six thousand of the Sun's output.

One contribution is easy to picture. A sound wave of speed amplitude $u$ carries an energy flux of about $\rho u^2c_s$, with $c_s$ the speed of sound. If the flux is conserved while $\rho$ falls by a factor of $10^4$, $u$ must grow by $10^2$. Long before that it approaches $c_s$, the crests overtake the troughs, and the wave becomes a shock that turns its energy into heat. Shocks are indeed seen throughout the chromosphere. Magnetic waves, reconnection and friction between ions and neutral atoms contribute too, and their shares are still debated.

The density also explains why a modest input has a large effect. A thin gas radiates through collisions between pairs of particles, so its loss per unit volume goes as $\rho^2$. If the heating per unit volume falls more slowly with height than this, the gas must become a more efficient radiator to stay in balance. Up to about $10^4\unit K$ a small rise in temperature is enough, because it excites and ionises much more hydrogen. This holds the chromosphere on a rough plateau. Once hydrogen is ionised the thermostat fails, and the temperature runs away until another process, conduction, takes over.

## A layer seen in emission lines

Seen beyond the edge of the disc, the chromosphere has little behind it except dark sky. The gas is transparent in the continuum but not in strong lines, so its spectrum consists of bright lines. One of the strongest in visible light is H$\alpha$ at $656.3\unit{nm}$, which gives the red colour. The K line of ionised calcium lies at $393.4\unit{nm}$, and the related pair of ionised magnesium near $280\unit{nm}$ is observed from space. In 1868 a yellow line in this spectrum matched no known element. It was named helium, after the Sun, and helium was found on Earth only in 1895.

On the disc the same lines are mostly dark, but their cores form high up. A filter that passes only the core of H$\alpha$ or calcium K therefore shows the chromosphere in front of the photosphere: a bright **network** around darker cells, and bright patches called plages near sunspots. Interpreting these images takes care. The lines are optically thick, and collisions are too rare to keep the atoms in local thermodynamic equilibrium, so brightness does not translate directly into temperature.

## Spicules

The upper chromosphere is less a layer than a field of jets. **Spicules** are narrow columns of gas that shoot up to heights of about $10\,000\unit{km}$ and fade or fall back within some ten minutes. They cannot be a static atmosphere: even for fully ionised gas at $10^4\unit K$, with $\mu\approx0.6$, the scale height is only $505\unit{km}$. The material has to be thrown. A projectile reaching $h=10^7\unit m$ would need

$$
v=\sqrt{2gh}=\sqrt{2\times274\times10^7}=7.4\times10^4\unit{m/s},
$$

that is $74\unit{km/s}$, and would take $v/g=270\unit s$ to reach the top, or nine minutes for the round trip. The time agrees with the observed one, though real spicules are guided and pushed by magnetic fields and are not simple projectiles. Many vanish from chromospheric images because part of their gas is heated to transition region temperatures.

## The transition region as a conduction front

In a fully ionised gas heat is carried by electrons, and hot electrons are both faster and less often deflected. The heat flux along the magnetic field is therefore strongly temperature dependent:

$$
F=\kappa_0T^{5/2}\frac{\dd T}{\dd z},\qquad \kappa_0\approx10^{-11}\unit{W\,m^{-1}\,K^{-7/2}},
$$

counted positive downwards, from the hot corona. Suppose that $F$ is the same at every height. Since $T^{5/2}\,\dd T=\frac27\,\dd(T^{7/2})$, integrating from a base at $T_0$, $z=0$ gives

$$
T^{7/2}=T_0^{7/2}+\frac{7F}{2\kappa_0}\,z .
$$

Cool plasma conducts badly, so it needs a steep gradient to carry the same flux. Take $F=100\unit{W/m^2}$ as an illustration and $T_0=10^4\unit K$:

- At $10^5\unit K$, $T^{5/2}=3.16\times10^{12}$, so $\dd T/\dd z=100/31.6=3.2\unit{K/m}$, or $3200\unit{K/km}$. Semi-empirical models of the quiet Sun give about $2000\unit{K/km}$.
- The height at which $10^5\unit K$ is reached is $2\kappa_0T^{7/2}/(7F)=9\unit{km}$. For $2\times10^5\unit K$ it is $102\unit{km}$.
- At $10^6\unit K$ the gradient has dropped to $10\unit{K/km}$, and the height is $2.9\times10^4\unit{km}$. This is already the corona. The often quoted thickness of a few tens of kilometres describes only the steep lower part.

The steep part is much thinner than a scale height, so the pressure hardly changes across it. With $p=2n_ek_\text BT$, the electron density $n_e$ must fall as $1/T$. From the measured $10^{16}\unit{m^{-3}}$ at $10^5\unit K$ it would drop to $10^{15}\unit{m^{-3}}$ at $10^6\unit K$, the usual textbook value for the base of the corona. Over the $29\,000\unit{km}$ to that level gravity does count: it lowers the pressure, and with it the density, by a further factor of about two.

**Where the model fails.** If $F$ and $p$ are constant, the emission measure per unit temperature, $n_e^2\,\dd z/\dd T\propto T^{-2}\,T^{5/2}=T^{1/2}$, should keep decreasing towards low temperature. Observations show a minimum near $1.6\times10^5\unit K$ and a steep increase below it. The cool part of the transition region must hold much more gas than a conduction front does, probably in separate small structures with their own heating.

## Common misconceptions

- **"The atmosphere is a set of smooth shells."** The layers are an average. Clouds of carbon monoxide below $4000\unit K$ exist at the same heights as much hotter gas, and transition region emission comes from thin threads that fill less than one per cent of the volume they seem to occupy.
- **"The hot corona heats the chromosphere."** The $100\unit{W/m^2}$ of our example is at least ten times too small. The chromosphere needs more power than the quiet corona above it.
- **"Hotter means brighter."** The chromosphere is hotter than the photosphere and yet almost invisible against it, because it is so thin that it is transparent to most visible light.

## Connections

The magnetic field changes role across these layers. Outside sunspots, gas pressure dominates below roughly $1000\unit{km}$ and magnetic pressure above, so the upper chromosphere is shaped by the field. Beyond the transition region lies the *solar corona*, whose density and heat flow set the position of the boundary computed here. What supplies the energy is the subject of the *coronal heating problem*. The cells of the network are the chromospheric trace of [supergranulation](granulation-and-supergranulation.md).
