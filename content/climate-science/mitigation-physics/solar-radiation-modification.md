---
id: climate-science/mitigation-physics/solar-radiation-modification
title: "Solar radiation modification"
summary: "Proposed stratospheric aerosol injection and marine cloud brightening as physics, their expected effects, side effects and uncertainties."
prerequisites: [climate-science/variability-and-natural-forcing/volcanic-eruptions-and-climate, climate-science/climate-system-and-forcing/aerosol-cloud-interactions]
tags: [climate, albedo, stratospheric-aerosol, marine-cloud-brightening, radiative-forcing]
aliases: [modificazione della radiazione solare, geoingegneria solare, gestione della radiazione solare]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Solar radiation modification"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Solar_radiation_modification"
    license: "CC-BY-SA-4.0"
    note: "Methods, albedo change of about one point for a CO2 doubling, IPCC 2021 assessment, precipitation, ozone, termination, limits of the volcanic analogue."
  - title: "Stratospheric aerosol injection"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stratospheric_aerosol_injection"
    license: "CC-BY-SA-4.0"
    note: "Tropopause heights, lifetime of particles by place of injection, growth of particles and diminishing returns, ozone, Pinatubo cooling of about 0.5 C."
  - title: "Marine cloud brightening"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Marine_cloud_brightening"
    license: "CC-BY-SA-4.0"
    note: "Stratocumulus targets, particles of about 200 nm, up to 2 W/m2 of negative forcing in late 2010s studies, response in days to weeks, limits of knowledge."
  - title: "1991 eruption of Mount Pinatubo"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/1991_eruption_of_Mount_Pinatubo"
    license: "CC-BY-SA-4.0"
    note: "17 to 20 million tonnes of sulfur dioxide, global cooling of about 0.4 to 0.5 C, increased ozone destruction."
---
The temperature of the planet is set by two flows, sunlight absorbed and infrared emitted. Greenhouse gases reduce the second. In principle the balance could be restored by reducing the first. **Solar radiation modification** (SRM) is the name for proposals to reflect slightly more sunlight back to space, on purpose and on a large scale.

This page treats them as a problem of physics: how large the change would have to be, what mechanisms could produce it, and why the result would differ from undoing the cause. None of these methods is in large-scale use, and what is known comes mainly from climate models, volcanic eruptions and the tracks left by ships.

## How much sunlight?

Each square metre of the Earth receives on average $S/4\approx340\unit{W/m^2}$ and reflects a fraction $\alpha\approx0.30$ of it, the albedo (see [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md)). A change $\Delta\alpha$ produces a [radiative forcing](../climate-system-and-forcing/radiative-forcing.md)

$$
\Delta F=-\frac S4\,\Delta\alpha .
$$

To cancel the forcing of a doubling of carbon dioxide, $3.71\unit{W/m^2}$, one needs

$$
\Delta\alpha=\frac{3.71}{340}\approx0.011 .
$$

The albedo must rise by about one percentage point, from $0.30$ to $0.31$. Equivalently, the absorbed flux of $0.70\times340=238\unit{W/m^2}$ must fall by $3.71/238=1.6\,\%$. The estimate agrees with the source, which quotes an increase of one point for the same purpose. It assumes that forcings of different kinds are equivalent for the global mean temperature. This is a fair approximation for the mean, not for other quantities.

## Aerosol in the stratosphere

The first proposal imitates large [volcanic eruptions](../variability-and-natural-forcing/volcanic-eruptions-and-climate.md). Sulfur dioxide released in the stratosphere is oxidised to sulfuric acid, which condenses with water into droplets of a fraction of a micrometre. They scatter sunlight, partly back to space, and are less effective in the infrared, because their size is much smaller than the wavelength of about $10$ micrometres at which the Earth emits.

**Why the stratosphere.** Particles in the lower atmosphere are removed by rain within days or weeks. Above the tropopause, at $11\unit{km}$ near the poles and $17\unit{km}$ at the equator, there is no rain. Particles that enter the rising branch of the circulation in the tropics remain aloft for a few years. Those released low in the Arctic stratosphere sink out within weeks or months. If $E$ is the mass injected per year and $\tau$ the residence time, the mass $B$ present in the steady state follows from $\dd B/\dd t=E-B/\tau=0$, that is $B=E\tau$. A long $\tau$ means that less must be supplied.

**Why the effect is less than proportional.** For a sphere of radius $r$ and density $\rho$, the area that intercepts light, per unit mass, is

$$
k=\frac{Q\,\pi r^2}{\tfrac43\pi r^3\rho}=\frac{3Q}{4\rho r},
$$

where the efficiency $Q$ is of order two when $r$ is comparable to the wavelength or larger. When more material is injected, new sulfuric acid condenses on the existing droplets, or the droplets collide and merge, and $r$ increases. Then $k$ falls as $1/r$, and the speed of settling rises (as $r^2$ in dense air, more slowly in the thin air of the stratosphere), which shortens $\tau$. Doubling the injection therefore less than doubles the cooling.

**The evidence.** Pinatubo in 1991 emitted $17$–$20$ million tonnes of sulfur dioxide, and the globe cooled by about $0.4$–$0.5\unit{K}$ in the following two years. This shows the sign and the speed of the effect, but the analogy is imperfect. An eruption is a single pulse, which decays before the ocean has responded; an intervention would be a permanent supply, with particles growing on older ones.

## Brighter marine clouds

The second proposal uses the [interaction of aerosols and clouds](../climate-system-and-forcing/aerosol-cloud-interactions.md). Sea salt particles of about $0.2$ micrometres, sprayed under low marine clouds, would act as additional condensation nuclei. The same water would be divided among more, smaller droplets.

For a cloud of fixed thickness and water content, with $n$ droplets of radius $r$ per unit volume, $nr^3$ is constant, so $r\propto n^{-1/3}$. The optical thickness is proportional to the total cross-section, $\delta\propto nr^2\propto n^{1/3}$. In a simple two-stream model the albedo of the cloud is $A=b\delta/(1+b\delta)$ with a constant $b$. Differentiating,

$$
\frac{\dd A}{\dd\ln\delta}=\frac{b\delta}{(1+b\delta)^2}=A(1-A)\quad\Longrightarrow\quad \Delta A\approx\frac{A(1-A)}3\,\Delta\ln n .
$$

The gain is largest for $A=0.5$: thin clouds have little to brighten, and thick ones are already white.

**Worked example.** Doubling $n$ in clouds with $A=0.50$ gives $\Delta A=0.25\times0.693/3=0.058$, and the exact expression gives $0.0575$. Let such clouds, treated in this way, cover a fraction $\varphi$ of the globe, and suppose that the air above them reduces the effect by a factor $0.8$ (an illustrative value). The mean forcing is

$$
\Delta F=-340\times0.8\times0.0575\,\varphi=-15.6\,\varphi\ \mathrm{W/m^2}.
$$

To reach $-2\unit{W/m^2}$, about the maximum in studies of the late 2010s, clouds over $\varphi=13\,\%$ of the Earth would have to be modified all the time. For $-3.7$, it would be $24\,\%$. Suitable clouds are common mainly over certain cooler oceans, which limits the method.

The real uncertainty lies in the assumption of fixed water. Smaller droplets form rain less easily, which can preserve the cloud. They also evaporate faster at its edges, which can thin it. Added particles do not always increase the number of droplets, and may even decrease it. Ship tracks show brightening in some conditions; the effect on a planetary scale has not been measured. The clouds would return to normal within days to weeks of the end of spraying.

## Why it does not simply undo the warming

A greenhouse gas and a reflecting layer can cancel in the global mean and still leave differences.

- **Geography and season.** The greenhouse forcing acts day and night and at all latitudes. The reflected sunlight is largest where and when the Sun is strong. A uniform dimming that cancels the mean tends to overcool the tropics and leave some warming at high latitudes.
- **Rain.** Evaporation must supply the latent heat that the atmosphere loses by radiation. More carbon dioxide makes the atmosphere itself lose less energy, which by itself reduces rain; the warming that follows increases it. If the warming is cancelled by reflecting sunlight, the first effect remains. Hence models find that a complete compensation of the temperature would bring the global mean precipitation *below* its pre-industrial value. Monsoons would generally weaken, with changes that depend on the strategy and are uncertain.
- **Ozone.** Sulfate surfaces favour the reactions that activate chlorine, as seen after Pinatubo. A delay in the recovery of the Antarctic ozone hole is expected in several scenarios. See [stratospheric ozone](../../environmental-chemistry/atmosphere-and-climate/stratospheric-ozone.md) for the chemistry.
- **Acidification of the ocean.** It depends on the carbon dioxide, which is not removed, and would continue.

The IPCC report of 2021 finds high agreement that stratospheric injection could limit warming to below 1.5 °C, together with substantial residual or overcompensating changes at regional and seasonal scales. It also reports high agreement that such methods could be at best a supplement to reaching net zero or negative emissions of carbon dioxide.

## If it stopped

The forcing of the gases lasts for centuries, that of the aerosol for a year or two. Take the two-layer model of [climate models](../../geophysics/climate-and-energy/climate-models.md), with $\lambda=1.2$ and $\gamma=0.7\unit{W\,m^{-2}\,K^{-1}}$. Let the greenhouse forcing grow by $3.71\unit{W/m^2}$ per century, and from year 30 let SRM hold the total at its value of that year. In year 100 it masks $2.6\unit{W/m^2}$. The warming is then $0.68\unit{K}$, against $2.07\unit{K}$ without SRM.

If SRM stops suddenly, and the decay of the remaining aerosol is neglected, the model warms by $1.1\unit{K}$ in five years. Without SRM the warming in the same five years would have been $0.12\unit{K}$, more than nine times less. This is called **termination shock**. Its size depends on how much was being masked, and a gradual withdrawal would soften it.

![(a) Two-layer model of the text: warming without SRM (red) and with SRM from year 30 to year 100, then suddenly stopped (blue). (b) Albedo of a cloud of fixed water content against the number of droplets, relative to the initial number, for three initial albedos; the gain is largest for the middle one. Both panels are computed from simple models, not from observations.](../../../figures/climate-science/mitigation-physics/termination-and-cloud-albedo.svg)

## Common mistakes

- **"It removes the cause."** It masks part of the effect as long as it is maintained.
- **"A volcano shows exactly what would happen."** It shows a transient response to a pulse.
- **Confusing SRM with [carbon dioxide removal](carbon-dioxide-removal.md).** The two were once grouped under "geoengineering", but they act on different terms of the balance, on different time scales.

## Where it leads

The same equations describe the unintended experiment already in progress, the cooling by pollution discussed in [aerosols and climate](../climate-system-and-forcing/aerosols-and-climate.md).
