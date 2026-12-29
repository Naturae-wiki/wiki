---
id: meteorology/atmosphere/surface-energy-balance
title: Surface energy balance
summary: How the net radiation absorbed by the ground is shared between sensible heat, latent heat of evaporation and heat conducted into the soil, the Bowen ratio that measures the split, and the daily cycle of these fluxes.
prerequisites: [geophysics/climate-and-energy/earths-radiative-balance]
tags: [meteorology, boundary-layer, energy-balance, evaporation]
aliases: [bilancio energetico superficiale, rapporto di Bowen]
references:
  - title: "EOS 314 Physical Oceanography, chapter 3: Surface fluxes"
    author: Klymak
    url: https://github.com/jklymak/Eos314Text/blob/main/Chap03Fluxes.tex
    license: CC-BY-4.0
    note: Checked the global ocean mean fluxes (170 shortwave, 53 net longwave, 16 sensible, 100 latent, about 0.8 W/m2 net) and the role of turbulence and dry air in the turbulent fluxes.
  - title: "The Climate Laboratory: Surface energy balance"
    author: Brian E. J. Rose
    url: https://github.com/brian-rose/ClimateLaboratoryBook/blob/main/courseware/surface-energy-balance.ipynb
    license: CC-BY-4.0
    note: Checked the eddy flux forms of SH and LE, the bulk aerodynamic formulas with a transfer coefficient, the Bowen ratio and the equilibrium Bowen ratio for saturated air.
  - title: "Phase Change and Latent Heat (Physics)"
    author: OpenStax
    url: https://github.com/openstax/osbooks-physics/blob/56e71824e73e371c0d20eb68a77611aa438b5f89/modules/m54292/index.cnxml
    license: CC-BY-4.0
    note: Checked the latent heat of vaporisation of water at 100 degrees Celsius, 2256 kJ/kg.
  - title: "Incorporating the effect of heterogeneous surface heating into a semi-empirical model of the surface energy balance closure"
    author: Wanner, Calaf, Mauder
    url: https://arxiv.org/abs/2111.13234
    license: CC-BY-4.0
    note: Checked that eddy covariance measurements systematically underestimate the turbulent fluxes, so the measured surface energy balance does not close.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The ground is where most sunlight that gets through the atmosphere is absorbed, but it cannot keep that energy. A thin surface has almost no heat capacity, so whatever radiation it gains must leave again almost at once by other routes: by warming the air in contact with it, by evaporating water, or by conducting heat down into the soil or the sea. How the energy is shared between these routes decides whether an afternoon is hot and dry or muggy, whether clouds build, and how fast a field dries. The surface energy balance is the bookkeeping of that split. It is the lower boundary condition for every weather and climate model, and the place where [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md) meets the turbulent air.

## The balance equation

Treat the surface as a layer so thin that it stores no energy. Then the energy flowing in per unit area must equal the energy flowing out:

$$
R_n = H + LE + G .
$$

Here $R_n$ is the net radiation, the absorbed shortwave minus the net longwave loss, $R_n = (1-\alpha)S_\downarrow + L_\downarrow - L_\uparrow$, with $\alpha$ the surface albedo, $S_\downarrow$ the incoming solar radiation and $L_\downarrow$, $L_\uparrow$ the downward and upward longwave radiation. $H$ is the *sensible* heat flux, carried into the air by conduction and turbulence when the surface is warmer than the air; $LE$ is the *latent* heat flux, the evaporation rate $E$ in $\mathrm{kg\,m^{-2}\,s^{-1}}$ times the latent heat of vaporisation $L$; and $G$ is the ground (or ocean) heat flux into the medium below. All terms are in $\mathrm{W/m^2}$. The sign convention here makes $R_n$ positive when the surface gains radiation and $H$, $LE$, $G$ positive when they carry energy away from the surface. Dimensionally every term is a power per area, $[M][T]^{-3}$, which is a quick check on any formula for them.

In practice a residual is often added for storage in a vegetation canopy or for heat used by photosynthesis, both usually small, and for horizontal advection of warm or dry air, which can be large near coasts or irrigated fields.

## Where the fluxes come from

The turbulent fluxes are driven by differences between the surface and the air above. The bulk aerodynamic formulas express them as

$$
H = \rho c_p C_H U (T_s - T_a), \qquad LE = \rho L C_E U (q_s - q_a),
$$

where $\rho$ is the air density, $c_p$ its specific heat, $U$ the wind speed, $T_s$ and $T_a$ the surface and air temperatures, $q_s$ and $q_a$ the specific humidities at the surface and in the air, and $C_H$, $C_E$ dimensionless transfer coefficients that depend on surface roughness and stability. The formulas say what intuition suggests: wind and turbulence speed up both fluxes, and dry air over a wet surface evaporates water quickly. Over the ocean the largest latent losses occur where cold, dry continental air blows over warm currents.

The ratio of the two turbulent fluxes is the **Bowen ratio**,

$$
\beta = \frac{H}{LE}.
$$

If heat and water vapour are carried by the same eddies, the transfer coefficients cancel and $\beta = (c_p/L)(\Delta T/\Delta q)$ across the same height interval. Using vapour pressure $e$ instead of specific humidity, $q \approx 0.622\,e/p$, this becomes

$$
\beta = \gamma \frac{\Delta T}{\Delta e}, \qquad \gamma = \frac{c_p\, p}{0.622\, L},
$$

where $\gamma$ is the psychrometric constant. Combining with the balance equation gives the partition directly:

$$
LE = \frac{R_n - G}{1+\beta}, \qquad H = \frac{\beta\,(R_n - G)}{1+\beta}.
$$

A wet surface, with plenty of water to evaporate, has a small $\beta$; a dry one has a large $\beta$ and heats the air instead. The ground flux $G$ follows Fourier's law in the soil, $G = -k\,\partial T/\partial z$, and is the only one of the three that is not turbulent.

## Measuring the terms

Net radiation is measured with a net radiometer, which compares the radiation arriving from above and below in both shortwave and longwave bands. The ground flux is measured with heat-flux plates buried a few centimetres down, corrected for the heat stored in the soil above them. The turbulent fluxes are harder. The Bowen ratio method measures temperature and humidity at two heights on a mast, computes $\beta$ from the differences and then uses the partition formulas above. The eddy covariance method measures the vertical wind $w$ and temperature many times a second with a sonic anemometer and computes $H = \rho c_p \overline{w'T'}$ directly from the correlated fluctuations, and similarly for water vapour. When the four terms are measured independently, the sum $H + LE + G$, with the turbulent fluxes from eddy covariance, systematically falls short of $R_n$, the energy-balance closure problem, a reminder that these numbers carry real uncertainty.

## Worked example: a clear midday over grass

The values here are invented for illustration but typical of a moist pasture at midday. Net radiation is $R_n = 500\unit{W/m^2}$ and the soil takes $G = 50\unit{W/m^2}$. Between 0.5 m and 2 m the temperature falls by $\Delta T = 1.0\unit{K}$ and the vapour pressure by $\Delta e = 0.25\unit{kPa}$. Take $c_p = 1004\unit{J/(kg\,K)}$, $p = 101.3\unit{kPa}$ and $L = 2.45\times10^6\unit{J/kg}$, a value for about $20^\circ\mathrm{C}$ that lies between the $2.5\times10^6\unit{J/kg}$ often used near $0^\circ\mathrm{C}$ and $2.256\times10^6\unit{J/kg}$ at $100^\circ\mathrm{C}$.

```python
cp, p, L = 1004.0, 101.3e3, 2.45e6
gamma = cp * p / (0.622 * L)                  # Pa/K
beta = gamma * 1.0 / 250.0                    # dT = 1.0 K, de = 250 Pa
Rn, G = 500.0, 50.0
LE = (Rn - G) / (1 + beta); H = Rn - G - LE
E = LE / L                                    # kg m^-2 s^-1 = mm of water per s
print(f"gamma = {gamma:.1f} Pa/K, beta = {beta:.2f}")
print(f"LE = {LE:.0f} W/m2, H = {H:.0f} W/m2, E = {E*3600:.2f} mm/h")
```

```output
gamma = 66.7 Pa/K, beta = 0.27
LE = 355 W/m2, H = 95 W/m2, E = 0.52 mm/h
```

Almost four fifths of the available energy goes into evaporation. Since a kilogram of water spread over a square metre is a layer 1 mm deep, the grass loses about half a millimetre of water an hour; if this midday rate held for six hours it would remove about 3 mm. With the same radiation over dry sand, where $\Delta e$ is tiny and $\beta$ might be 5, the same formulas give $LE = 75\unit{W/m^2}$ and $H = 375\unit{W/m^2}$: the air above heats strongly, which is why deserts are hot.

## Checks and limiting cases

The global ocean average provides a check on the bookkeeping. Averaged over the ocean, about $170\unit{W/m^2}$ of sunlight is absorbed and the net longwave loss is $53\unit{W/m^2}$, so $R_n \approx 117\unit{W/m^2}$. The sensible and latent losses are $16$ and $100\unit{W/m^2}$, which leaves $1\unit{W/m^2}$ for $G$, consistent with the estimated net uptake of about $0.8\unit{W/m^2}$ that is warming the ocean. The ocean Bowen ratio is $16/100 \approx 0.16$: evaporation dominates, as expected for a wet surface.

Two limits frame the problem. For a perfectly dry surface, $LE = 0$, $\beta \to \infty$ and all available energy becomes sensible heat. For a wet surface over which the air has come into equilibrium with it, so that the air at every level is saturated, the vapour pressure difference is fixed by the temperature difference, $\Delta e = s\,\Delta T$, and $\beta$ approaches the equilibrium value $\gamma/s$, where $s = \dd e_s/\dd T$ is the slope of the saturation vapour pressure curve; because $s$ grows with temperature, warm wet surfaces put an even larger share into evaporation.

## The daily cycle

On a clear day $R_n$ follows the Sun: it rises from slightly negative values at dawn to a peak near solar noon and becomes negative again in the evening, when the surface keeps radiating in the longwave but receives no sunlight. The turbulent fluxes follow $R_n$ with large positive values by day. At night, with $R_n$ negative, the signs reverse: the cooling surface draws heat from the soil ($G < 0$) and from the air ($H < 0$), and dew may form, which is a negative $LE$. The ground flux tends to peak somewhat earlier than the turbulent fluxes, because the top of the soil warms first, while turbulence keeps growing into the afternoon.

![Idealised daily cycle on a clear day over moist grass, from a simple model with peak net radiation 500 watts per square metre, a ground flux one tenth of net radiation and a daytime Bowen ratio of 0.3: latent heat takes most of the energy by day, and at night the negative net radiation is supplied by heat from the air and soil.](../../../figures/meteorology/atmosphere/surface-energy-daily-cycle.svg)

## Common misconceptions

The ground is not mainly heated by the air above it; on a sunny day the reverse holds, and the air is heated from below by the sensible flux. Evaporation does not need the water to be hot: it is driven by the energy supply and the humidity difference, which is why cold, dry winds over warm water cause the largest latent losses. A surface energy balance is not the same as the top-of-atmosphere radiative balance: the global surface balance includes large turbulent fluxes that do not appear at the top. And a high Bowen ratio says that the surface is dry, not that it receives more radiation.

## Connections

The balance builds on the radiation budget of the [radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md) page and on the moisture variables of [atmospheric humidity variables](atmospheric-humidity-variables.md). The sensible flux $H$ is what heats and deepens the daytime mixed layer described on *The atmospheric boundary layer*, and the latent flux supplies the water vapour that later condenses in clouds, releasing the same energy higher up. The temperature of the air measured by a screen thermometer, discussed in [air temperature and its measurement](air-temperature-and-its-measurement.md), is itself a result of this balance.
