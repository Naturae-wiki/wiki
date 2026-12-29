---
id: climate-science/paleoclimate/long-term-carbon-cycle
title: "The long-term carbon cycle and silicate weathering"
summary: "Volcanic outgassing balanced by silicate weathering and carbonate burial, a thermostat acting over millions of years."
prerequisites: [geology/weathering-and-sedimentary-rocks/chemical-weathering, climate-science/carbon-ocean-and-cryosphere/global-carbon-budget]
tags: [carbon-cycle, weathering, paleoclimate]
aliases: ["ciclo del carbonio a lungo termine", "ciclo carbonati-silicati", "termostato geologico"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Carbonate–silicate cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbonate%E2%80%93silicate_cycle"
    license: "CC-BY-SA-4.0"
    note: "Weathering, precipitation and metamorphic reactions, negative feedback, role of plants and mountain uplift, conditions on Venus and Mars."
  - title: "Carbon cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbon_cycle"
    license: "CC-BY-SA-4.0"
    note: "Carbon pools (year 2000), flux of 10 to 100 million tonnes of carbon per year through the slow cycle, less than one percent of fossil emissions."
  - title: "Paleocene–Eocene Thermal Maximum"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Paleocene%E2%80%93Eocene_Thermal_Maximum"
    license: "CC-BY-SA-4.0"
    note: "Recovery in 100,000 to 200,000 years, lithium isotope evidence for faster weathering, present emissions above 10 Gt of carbon per year."
---

Volcanoes release carbon dioxide all the time. Rain, slightly acid because it contains dissolved carbon dioxide, attacks the rocks of the continents and carries the products to the sea, where they end up as limestone. Over millions of years the second process removes about as much carbon from the air and the ocean as the first one adds. The balance is no coincidence. In a warmer climate rocks weather faster, so any excess of carbon dioxide speeds up its own removal. This loop, slow and imperfect, acts as a thermostat for the planet.

It is different from the exchange among air, plants, soils and surface ocean described in the [global carbon budget](../carbon-ocean-and-cryosphere/global-carbon-budget.md). That exchange moves carbon quickly between reservoirs at the surface. The long-term cycle sets how much carbon there is at the surface in total.

## The chemistry: why silicates count

Real silicate rocks are mixtures of minerals; geochemists use calcium silicate, $\mathrm{CaSiO_3}$, as a simple representative. Its [chemical weathering](../../geology/weathering-and-sedimentary-rocks/chemical-weathering.md) by carbonic acid is

$$
\mathrm{CaSiO_3+2\,CO_2+H_2O\longrightarrow Ca^{2+}+2\,HCO_3^-+SiO_2}.
$$

Rivers bring the ions to the ocean. There organisms build shells, some of which are buried:

$$
\mathrm{Ca^{2+}+2\,HCO_3^-\longrightarrow CaCO_3+CO_2+H_2O}.
$$

Two molecules of carbon dioxide were taken up and one is given back. Adding the two lines gives the net result

$$
\mathrm{CaSiO_3+CO_2\longrightarrow CaCO_3+SiO_2}.
$$

One molecule is locked in rock for each calcium ion released from a silicate. For limestone the first step is $\mathrm{CaCO_3+CO_2+H_2O\to Ca^{2+}+2\,HCO_3^-}$, exactly the reverse of the second. The sum is zero: **weathering of carbonates followed by burial of carbonates removes nothing** in the long run.

The circle closes in the Earth's interior. Sediments carried down in [subduction zones](../../geology/tectonics-and-mountain-building/subduction-zones.md) are heated, the net reaction runs backwards, $\mathrm{CaCO_3+SiO_2\to CaSiO_3+CO_2}$, and part of the gas returns through volcanoes. A second, *organic* branch works in parallel: burial of organic matter removes carbon, and oxidation of old organic matter in rocks returns it. This page treats the inorganic branch.

## Reservoirs and times

Ocean and atmosphere together held $38\,400+720\approx39\,100$ Gt of carbon in the year 2000, almost all of it in the ocean. Sedimentary carbonates hold more than $60$ million Gt, over 1500 times as much. The flux $F$ through the slow cycle is only 0.01 to 0.1 Gt per year. The residence time of carbon in the ocean and atmosphere with respect to this flux is therefore

$$
\tau=\frac{M}{F}=\frac{39\,100}{0.1}\approx4\times10^5\unit{yr}
\quad\text{to}\quad
\frac{39\,100}{0.01}\approx4\times10^6\unit{yr}.
$$

This is short compared with the history of the Earth, and it shows that a regulator is needed. Suppose that outgassing exceeded removal by just 1% of $0.1$ Gt per year for 100 million years. The surplus would be $0.001\times10^8=10^5$ Gt, some 2.6 times all the carbon in ocean and air. The two fluxes must have been tied to each other much more closely than that.

## A simple model of the thermostat

Let $p$ be the partial pressure of carbon dioxide relative to a reference state in balance, $W$ the removal by silicate weathering and $V$ the outgassing, both relative to their reference values. Three assumptions:

1. Weathering increases with temperature and, more weakly, with carbon dioxide itself: $W=p^{\,\beta}e^{\Delta T/T_e}$. The exponential contains both the reaction rates and the greater rainfall of a warm climate.
2. Temperature follows the logarithm of the concentration, $\Delta T=s\log_2p$, where $s$ is the warming per doubling ([equilibrium climate sensitivity](../feedbacks-and-sensitivity/equilibrium-climate-sensitivity.md)).
3. Land area, relief, vegetation and sunlight stay the same.

Since $\log_2p=\ln p/\ln2$, substituting (2) in (1) gives a power law:

$$
W=p^{\,\gamma},\qquad \gamma=\beta+\frac{s}{T_e\ln2}.
$$

In a steady state $W=V$, hence

$$
p=V^{1/\gamma},\qquad \Delta T=\frac{s}{\gamma}\log_2V .
$$

**The outgassing determines the weathering rate; the climate adjusts until that rate is reached.** Without feedback, $\gamma=0$, no steady state would exist for $V\neq1$. A strong feedback (large $\gamma$) keeps the temperature nearly constant; a weak one allows large swings.

How fast is the adjustment? Let $m$ be the carbon in ocean and air relative to the reference. Then $\dd m/\dd t=(V-W)/\tau$. The ocean on these time scales stays close to saturation with solid carbonate, so the mass-action law of the precipitation reaction, with constant calcium, makes the dissolved gas proportional to the square of the bicarbonate concentration. Most of the carbon is bicarbonate, therefore $p\approx m^2$. For a small departure $m=1+x$ at $V=1$, $W\approx1+2\gamma x$ and

$$
\frac{\dd x}{\dd t}=-\frac{2\gamma}{\tau}\,x
\quad\Longrightarrow\quad
x\propto e^{-t/\tau_a},\qquad \tau_a=\frac{\tau}{2\gamma}.
$$

## Worked example: doubled volcanism

Choose $s=3\unit{K}$, $\beta=0.3$ and $T_e=14\unit{K}$, plausible values used here for illustration; the real ones are uncertain. Then $\gamma=0.3+3/(14\times0.693)=0.61$.

- **Outgassing doubled**, $V=2$: $p=2^{1/0.61}\approx3.1$ and $\Delta T=3/0.61\approx4.9\unit{K}$. Twice the source gives a much warmer climate, but not a runaway (panel a).
- **Outgassing halved:** $p\approx0.32$ and $\Delta T\approx-4.9\unit{K}$.
- **Adjustment time**, with $\tau=3.9\times10^5$ years: $\tau_a=3.9\times10^5/1.22\approx3.2\times10^5$ years; ten times longer for the lowest flux (panel b).

*Check.* The two factors of the weathering law at the new steady state are $3.12^{0.3}=1.41$ and $e^{4.92/14}=1.42$; their product is $2.0$, equal to $V$. As for the time, after the warm event of 56 million years ago the carbon cycle recovered in about 100,000 to 200,000 years (see [past warm climates](past-warm-climates.md)), the same order of magnitude but somewhat faster. Extra burial of organic carbon and a stronger feedback are possible reasons.

![(a) Weathering rate in the model against temperature change: the climate settles where the curve meets the outgassing, shown for V = 1 and V = 2. (b) Computed approach to the new steady state after a doubling of the outgassing, for carbon dioxide (blue) and temperature (red), with a residence time of 390,000 years](../../../figures/climate-science/paleoclimate/silicate-weathering-thermostat.svg)

## What moves the set point

If assumption 3 is dropped, the weathering law gets a factor $k$, the *weatherability*, and the steady state becomes $k\,p^{\,\gamma}=V$. Rising mountains expose fresh rock, plants acidify soils with roots and decaying matter, and continents that move into the rainy tropics weather faster. All these increase $k$. With $k=1.5$ and $V=1$, the model gives $p=1.5^{-1/0.61}\approx0.51$ and a cooling of $2.9\unit{K}$.

Note what does *not* change: in the new steady state the weathering flux again equals the outgassing. Uplift lowers carbon dioxide without permanently raising the total rate of weathering. The rise of the Himalayas and the Andes has been proposed as a cause of the late Cenozoic cooling in this way. Lower outgassing is a rival explanation, and their relative importance is debated.

## How sure are we?

That silicate weathering removes carbon dioxide, and that it goes faster in warm and wet conditions, is well established. That it stabilises the climate is widely accepted: it offers an explanation of how liquid water could persist while the Sun brightened, as discussed in the [faint young Sun paradox](faint-young-sun-paradox.md). Lithium isotopes suggest faster weathering during the warm event of 56 million years ago. The strength of the feedback is much less certain. Some reconstructions point to a weak one, and weathering of the sea floor may contribute.

The thermostat has limits. It needs liquid water and a supply of fresh rock. On Venus the loss of water left nothing to remove the carbon dioxide.

## Common mistakes

- **Expecting it to remove present emissions soon.** Fossil fuel burning releases more than 10 Gt of carbon per year, at least 100 times the flux of the slow cycle. The response takes hundreds of thousands of years.
- **Counting the weathering of limestone as a permanent sink.** It takes up carbon dioxide for thousands of years, until the carbonate is deposited again.
- **Saying that weathering keeps the temperature constant.** It limits the changes, and glaciations as well as hot periods occurred with the thermostat at work.
