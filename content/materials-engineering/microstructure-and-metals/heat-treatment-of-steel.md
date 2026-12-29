---
id: materials-engineering/microstructure-and-metals/heat-treatment-of-steel
title: "Heat treatment of steel"
summary: "Annealing, quenching and tempering, martensite and bainite, transformation diagrams and hardenability."
prerequisites: [materials-engineering/microstructure-and-metals/iron-carbon-phase-diagram, materials-engineering/microstructure-and-metals/phase-transformation-kinetics]
tags: [steel, heat-treatment, martensite, tempering, hardenability]
aliases: ["trattamenti termici degli acciai", "tempra e rinvenimento", "bonifica", "temprabilità"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Martensite"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Martensite
    license: CC-BY-SA-4.0
    note: "Checked: diffusionless change of fcc austenite to supersaturated tetragonal martensite, Ms and Mf, lower density than austenite, 6 to 10 % retained austenite in eutectoid steel, tempering."
---

Two bars cut from the same steel can be very different: one soft enough to machine easily, the other hard enough to cut the first. They have the same composition. What differs is how they were cooled from red heat. In hot steel the carbon is dissolved in austenite. If cooling is slow, the carbon has time to move out and form plates of cementite. If cooling is fast, the carbon is trapped and the crystal changes shape around it, giving a hard phase called martensite. **Heat treatment** is the choice of heating, holding and cooling that produces the structure wanted for the job.

## Three structures from one austenite

Nearly every hardening treatment starts by **austenitising**: heating above the $A_3$ line of the [iron-carbon diagram](iron-carbon-phase-diagram.md), or just above $A_1$ for steels richer than the eutectoid, and holding until the carbon is dissolved. What follows depends on where the cooling path goes on the transformation diagram, whose C-shape is explained by the [kinetics of phase transformations](phase-transformation-kinetics.md).

- **Pearlite** forms at the higher temperatures, by diffusion of carbon over short distances. The lower the temperature, the finer the plates and the harder the steel.
- **Bainite** forms at lower temperatures, above the martensite range. It consists of fine ferrite plates or laths with very small carbides, and it can combine good strength and toughness.
- **Martensite** forms when austenite is cooled so fast that it misses the nose of the curve. Below the **martensite start temperature** $M_s$ the fcc lattice shears into a body-centred one without diffusion. The carbon stays in the gaps and stretches the cell along one axis, making it tetragonal. The trapped carbon and a very high density of dislocations block slip, as in the [strengthening of metals](strengthening-of-metals.md).

![Left: sketch of an isothermal transformation diagram for a eutectoid steel; the solid curve marks the start of transformation and the broken one the end. Path 1 is a rapid quench to martensite, path 2 a quench to 340 °C followed by a hold that gives bainite, and path 3 slow cooling that gives pearlite. Right: fraction of martensite against the temperature reached, computed for the two steels of the text; dots mark 20 °C.](../../../figures/materials-engineering/microstructure-and-metals/cooling-paths-and-martensite-fraction.svg)

The usual treatments can be read as paths on this diagram. **Full annealing** cools slowly in the furnace and gives coarse pearlite with ferrite, soft and easy to machine. **Normalising** cools in still air and gives finer grains and pearlite, so a somewhat stronger steel. **Quenching** cools in water, oil, polymer solution or gas to obtain martensite. **Austempering** stops the quench above $M_s$ and holds until bainite has formed.

## How much martensite forms

Without diffusion, time matters little: the fraction depends mainly on the lowest temperature reached. Suppose that each small drop $-\dd T$ below $M_s$ transforms a fixed proportion $\alpha$ of the austenite that is left. With $f$ the martensite fraction,

$$
\dd f = -\alpha\,(1 - f)\,\dd T .
$$

Separate the variables and integrate from $M_s$, where $f = 0$, down to $T$: $-\ln(1 - f) = \alpha(M_s - T)$, so

$$
f = 1 - e^{-\alpha(M_s - T)}, \qquad \alpha \approx 0.011\unit{K^{-1}} .
$$

This is the **Koistinen-Marburger equation**, with $\alpha$ fitted to plain carbon steels. For $M_s$ a much used fit, due to Andrews, is

$$
M_s = 539 - 423\,\mathrm{C} - 30.4\,\mathrm{Mn} - 17.7\,\mathrm{Ni} - 12.1\,\mathrm{Cr} - 7.5\,\mathrm{Mo} ,
$$

in degrees Celsius, with contents in percent by mass. Carbon has by far the strongest effect.

**Example.** A steel with $0.40\%$ C, $0.85\%$ Mn, $1.0\%$ Cr and $0.20\%$ Mo has $M_s = 330^\circ\mathrm{C}$. After a full quench to $20^\circ\mathrm{C}$,

$$
f = 1 - e^{-0.011\cdot310} = 0.967 ,
$$

and $3.3\%$ of **retained austenite** remains. For $0.80\%$ C and $0.30\%$ Mn the fit gives $M_s = 191^\circ\mathrm{C}$, and $15\%$ is retained. Cooling on to $-80^\circ\mathrm{C}$ would reduce this to $5\%$. The second result is rough. The fit for $M_s$ is meant mainly for steels with less carbon, and measured values for eutectoid steel are nearer $6$ to $10\%$. The trend is reliable: more carbon leaves more soft austenite.

## Tempering

Fresh martensite with a medium or high carbon content is too brittle for most uses. It also contains large internal stresses, because it is less dense than austenite and the surface transforms before the core. **Tempering** reheats it, below $A_1$. Carbon leaves the strained lattice and forms fine carbides. Hardness normally falls and toughness normally rises as temperature and time increase.

Time and temperature can be exchanged. Suppose that a given hardness is reached when a thermally activated process has gone a fixed distance, at a rate $A\,e^{-Q/(RT)}$. Then the time needed satisfies $t\,A\,e^{-Q/(RT)} = \text{constant}$, and absorbing the constant in $A$ and taking logarithms to base 10,

$$
\log_{10}t + \log_{10}A = \frac{Q}{RT\ln10}
\quad\Rightarrow\quad
T\left(C + \log_{10}t\right) = \frac{Q}{R\ln10} = P .
$$

If $C = \log_{10}A$ is the same for all hardness levels while $Q$ varies, each hardness corresponds to one value of the **Hollomon-Jaffe parameter** $P$. With $T$ in kelvin and $t$ in hours, $C \approx 20$ is common for steels.

**Example.** One hour at $600^\circ\mathrm{C}$ gives $P = 873.15\cdot20 = 17\,463$. The time at $550^\circ\mathrm{C}$ for the same hardness follows from $\log_{10}t = 17\,463/823.15 - 20 = 1.215$, so $t = 16\unit{h}$. At $650^\circ\mathrm{C}$ it is $0.083\unit{h}$, or $5\unit{min}$. Temperature has to be controlled much more closely than time.

## Hardenability: how deep the hardness goes

A quench cools the surface directly, while the core must wait for heat to flow out. If the core cools too slowly, it becomes pearlite or bainite. **Hardenability** is the ability to form martensite at depth, at slow cooling rates. It is not the same as hardness: the *highest hardness* of martensite is set mainly by carbon, while its *depth* is set by carbon, the alloying elements and the austenite grain size. Manganese, chromium, molybdenum and nickel delay pearlite and move the nose to longer times.

To estimate cooling, treat a long bar of diameter $D$ as having one uniform temperature, with density $\rho$, specific heat $c$ and surface heat transfer coefficient $h$. Heat lost through the area $A$ equals the fall in stored heat, $\rho cV\,\dd T/\dd t = -hA(T - T_b)$, with $V/A = D/4$ and $T_b$ the bath temperature. The time to go from $800$ to $500^\circ\mathrm{C}$ is

$$
t_{8/5} = \frac{\rho cD}{4h}\,\ln\frac{800 - T_b}{500 - T_b} .
$$

Take $\rho = 7800\unit{kg/m^3}$, an average $c = 650\unit{J/(kg\,K)}$, $T_b = 20^\circ\mathrm{C}$ and $D = 20\unit{mm}$. In still air with $h = 50\unit{W/(m^2K)}$, $t_{8/5} = 246\unit{s}$. In oil with $h = 1000\unit{W/(m^2K)}$ it is $12\unit{s}$. A plain carbon steel whose nose is near one second becomes mostly pearlite in both cases. An alloy steel whose nose lies beyond a minute hardens in the oil. At $D = 60\unit{mm}$ the oil time is three times longer, $37\unit{s}$, and the core lags further behind than this formula says, because temperature differences inside the bar are then large ([transient conduction](../../energy-engineering/engineering-heat-transfer/transient-heat-conduction.md)).

Hardenability is measured by the **Jominy end-quench test**. A hot cylinder is cooled by a water jet on one end only, and hardness is measured along its length. Each distance from the end has a known cooling rate, so one specimen gives the hardness for a wide range of rates.

## Checks, mistakes and limits

- **Dimensions.** $\rho cD/h$ is $\mathrm{(J\,m^{-3}K^{-1})\,m/(W\,m^{-2}K^{-1})} = \mathrm{s}$. The product $\alpha(M_s - T)$ is a pure number.
- **Limit.** At $T = M_s$, $f = 0$. The equation reaches $f = 1$ only as $T \to -\infty$, so the finish temperature $M_f$ is by convention that of about $99\%$ martensite.
- **"Faster quenching is better."** Beyond the critical rate it gives no more martensite, only larger stresses, distortion and a risk of cracks. The gentlest quench that still misses the nose is preferable.
- **Quenching a very low-carbon steel to make it a tool.** With little trapped carbon the martensite is not very hard.
- **Logarithm and units in $P$.** Changing hours to seconds without changing $C$ gives a wrong parameter.
- **Tempering is not always monotonic.** Some alloy steels harden again near $500$ to $600^\circ\mathrm{C}$ as fine alloy carbides form, and some temperature ranges cause embrittlement.
- **Isothermal diagram, continuous cooling.** Paths 1 and 3 in the figure cool continuously, so reading them on an isothermal diagram is only qualitative.

The results are checked by [hardness testing](../mechanical-behaviour/hardness-testing.md) and [impact tests](../mechanical-behaviour/impact-toughness.md). A carburised surface from [solid-state diffusion](solid-state-diffusion.md) needs a quench to become hard, and unwanted martensite beside a [weld](../../mechanical-engineering/manufacturing-and-reliability/welding.md) can crack. With enough chromium and nickel these rules change, as in [stainless steels](stainless-steels.md).
