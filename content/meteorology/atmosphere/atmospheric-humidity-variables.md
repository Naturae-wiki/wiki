---
id: meteorology/atmosphere/atmospheric-humidity-variables
title: Atmospheric humidity variables
summary: The quantities meteorologists use for water vapour in air (vapour pressure, mixing ratio, specific humidity, relative humidity, dew point and virtual temperature), how they are related and when each is the right one to use.
prerequisites: [energy-engineering/thermal-power-and-refrigeration/psychrometrics, thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation]
tags: [meteorology, humidity, water-vapour, thermodynamics]
aliases: [umidità atmosferica, umidità relativa, punto di rugiada]
references:
  - title: "Chemistry 2e, section 9.3: Stoichiometry of Gaseous Substances, Mixtures, and Reactions"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68752/index.cnxml
    license: CC-BY-4.0
    note: Checked Dalton's law of partial pressures and the table of vapour pressure of water from -10 to 101 degrees Celsius used for the figure and the example.
  - title: "Atmosphere of Earth"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Atmosphere_of_Earth
    license: CC-BY-SA-4.0
    note: Checked the range of water vapour mole fraction (10 ppm to 5 %), the mean molar mass of dry air and that humid air has a lower molar mass.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Water vapour is the one ingredient of air whose amount changes from hour to hour, from about ten parts per million in the coldest air to a few percent in a tropical air mass. Meteorologists need to describe it in several ways because they ask several questions. How much water is there, in a form that stays the same when air rises and expands? How close is the air to condensing? At what temperature would dew or cloud form? How much does the vapour change the air's density? Each question has its own variable. All of them start from the same two facts: water vapour behaves as an ideal gas mixed with dry air, and there is a maximum vapour pressure set by temperature alone. The engineering versions of these quantities appear in *psychrometrics*; this page covers the conventions and approximations of meteorology.

## Vapour pressure and its saturation value

By Dalton's law, the total pressure of moist air is the sum of the partial pressures of dry air and water vapour, $p = p_d + e$. The *vapour pressure* $e$ is the pressure the vapour alone would exert if it filled the volume. It obeys the ideal gas law $e = \rho_v R_v T$, where $\rho_v$ is the vapour density and $R_v = R/M_w = 8.314/0.018015 = 461.5\unit{J/(kg\,K)}$ is the specific gas constant of water vapour.

Air in contact with a flat surface of pure water at temperature $T$ comes into equilibrium when $e$ reaches the *saturation vapour pressure* $e_s(T)$, at which evaporation and condensation balance. It depends on temperature only, not on the presence of air. The [Clausius-Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md), with the vapour treated as ideal and the liquid volume neglected, gives

$$
\frac{\dd e_s}{\dd T} = \frac{L\, e_s}{R_v T^2}
\quad\Rightarrow\quad
e_s(T) = e_s(T_0)\exp\!\left[\frac{L}{R_v}\left(\frac{1}{T_0} - \frac{1}{T}\right)\right],
$$

with $L$ the latent heat of vaporisation, taken constant at $2.50\times10^6\unit{J/kg}$, and $e_s(T_0) = 0.613\unit{kPa}$ at $T_0 = 273.15\unit{K}$. Near $20^\circ\mathrm{C}$ the slope is $L/(R_v T^2) \approx 6.3\,\%$ per kelvin: every degree of warming raises the saturation value by about six percent.

![Saturation vapour pressure of water from minus ten to forty degrees Celsius: dots are tabulated values and the line is the Clausius-Clapeyron formula with constant latent heat, which drifts slightly high at the warm end. The square marks air at 30 degrees Celsius with a vapour pressure of 2.12 kilopascals; moving horizontally to the curve gives its dew point of 18.4 degrees Celsius.](../../../figures/meteorology/atmosphere/saturation-vapour-pressure.svg)

## Mixing ratio and specific humidity

Vapour pressure changes when a parcel expands, even if no water is added. Meteorologists therefore prefer mass ratios, which are conserved as long as vapour neither condenses nor evaporates. The *mixing ratio* $r$ is the mass of vapour per unit mass of dry air, and the *specific humidity* $q$ is the mass of vapour per unit mass of moist air:

$$
r = \frac{\rho_v}{\rho_d}, \qquad q = \frac{\rho_v}{\rho_d + \rho_v} = \frac{r}{1+r}.
$$

Writing each density with its own gas law, $\rho_v = e/(R_v T)$ and $\rho_d = (p-e)/(R_d T)$, the temperature cancels:

$$
r = \varepsilon\,\frac{e}{p - e}, \qquad q = \varepsilon\,\frac{e}{p - (1-\varepsilon)e}, \qquad \varepsilon = \frac{R_d}{R_v} = \frac{M_w}{M_d} \approx 0.622 .
$$

Because $e$ is at most a few percent of $p$, $r \approx q \approx 0.622\,e/p$, and both are usually quoted in grams per kilogram. The saturation mixing ratio $r_s$ follows by putting $e_s$ in place of $e$. It depends on pressure as well as temperature, which is why a parcel lifted to lower pressure has a larger saturation mixing ratio at the same temperature, while the cooling that comes with lifting more than cancels this.

## Relative humidity and dew point

The *relative humidity* is the ratio of the actual to the saturation vapour pressure, $\mathrm{RH} = e/e_s(T)$, usually given in percent. Some definitions use the ratio of mixing ratios, $r/r_s$, instead; since $r \approx 0.622\,e/p$, the two differ only by the small factor $(p-e_s)/(p-e)$. It says how close air is to saturation but not how much water it holds, and it changes whenever temperature changes. The *dew point* $T_d$ is the temperature to which air must be cooled at constant pressure, with no change in its vapour content, for it to become saturated: $e_s(T_d) = e$. Below $0^\circ\mathrm{C}$ the corresponding temperature over ice is the frost point. Unlike relative humidity, the dew point is a direct measure of the moisture content, so it is the better quantity to compare air masses.

## Virtual temperature

Moist air is lighter than dry air at the same temperature and pressure, because a water molecule, 18 g/mol, is lighter than the average dry-air molecule, about 29 g/mol. Rather than carry a variable gas constant, meteorology keeps $R_d$ and defines a *virtual temperature* $T_v$ such that $p = \rho R_d T_v$ for the moist air. Adding the densities, $\rho = (p-e)/(R_d T) + e/(R_v T) = \frac{p}{R_d T}\left[1 - (1-\varepsilon)e/p\right]$, so

$$
T_v = \frac{T}{1 - (1-\varepsilon)\,e/p} \approx T\,(1 + 0.608\,q),
$$

where the second form uses $e/p \approx q/\varepsilon$ and keeps first order in $q$; the coefficient is $(1-\varepsilon)/\varepsilon = 0.608$. $T_v$ is the temperature dry air would need to have the same density as the moist air.

## Worked example: a humid summer afternoon

Air at $30^\circ\mathrm{C}$ and $1000\unit{hPa}$ has a relative humidity of 50 %. From the table, $e_s(30^\circ\mathrm{C}) = 31.8\unit{torr} = 4.24\unit{kPa}$, so $e = 2.12\unit{kPa}$.

```python
p, e = 100.0, 0.5 * 31.8 * 101.325 / 760      # kPa
r = 0.622 * e / (p - e); q = 0.622 * e / (p - 0.378 * e)
Td = 18 + (e * 760 / 101.325 - 15.5) / (16.5 - 15.5)   # table: 15.5 torr at 18 C, 16.5 at 19 C
Tv = 303.15 * (1 + 0.608 * q)
print(f"e = {e:.2f} kPa, r = {1000*r:.1f} g/kg, q = {1000*q:.1f} g/kg")
print(f"dew point = {Td:.1f} C, Tv - T = {Tv - 303.15:.1f} K")
```

```output
e = 2.12 kPa, r = 13.5 g/kg, q = 13.3 g/kg
dew point = 18.4 C, Tv - T = 2.4 K
```

The air holds about 13 g of water per kilogram. Cooled to $18.4^\circ\mathrm{C}$, for instance at night or by lifting, it saturates. The Clausius-Clapeyron formula with constant $L$ gives $18.2^\circ\mathrm{C}$, close to the table. The vapour lowers the air's density as much as a 2.4 K rise in temperature would, which matters for buoyancy: a cloud parcel only a little warmer than its surroundings may be lighter or heavier depending on its moisture.

## Checks and common mistakes

In the dry limit, $e \to 0$ gives $r = q = 0$, $\mathrm{RH} = 0$ and $T_v = T$, as it should; at saturation $\mathrm{RH} = 1$ and $T_d = T$. All the ratios are dimensionless and $T_v$ has units of temperature. A frequent misconception is that air "holds" water like a sponge whose capacity grows with temperature; in fact $e_s$ is a property of water alone and would be the same with no air present. Another is to read relative humidity as a moisture content: desert air at $40^\circ\mathrm{C}$ and 20 % holds more vapour ($e \approx 1.5\unit{kPa}$ from the table) than foggy air at $5^\circ\mathrm{C}$ and 100 % ($e \approx 0.9\unit{kPa}$). Finally, the formulas for $e_s$ here are for a flat surface of pure water; over ice, curved droplets or salty water the saturation value differs, which is central to cloud physics.

## Connections

Water vapour's place in air is described in [composition of the atmosphere](composition-of-the-atmosphere.md), and the pressure that enters $r$ and $q$ is treated in [atmospheric pressure and its measurement](atmospheric-pressure-and-its-measurement.md). Specific humidity differences drive the latent heat flux in the [surface energy balance](surface-energy-balance.md), and the dew point and virtual temperature are the tools of cloud formation and atmospheric stability treated on later pages.
