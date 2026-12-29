---
id: climate-science/climate-system-and-forcing/aerosol-cloud-interactions
title: "Aerosol-cloud interactions"
summary: "How aerosols change cloud droplet number, brightness and lifetime, the Twomey effect, ship tracks and the uncertainty they add."
prerequisites: [climate-science/climate-system-and-forcing/aerosols-and-climate]
tags: [climate, aerosols, clouds, albedo, twomey-effect]
aliases: [interazioni aerosol-nubi, effetto Twomey, effetto indiretto degli aerosol]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Ship tracks"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ship_tracks"
    license: "CC-BY-SA-4.0"
    note: "First seen in 1965; droplet number more than doubled, radius down 6 %, liquid water doubled; about 25 % of tracks dimmer than surroundings; 2020 fuel rule."
  - title: "Particulates"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Particulates"
    license: "CC-BY-SA-4.0"
    note: "First and second indirect effects (Twomey, Albrecht), semi-direct effect, more and smaller droplets around human-made particles."
  - title: "Cloud albedo"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cloud_albedo"
    license: "CC-BY-SA-4.0"
    note: "Dependence of albedo on liquid water, thickness and droplet size; range from under 10 % to over 90 %; clouds give about half of Earth's albedo."
---

Crush a block of clear ice and it turns white. Nothing has been added, but there are many more surfaces to reflect light. A cloud behaves in the same way. Share the same water among more droplets, each smaller, and the cloud becomes brighter.

The number of droplets depends on the number of particles on which they can form. Pollution adds particles. So it can brighten clouds, reflect more sunlight and cool the planet, with an effect that may be larger than that of the particles alone. It is also much harder to measure, because clouds vary enormously for other reasons.

## From particles to droplets

As shown in [cloud physics](../../geophysics/atmosphere-and-ocean/cloud-physics.md), a droplet starts on a particle that is large and soluble enough to grow freely at the supersaturation reached in the rising air. Such particles are called **cloud condensation nuclei**. Sulfate and sea salt are good nuclei, and fresh soot is a poor one.

The droplet number $N$ increases with the number of nuclei, but less than in proportion. When many droplets grow at once, they consume the vapour quickly, the supersaturation peaks at a lower value, and the smaller particles are left out. The response is strongest in clean air, over remote oceans, and weak where the air is already polluted. An added particle does most where there were few.

## The Twomey effect

Consider a uniform layer cloud of depth $H$, with $N$ droplets per unit volume, all of radius $r$, and a mass $w$ of liquid water per unit volume. The water content fixes the radius:

$$
w=\frac43\pi r^3\rho_wN\quad\Longrightarrow\quad r=\left(\frac{3w}{4\pi\rho_wN}\right)^{1/3}.
$$

Droplets are much larger than the wavelength of light, and each removes from the beam about twice its cross-section. The optical depth is then

$$
\tau=2\pi r^2NH\ \propto\ N^{1/3}\,w^{2/3}\,H .
$$

**From optical depth to albedo.** Follow two streams of diffuse light, $F_\downarrow$ and $F_\uparrow$, through the cloud. Droplets hardly absorb visible light, so what one stream loses the other gains:

$$
\frac{\dd F_\downarrow}{\dd\tau}=\frac{\dd F_\uparrow}{\dd\tau}=-\gamma\,(F_\downarrow-F_\uparrow).
$$

The net flux $F=F_\downarrow-F_\uparrow$ does not vary with depth, so $F_\downarrow$ falls linearly from its value $F_0$ at the top. If the surface below is dark, $F_\uparrow=0$ at the base, where therefore $F_\downarrow=F$. Thus $F=F_0-\gamma\tau F$, that is, $F=F_0/(1+\gamma\tau)$. The reflected fraction is

$$
A=1-\frac F{F_0}=\frac{\gamma\tau}{1+\gamma\tau}.
$$

The constant $\gamma$ is small because droplets scatter mainly forwards. In a common version of this approximation $\gamma=\tfrac{\sqrt3}2(1-g)$, where $g\approx0.85$ is the mean cosine of the scattering angle, so $\gamma\approx0.13$.

**Sensitivity to the droplet number.** Differentiating, $\dd A/\dd\ln\tau=\gamma\tau/(1+\gamma\tau)^2=A(1-A)$. At fixed water and depth, $\dd\ln\tau=\tfrac13\,\dd\ln N$. Hence

$$
\left(\frac{\partial A}{\partial\ln N}\right)_{w,H}=\frac{A(1-A)}3 .
$$

This is the **Twomey effect**. It is largest for $A=0.5$, where it equals $1/12$. Very thin clouds reflect too little for it to matter, and very thick ones are already nearly white. Low marine layer clouds, of intermediate albedo and in clean air over a dark sea, are the most sensitive.

![Left: albedo of a cloud with 0.3 g of water per cubic metre against droplet number, for three depths, in the two-stream approximation. Right: change in albedo per unit change of ln N, largest at an albedo of one half](../../../figures/climate-science/climate-system-and-forcing/twomey-effect.svg)

## Worked example

Take $w=0.3\unit{g/m^3}$, $H=300\unit{m}$ and $N=100$ droplets per cubic centimetre. Then $r=8.9$ micrometres, $\tau=15.1$ and $A=0.66$. Double the number at constant water: $r=7.1$ micrometres, $\tau=19.0$ and $A=0.71$. The derivative predicts a change of $\tfrac13(0.66)(0.34)\ln2=0.052$, close to the exact $0.050$.

Averaged over day and night, each square metre at the top of the atmosphere receives $340\unit{W/m^2}$. With a transmission of $0.76$ each way through the air above, the extra reflection over that cloud is $340\times0.58\times0.050\approx10\unit{W/m^2}$.

**Global scale.** Let clouds that can respond cover a fraction $f=0.25$ of the Earth (an assumed value) with $A\approx0.5$. Then

$$
\Delta F\approx-340\times0.58\times0.25\times\tfrac1{12}\,\Delta\ln N\approx-4.1\,\Delta\ln N\unit{W/m^2}.
$$

A forcing of $-1\unit{W/m^2}$ needs $\Delta\ln N\approx0.24$, a rise of the mean droplet number by $28\,\%$. A modest change, unnoticeable to the eye, is enough to matter for the climate.

## Adjustments: water, lifetime and cover

The Twomey formula holds the water fixed. Real clouds do not.

- **Less drizzle.** Small droplets collide and merge less easily, so rain is delayed. The cloud may keep more water, last longer and cover more sky. This is the *Albrecht* or cloud lifetime effect, and adds cooling.
- **More evaporation.** Small droplets also evaporate faster at the cloud top, which promotes mixing with the dry air above. The cloud may lose water and become thinner, which offsets part of the cooling.
- **Heating by soot.** Absorbing particles warm the air around them, which can dissolve a cloud or, if they lie above it, strengthen the layer that keeps it in place.

At fixed $w$ the optical depth varies as $N^{1/3}H$. If the number of droplets doubles, a thinning of $1-2^{-1/3}\approx21\,\%$ is enough to cancel the brightening. The sign of the total therefore depends on a contest between small terms. On a global mean the evidence favours cooling, while the size of the adjustments, and in some clouds their sign, is debated.

These changes occur without any warming of the surface, within hours or days. For this reason they are now counted in the effective [radiative forcing](radiative-forcing.md), not among the feedbacks. Some older texts classify them differently.

## Ship tracks: an experiment by accident

In 1965 a weather satellite showed long bright lines in the clouds over the ocean. They were caused by the exhaust of ships. A narrow track lies beside clean cloud with the same weather, so the two can be compared.

One set of measurements found that in the tracks the number of droplets had more than doubled, the radius was about $6\,\%$ smaller, and the liquid water had doubled. The numbers can be checked: $w\propto Nr^3$ gives $N$ larger by a factor $2/0.94^3=2.4$. In that case the extra water contributed more to the optical depth ($2^{2/3}=1.59$) than the larger number ($2.4^{1/3}=1.34$).

Not every track is brighter. Among several hundred seen between 2006 and 2009, about a quarter were dimmer than their surroundings. They had lost water, probably because the air above was dry.

In 2020 an international rule lowered the permitted sulfur in ship fuel by $86\,\%$, and visible tracks became much rarer. How much this has added to recent warming is under study.

## How large, and how uncertain

The IPCC's [Sixth Assessment Report](https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-7/) (2021) gives an effective forcing from aerosol-cloud interactions of $-1.0\unit{W/m^2}$ for 1750-2014, with a range from $-1.7$ to $-0.3$. In our estimate, with no adjustments, the ends of that range correspond to a rise of the droplet number by $51\,\%$ and $8\,\%$. This is the largest uncertainty in the human forcing. There are three main reasons.

1. Nobody measured droplet numbers in 1750, and the effect depends strongly on how clean the air was.
2. Clouds and particles are correlated for reasons other than cause and effect, since the same winds bring both.
3. The processes occur over metres, and models must represent them within cells of many kilometres.

The uncertainty spreads. If the hidden cooling is strong, the observed warming was produced by a small net forcing, and the climate must be more sensitive. If it is weak, the climate is less sensitive.

## Common mistakes

- **Taking "smaller droplets" as the cause by itself.** Smaller droplets at constant water means more of them, and it is the total area that counts.
- **Reading ship tracks as a global average.** They form in the most sensitive clouds, in still and clean air.
- **Confusing this with [cloud feedback](../feedbacks-and-sensitivity/cloud-feedbacks.md).** That is the response of clouds to warming, and this is their response to particles.

The deliberate use of the same mechanism, by spraying sea salt, is discussed in [solar radiation modification](../mitigation-physics/solar-radiation-modification.md).
