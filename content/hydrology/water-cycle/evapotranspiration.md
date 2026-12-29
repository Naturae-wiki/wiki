---
id: hydrology/water-cycle/evapotranspiration
title: "Evapotranspiration"
summary: "Transpiration and interception by vegetation, potential and actual evapotranspiration, and the Penman-Monteith equation."
prerequisites: [hydrology/water-cycle/evaporation-from-open-water, botany/plant-physiology/transpiration-and-cohesion-tension]
tags: [hydrology, evapotranspiration, penman-monteith, water-balance]
aliases: [evapotraspirazione, evapotraspirazione potenziale, equazione di Penman-Monteith]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Evapotranspiration"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Evapotranspiration"
    license: "CC-BY-SA-4.0"
    note: "Definition, three-fifths to three-quarters of land precipitation, potential and actual rates, lysimeter, water and energy balance methods."
  - title: "Penman–Monteith equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Penman%E2%80%93Monteith_equation"
    license: "CC-BY-SA-4.0"
    note: "The equation, psychrometric constant 66 Pa/K, FAO 56 reference crop and formula, crop coefficients, errors from -9 to 40%, Priestley-Taylor factor 1.26."
---
A field of maize loses water in two ways. Some evaporates from wet soil and wet leaves, as it would from a puddle. The rest is drawn up from the soil by roots and leaves the plant as vapour through its stomata. From above the field the two streams of vapour are hard to tell apart, and the water balance needs only their sum. That sum is **evapotranspiration**, written $ET$. It is a large term: globally, between about three-fifths and three-quarters of the precipitation on land is estimated to return to the air in this way.

## Three paths and one unit

- **Soil evaporation** comes from the top of the soil and falls quickly once the surface has dried.
- **Transpiration** passes through the plant, as described in [Transpiration and cohesion-tension](../../botany/plant-physiology/transpiration-and-cohesion-tension.md). Roots reach water that surface evaporation cannot, so it can continue long after rain.
- **Interception loss** is rain caught by leaves and stems that evaporates without reaching the ground.

Transpiration tends to dominate where vegetation is dense.

$ET$ is expressed as a depth of liquid water per unit time, for example $\mathrm{mm/day}$. One millimetre is one litre, or about $1\ \mathrm{kg}$, on each square metre. Evaporating it at $20\ ^\circ\mathrm{C}$ takes $\lambda = 2.45\ \mathrm{MJ/kg}$, so $1\ \mathrm{mm/day}$ corresponds to a mean energy flux of

$$
\frac{2.45\times10^6}{86\,400} = 28.4\ \mathrm{W/m^2} .
$$

This double identity, as a flux of water and as a flux of energy $\lambda E$, is the key to calculating it.

## Potential, reference and actual

**Potential evapotranspiration** is the rate that a given vegetated surface would have if water were amply available. It measures the *demand* of the atmosphere: radiation, dry air and wind all raise it. **Actual evapotranspiration** is what really occurs, and is lower when the soil cannot supply the demand. Over the year, the comparison of the two with precipitation underlies the Budyko framework of the [water balance](water-balance.md).

The word "potential" is ambiguous unless the surface is named. Agronomists therefore use **reference evapotranspiration** $ET_0$, the rate from an extensive, well-watered grass $0.12\ \mathrm{m}$ tall, with albedo $0.23$ and a fixed surface resistance of $70\ \mathrm{s/m}$. A crop with ample water then has $ET = K_c\,ET_0$, where the **crop coefficient** $K_c$ depends on the species and its stage of growth. A further factor reduces the rate when the crop is short of water.

## Deriving the Penman-Monteith equation

Treat the canopy as one "big leaf" at temperature $T_s$. The air at a reference height has temperature $T_a$ and vapour pressure $e_a$. Two resistances, in $\mathrm{s/m}$, oppose the flow of vapour. The **surface resistance** $r_s$ represents the path through the [stomata](../../botany/plant-physiology/stomata.md), where the air inside is saturated at $T_s$. The **aerodynamic resistance** $r_a$ represents the turbulent air above; wind and a rough canopy make it smaller. Heat meets only $r_a$. With air density $\rho$, specific heat $c_p$ and psychrometric constant $\gamma \approx 66\ \mathrm{Pa/K}$,

$$
H = \rho c_p\,\frac{T_s - T_a}{r_a}, \qquad
\lambda E = \frac{\rho c_p}{\gamma}\,\frac{e_s(T_s) - e_a}{r_a + r_s} .
$$

The energy balance adds a third equation. Net radiation $R_n$ minus the heat flux into the ground $G$ is the available energy $A$, which feeds both:

$$
A = R_n - G = H + \lambda E .
$$

The surface temperature is rarely known, so we eliminate it. Assume steady conditions, no storage of heat in the canopy, and a difference $T_s-T_a$ small enough to treat the saturation curve as a straight line of slope $\Delta$, given by the [Clausius-Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md):

$$
e_s(T_s) \approx e_s(T_a) + \Delta\,(T_s - T_a) .
$$

1. From $H = A - \lambda E$, the temperature difference is $T_s - T_a = (A-\lambda E)\,r_a/(\rho c_p)$.
2. Call $\delta e = e_s(T_a) - e_a$ the vapour pressure deficit of the air. Insert both expressions into the vapour equation and multiply by $\gamma(r_a+r_s)$:

$$
\lambda E\,\gamma\,(r_a + r_s) = \rho c_p\,\delta e + \Delta\,(A - \lambda E)\,r_a .
$$

3. Collect $\lambda E$ and divide by $r_a$:

$$
\lambda E = \frac{\Delta\,(R_n - G) + \rho c_p\,\delta e/r_a}{\Delta + \gamma\,(1 + r_s/r_a)} .
$$

The first term of the numerator is the supply of energy, the second the drying power of the air. **Limit:** with $r_s = 0$ the formula becomes the Penman equation for a wet surface, met in [Evaporation from open water](evaporation-from-open-water.md).

## Worked example: a summer day on grass

Take $T_a = 20\ ^\circ\mathrm{C}$, for which $e_s = 2338\ \mathrm{Pa}$ and $\Delta = 145\ \mathrm{Pa/K}$. Relative humidity is $60\%$, so $\delta e = 0.40\times2338 = 935\ \mathrm{Pa}$. Net radiation is $14\ \mathrm{MJ/m^2}$ per day, or $162\ \mathrm{W/m^2}$, and $G \approx 0$ over a day. Use $\rho c_p = 1206\ \mathrm{J/(m^3\,K)}$, $r_s = 70\ \mathrm{s/m}$ and, for a wind of $2\ \mathrm{m/s}$, $r_a = 103\ \mathrm{s/m}$.

- Energy term: $144.7\times162.0 = 23\,450$.
- Aerodynamic term: $1206\times935/103 = 10\,950$.
- Denominator: $144.7 + 66(1+70/103) = 255.6\ \mathrm{Pa/K}$.

Hence $\lambda E = 34\,400/255.6 = 135\ \mathrm{W/m^2}$, or $4.7\ \mathrm{mm/day}$.

**Checks.** The radiation alone could evaporate $162/28.4 = 5.7\ \mathrm{mm/day}$, so the result uses 83% of it. The FAO 56 formula, the standard simplification for $ET_0$, reads

$$
ET_0 = \frac{0.408\,\Delta(R_n-G) + \dfrac{900}{T}\,\gamma\,u_2\,\delta e}{\Delta + \gamma(1+0.34\,u_2)} ,
$$

with $T$ in kelvins, $u_2$ the wind speed at $2\ \mathrm{m}$ in $\mathrm{m/s}$, radiation in $\mathrm{MJ/m^2}$ per day and pressures in $\mathrm{kPa}$. It gives $(0.827+0.379)/0.2556 = 4.7\ \mathrm{mm/day}$. Agreement is expected: its $0.34\,u_2$ is $70/r_a$, which is where our value of $r_a$ came from.

## Forests, wet leaves and stomata

![Computed latent heat flux against surface resistance for available energy 400 watts per square metre, air at 20 degrees Celsius and a vapour pressure deficit of 935 pascals. The rough canopy (solid) falls from 810 at zero resistance to 196 at 100 seconds per metre. The smooth canopy (dashed) falls only from 328 to 250. The curves cross near 62 seconds per metre](../../../figures/hydrology/water-cycle/evapotranspiration-and-surface-resistance.svg)

The figure compares a rough, forest-like canopy ($r_a = 10\ \mathrm{s/m}$) with a smooth, grass-like one ($r_a = 100\ \mathrm{s/m}$); the values are illustrative.

When leaves are dry, the rough canopy is controlled by its stomata. Raising $r_s$ from $100$ to $200\ \mathrm{s/m}$ cuts its rate by 43%, but that of the smooth canopy by only 19%, because there the available energy is the main limit.

When leaves are wet, $r_s \approx 0$ and the rough canopy evaporates very fast. The calculated $810\ \mathrm{W/m^2}$ exceeds the available energy: $H$ is negative, and the air supplies the difference as heat. Even with no radiation and air close to saturation ($\delta e = 100\ \mathrm{Pa}$), the formula gives $57\ \mathrm{W/m^2}$, or $0.08\ \mathrm{mm}$ each hour. This is why interception can be a substantial loss in forests that are often wetted.

## Measuring and estimating

- A **weighing lysimeter** is a block of soil and plants on a balance. The loss of mass, corrected for rain and drainage, is $ET$ over a small area.
- The **catchment balance** gives $ET = P - Q - D - \Delta S$, from precipitation, streamflow, deep drainage and change of storage. Errors in every term end up in $ET$.
- The **energy balance** gives $\lambda E = R_n - G - H$. Some satellite methods apply it pixel by pixel.

Formulas carry errors too. Differences between Penman-Monteith and other methods, including direct measurement, are reported from $-9$ to $40\%$. When only radiation and temperature are known, the Priestley-Taylor formula replaces the drying term with a factor of $1.26$ on the energy term; it is meant for extensive, well-watered surfaces.

## Common mistakes

- **"Potential evapotranspiration is what the plants lose."** In a dry season the actual rate can be a small fraction of it.
- **"Transpiration must be added to $ET$."** It is already part of it, like soil evaporation; adding it again counts water twice.
- **"Evaporation cannot exceed net radiation."** Over a wet rough canopy, or an irrigated field in dry surroundings, heat from the air can add to it.
- **Mixing units.** The coefficient $0.408$ is $1/2.45$ and works only with radiation in $\mathrm{MJ/m^2}$ per day.

Between rains, the water that feeds $ET$ comes from the store described in [Soil moisture and the unsaturated zone](../surface-water/soil-moisture-and-the-unsaturated-zone.md).
