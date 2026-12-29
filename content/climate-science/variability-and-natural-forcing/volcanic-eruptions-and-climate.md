---
id: climate-science/variability-and-natural-forcing/volcanic-eruptions-and-climate
title: "Volcanic eruptions and climate"
summary: "Stratospheric sulfate from large eruptions, the cooling after Pinatubo and Tambora, and volcanic forcing in the past."
prerequisites: [climate-science/climate-system-and-forcing/aerosols-and-climate]
tags: [volcanoes, stratospheric-aerosol, sulfate, natural-forcing, climate]
aliases: [eruzioni vulcaniche e clima, inverno vulcanico, forzante vulcanico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Volcanic winter"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Volcanic_winter"
    license: "CC-BY-SA-4.0"
    note: "Conversion of SO2 in the stratosphere, decay time of about a year, no correlation of cooling with VEI, table of Northern Hemisphere coolings, Toba."
  - title: "1991 eruption of Mount Pinatubo"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/1991_eruption_of_Mount_Pinatubo"
    license: "CC-BY-SA-4.0"
    note: "17-20 Mt of SO2, global cooling about 0.4 C with estimates from 0.2 to 0.5 C, stratospheric warming, ozone loss, cloud lasting about three years."
  - title: "1815 eruption of Mount Tambora"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/1815_eruption_of_Mount_Tambora"
    license: "CC-BY-SA-4.0"
    note: "VEI 7, sulfur yield 10-120 Mt depending on the method, cooling 0.4-0.7 C, summer anomalies of 1816-1818, ice cores."
  - title: "Little Ice Age"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Little_Ice_Age"
    license: "CC-BY-SA-4.0"
    note: "Hypothesis of a cluster of sulfur-rich eruptions in the thirteenth century sustained by sea-ice and ocean feedbacks."
---
A large volcanic eruption can cool the whole planet for a year or two. The agent is not mainly the ash, which is heavy and falls out within weeks. It is sulfur. If the eruption column carries sulfur dioxide into the stratosphere, the gas turns into a thin veil of sulfuric acid droplets that spreads around the globe and reflects a little sunlight back to space. Then the veil falls out and the climate recovers. Because the push is short, strong and independently measured, eruptions are the nearest thing to a controlled experiment that nature performs on the climate.

## From sulfur dioxide to a veil

In the stratosphere sulfur dioxide reacts with hydroxyl radicals and water, over a time of weeks:

$$
\mathrm{SO_2}\;\longrightarrow\;\mathrm{H_2SO_4}\;\longrightarrow\;\text{droplets of acid and water.}
$$

The droplets are typically a few tenths of a micrometre in radius. That is comparable with the wavelength of visible light, so they scatter it efficiently. They are small compared with the wavelength of thermal infrared, on which their effect is weaker. The net result at the surface is cooling. The droplets do absorb some infrared, and this *warms* the stratosphere, by several degrees after Pinatubo.

What counts is the height. In the troposphere rain removes sulfate within days, as described in [aerosols and climate](../climate-system-and-forcing/aerosols-and-climate.md). The stratosphere has no rain, and the veil decays with an e-folding time of about one year. Latitude matters as well. Stratospheric air rises in the tropics and moves towards the poles, so a tropical eruption can veil both hemispheres. The cloud of a high-latitude eruption is removed sooner and stays mostly in one hemisphere.

It follows that the volcanic explosivity index, which measures the volume of ejected material, is a poor guide to the cooling. The sulfur content of the magma and the injection height are what matter.

## How much light is lost

The **optical depth** $\tau$ of the veil is defined by the transmission of a vertical beam, $I=I_0e^{-\tau}$. Suppose the veil has mass $M$ of spherical droplets, all of radius $r$ and density $\rho$, spread uniformly over an area $A$. Each droplet has mass $\tfrac43\pi r^3\rho$, so the number per unit area is

$$
n=\frac{M}{A}\,\frac{3}{4\pi r^3\rho}.
$$

Each removes light from an area $Q\pi r^2$, where $Q$ is the extinction efficiency. It is between about 2 and 3 for visible light and droplets of this size, and tends to 2 for large ones; the value 2 is used below. Hence

$$
\tau=nQ\pi r^2=\frac{3QM}{4\rho rA}.
$$

For a given mass, large droplets are less effective: $\tau$ falls as $1/r$. They also settle faster.

**Example: Pinatubo.** The eruption of June 1991 released $17$ to $20\unit{Mt}$ of $\mathrm{SO_2}$. Take $17\unit{Mt}$. The molar masses are $64$ and $98\unit{g/mol}$, giving $17\times98/64=26\unit{Mt}$ of acid, and about $35\unit{Mt}$ of droplets if these contain $75\,\%$ of acid by mass (an assumed, typical value). With assumed $r=0.5\unit{\mu m}$ and $\rho=1700\unit{kg/m^3}$, over the Earth's surface $A=5.1\times10^{14}\unit{m^2}$,

$$
\tau=\frac{3\times2\times3.5\times10^{10}}{4\times1700\times5\times10^{-7}\times5.1\times10^{14}}\approx0.12 .
$$

**An upper estimate of the forcing.** Scattering sends most light forward. Let $b\approx0.17$ be the fraction sent backwards. Rays crossing the veil obliquely have a longer path, and the average over the sunlit hemisphere, weighted by the light received, doubles it. The veil then reflects about $2b\tau\approx0.04$ of the sunlight. Only the light that would otherwise have been absorbed counts, which brings in a factor of about $(1-\alpha)^2$ with albedo $\alpha=0.30$, because light passes the veil going down and, if reflected below, going up. With $S/4=340\unit{W/m^2}$,

$$
\Delta F\approx-340\times0.7^2\times0.04\approx-7\unit{W/m^2}.
$$

This is too large in magnitude for the real case. Infrared absorption by the veil offsets part of it, and some of the sulfur is lost before the cloud covers the globe. The actual peak [radiative forcing](../climate-system-and-forcing/radiative-forcing.md) is therefore a few watts per square metre, comparable in size with a doubling of carbon dioxide and opposite in sign, but short-lived.

## The response to a pulse

Let the forcing decay as $F=-F_0e^{-t/\tau_a}$ with $\tau_a=1\unit{yr}$. The upper ocean, of heat capacity $C$, loses heat to space and to the deep ocean at a rate $\lambda'T$:

$$
C\frac{\dd T}{\dd t}=-F_0e^{-t/\tau_a}-\lambda'T .
$$

With $\tau_s=C/\lambda'$ and $T(0)=0$, multiply by $e^{t/\tau_s}$ and integrate:

$$
T(t)=-\frac{F_0}{C}\,\frac{e^{-t/\tau_s}-e^{-t/\tau_a}}{1/\tau_a-1/\tau_s}.
$$

Setting the derivative to zero gives the time of the greatest cooling, $t^*=\ln(\tau_s/\tau_a)/(1/\tau_a-1/\tau_s)$.

Use the values of [climate models](../../geophysics/climate-and-energy/climate-models.md), $C=2.03\times10^8\unit{J\,m^{-2}\,K^{-1}}$ and $\lambda'=1.9\unit{W\,m^{-2}\,K^{-1}}$, so $\tau_s=3.4\unit{yr}$, and assume $F_0=4\unit{W/m^2}$. The cooling is greatest after $1.7$ years and reaches $0.37\unit{K}$. A *constant* forcing of that size would give $4/1.9=2.1\unit{K}$ in the same model. The ocean does not have time to follow.

The observed global cooling after Pinatubo was about $0.4\,^\circ\mathrm{C}$, with estimates between $0.2$ and $0.5\,^\circ\mathrm{C}$. The agreement is encouraging but not a proof, because $F_0$ was assumed and an El Niño, as well as other [internal variability](internal-climate-variability.md), affects the estimate from observations.

![(a) Computed forcing with a one-year decay, as a fraction of its peak, and computed temperature for a peak of 4 watts per square metre: the cooling peaks after 1.7 years. (b) Peak cooling of the Northern Hemisphere after volcanic episodes, from the compilation cited in the references](../../../figures/climate-science/variability-and-natural-forcing/volcanic-pulse-and-past-coolings.svg)

## Tambora and the archive of ice

Tambora, in Indonesia, erupted in April 1815, the most recent confirmed eruption of explosivity index 7. The following year became known in Europe and North America as the "year without a summer", with frost and snow in June in New England and widespread crop failures. The estimated global cooling is $0.4$ to $0.7\,^\circ\mathrm{C}$. Reconstructed summer anomalies, which refer to the Northern Hemisphere, were $-0.51$, $-0.44$ and $-0.29\,^\circ\mathrm{C}$ in 1816, 1817 and 1818: a slow recovery, as in the model. An unidentified eruption around 1808 had already cooled the decade.

Estimates of the sulfur released range from $10$ to $120\unit{Mt}$, depending on the method, with typical values of $25$ to $30\unit{Mt}$ of sulfur. Pinatubo's $17\unit{Mt}$ of $\mathrm{SO_2}$ contain $8.5\unit{Mt}$ of sulfur, about three times less. The cooling was not three times greater. This is what $\tau\propto M/r$ suggests, because a denser cloud makes larger droplets.

For older eruptions the evidence lies in [ice cores](../paleoclimate/ice-cores.md), where the fallout leaves a layer rich in sulfate. If $17\unit{Mt}$ of $\mathrm{SO_2}$ became $25.5\unit{Mt}$ of sulfate and fell uniformly on the Earth, each square metre would receive $0.05\unit{g}$. A signal in both Greenland and Antarctica indicates a tropical eruption or two simultaneous ones. The conversion from deposit to total mass is uncertain, since the fallout is not uniform. Tree rings independently record the cold summers.

The largest injection of the Common Era is attributed to Samalas, in 1257. A cluster of sulfur-rich eruptions around that time has been proposed as the trigger of the Little Ice Age, kept going by sea ice and ocean feedbacks. The idea is supported by model experiments but still debated. For the far greater Toba eruption, about 74 000 years ago, the climatic evidence is mixed.

## What eruptions tell us, and common mistakes

Eruptions test climate models, which must reproduce the size and the duration of the cooling, including the part due to feedbacks such as that of [water vapour](../feedbacks-and-sensitivity/water-vapour-feedback.md). They are also the natural analogue discussed in [solar radiation modification](../mitigation-physics/solar-radiation-modification.md), with the difference that a single pulse is not a sustained layer. One side effect is chemical: the droplets provide surfaces on which chlorine compounds are activated, and [stratospheric ozone](../../environmental-chemistry/atmosphere-and-climate/stratospheric-ozone.md) at middle latitudes fell to the lowest values recorded until then.

- **"Ash causes the cooling."** Sulfate does, for the most part.
- **"A bigger eruption cools more."** More sulfur in the stratosphere does, and less than in proportion.
- **"Volcanoes explain recent warming."** Their usual effect is a cooling of a few years. Their carbon dioxide emissions are less than $1\,\%$ of present human ones.
- **Confusing global and regional values.** Summer cooling over land in one hemisphere can be several times the annual global mean, so numbers for the same eruption differ between sources.
