---
id: climate-science/paleoclimate/faint-young-sun-paradox
title: "Faint young Sun paradox"
summary: "Why early Earth was not frozen despite a Sun about 30 percent dimmer, and proposed greenhouse and albedo solutions."
prerequisites: [climate-science/paleoclimate/long-term-carbon-cycle]
tags: [paleoclimate, early-earth, greenhouse-effect, solar-evolution]
aliases: ["paradosso del Sole giovane e debole", "paradosso del giovane Sole debole"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Faint young Sun paradox"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Faint_young_Sun_paradox"
    license: "CC-BY-SA-4.0"
    note: "Luminosity 70% of today's, Sagan and Mullen 1972, factor 1.4 in 4.6 billion years, 0.1 to 10 bar of CO2, ammonia, methane, clouds, tidal heating, solar mass loss, Mars."
---

Stars like the Sun grow brighter as they age. When the Earth was young the Sun gave only about 70% of its present light. With today's atmosphere, such a Sun would have left the oceans frozen for the first billions of years. Yet the oldest rocks and fossils speak of liquid water and of life. This contradiction, raised by Carl Sagan and George Mullen in 1972, is the **faint young Sun paradox**. The word paradox is generous: it does not show that something is wrong with physics. It shows that the early atmosphere, or the early surface, must have been different from ours, and it asks how.

## Why the Sun was fainter

In its core the Sun turns hydrogen into helium. Four protons and four electrons become one helium nucleus and two electrons: eight particles are replaced by three. Fewer particles at the same temperature exert less pressure, so the core contracts slightly and heats up until it can again support the layers above. A hotter and denser core lets more energy flow out, and fusion settles at a higher rate.

The size of the effect can be estimated from the scaling derived in [stellar equilibrium equations](../../astrophysics/stars/stellar-equilibrium-equations.md),

$$
L\propto\frac{\mu^4M^3}{\kappa},
$$

where $L$ is the luminosity, $\mu$ the mean mass per particle in atomic units, $M$ the mass and $\kappa$ the opacity. At constant mass and opacity, an increase of $\mu$ by 9% is enough to raise $L$ by $1.09^4\approx1.4$. That is the factor found by detailed models of the Sun over the last 4.6 billion years. The brightening follows from basic stellar physics and is considered very secure.

A simple curve that is widely used to approximate the models is

$$
\frac{L(t)}{L_0}=\left[1+0.4\left(1-\frac{t}{t_0}\right)\right]^{-1},\qquad t_0=4.6\ \text{billion years},
$$

with $t$ the age of the Sun and $L_0$ the present luminosity. It gives $1/1.4=0.71$ at the beginning and $1$ today. It also shows that the brightening is accelerating: its rate is $0.4L^2/(L_0t_0)$, now about 9% per billion years and at first half as much.

## The energy balance of the early Earth

In [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md), absorbed sunlight equals emitted infrared radiation, and a one-layer atmosphere of infrared absorptivity $\varepsilon$ gives

$$
\sigma T_e^4=(1-\alpha)\frac{S}{4},\qquad
T_s=T_e\left(\frac{2}{2-\varepsilon}\right)^{1/4}.
$$

With $\alpha=0.30$, $\varepsilon=0.78$ and the solar flux $S_0$ of that page, today's values are $T_e=254.8\unit{K}$ and $T_s=288.3\unit{K}$. Both are proportional to $S^{1/4}$. If nothing but the Sun changes,

$$
T_s=288.3\left(\frac{L}{L_0}\right)^{1/4}\unit{K}.
$$

For $L=0.70\,L_0$ this is $288.3\times0.915=263.7\unit{K}$, or $-9.4\,^\circ\mathrm{C}$. The Earth of that time would have had a mean temperature well below freezing. In reality it would have been even colder, because ice and snow reflect more light and the cold air holds less water vapour, both amplifying the cooling. The [ice-albedo feedback](../feedbacks-and-sensitivity/ice-albedo-feedback.md) could then lock the planet into complete glaciation.

When would the mean have crossed the freezing point? Set $T_s=273.15\unit{K}$:

$$
\frac{L}{L_0}=\left(\frac{273.15}{288.3}\right)^4=0.806,
\qquad 1-\frac{t}{t_0}=\frac{1/0.806-1}{0.4}=0.60 .
$$

This lies $0.60\times4.6\approx2.8$ billion years ago. Without some difference in the planet, more than a third of the Earth's history should have been frozen even in this lenient calculation (panels a and b).

![(a) Solar luminosity against time before present from the approximate formula of the text. (b) Mean surface temperature of the one-layer model with today's albedo and infrared absorptivity: it reaches the freezing point, dashed, only about 2.8 billion years ago](../../../figures/climate-science/paleoclimate/faint-sun-and-surface-temperature.svg)

## Worked example: how much help is needed

The missing sunlight at $0.70\,L_0$ is $0.30\times239\approx72\unit{W/m^2}$ of absorbed power, almost twenty times the forcing of $3.7\unit{W/m^2}$ from a doubling of carbon dioxide. Let us see what each remedy must achieve in the model.

**A stronger greenhouse effect.** Now $T_e=254.8\times0.915=233.1\unit{K}$. To keep the mean at the freezing point,

$$
\frac{2}{2-\varepsilon}=\left(\frac{273.15}{233.1}\right)^4=1.89
\quad\Longrightarrow\quad \varepsilon\approx0.94,
$$

instead of $0.78$. To have today's $288.3\unit{K}$, the ratio would have to be $2.34$. A single layer cannot exceed 2, so the atmosphere would have to be optically thicker than one fully absorbing layer. That is demanding, and physically possible: Venus does far more.

**A darker planet.** With $\varepsilon$ unchanged, the absorbed power must reach $0.806$ of today's, $0.70(1-\alpha)=0.806\times0.70$, so $\alpha=0.19$ for the freezing point. To recover $288.3\unit{K}$ one needs $1-\alpha=1$, a planet that reflects nothing, which is impossible. For any realistic [albedo](../climate-system-and-forcing/planetary-albedo.md) the mean stays far below today's. A detailed study of clouds likewise found that their changes could at most bring it to just above freezing.

## The proposed solutions

**Carbon dioxide** is the leading explanation. It comes with a mechanism: in the [long-term carbon cycle](long-term-carbon-cycle.md), a cold climate slows the weathering of silicates, volcanic carbon dioxide accumulates over some hundred thousand years, and the planet warms until removal balances supply again. This is thousands of times faster than the brightening of the Sun, so the atmosphere could follow. One-dimensional models require at least about 0.1 bar of carbon dioxide 4.5 billion years ago to stay above freezing, some 360 times the pre-industrial $2.8\times10^{-4}$ bar; about 10 bar has been suggested as an upper limit. The rocks are less clear. Iron minerals in ancient marine sediments have been read as evidence for lower concentrations in the later part of this period.

**Other greenhouse gases.** Sagan and Mullen proposed ammonia, but sunlight destroys it quickly unless a high haze protects it. Methane made by microbes could have lasted longer in an atmosphere without oxygen, and probably helped.

**Clouds and surface.** Less land and fewer particles on which droplets form might have meant fewer or less reflective clouds. The sign and the size of the effect are uncertain, and it is hardly sufficient alone.

**A more massive young Sun.** If the Sun had lost mass, it would have been brighter at first and the Earth closer to it. With $L\propto M^4$, a typical value for stars like the Sun, and an orbital radius $a\propto1/M$ (slow loss conserves angular momentum), the flux varies as $L/a^2\propto M^6$. A Sun 5% heavier would give $1.05^6\approx1.34$ times the flux, enough to compensate almost completely. The difficulty is time: meteorites, lunar samples and observations of a young star similar to the Sun indicate a strong wind for only about 100 million years, not for the billion or more required.

**Tidal heating** by the nearer Moon was first estimated at $0.02\unit{W/m^2}$. A study of 2021 argued for up to about $10\unit{W/m^2}$ early on, still far below the 72 needed.

## What is settled

The faintness of the young Sun and the presence of liquid water early in the Earth's history are both well established. That a stronger greenhouse effect was the main cause is widely accepted. The mixture of gases, the role of clouds, and the temperature itself remain open, because few rocks of that age survive and their indicators can be read in different ways. The answer may also differ with time: the early Earth covers two billion years, and there were glaciations within it.

Mars poses a harder version of the problem. Valley networks show that water flowed there under the same faint Sun and at a greater distance, and carbon dioxide alone, which condenses in the cold, does not seem able to explain it.

## Common mistakes

- **Taking 30% less light to mean 30% lower temperature.** The fourth root makes it 8.5% of the absolute temperature, about $25\unit{K}$, still enough to freeze the oceans.
- **Extrapolating the logarithmic forcing law to extreme concentrations.** The rule of $3.7\unit{W/m^2}$ per doubling holds near present amounts. At 0.1 bar further absorption bands and the pressure of the gas itself matter, and a full radiative calculation is required.
- **Concluding that the Sun drives recent warming.** The brightening of about 9% per billion years is $10^{-8}$ of the luminosity in a century or so, entirely negligible.
