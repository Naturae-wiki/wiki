---
id: climate-science/climate-system-and-forcing/global-warming-potential
title: "Greenhouse gas lifetimes and global warming potential"
summary: "Atmospheric lifetimes of greenhouse gases, global warming and temperature potentials, and comparing short and long-lived gases."
prerequisites: [climate-science/climate-system-and-forcing/radiative-forcing]
tags: [climate, greenhouse-gases, methane, lifetime, metrics]
aliases: [potenziale di riscaldamento globale, tempo di vita atmosferico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Global warming potential"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Global_warming_potential"
    license: "CC-BY-SA-4.0"
    note: "Definition as ratio of integrated forcings; table of lifetimes, radiative efficiencies and GWP at 20, 100, 500 years (IPCC 2021); GTP and GWP*."
  - title: "Greenhouse gas"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Greenhouse_gas"
    license: "CC-BY-SA-4.0"
    note: "One-box lifetime as mass over removal rate; no single lifetime for carbon dioxide, a large part of which stays for centuries to millennia."
---

A tonne of methane leaking from a pipe warms the climate strongly for a couple of decades and then has mostly gone. A tonne of carbon dioxide warms it far less at first, but part of it will still be in the air in a thousand years. Which is worse? The question has no answer until we say over what time, and what we want to compare: accumulated heating, or temperature at a given date.

Two ingredients are needed: how strongly each gas acts while it is in the air, and how long it stays. The global warming potential combines them into a single number. It is useful, and it hides a choice.

## Lifetime

Treat the atmosphere as one well-mixed box holding a mass $m$ of a gas. If the gas enters at a rate $E$ and is removed in proportion to the amount present,

$$
\frac{\dd m}{\dd t}=E-\frac m\tau .
$$

The constant $\tau$, the mass divided by the removal rate, is the **lifetime**. Two consequences follow.

- *A pulse decays.* If $E=0$ after an emission $m_0$, then $m=m_0e^{-t/\tau}$, the same law as in [radioactive decay](../../nuclear-physics/decays/radioactive-decay-law.md). After one lifetime $37\,\%$ is left.
- *Steady emission gives a steady amount.* Setting $\dd m/\dd t=0$ gives $m=E\tau$. For a short-lived gas, constant emissions soon mean constant concentration.

Methane is destroyed mainly by reactions in the air, and its perturbation lifetime is about $11.8$ years. "Perturbation" is a needed word: added methane uses up some of the hydroxyl radical that destroys it, and so slows its own removal. Nitrous oxide lasts about $109$ years and sulfur hexafluoride $3200$.

**Carbon dioxide has no single lifetime.** It is not destroyed but shared out among air, land and sea, by processes with very different speeds. The upper ocean and plants take up part within years, the deep ocean takes centuries, and reactions with rocks far longer. The fraction $x(t)$ remaining from a pulse is a sum of several exponentials, with a tail that lasts for millennia. See the [airborne fraction](../carbon-ocean-and-cryosphere/airborne-fraction-and-carbon-sinks.md).

## Definition of the global warming potential

The **radiative efficiency** $a$ of a gas is the extra [radiative forcing](radiative-forcing.md) per unit mass added, in $\mathrm{W\,m^{-2}\,kg^{-1}}$. It is defined for a small addition to the present air. After a pulse of $1\unit{kg}$ the forcing is $a\,x(t)$, and its integral up to a **time horizon** $H$ is the absolute global warming potential:

$$
\mathrm{AGWP}(H)=a\int_0^Hx(t)\,\dd t .
$$

The **global warming potential** (GWP) is the ratio to carbon dioxide for equal masses:

$$
\mathrm{GWP}(H)=\frac{a\int_0^Hx(t)\,\dd t}{a_{\mathrm{CO_2}}\int_0^Hx_{\mathrm{CO_2}}(t)\,\dd t}.
$$

It is a pure number, and equals $1$ for carbon dioxide at every horizon. For a gas with a single lifetime the integral on top is

$$
\int_0^He^{-t/\tau}\,\dd t=\tau\left(1-e^{-H/\tau}\right),
$$

which stops growing once $H$ is a few times $\tau$. The denominator keeps growing. So the GWP of a short-lived gas falls as the horizon lengthens. Values assessed by the IPCC in 2021 are:

| Gas | $\tau$ (years) | GWP, $20$ yr | GWP, $100$ yr | GWP, $500$ yr |
|---|---|---|---|---|
| Methane, non-fossil | $11.8$ | $81$ | $27$ | $7.3$ |
| Nitrous oxide | $109$ | $273$ | $273$ | $130$ |
| HFC-134a | $14$ | $4144$ | $1526$ | $436$ |
| Sulfur hexafluoride | $3200$ | $17500$ | $23500$ | $32600$ |

Fossil methane has a slightly higher value, about $30$ at $100$ years, because the carbon dioxide it turns into is new to the atmosphere. Earlier reports gave other numbers: for methane at $100$ years, $21$, $25$ and $28$. A quoted GWP needs its source and its horizon.

## Worked example: from molecules to the table

One extra part per billion of methane adds $5.7\times10^{-4}\unit{W/m^2}$; one of carbon dioxide adds $1.37\times10^{-5}$. The methane value includes the ozone and the stratospheric water vapour that its breakdown produces. Molecule for molecule the ratio is $41.6$. A kilogram of methane contains $44/16=2.75$ times more molecules, so per unit mass the ratio is $41.6\times2.75=114$.

The integral for methane over $100$ years is $11.8\,(1-e^{-8.47})=11.8$ years. With a GWP of $27.0$, the integral for carbon dioxide must be

$$
\int_0^{100}x_{\mathrm{CO_2}}\,\dd t=\frac{114\times11.8}{27.0}\approx50\ \text{years}.
$$

So over the first century an average of $50\,\%$ of a pulse of carbon dioxide is still in the air. The same step at $20$ and $500$ years gives averages of $68\,\%$ and $37\,\%$: a quick early uptake, then a very slow one.

**Check with other gases.** For nitrous oxide, with the same molar mass as carbon dioxide and an efficiency of $3\times10^{-3}$ per ppb, the mass ratio is $219$ and the integral is $109\,(1-e^{-0.917})=65.4$ years. The GWP is $219\times65.4/50\approx287$, against $273$ in the table. For sulfur hexafluoride (efficiency $0.57$, molar mass $146$) the result is about $24\,700$, against $23\,500$. Agreement to about $5\,\%$ is what rounded efficiencies allow.

![Left: fraction of a pulse remaining in the air for methane, nitrous oxide and carbon dioxide; the last curve is a simple fit made on this page. Right: GWP of non-fossil methane against the time horizon computed with that fit, with dots at the assessed values](../../../figures/climate-science/climate-system-and-forcing/pulse-decay-and-gwp.svg)

The curve for carbon dioxide in the figure is $x=0.37+0.63\,e^{-t/15}$, with $t$ in years. It was fitted to the three averages just found and reproduces them within about $8\,\%$. It is a summary, not a carbon-cycle model: it levels off too early, while the real fraction keeps falling slowly for centuries.

## Temperature instead of heating

The GWP adds up forcing and does not say when the warming occurs. The **global temperature change potential** (GTP) compares the temperature at the end of the horizon instead:

$$
\mathrm{GTP}(H)=\frac{\Delta T(H)}{\Delta T_{\mathrm{CO_2}}(H)},\qquad
\Delta T(H)=\int_0^Ha\,x(t)\,R(H-t)\,\dd t .
$$

$R(s)$ is the warming at a time $s$ after a unit impulse of forcing, and has to come from a climate model. With the two-layer model and the illustrative parameters of [climate models](../../geophysics/climate-and-energy/climate-models.md) (response times of $3.4$ and about $230$ years) and the fit above, the temperature effect of a pulse of methane peaks after about $6$ years. The GTP of methane comes out near $50$ at $20$ years and $5$ at $100$. These are estimates of this page, and they depend on the model. They show the main point: at $100$ years the GWP still counts the early heating, although most of its effect on temperature has faded.

## Comparing a flow with a stock

Suppose methane is emitted at a constant rate. After a few decades the amount in the air is $E\tau$ and stops growing, and so does its forcing. Constant emissions of carbon dioxide instead keep piling up, and their forcing keeps growing. A steady flow of a short-lived gas therefore resembles a fixed *stock* of carbon dioxide emitted once.

A GWP multiplies both flows by constants, and cannot show this difference. A metric called GWP* compares the *change* in the rate of a short-lived gas with a one-off emission of carbon dioxide. It follows temperature more closely, but its result depends on the chosen reference year, and its use to compare the responsibilities of countries is disputed. No single number serves every purpose.

## Common mistakes

- **Quoting a GWP without a horizon.** For methane the choice between $20$ and $100$ years is a factor of three.
- **Reading a GWP as a ratio of temperatures.** It is a ratio of integrated forcings.
- **Comparing volumes.** The GWP is per unit mass.
- **Giving carbon dioxide a lifetime of a century.** A molecule may leave the air within years, while the excess persists for much longer.
- **Assigning a GWP to water vapour like the others.** Emitted vapour rains out within weeks, and its amount is set by temperature.

## Where it leads

Sources and sinks are treated in [methane and nitrous oxide budgets](../carbon-ocean-and-cryosphere/methane-and-nitrous-oxide-budgets.md). The persistence of carbon dioxide is the reason why warming follows its total emissions, as in the [remaining carbon budget](../mitigation-physics/remaining-carbon-budget.md).
