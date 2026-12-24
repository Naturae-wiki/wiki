---
id: geophysics/atmosphere-and-ocean/cloud-physics
title: Cloud physics
summary: Formation of cloud droplets and ice crystals and the processes leading to precipitation.
prerequisites: [geophysics/atmosphere-and-ocean/atmospheric-thermodynamics]
tags: [atmosphere, meteorology, clouds, nucleation, supersaturation, precipitation]
aliases: [fisica delle nubi, microfisica delle nubi]
references:
  - title: Cloud physics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cloud_physics
    license: CC-BY-SA-4.0
    note: Checked that supersaturation rarely exceeds 1-2 percent, the role of nuclei, supercooling down to about -38 C, ice nucleating particles, the warm-rain process and Bergeron's mechanism.
  - title: Köhler theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/K%C3%B6hler_theory
    license: CC-BY-SA-4.0
    note: Checked the Kelvin and Raoult terms, Köhler's 1936 paper, and the example of a salt particle of dry diameter 0.05 micrometres, which grows freely at 0.35 percent but not at 0.3.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A low cloud is not vapour: like the white plume of a kettle, it is made of liquid drops, each about a hundredth of a millimetre in size and so light that the slightest updraught holds it up. A raindrop is about a hundred times wider and holds the water of a million cloud droplets. Cloud physics answers two questions that turn out to be surprisingly hard. How does vapour manage to start a droplet at all? And how do some droplets grow a millionfold in the hour or less that a shower cloud lives? The first answer is dust and salt. The second is collisions, or ice.

## Supersaturation and the cost of a surface

[Atmospheric thermodynamics](atmospheric-thermodynamics.md) follows rising air up to the level where it saturates. Let $e$ be the vapour pressure and $e_s(T)$ its saturation value over a *flat* surface of pure water. The **saturation ratio** is $S = e/e_s$ and the **supersaturation** is $s = S - 1$, usually quoted in per cent.

At $S = 1$ a flat surface neither gains nor loses water, but a tiny droplet evaporates. To see why, compute the change in [Gibbs free energy](../../thermodynamics/thermodynamic-potentials/gibbs-free-energy.md) when vapour forms a drop of radius $r$ at constant temperature. Condensing a kilogram of vapour from pressure $e$ rather than $e_s$ lowers the free energy by $R_vT\ln S$, where $R_v = 461.5\unit{J/(kg\,K)}$. Making the surface costs $\sigma$ per unit area, with $\sigma = 0.0756\unit{N/m}$ the surface tension of cold water. With $\rho_w$ the density of water,

$$
\Delta G(r) = 4\pi r^2\sigma - \frac43\pi r^3\rho_wR_vT\ln S.
$$

For small $r$ the surface term wins and growth costs energy. The peak is where $\dd(\Delta G)/\dd r = 8\pi r\sigma - 4\pi r^2\rho_wR_vT\ln S = 0$, that is,

$$
r^* = \frac{2\sigma}{\rho_wR_vT\ln S} = \frac{A}{\ln S},\qquad A = \frac{2\sigma}{\rho_wR_vT}.
$$

A drop smaller than $r^*$ evaporates; a larger one grows. Read the other way, a pure drop of radius $r$ is in balance with vapour only at $S = e^{A/r} \approx 1 + A/r$. This rise of vapour pressure over a curved surface is the **Kelvin effect**. At $5\unit{^\circ C}$, $A = 1.18\times10^{-9}\unit{m}$.

**Why pure vapour does not form clouds.** At $S = 1.01$ the critical radius is $0.12\unit{\mu m}$. A drop of that size contains $2\times10^8$ molecules, which would have to come together by chance. The energy barrier, $\Delta G(r^*) = \frac43\pi r^{*2}\sigma$, is about a million times $k_BT$, which rules it out. Even at $S = 4$ the barrier is about $60\,k_BT$. Yet in real clouds the supersaturation seldom exceeds one or two per cent.

## Cloud condensation nuclei: the Köhler curve

Droplets start instead on particles already in the air: sea salt, sulfates, some dusts and organic material. A soluble particle takes up water and becomes a drop of solution, and dissolved ions lower the vapour pressure in proportion to their number (Raoult's law). For a dilute solution the reduction factor is $1 - n_s/n_w$, where $n_s$ and $n_w$ are the moles of dissolved ions and of water. A salt of mass $m_s$ and molar mass $M_s$ that splits into $i$ ions gives $n_s = i\,m_s/M_s$, and the drop holds $n_w = \frac43\pi r^3\rho_w/M_w$ moles of water, with $M_w$ its molar mass. So

$$
\frac{n_s}{n_w} = \frac{B}{r^3},\qquad B = \frac{3\,i\,m_sM_w}{4\pi\rho_wM_s}.
$$

Multiplying the two effects and keeping first-order terms, the supersaturation at which a drop is in balance is

$$
s_\text{eq}(r) = \frac Ar - \frac B{r^3}.
$$

This is the **Köhler equation**, published by Hilding Köhler in 1936. Setting its derivative $-A/r^2 + 3B/r^4$ to zero locates the maximum:

$$
r_c = \sqrt{\frac{3B}{A}},\qquad s_c = \frac{2A}{3r_c} = \sqrt{\frac{4A^3}{27B}}.
$$

Left of the peak the balance is stable: a drop that grows a little needs a higher supersaturation than is available and shrinks back. Such drops are *haze*. If the supersaturation exceeds $s_c$, no balance exists, and the drop is **activated**: it grows freely into a cloud droplet.

![Left: supersaturation in balance with a droplet of given radius, for salt nuclei of three masses; the dots mark the critical points, beyond which droplets grow freely, and the dashed curve is pure water. Right: growth in time at 0.3 percent supersaturation. Condensation (dashed) slows down as the drop grows, while collecting smaller drops (solid) speeds up and gives millimetre drops within about 40 minutes more](../../../figures/geophysics/atmosphere-and-ocean/cloud-droplet-growth.svg)

**Example.** For a sodium chloride particle of mass $10^{-18}\unit{kg}$ (dry radius $0.05\unit{\mu m}$, $i = 2$, $M_s = 0.0584\unit{kg/mol}$), $B = 1.47\times10^{-22}\unit{m^3}$. Then $r_c = 0.61\unit{\mu m}$ and $s_c = 0.13\%$. A particle ten times lighter needs $0.41\%$. As air rises through cloud base its supersaturation climbs, the largest nuclei activate first, and the droplets soon consume vapour as fast as cooling supplies it. That is what keeps $s$ below about one per cent. Air rich in nuclei makes more, smaller droplets from the same water.

## Growth by condensation is fast, then slow

Vapour reaches a drop by diffusion. In a steady state the mass crossing every sphere of radius $R$ around the drop is the same, $\dot m = 4\pi R^2D\,\dd\rho_v/\dd R$, with $D$ the diffusivity and $\rho_v$ the vapour density. Integrating from the surface $R = r$ to far away gives $\dot m = 4\pi rD(\rho_\infty - \rho_r)$. Heat flows out in the same way and carries away the latent heat: $L\dot m = 4\pi rK(T_r - T)$, with $K$ the thermal conductivity of air and $T_r$ the drop's temperature. The drop is slightly warm, which raises the vapour density at its surface. Using the [Clausius–Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md) and $\rho_s = e_s/(R_vT)$, this is

$$
\rho_r = \rho_s\left[1 + \left(\frac{L}{R_vT^2} - \frac1T\right)(T_r - T)\right],\qquad \rho_\infty = (1 + s)\rho_s.
$$

Eliminating $T_r$ and writing $\dot m = 4\pi r^2\rho_w\dot r$,

$$
r\frac{\dd r}{\dd t} = G\,s,\qquad \frac1G = \frac{\rho_wR_vT}{D\,e_s} + \frac{\rho_wL}{KT}\left(\frac{L}{R_vT} - 1\right),
$$

and so $r^2 = r_0^2 + 2Gst$. At $5\unit{^\circ C}$, with $e_s = 872\unit{Pa}$, $D = 2.2\times10^{-5}\unit{m^2/s}$, $K = 0.024\unit{W/(m\,K)}$ and $L = 2.5\times10^6\unit{J/kg}$, $G = 7.3\times10^{-11}\unit{m^2/s}$.

Take $s = 0.3\%$. A droplet reaches $10\unit{\mu m}$ in about $4$ minutes and $25\unit{\mu m}$ in $24$ minutes. A radius of $1\unit{mm}$ would take $26$ days. Condensation makes clouds, but it cannot make rain.

## Warm rain: collision and coalescence

Large drops fall faster than small ones and sweep them up. A drop of radius $r$ falling at speed $v(r)$ through a cloud holding a mass $w$ of small droplets per unit volume clears a cylinder of cross-section $\pi r^2$, so $\dot m = E\,\pi r^2v\,w$, where the efficiency $E$ allows for droplets carried around it by the airflow. With $\dot m = 4\pi r^2\rho_w\dot r$,

$$
\frac{\dd r}{\dd t} = \frac{E\,w\,v(r)}{4\rho_w}.
$$

The fall speed follows from balancing weight and air drag. For small drops, Stokes drag $6\pi\eta rv$ gives $v = 2\rho_wgr^2/9\eta$: about $1.2\unit{cm/s}$ at $r = 10\unit{\mu m}$, with $\eta = 1.75\times10^{-5}\unit{Pa\,s}$ the viscosity of air. At $1\unit{mm}$, where drag is turbulent, it is about $7\unit{m/s}$. Because $v$ increases with $r$, growth accelerates. For $w = 1\unit{g/m^3}$ and $E = 1$, a drop starting at $25\unit{\mu m}$ reaches $1\unit{mm}$ in $38$ minutes. Real efficiencies are much lower for the smallest collectors, so the first few lucky large droplets are the bottleneck.

## Cold clouds: ice grows at the expense of water

Cloud droplets do not freeze at $0\unit{^\circ C}$. Without a suitable solid particle, a *supercooled* droplet can stay liquid down to about $-38\unit{^\circ C}$. Ice-nucleating particles, such as mineral dust, trigger freezing at higher temperatures but are rare, so ice crystals and supercooled droplets often coexist.

Molecules are bound more tightly in ice, by the latent heat of fusion $L_f = 3.34\times10^5\unit{J/kg}$. Writing the Clausius–Clapeyron solution for each phase, starting from equal pressures at $T_0 = 273.15\unit{K}$, and dividing,

$$
\frac{e_s}{e_i} = \exp\left[\frac{L_f}{R_v}\left(\frac1T - \frac1{T_0}\right)\right],
$$

where $e_i$ is the saturation pressure over ice. At $-15\unit{^\circ C}$ the ratio is $1.17$ (about $1.16$ if one allows for the slow decrease of $L_f$ below $0\unit{^\circ C}$). Air just saturated for droplets is therefore supersaturated by some $16\%$ for ice, against a few tenths of a per cent available to droplets in a warm cloud. The crystals grow quickly, the vapour falls below saturation for water, and the droplets evaporate to feed them. This is the **Wegener–Bergeron–Findeisen process**. The crystals then clump into snowflakes or collect freezing droplets as graupel and hail, and melt into rain if the air below is warm.

## Checks

- **Dimensions.** $\sigma/(\rho_wR_vT)$ is $\mathrm{(N/m)/(J/m^3) = m}$. $E\,w\,v/\rho_w$ is a speed.
- **Large drops.** As $r \to \infty$, $s_\text{eq} \to 0$: the flat surface is recovered.
- **No salt.** With $B = 0$ the curve has no maximum, and small drops are always unstable.
- **Limits of the model.** The growth law leaves out the curvature and salt terms, which matter below a micrometre or so. Real clouds are turbulent, mix with dry air and hold drops of many sizes, all of which alter these growth times.

## Common mistakes

- **"Cold air holds less water."** Air does not hold vapour like a sponge. Saturation is a balance between vapour and liquid that depends on temperature.
- **Thinking clouds are vapour.** Vapour is invisible; the white is light scattered by droplets or ice.
- **Assuming a cloud must rain.** Most droplets evaporate again. Rain needs collisions or ice, and time.
- **Extrapolating condensation.** The law $r \propto \sqrt t$ holds back large drops, however moist the air.

## Connections

The page starts at the condensation level found in [atmospheric thermodynamics](atmospheric-thermodynamics.md) and uses the [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md) that also drives the updraught. The large-scale ascent that makes layered clouds comes from *atmospheric dynamics*. Clouds in turn reflect sunlight and trap infrared radiation, with a large effect on [Earth's radiative balance](../climate-and-energy/earths-radiative-balance.md).
