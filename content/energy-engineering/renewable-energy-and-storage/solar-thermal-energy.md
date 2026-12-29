---
id: energy-engineering/renewable-energy-and-storage/solar-thermal-energy
title: "Solar thermal energy"
summary: "Flat-plate collectors and their efficiency line, and concentrating plants with their optimal temperature."
prerequisites: [energy-engineering/renewable-energy-and-storage/solar-radiation-on-surfaces, energy-engineering/engineering-heat-transfer/thermal-resistance-networks]
tags: [solar-energy, solar-collector, concentrated-solar-power, efficiency]
aliases: [energia solare termica, collettori solari piani, solare termodinamico a concentrazione]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Concentrated solar power"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Concentrated_solar_power"
    license: CC-BY-SA-4.0
    note: "Checked: receiver efficiency falls with the fourth power of temperature, optimum temperature rising with concentration, trough and tower temperatures, real engines at 50 to 70% of Carnot, storage."
---

A black hose left in the sun gives hot water for a few seconds. It is a complete solar thermal collector: it absorbs sunlight, warms up, and passes the heat to water. Its weakness shows as soon as we want hotter water. The hotter the hose, the more heat it loses to the air, and at some temperature it loses everything it absorbs. Every solar thermal device is a contest between a fixed gain and a loss that grows with temperature. A cover and insulation reduce the loss. Mirrors attack the problem differently: they gather light from a large area onto a small one, so that there is less hot surface to lose heat.

## The efficiency line of a flat collector

A **flat-plate collector** is a dark absorber plate with fluid channels, under a transparent cover and above a layer of insulation. Let $G$ be the irradiance on its plane in $\mathrm{W/m^2}$, found as in [solar radiation on surfaces](solar-radiation-on-surfaces.md). The cover transmits a fraction $\tau$ and the plate absorbs a fraction $\alpha$ of what arrives, so the plate gains $\tau\alpha\,G$ per unit area.

The plate at temperature $T_p$ loses heat to the air at $T_a$ through the cover, the back and the edges. These paths form a [thermal resistance network](../engineering-heat-transfer/thermal-resistance-networks.md), summarised by one overall loss coefficient $U_L$ in $\mathrm{W/(m^2\,K)}$. In the steady state the useful heat per unit area is

$$
q_u = \tau\alpha\,G - U_L\,(T_p - T_a) .
$$

The plate temperature is awkward to measure. The mean temperature $T_m$ of the fluid is easy, being roughly the average of inlet and outlet. Heat passes from plate to fluid through a small resistance $R_f$, in $\mathrm{m^2\,K/W}$, so $T_p = T_m + q_uR_f$. Substituting,

$$
q_u\,(1 + U_LR_f) = \tau\alpha\,G - U_L\,(T_m - T_a) .
$$

Define $F' = 1/(1 + U_LR_f)$, a number slightly below one, and divide by $G$. The **collector efficiency** $\eta = q_u/G$ is

$$
\eta = F'\tau\alpha - F'U_L\,\frac{T_m - T_a}{G} .
$$

Plotted against $x = (T_m - T_a)/G$ this is a straight line. Its intercept $\eta_0 = F'\tau\alpha$ is the optical efficiency, and its slope is $-F'U_L$. Two numbers therefore describe a collector. In reality $U_L$ grows a little with temperature, because part of the loss is radiation, and test reports add a small quadratic term.

![Left: efficiency lines of three collectors with typical chosen constants; the dot is the worked example. Right: ideal efficiency of a concentrating receiver followed by a Carnot engine, against receiver temperature, for concentrations of 50, 500 and 2000. The dots mark the optimal temperatures and the dotted curve is the Carnot efficiency alone.](../../../figures/energy-engineering/renewable-energy-and-storage/collector-lines-and-optimal-temperature.svg)

## Worked example: hot water

Let $\tau\alpha = 0.80$, $U_L = 4.0\unit{W/(m^2\,K)}$ and $R_f = 0.013\unit{m^2\,K/W}$. Then $F' = 1/1.052 = 0.951$, the intercept is $0.760$ and the slope is $-3.80\unit{W/(m^2\,K)}$.

On a clear winter day $G = 800\unit{W/m^2}$, $T_a = 10\unit{^\circ C}$ and the fluid averages $50\unit{^\circ C}$. So $x = 40/800 = 0.050\unit{K\,m^2/W}$ and

$$
\eta = 0.760 - 3.80 \times 0.050 = 0.570 .
$$

A collector of $3.0\unit{m^2}$ delivers $0.570 \times 800 \times 3.0 = 1.37\unit{kW}$. Heating $200\unit{kg}$ of water from $15$ to $55\unit{^\circ C}$ takes $200 \times 4186 \times 40 = 33.5\unit{MJ} = 9.3\unit{kWh}$, or $6.8$ hours at this rate.

**Stagnation.** If the pump stops, no heat is removed, $q_u = 0$, and the plate warms until $T_p - T_a = \tau\alpha\,G/U_L = 160\unit{K}$. At $170\unit{^\circ C}$ ordinary water at atmospheric pressure would boil, so the circuit needs protection.

**Choice of collector.** The left panel compares this collector with two others.

- **No cover**, $\eta = 0.90 - 15x$. It is the best of the three up to $x = 0.0125$, which is $10\unit{K}$ above the air at $800\unit{W/m^2}$. That suits a swimming pool.
- **Evacuated tubes**, $\eta = 0.65 - 1.2x$. The vacuum stops convection, and the line is nearly flat. Its lower intercept, partly due to the gaps between tubes, makes it better than the flat plate only above $x = 0.042$, or $34\unit{K}$ at $800\unit{W/m^2}$.

Flat plates and evacuated tubes usually have a **selective surface**, which absorbs sunlight strongly but emits little infrared. This does not contradict Kirchhoff's law, which links absorption and emission at the same wavelength.

## Concentration and the optimal temperature

To drive a [heat engine](../../thermodynamics/second-law/heat-engines.md) we want a high temperature. Mirrors of aperture $A_a$ send light to a receiver of area $A_r$, and $C = A_a/A_r$ is the **concentration**. The gain is proportional to $A_a$, the loss to $A_r$.

Consider an ideal model. All the direct radiation $G$ falling on the mirrors reaches the receiver. The receiver has absorptance $\alpha$ for sunlight and emissivity $\varepsilon$ in the infrared, and it loses heat only by radiation to surroundings at $T_0$. With $\sigma$ the Stefan-Boltzmann constant, the net heat divided by the solar power $GA_a$ is

$$
\eta_r = \alpha - \frac{\varepsilon\sigma\,(T^4 - T_0^4)}{CG} .
$$

A reversible engine between $T$ and $T_0$ converts the fraction $1 - T_0/T$ of this heat, the [Carnot limit](../../thermodynamics/second-law/carnot-theorem.md). The overall efficiency is $\eta = \eta_r\,(1 - T_0/T)$. The first factor falls with $T$ and the second rises, so there is a maximum. Write $b = \varepsilon\sigma/(CG)$ and $K = \alpha + bT_0^4$, so that $\eta = (K - bT^4)(1 - T_0/T)$. Then

$$
\frac{\dd\eta}{\dd T} = -4bT^3\left(1 - \frac{T_0}{T}\right) + (K - bT^4)\,\frac{T_0}{T^2} = 0 .
$$

Multiply by $T^2/b$ and collect the terms in $T^4$:

$$
4T^5 - 3T_0T^4 = T_0\left(\frac{\alpha\,CG}{\varepsilon\sigma} + T_0^4\right) .
$$

**Numbers.** Take $C = 500$, as in a power tower, with $G = 900\unit{W/m^2}$, $\alpha = 0.95$, $\varepsilon = 0.90$ and $T_0 = 300\unit{K}$. The numerical solution is $T = 961\unit{K}$, or $688\unit{^\circ C}$. There $\eta_r = 0.854$, the Carnot factor is $0.688$ and the product is $0.588$. Without an engine the receiver would stagnate where $\eta_r = 0$, at $1702\unit{K}$.

| $C$ | Optimal $T$ | $\eta$ at the optimum | Stagnation $T$ |
|---|---|---|---|
| 50 | 629 K | 0.41 | 959 K |
| 500 | 961 K | 0.59 | 1702 K |
| 2000 | 1251 K | 0.67 | 2406 K |

The curve is flat near its top. For $C = 500$, working at $800\unit{K}$ instead of $961\unit{K}$ lowers $\eta$ only from $0.588$ to $0.565$. Materials and heat transfer fluids are easier at the lower temperature.

If the real engine reaches a constant fraction of the Carnot efficiency, the optimal temperature does not move, because a constant factor does not shift a maximum. Convection from the receiver does shift it downwards. Mirror losses lower the light received and act like a smaller $C$.

## Real concentrating plants

**Parabolic troughs** focus light on a line and turn about one axis. Their fluid reaches roughly $150$ to $350\unit{^\circ C}$. **Power towers** use a field of mirrors that turn about two axes, and receivers at about $500$ to $1000\unit{^\circ C}$. The heat usually feeds a [Rankine cycle](../thermal-power-and-refrigeration/rankine-cycle.md). Real engines reach about $50$ to $70\%$ of the Carnot efficiency, so the overall figure is well below those in the table.

The advantage over [photovoltaic systems](photovoltaic-systems.md) is storage. Hot molten salt can wait in an insulated tank and make steam after sunset, as discussed under [energy storage](energy-storage.md).

## Checks, mistakes and limits

- **Dimensions.** $U_L(T_m - T_a)/G$ is $\mathrm{[W/(m^2\,K)]\,K/(W/m^2)}$, a pure number.
- **Limits.** At $T = T_0$ the Carnot factor is zero, and at stagnation the useful heat is zero. The optimum must lie between them. For $C \to \infty$ the receiver loss disappears and hotter is always better in this model.
- **Quoting one efficiency for a collector.** The value depends on $x$. The same panel gives $0.76$ when the fluid is at air temperature and $0.57$ in the example.
- **Concentrating diffuse light.** Mirrors with a high $C$ accept light from a narrow cone around the Sun. Under an overcast sky they receive almost nothing, while a flat collector still gets some heat.
- **Unlimited concentration.** The Sun's disc has an angular radius of $0.267^\circ$. In air this limits $C$ to about $1/\sin^2(0.267^\circ) \approx 46\,000$ for a point focus and $1/\sin(0.267^\circ) \approx 215$ for a line focus. Otherwise the receiver could become hotter than the Sun, against the second law.
- **Steady state.** Morning warm-up and passing clouds are left out, so daily output is lower than a sum of steady values.
