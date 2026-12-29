---
id: climate-science/carbon-ocean-and-cryosphere/glaciers-in-a-changing-climate
title: "Mountain glaciers in a changing climate"
summary: "Glacier mass balance as a climate indicator, the worldwide retreat of glaciers, and the response time of glaciers."
prerequisites: [geology/geomorphology/glacier-formation-and-flow]
tags: [climate, cryosphere, glaciers, mass-balance, response-time]
aliases: [bilancio di massa dei ghiacciai, ritiro dei ghiacciai, linea di equilibrio]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Glacier mass balance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Glacier_mass_balance"
    license: "CC-BY-SA-4.0"
    note: "Definitions, equilibrium line, stakes, pits, geodetic and gravity methods; -16 m mean cumulative balance 1980-2012; Storglaciaren -17 m 1946-2006; Easton Glacier retreat 255 m 1990-2005."
  - title: "Retreat of glaciers since 1850"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Retreat_of_glaciers_since_1850"
    license: "CC-BY-SA-4.0"
    note: "5500 Gt lost in 1993-2018, 210 Gt per year; Little Ice Age, slower retreat 1950-1980, acceleration since 1980; human influence as principal driver."
  - title: "Sea level rise"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_level_rise"
    license: "CC-BY-SA-4.0"
    note: "Section on mountain glacier loss: about 200,000 glaciers, under 1% of glacier ice; projected loss by 2100 at 1.5 and 4 degrees and its sea-level equivalent."
---

A glacier is a slow conveyor belt. Snow piles up at the top, turns into ice, flows downhill and melts at the bottom. If the climate is steady, the ice delivered by the flow replaces what melts, and the front stays where it is although the ice in it is always moving. When summers become warmer, more melts than arrives, and the glacier shortens until its remaining, higher part is again in balance with the climate. A glacier therefore keeps a record of temperature and snowfall that anyone can see from the valley. It is a delayed record, though: the front of today answers to the climate of the past decades.

## Mass balance and the equilibrium line

The motion is described in [glacier formation and flow](../../geology/geomorphology/glacier-formation-and-flow.md); here we need the budget. **Accumulation** is all the mass gained, mostly by snowfall and sometimes by avalanches or drifting snow. **Ablation** is all the mass lost, by melting, sublimation and, where the front stands in water, calving. The **specific mass balance** $b$ at a point is accumulation minus ablation over a year. It is expressed in metres of water equivalent (m w.e.), the depth of the layer of water with the same mass: $1\unit{m}$ w.e. is $1000\unit{kg/m^2}$, or about $1.1\unit{m}$ of ice. The balance of the whole glacier, of area $S$, is

$$
B=\int_S b\,\dd S .
$$

Low down the air is warm and $b<0$; high up snow survives the summer and $b>0$. The altitude at which $b=0$ is the **equilibrium line altitude**, $E$. Near it the balance grows roughly in proportion to height,

$$
b(z)=\beta\,(z-E),
$$

where $\beta$, in m w.e. per year per metre of height, is the balance gradient.

This is why the balance, rather than the length, is the direct climate indicator: it answers to the weather of the same year. Temperature falls with altitude, by about $6.5\unit{K}$ per kilometre in the mean [atmosphere](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md). A warming of $1\unit{K}$ with unchanged snowfall thus raises the equilibrium line by something like $1000/6.5\approx150\unit{m}$. This is a first estimate, since melting depends on sunshine, humidity and the reflectivity of the surface as well as on air temperature.

## Length and response time of a simple glacier

Consider a glacier of uniform width $W$, constant slope $s$ (drop per unit length) and constant thickness $h$, measured in water equivalent. Its top is at altitude $z_0$ and its length is $L$, so its mean altitude is $z_0-sL/2$. The volume is $WhL$, and conservation of mass, with the linear balance above, reads

$$
Wh\frac{\dd L}{\dd t}=W\int_0^L\beta\,(z_0-sx-E)\,\dd x=W\beta L\left(z_0-\frac{sL}{2}-E\right).
$$

**Steady state.** The bracket vanishes when the mean altitude equals $E$, that is

$$
L_0=\frac{2(z_0-E)}{s}.
$$

If the equilibrium line rises by $\delta E$, the final change is $\delta L_\infty=-2\,\delta E/s$. Gentle glaciers are the more sensitive ones. If the line rises above $z_0$ no steady length exists, and the glacier disappears.

**Approach to it.** Put $L=L_0+\delta L$ and keep first-order terms:

$$
h\frac{\dd\,\delta L}{\dd t}=\beta L_0\left(-\frac{s}{2}\,\delta L-\delta E\right)
\quad\Longrightarrow\quad
\tau=\frac{2h}{\beta sL_0}.
$$

The balance at the terminus is $b_t=\beta(z_0-sL_0-E)=-\beta sL_0/2$, so that

$$
\tau=\frac{h}{|b_t|}:
$$

the **response time** is the thickness divided by the rate of melting at the front. The change follows $\delta L=\delta L_\infty(1-\mathrm e^{-t/\tau})$. The same combination, with the maximum thickness, is the usual estimate for real glaciers. Thickness changes, uneven width and the time taken by the flow to transmit a disturbance make it reliable only as an order of magnitude.

## Worked example

Take $L_0=5\unit{km}$, $s=0.10$, $h=90\unit{m}$ w.e. (about $100\unit{m}$ of ice) and $\beta=0.0075\unit{yr^{-1}}$, that is, $0.75\unit{m}$ w.e. for every $100\unit{m}$ of height. These are illustrative values.

- Balance at the front: $b_t=-0.0075\times0.10\times5000/2=-1.9\unit{m}$ w.e. per year.
- Response time: $\tau=90/1.875=48$ years.
- Raise the equilibrium line by $50\unit{m}$, which corresponds to about $0.3\unit{K}$: the final retreat is $2\times50/0.10=1000\unit{m}$, a fifth of the length.
- Initial speed of retreat: $1000/48\approx21\unit{m}$ per year.

**Check.** The Easton Glacier in the North Cascades retreated $255\unit{m}$ from 1990 to 2005, or $17\unit{m}$ per year, the same order. After 30 years our glacier has completed $1-\mathrm e^{-30/48}=46\,\%$ of its retreat, so more than half is still to come even if the climate stops changing. This is **committed** retreat.

![(a) Linear mass balance against altitude for the glacier of the example, before and after the equilibrium line rises by 50 m. (b) Length computed from the mass equation of the text, for a rise of 50 m and of 25 m; at the dotted line a little over 60 per cent of the change is complete](../../../figures/climate-science/carbon-ocean-and-cryosphere/glacier-balance-and-length-response.svg)

A review for general readers by the glaciologist Bethan Davies ([AntarcticGlaciers.org](https://www.antarcticglaciers.org/glaciers-and-climate/glacier-response-time/)) describes a wide range: decades for temperate glaciers in wet maritime climates and centuries for cold polar ice caps, in which melting at the edge is slow.

## The worldwide retreat

There are roughly 200,000 glaciers outside the two ice sheets. They hold less than $1\,\%$ of the ice on land, but they are thin and many are close to the melting point, so they react quickly.

The observed history is not a uniform decline. Many glaciers advanced during the Little Ice Age, from about 1550 to 1850 in some regions. They retreated widely until about 1940, and between 1950 and 1980 the retreat slowed and in many cases reversed, while temperatures dipped slightly. Since 1980 it has become faster and nearly general. The glaciers reporting to the World Glacier Monitoring Service lost on average $16\unit{m}$ w.e. from 1980 to 2012, or $0.5\unit{m}$ per year. Storglaciären in Sweden, which has the longest continuous series, lost $17\unit{m}$ between 1946 and 2006.

In total, glaciers away from the ice-sheet margins lost about $5500\unit{Gt}$ in 1993-2018, or $210\unit{Gt}$ per year. Spread over an ocean of $3.62\times10^{14}\unit{m^2}$, $1\unit{mm}$ of water weighs $362\unit{Gt}$, so this is $0.58\unit{mm}$ of [sea level rise](sea-level-rise.md) per year.

As for causes, the retreat up to the early twentieth century probably includes a delayed recovery from the Little Ice Age, a consequence of the response time. For recent decades the assessed conclusion is that human influence is the principal driver. For the future, a 2023 model study found that about a quarter of the glacier mass would be lost by 2100 with a global warming of $1.5\unit{K}$, and nearly half with $4\unit{K}$, adding about $9$ and $15\unit{cm}$ to sea level.

## How it is measured, and common mistakes

In the *glaciological* method, stakes drilled into the ice show how much has melted, and pits give the depth and density of the remaining snow; point values are then extended to the whole surface. The *geodetic* method subtracts two maps of surface height and multiplies the volume by a density. Satellite gravimetry weighs whole mountain regions but cannot separate individual glaciers. The first method follows each year, and the second corrects its accumulated errors.

- **"The glacier flows backwards."** Ice always moves downhill. The front retreats because it melts faster than it is fed.
- **Reading one glacier as the climate.** Glaciers that surge, end in deep water or are covered by debris can advance or retreat for reasons of their own. The signal is in the many that agree.
- **Reading the front as this year's weather.** A front may retreat through a cool, snowy decade because it is still adjusting.
- **Forgetting the density.** A metre of lost ice is $0.9\unit{m}$ w.e., a metre of lost snow far less.

At continental scale discharge into the sea becomes as important as melting, which leads to the [ice sheet mass balance](ice-sheet-mass-balance.md).
