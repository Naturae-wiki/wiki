---
id: hydrology/water-quality/dissolved-oxygen-in-rivers
title: "Dissolved oxygen in rivers"
summary: "Biochemical oxygen demand, reaeration and the Streeter-Phelps oxygen sag curve downstream of a pollution source."
prerequisites: [hydrology/water-quality/water-quality-parameters]
tags: [water-quality, dissolved-oxygen, river-pollution]
aliases: [Ossigeno disciolto nei fiumi, Modello di Streeter-Phelps, Curva a sacco dell'ossigeno]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Streeter–Phelps equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Streeter%E2%80%93Phelps_equation"
    license: "CC-BY-SA-4.0"
    note: "Equation, critical time, ranges of the rates, reaeration formula, temperature factors, mixing, nitrification, history (Ohio River, 1925)."
  - title: "Office of Water Quality Technical Memorandum 2011.03"
    author: "U.S. Geological Survey"
    url: "https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf"
    license: "public-domain"
    note: "Benson and Krause equation for oxygen solubility in fresh water at 1 atm; the values on the page were recomputed from it."
  - title: "Dissolved Oxygen (Techniques and Methods 9-A6.2)"
    author: "U.S. Geological Survey"
    url: "https://pubs.usgs.gov/tm/09/a6.2/tm9a6.2.pdf"
    license: "public-domain"
    note: "Sources and sinks of oxygen in water, dependence of solubility on pressure, temperature and conductivity, supersaturation by photosynthesis."
---

A river breathes through its surface. Oxygen from the air dissolves in the water, and fish, insects and microbes use it. Pour sewage into the river and the microbes multiply on the new food; they use oxygen faster than the surface can supply it, and the concentration falls. Further downstream most of the food has been eaten, the supply catches up and the river recovers. The lowest oxygen is therefore not at the outfall, where the water looks worst, but some way downstream, often a day or more of travel. The dip in the graph of oxygen against distance is called the **oxygen sag**.

## How much oxygen water can hold

Dissolved oxygen (DO) is given in $\mathrm{mg/L}$, which is the same as $\mathrm{g/m^3}$. Water in equilibrium with the air holds the **saturation concentration** $C_s$. It falls as temperature rises:

| Temperature ($^\circ\mathrm{C}$) | 0 | 10 | 20 | 30 |
|---|---|---|---|---|
| $C_s$ ($\mathrm{mg/L}$) | 14.62 | 11.29 | 9.09 | 7.56 |

These values are for fresh water at a pressure of 1 atm. The amount is roughly proportional to pressure, so mountain rivers hold less, and dissolved salt also lowers it. The **oxygen deficit** is $D=C_s-C$, where $C$ is the actual concentration.

A litre of water at $20\,^\circ\mathrm{C}$ holds only about $9\ \mathrm{mg}$ of oxygen, whereas a litre of air holds nearly $280\ \mathrm{mg}$. This scarcity is the reason why a modest amount of organic waste matters.

## Biochemical oxygen demand

The **biochemical oxygen demand** (BOD) is the mass of oxygen, per litre of water, that microbes consume while they decompose the organic matter in it. We call $L$ the demand that is still to be exerted. If the rate of decomposition is proportional to the remaining material, as in a [first-order reaction](../../physical-chemistry/chemical-kinetics/integrated-rate-laws.md),

$$
\frac{\dd L}{\dd t}=-k_1L\quad\Longrightarrow\quad L=L_0e^{-k_1t} .
$$

$L_0$ is the *ultimate* BOD and $k_1$ (in $\mathrm{d^{-1}}$) the deoxygenation rate. The oxygen used up to time $t$ is $L_0-L=L_0(1-e^{-k_1t})$.

The standard test keeps a sample, diluted if necessary, in a closed bottle in the dark at $20\,^\circ\mathrm{C}$ and measures the oxygen lost in five days. The result, $\mathrm{BOD_5}$, is less than $L_0$. With $k_1=0.3\ \mathrm{d^{-1}}$ the ratio is $1-e^{-1.5}=0.78$. Darkness prevents algae from producing oxygen in the bottle.

## The Streeter-Phelps equation

In 1925 H. W. Streeter and E. B. Phelps published a model based on measurements in the Ohio River. Its assumptions are:

- the discharge of waste and the flow of the river are steady, and the waste mixes at once over the whole cross-section;
- each slice of water travels downstream at speed $v$ without mixing with its neighbours (*plug flow*), so distance and time are linked by $x=vt$;
- the only processes are first-order decay of BOD and exchange with the air;
- the gain through the surface, called **reaeration**, is proportional to the deficit, $k_2D$;
- temperature, $k_1$ and $k_2$ are constant, and oxygen never runs out.

Follow one slice. Decay increases the deficit by $k_1L$ and reaeration reduces it by $k_2D$:

$$
\frac{\dd D}{\dd t}=k_1L_0e^{-k_1t}-k_2D .
$$

This is a [linear first-order equation](../../differential-equations/ordinary-differential-equations/first-order-odes.md). Multiply by the integrating factor $e^{k_2t}$:

$$
\frac{\dd}{\dd t}\left(D\,e^{k_2t}\right)=k_1L_0\,e^{(k_2-k_1)t}.
$$

Integrate from $0$ to $t$, with $D=D_0$ at the outfall and $k_1\neq k_2$, and multiply by $e^{-k_2t}$:

$$
D(t)=\frac{k_1L_0}{k_2-k_1}\left(e^{-k_1t}-e^{-k_2t}\right)+D_0e^{-k_2t}.
$$

The first term is the deficit created by the waste, the second the initial deficit being healed.

The worst point is where $\dd D/\dd t=0$. There the differential equation gives directly $D_c=(k_1/k_2)\,L_0e^{-k_1t_c}$. Setting the derivative of the solution to zero gives the time:

$$
t_c=\frac{1}{k_2-k_1}\ln\left[\frac{k_2}{k_1}\left(1-\frac{D_0(k_2-k_1)}{k_1L_0}\right)\right].
$$

If this comes out negative, or the logarithm has a negative argument, the oxygen rises from the outfall onwards and there is no sag.

## The two rates

$k_1$ depends on the waste, and values of $0.05$ to $0.5\ \mathrm{d^{-1}}$ are typical. $k_2$ depends on the river: turbulence renews the water at the surface, and in shallow water each square metre of surface serves a smaller volume. One of several empirical formulas, with $v$ in $\mathrm{m/s}$ and depth $H$ in $\mathrm{m}$, is

$$
k_2=2.148\,v^{0.878}H^{-1.48}\quad(\mathrm{d^{-1}}).
$$

A shallow torrent therefore recovers quickly, and a deep slow river does not. Rates at another temperature $T$ (in $^\circ\mathrm{C}$) follow from $k=k_{20}\,\theta^{\,T-20}$, with $\theta=1.048$ for $k_1$ and $1.024$ for $k_2$. Warming speeds up the consumption more than the supply.

## Worked example

A river at $20\,^\circ\mathrm{C}$ carries $8\ \mathrm{m^3/s}$ with $L=3\ \mathrm{mg/L}$ and $8.5\ \mathrm{mg/L}$ of oxygen. A town discharges $1\ \mathrm{m^3/s}$ with $L=75\ \mathrm{mg/L}$ and $2\ \mathrm{mg/L}$ of oxygen. Conservation of mass gives the mixture:

$$
L_0=\frac{8\times3+1\times75}{9}=11.0\ \mathrm{mg/L},\qquad C_0=\frac{8\times8.5+1\times2}{9}=7.78\ \mathrm{mg/L}.
$$

So $D_0=9.09-7.78=1.31\ \mathrm{mg/L}$. Below the outfall $v=0.4\ \mathrm{m/s}$ and $H=1.5\ \mathrm{m}$, hence $k_2=0.527\ \mathrm{d^{-1}}$; we take $k_1=0.30\ \mathrm{d^{-1}}$. Then

$$
t_c=\frac{1}{0.227}\ln\left[1.757\left(1-\frac{1.31\times0.227}{0.30\times11.0}\right)\right]=2.06\ \mathrm{d},
$$

$$
D_c=\frac{0.30}{0.527}\times11.0\,e^{-0.30\times2.06}=3.37\ \mathrm{mg/L}.
$$

The minimum is $9.09-3.37=5.7\ \mathrm{mg/L}$. It lies $x_c=0.4\times86400\times2.06\approx71\ \mathrm{km}$ downstream, perhaps in another district.

*Check.* At the critical point consumption, $k_1L=0.30\times5.92=1.78$, equals supply, $k_2D_c=0.527\times3.37=1.78\ \mathrm{mg\,L^{-1}d^{-1}}$. After ten days the deficit is down to $0.65\ \mathrm{mg/L}$, so the river does recover.

*A warm spell.* At $28\,^\circ\mathrm{C}$, with the same $L_0$ and $C_0$, the rates become $0.44$ and $0.64\ \mathrm{d^{-1}}$ and $C_s=7.83\ \mathrm{mg/L}$. The minimum drops to $4.5\ \mathrm{mg/L}$ and arrives earlier, after $1.9$ days. Low summer flow would worsen it further by diluting the waste less.

![Oxygen concentration computed with the Streeter-Phelps equation for the worked example at two temperatures. Dotted lines mark saturation, dots the minimum.](../../../figures/hydrology/water-quality/oxygen-sag.svg)

## Limits, measurement and common mistakes

Real rivers have further sources and sinks. Aquatic plants release oxygen by day and consume it at night, so the concentration can exceed saturation in the afternoon and be lowest around dawn: one reading at noon may hide the problem. Mud on the bed consumes oxygen. Bacteria oxidise ammonium to nitrate,

$$
\mathrm{NH_4^+}+2\,\mathrm{O_2}\rightarrow\mathrm{NO_3^-}+\mathrm{H_2O}+2\,\mathrm{H^+},
$$

which takes $64/14=4.6\ \mathrm{g}$ of oxygen per gram of nitrogen. Later models, from the 1960s onwards, add these terms to the same balance.

DO is measured in the river with optical or electrochemical sensors, left in place for days to capture the daily cycle. Mistakes to avoid:

- **Using $\mathrm{BOD_5}$ for $L_0$.** With $k_1=0.3\ \mathrm{d^{-1}}$, as in the example, this would underestimate the demand by $22\%$.
- **Trusting a negative concentration.** If $D_c>C_s$, the formula gives $C<0$. In reality oxygen has run out, decomposition continues without it at a different rate, and the model no longer applies.
- **Looking for the damage at the outfall.** The minimum moves downstream when the flow is faster.
- **Mixing rates in base 10 and base $e$.** Some tables give $k$ for $10^{-kt}$, which must be multiplied by $2.303$.

The velocity and depth come from [river discharge measurement](../surface-water/river-discharge-measurement.md), and the same oxygen budget, with layers in place of distance, governs [lakes](../surface-water/lakes.md). The analogous shortage in the sea is treated in *oxygen minimum zones*.
