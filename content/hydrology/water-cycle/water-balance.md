---
id: hydrology/water-cycle/water-balance
title: "Water balance of a catchment"
summary: "The water balance equation linking precipitation, evapotranspiration, runoff and storage change, and the Budyko framework."
prerequisites: [hydrology/water-cycle/hydrological-cycle]
tags: [hydrology, water-balance, catchments]
aliases: [bilancio idrologico, bilancio idrico di bacino, curva di Budyko]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Water balance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Water_balance"
    license: "CC-BY-SA-4.0"
    note: "The equation P = Q + ET + storage change for a basin, and the condition that the basin be closed."
  - title: "Theoretical and empirical evidence against the Budyko catchment trajectory conjecture"
    author: "Nathan G. F. Reaver, David A. Kaplan, Harald Klammler, James W. Jawitz"
    url: "https://hess.copernicus.org/articles/26/1507/2022/hess-26-1507-2022.html"
    license: "CC-BY-4.0"
    note: "Formulas of Budyko (1974) and Fu, water and energy limits, and the objection to moving along one curve."
  - title: "Catchments do not strictly follow Budyko curves over multiple decades, but deviations are minor and predictable"
    author: "M. Ibrahim, M. Coenders-Gerrits, R. van der Ent, M. Hrachowitz"
    url: "https://hess.copernicus.org/articles/29/1703/2025/hess-29-1703-2025.html"
    license: "CC-BY-4.0"
    note: "Tixeront-Fu equation, and the finding that deviations from the curves over decades are mostly minor."
---

Treat a river basin as a bank account. Rain and snow are the deposits. The river at the outlet is one withdrawal, and evaporation, much of it through plants, is the other. Whatever is not withdrawn stays in the account, as soil water, groundwater, snow and lakes. Three of these four entries can be measured or estimated, more or less well, and the fourth follows by subtraction. That simple bookkeeping is the starting point of most of hydrology. A second question is deeper: what decides how the rain is *shared* between river and air? Over many years the answer depends mainly on a contest between two supplies, water and energy.

## The equation

Choose a region with a definite boundary, usually a [drainage basin](../surface-water/drainage-basins.md) of area $A$, bounded by its divide and closed at a gauging station. Let $S$ be the volume of water stored inside, divided by $A$. Conservation of mass, for water of constant density, says that storage changes by inflow minus outflow:

$$
\frac{\dd S}{\dd t} = p + g_\text{in} - e - q - g_\text{out} .
$$

Here $p$, $e$ and $q$ are the rates of precipitation, evapotranspiration and river outflow, and $g_\text{in}$, $g_\text{out}$ those of groundwater crossing the boundary, all per unit area. Integrate over a period, write capital letters for the totals, and assume that the basin is **closed**: no net groundwater exchange, no canals or pipelines across the divide. Then

$$
P = Q + ET + \Delta S .
$$

Every term is a depth, in millimetres over the period. A mean discharge $\bar q_V$ in $\mathrm{m^3/s}$ becomes a depth through $Q = \bar q_V\,t/A$. The ratio $Q/P$ is the **runoff coefficient**.

The storage term is what makes the choice of period matter. Over a day or a season, $\Delta S$ can be as large as the rain or the runoff: snow piles up in winter and leaves in spring. Over many years, the inputs keep adding up while the storage only fluctuates within bounds, so $\Delta S/P \to 0$. Averages over ten or twenty years are commonly used for this reason, though a shrinking glacier or an overpumped aquifer can keep $\Delta S$ from vanishing even then. To reduce $\Delta S$ in annual balances, hydrologists start the **water year** in a season when storage is usually low.

## Worked example: a balance and its error

A basin of $850\unit{km^2}$ receives $P = 900\unit{mm/yr}$ on average over $20$ years, and its river carries $9.1\unit{m^3/s}$. These are illustrative numbers. The runoff depth is

$$
Q = \frac{9.1\times3.156\times10^7}{850\times10^6}\unit{m} = 0.338\unit{m} = 338\unit{mm/yr} .
$$

Neglecting $\Delta S$, $ET = 900 - 338 = 562\unit{mm/yr}$, and the runoff coefficient is $0.38$.

How good is this? Suppose $P$ and $Q$ are each uncertain by $5\%$, with independent errors: $45$ and $17\unit{mm}$. The error of the difference is $\sqrt{45^2 + 17^2} \approx 48\unit{mm}$, or $9\%$ of $ET$. The largest part comes from rainfall, which is why [precipitation measurement](precipitation-measurement.md) deserves so much care. A *systematic* error is worse, since averaging more years does not remove it.

For a single year, storage matters too. If the water table falls by $1\unit{m}$ in material that releases $10\%$ of its volume as water, $\Delta S = -100\unit{mm}$. Ignoring that would underestimate $ET$ by the same $100\unit{mm}$, because the balance is $ET = P - Q - \Delta S$.

## Two limits: water and energy

Let $E_p$ be the **potential evapotranspiration**, the depth that would evaporate if water were always available; it is set mostly by radiation and is discussed under [evapotranspiration](evapotranspiration.md). Over many years, with $\Delta S = 0$, the actual $ET$ obeys two bounds:

- $ET \le P$, the **water limit**: a closed basin cannot evaporate more than it receives;
- $ET \le E_p$, the **energy limit**: it cannot evaporate more than the demand allows.

Divide by $P$ and define the **aridity index** $\phi = E_p/P$ and the **evaporative index** $ET/P$. The bounds become $ET/P \le \min(1, \phi)$, two straight lines in the plane of the figure. In very wet climates, $\phi \to 0$, energy is scarce and $ET \to E_p$. In very dry ones, $\phi \to \infty$, water is scarce and $ET \to P$. The **Budyko hypothesis** is that, between the two extremes, long-term means lie close to a single curve

$$
\frac{ET}{P} = F(\phi), \qquad F(\phi) \to \phi \ \ (\phi\to0), \qquad F(\phi)\to1 \ \ (\phi\to\infty) .
$$

![Evaporative index against aridity index. Dashed lines: the energy limit and the water limit. Solid curves: Budyko's equation and the one-parameter equation of Fu for three values of the parameter. The point is the basin of the worked example.](../../../figures/hydrology/water-cycle/budyko-curve.svg)

Budyko's empirical form is

$$
F(\phi) = \sqrt{\phi\,\tanh\!\left(\frac1\phi\right)\left(1 - e^{-\phi}\right)} .
$$

Why do real basins fall *below* the limits? Because water and energy often do not arrive together. Rain that comes in winter, or in storms too intense to soak in, escapes to the river before it can be evaporated. Soil able to hold water until the warm season reduces this loss. A second form, due to Fu and proposed earlier by Tixeront, condenses such effects into one number $\omega > 1$:

$$
F(\phi) = 1 + \phi - \left(1 + \phi^\omega\right)^{1/\omega} .
$$

With $\omega \to \infty$ it reaches the limits; with $\omega = 1$ it gives no evapotranspiration at all. The value $\omega = 2.6$ lies very near Budyko's curve.

**Check on the example.** With $E_p = 720\unit{mm/yr}$, $\phi = 0.80$. Fu's equation with $\omega = 2.6$ gives $F = 0.614$, so $ET = 552\unit{mm/yr}$, and Budyko's gives $550$. The balance gave $562\pm48$, in agreement.

## How runoff responds to climate

Since $ET = P\,F(\phi)$, long-term runoff is $Q = P\,G(\phi)$ with $G = 1 - F$. Define the **elasticity** $\varepsilon_P$ as the relative change of $Q$ per relative change of $P$. Differentiating, with $\partial\phi/\partial P = -\phi/P$ and $\partial\phi/\partial E_p = \phi/E_p$,

$$
\varepsilon_P = \frac PQ\frac{\partial Q}{\partial P} = 1 - \frac{\phi G'}{G},
\qquad
\varepsilon_{E} = \frac{E_p}{Q}\frac{\partial Q}{\partial E_p} = \frac{\phi G'}{G} .
$$

The two add up to $1$ for any curve $F$. Since $F$ increases with $\phi$, $G' < 0$, so $\varepsilon_P > 1$: runoff amplifies changes of rainfall. For the example, Fu's equation gives $F'(0.8) = 0.468$ and $\varepsilon_P = 1 + 0.8\times0.468/0.386 = 1.97$. A permanent $10\%$ decrease of rain, with $E_p$ and $\omega$ unchanged, would cut runoff by about $19\%$, from $348$ to $281\unit{mm/yr}$ by the full formula.

This use of the curve is debated. It assumes that a basin whose climate changes slides along its own curve with $\omega$ fixed. Reaver and co-workers (2022) argued that neither theory nor data require this. Ibrahim and co-workers (2025), using a large sample of catchments, found that basins do not follow their curves strictly, but that deviations over decades are mostly small. The framework is best seen as a first estimate for long-term means, not as a law for individual years.

## Common mistakes

- **Applying Budyko curves to months or single years.** They neglect storage.
- **Calling the residual a measurement.** $P - Q$ contains the errors of both, any leakage under the divide, and the storage change.
- **Assuming a closed basin.** In [karst](../groundwater/karst-hydrogeology.md), groundwater can cross the surface divide, and $P - Q$ may even exceed $E_p$ or turn negative.
- **Mixing volumes and depths.** Divide by the area first.

The same equation, applied to a lake or a soil column instead of a basin, is the basis of the pages on [lakes](../surface-water/lakes.md) and [soil moisture](../surface-water/soil-moisture-and-the-unsaturated-zone.md).
