---
id: geology/igneous-rocks-and-volcanism/volcanic-hazards-and-monitoring
title: "Volcanic hazards and monitoring"
summary: "Lava, pyroclastic flows, lahars, ash and gases as hazards, and monitoring by seismicity, ground deformation and gas emissions."
prerequisites: [geology/igneous-rocks-and-volcanism/volcano-types-and-landforms, geology/igneous-rocks-and-volcanism/pyroclastic-deposits]
tags: [volcanism, natural-hazards, monitoring, lahar, ground-deformation]
aliases: ["pericolosità vulcanica", "rischio vulcanico", "monitoraggio dei vulcani"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Volcanic hazard"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Volcanic_hazard
    license: CC-BY-SA-4.0
    note: "Checked: definition of hazard against risk, effects of lava, ash, gases and sulfate aerosol, aircraft encounters of 1982 and 1989, share of volcanoes monitored."
  - title: "Prediction of volcanic activity"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Prediction_of_volcanic_activity
    license: CC-BY-SA-4.0
    note: "Checked: types of volcanic earthquake, sulfur dioxide at Pinatubo in 1991, deformation at St. Helens, Popocatépetl 2000, Nyiragongo 2002."
  - title: "Lahar"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Lahar
    license: CC-BY-SA-4.0
    note: "Checked: triggers, speeds, sediment concentrations, share of deaths 1783-1997, Armero 1985, recurrence near Mount Rainier, Pinatubo warning system."
  - title: "Pyroclastic flow"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Pyroclastic_flow
    license: CC-BY-SA-4.0
    note: "Checked: speeds, temperatures, ranking as the deadliest volcanic hazard, Mount Unzen 1991."
---

An earthquake strikes within seconds and almost without warning. A volcano is different: before it erupts, magma has to push its way up through kilometres of rock, and as it does so it breaks rock, lifts the ground and lets gas escape. These signals can be measured. They do not say exactly what will happen, but they often give days or weeks to move people away. The two halves of the subject are therefore knowing what a volcano can do, and listening to what it is doing now.

## Hazard is not risk

A **volcanic hazard** is the probability that a damaging event, such as a mudflow, reaches a given place within a given time. **Risk** also counts what is there to be damaged. It is often summarised as

$$
\text{risk} = \text{hazard}\times\text{exposed value}\times\text{vulnerability},
$$

where vulnerability is the fraction of the exposed value (people, buildings) lost if the event occurs. A violent volcano on an empty island is a great hazard and a small risk. Nobody can prevent an eruption. Dams and channels can keep some mudflows away from a place, but land use, shelters and evacuation, which reduce the other two factors, usually do more.

**Example.** Large mudflows descend the valley of the Puyallup River, below Mount Rainier (USA), every $500$ to $1000$ years. If they occur at random at a mean rate $1/\tau$, as in a [Poisson process](../../probability-and-statistics/stochastic-processes/poisson-process.md), the probability of at least one in a time $t$ is $P = 1 - e^{-t/\tau}$. For $t = 50$ years this is $9.5\%$ with $\tau = 500$ years and $4.9\%$ with $\tau = 1000$. An event that sounds remote is quite likely during the life of a house.

## What a volcano can do

- **Lava flows** burn and bury what lies in their path, and mostly follow valleys. They usually advance slowly enough for people to leave, so they destroy property more than lives.
- **Pyroclastic density currents** are the deadliest hazard. They move at about $100\unit{km/h}$ on average and up to $700\unit{km/h}$, at $200$ to $700\unit{^\circ C}$. They cannot be outrun, and the dilute part can climb out of valleys: in 1991 a surge at Mount Unzen in Japan killed 43 people on a spur above the main flow. See [pyroclastic deposits](pyroclastic-deposits.md).
- **Lahars** are flows of volcanic debris and water, often as dense as wet concrete. The word is Javanese. They follow rivers, at tens of metres per second when large, and may travel more than $300\unit{km}$. Water comes from melted snow and ice, a crater lake or heavy rain, so lahars can strike years after an eruption. They caused about $17\%$ of the deaths linked to volcanoes between 1783 and 1997.
- **Ash fall** reaches farthest. A layer $10\unit{cm}$ thick with a wet density of $1500\unit{kg/m^3}$ loads a roof with $1500\times9.81\times0.1 \approx 1.5\unit{kPa}$, or $150\unit{kg}$ on each square metre, and roofs may collapse. In jet engines ash melts and sticks to the turbine blades. After dangerous encounters in 1982 and 1989, nine centres were set up to warn aircraft of ash clouds.
- **Gases.** Carbon dioxide is denser than air and can collect unseen in hollows. Sulfur dioxide irritates the lungs. When a large eruption carries it into the stratosphere it becomes a veil of sulfuric acid droplets that reflects sunlight and can cool the surface by a few tenths of a degree for one to three years.
- **Flank collapse and tsunamis.** Volcanoes are steep piles of weak rock, and part of one can slide away.

**A small eruption can be a great disaster.** In 1985 a modest eruption of Nevado del Ruiz in Colombia melted part of its ice cap. Lahars ran down the valleys at about $60\unit{km/h}$ and buried the town of Armero, killing more than $20\,000$ people. At that speed a flow takes $50$ minutes for $50\unit{km}$. High ground may be only a short walk away: a warning that reaches people in time is enough to save them.

## Listening: earthquakes and tremor

Seismometers are the backbone of most volcano observatories, because an awakening volcano shakes. Three kinds of signal are distinguished:

- **Volcano-tectonic earthquakes** are ordinary small [earthquakes](../../geophysics/solid-earth/earthquake-seismology.md), with sharp onsets and high frequencies. They show that rock is breaking around moving magma.
- **Long-period events** are dominated by low frequencies. They are attributed to the resonance of cracks and conduits filled with fluid, like the banging of water pipes, and suggest rising gas pressure.
- **Tremor** is a continuous vibration that lasts minutes to days.

Hypocentres that become shallower, more long-period events and strong tremor together indicate growing danger. In December 2000 such signals led scientists to forecast an eruption of Popocatépetl, in Mexico, within two days. Tens of thousands of people were evacuated, and the eruption came about 48 hours later.

## Measuring the swelling

Magma that accumulates underground makes room for itself and pushes the surface up. In the simplest model, due to Kiyoo Mogi, the reservoir is a small sphere at depth $d$ in a uniform elastic half-space. If its volume grows by $\Delta V$, the ground at horizontal distance $r$ rises by

$$
u_z(r) = \frac{(1-\nu)\,\Delta V}{\pi}\,\frac{d}{(r^2 + d^2)^{3/2}},
$$

where $\nu$ is Poisson's ratio, about $0.25$ for rock. Dimensions check: $\mathrm{m^3\cdot m/m^3 = m}$.

**Example.** A reservoir at $d = 4\unit{km}$ grows by ten million cubic metres ($\Delta V = 10^7\unit{m^3}$). Above it the uplift is $0.75\,\Delta V/(\pi d^2) = 0.15\unit{m}$. At $d = 8\unit{km}$ it is four times smaller, $3.7\unit{cm}$, but spread more widely. Setting $u_z(r) = \frac12u_z(0)$ gives $r = d\sqrt{2^{2/3} - 1} = 0.77\,d$. The *width* of the bulge thus tells the depth, and then its height tells the volume change. The magma that entered can take up more than $\Delta V$, because the magma already there is compressed.

![Top: uplift of the ground when ten million cubic metres are added to a small magma body at 4 km depth (solid) and at 8 km depth (dashed), calculated with the Mogi model. Bottom: positions of the two sources at the same horizontal scale. The deeper source gives a lower and broader bulge](../../../figures/geology/igneous-rocks-and-volcanism/uplift-above-magma-source.svg)

Satellite navigation receivers see such movements at the centimetre level or better. Radar interferometry from satellites (InSAR) compares two images and maps the whole bulge: with a wavelength of $5.6\unit{cm}$ one colour cycle means $2.8\unit{cm}$ of motion towards the satellite, so $15\unit{cm}$ gives about five cycles. Tiltmeters detect changes in slope. The maximum in the example is $32$ microradians, a rise of $3\unit{cm}$ over a kilometre.

Volcanoes with shallow reservoirs, such as those of Hawaii, swell before eruptions and sink after them. At Mount St. Helens in 1980 the north flank bulged for weeks before it slid away on 18 May and released the pressure in a sideways blast.

## Smelling the magma

Gas comes out of solution as magma rises ([eruption styles](volcanic-eruption-styles.md)). Carbon dioxide, the less soluble, escapes first and sulfur dioxide at shallower depth, so an increase of the ratio $\mathrm{CO_2/SO_2}$ can announce new magma from below. At Etna it rose before eruptions in 2006.

The flux of $\mathrm{SO_2}$, measured from its absorption of ultraviolet light, gives a mass balance. In May 1991 the emission of Pinatubo (Philippines) grew tenfold in two weeks to about $5000$ tonnes per day. Suppose the magma loses $0.1\%$ of its mass as sulfur. Since $\mathrm{SO_2}$ weighs twice as much as the sulfur in it, each kilogram of magma yields $2\unit{g}$. The flux then requires $5\times10^6/0.002 = 2.5\times10^9\unit{kg}$ of magma degassing per day, or $10^6\unit{m^3}$ at $2500\unit{kg/m^3}$. Fresh magma was clearly close. The emission then fell, probably because hardened magma sealed the conduit, and after weeks of steam explosions magma reached the surface in June. Lahar warnings based on rain gauges and ground vibration later saved hundreds of lives there.

## Limits and common mistakes

- **Less gas is not always good news.** It can mean a blocked conduit and rising pressure.
- **Unrest is not eruption.** Magma often stalls. A forecast is a probability, and false alarms are part of the price.
- **Some eruptions give little warning.** Steam explosions, such as that of Ontake (Japan) in 2014, need no new magma.
- **"It has never erupted, so it is safe."** Of the largest explosive eruptions between 1800 and the mid-1990s, about three quarters came from volcanoes with no earlier historical eruption. In 1995 fewer than a quarter of the historically active volcanoes were monitored.
- **A forecast is useless if it does not arrive.** In 2002 a local expert's warning about Nyiragongo (Congo) was not acted upon, and lava destroyed about $40\%$ of the city of Goma.
- **Model limits.** Real reservoirs are not points, crust is not uniform, and hot water can also lift the ground. Deformation alone does not identify magma.

## Connections

The hazard of a volcano follows from its [type and structure](volcano-types-and-landforms.md) and is read from its past [deposits](pyroclastic-deposits.md). Collapses and debris flows on other slopes are treated in [mass wasting](../geomorphology/mass-wasting.md), and satellite methods in [remote sensing](../field-methods/remote-sensing-in-geology.md).
