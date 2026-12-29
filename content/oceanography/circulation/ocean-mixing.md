---
id: oceanography/circulation/ocean-mixing
title: "Ocean mixing"
summary: "Turbulent mixing in the surface and bottom layers, breaking internal waves, double diffusion and salt fingers."
prerequisites: [fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification, oceanography/seawater/thermocline-and-pycnocline]
tags: [oceanography, ocean-mixing, turbulence, mixed-layer, double-diffusion, internal-waves]
aliases: [mescolamento oceanico, strato mescolato, dita di sale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Mixed layer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Mixed_layer"
    license: "CC-BY-SA-4.0"
    note: "Energy sources of the surface mixed layer, Langmuir circulation, depths over 2000 m in the Labrador Sea, criteria of 0.5 °C and 0.125 in sigma-t."
  - title: "Topographic enhancement of vertical turbulent mixing in the Southern Ocean"
    author: "A. Mashayek, R. Ferrari, S. Merrifield, L. St. Laurent, J. R. Ledwell, A. Naveira Garabato"
    url: "https://link.springer.com/article/10.1038/ncomms14197"
    license: "CC-BY-4.0"
    note: "Mean diffusivity 2e-5 m²/s at 1500 m; tracer value 3.6e-4; simulated tracer 1.6e-3 within 1 km of the bottom, 4e-5 above; flux coefficient 0.2; Munk's estimate."
  - title: "Turbulent diapycnal fluxes as a pilot Essential Ocean Variable"
    author: "A. Le Boyer, N. Couto, M. H. Alford and others"
    url: "https://oceanrep.geomar.de/id/eprint/59496/1/fmars-10-1241023.pdf"
    license: "CC-BY-4.0"
    note: "Relation between diffusivity, dissipation rate and N², mixing coefficient near 0.2, shear probes, agreement with dye release experiments, range of dissipation rates."
  - title: "Double diffusive convection"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Double_diffusive_convection"
    license: "CC-BY-SA-4.0"
    note: "Finger and diffusive types, mechanism of salt fingers, density ratio and Lewis number."
---

Pour cream gently on cold coffee and it stays on top. One turn of the spoon and it is gone. The ocean is a layered drink of the same kind, with warm light water over cold dense water, and the question of this page is who holds the spoon. Mixing across the layers carries heat downwards and nutrients upwards, and it lets the dense water that sinks near the poles become light enough to rise again.

Mixing *along* surfaces of equal density costs almost nothing, and eddies do it efficiently. Mixing *across* them, called **diapycnal** mixing, means lifting heavy water and pushing light water down. It needs energy. That is why it is weak, uneven, and important.

## Turbulence as a diffusivity

Molecules alone are hopelessly slow. Heat diffuses in water at about $\kappa_T=1.4\times10^{-7}\unit{m^2/s}$, so crossing a thickness $d=100\unit{m}$ takes a time of order $d^2/\kappa_T$, more than two thousand years. Turbulence stretches and folds the water until differences lie a millimetre to centimetres apart, and there molecules finish the work quickly.

The average effect is described by a **turbulent diffusivity** $K$, in $\mathrm{m^2/s}$, defined by the flux it produces. For temperature the downward heat flux is $\rho c_pK\,\partial T/\partial z$, with $z$ upwards.

**How much energy does it need?** Consider steady turbulence in water with [buoyancy frequency](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification.md) $N$, where $N^2=-(g/\rho)\,\partial\rho/\partial z$. The turbulent mass flux is $-K\,\partial\rho/\partial z$, directed upwards. Lifting this mass against gravity takes a power per unit mass

$$
B = \frac g\rho\left(-K\frac{\partial\rho}{\partial z}\right) = KN^2 .
$$

The rest of the energy supplied to the turbulence is dissipated by viscosity at a rate $\varepsilon$, in $\mathrm{W/kg}$. If $B$ is a fraction $\Gamma$ of $\varepsilon$, then

$$
K = \Gamma\,\frac{\varepsilon}{N^2}.
$$

The coefficient $\Gamma$ is usually taken as about $0.2$. It is not a constant of nature, but it varies far less than $\varepsilon$, whose observed values span at least six orders of magnitude. For $K=2\times10^{-5}\unit{m^2/s}$ and $N=5\times10^{-3}\unit{rad/s}$ the formula gives $\varepsilon=2.5\times10^{-9}\unit{W/kg}$. That is $2.6\unit{kW}$ for a whole cubic kilometre of water, the power of an electric kettle.

## The surface mixed layer

At the top, energy is plentiful. Three agents stir the **mixed layer**.

- **Waves.** Breaking waves inject much energy, most of it lost within a few metres. Waves interacting with currents also drive *Langmuir circulation*, rolls that reach tens of metres.
- **Wind-driven currents.** The shear at the base of the layer can overturn the stratified water below when the *Richardson number* $N^2/(\partial u/\partial z)^2$ falls below about $\tfrac14$ (see [Kelvin-Helmholtz instability](../../fluid-dynamics/instabilities-and-turbulence/kelvin-helmholtz-instability.md)).
- **Loss of buoyancy.** Cooling, evaporation or salt rejected by freezing make the surface water dense, and it sinks. This convection produces the deepest mixed layers, over $2000\unit{m}$ in places such as the Labrador Sea.

**The cost of deepening.** Let the density increase linearly with depth, $\rho=\rho_0(1-N^2z/g)$, and stir the top $h$ metres to uniformity at the mean density $\rho_0(1+N^2h/2g)$. The potential energy per unit area rises by

$$
\Delta E = \int_{-h}^0\rho_0\frac{N^2}g\left(\frac h2+z\right)gz\,\dd z = \rho_0N^2h^3\left(\frac13-\frac14\right) = \frac{\rho_0N^2h^3}{12}.
$$

With $N=0.010\unit{rad/s}$ and $h=50\unit{m}$, $\Delta E=1.1\unit{kJ/m^2}$. For $100\unit{m}$ it is eight times as much. The cube explains why summer layers are shallow and why storms deepen them by small steps. Winter cooling, which removes the stratification itself, is far more effective.

The depth of the layer is a matter of definition. A common choice is the depth where the temperature is $0.5\unit{K}$ below the surface value, or the density $0.125\unit{kg/m^3}$ above it. Such a depth records mixing over recent weeks, not turbulence at that moment.

## Breaking internal waves

Below the mixed layer the direct action of the wind is shielded by the [pycnocline](../seawater/thermocline-and-pycnocline.md). Energy arrives instead through [internal waves](../waves-and-tides/internal-waves-in-the-ocean.md), generated by changing winds and by tides that flow over a rough bottom. When their shear grows too strong they overturn and break, like surf inside the ocean.

This mixing is patchy. In a sector of the Southern Ocean, a study published in 2017 found $K\approx2\times10^{-5}\unit{m^2/s}$ on average at a depth of $1500\unit{m}$, far above the sea floor. Yet a tracer released in the same region spread as if $K=(3.6\pm0.6)\times10^{-4}\unit{m^2/s}$, over ten times more. The authors followed a simulated tracer, with mixing prescribed from the turbulence measurements. The part of it within one kilometre of the bottom met an average $K\approx1.6\times10^{-3}\unit{m^2/s}$, the rest only about $4\times10^{-5}$. The small share that washes over tall topography, and lingers there, dominates the result. **Bottom layers** are stirred also by the friction of currents and tides on the bed, and near a slope mixed water can slide away along density surfaces into the interior.

## How much mixing does the ocean need?

In 1966 Walter Munk turned the question around. Suppose that dense water sinks at high latitudes and rises uniformly elsewhere, at a speed $w$, while heat diffuses down to meet it. In a steady state

$$
w\frac{\dd T}{\dd z} = K\frac{\dd^2T}{\dd z^2}
\quad\Longrightarrow\quad
T = T_\text{d}+\Delta T\,e^{wz/K},
$$

so the thermocline has a thickness $K/w$. To warm the rising water over a scale of $1\unit{km}$ at $w=1\times10^{-7}\unit{m/s}$ ($3\unit{m}$ per year) one needs $K=10^{-4}\unit{m^2/s}$, about a thousand times the molecular value. Over $3.6\times10^{14}\unit{m^2}$ of ocean this $w$ carries $36$ million $\mathrm{m^3/s}$. With the weak interior value $2\times10^{-5}$ the scale would be $200\unit{m}$.

The gap between the two values started a long debate. The present view has two parts: strong mixing over rough topography raises the average, and part of the deep water returns to the surface in the Southern Ocean along sloping density surfaces, drawn up by the wind, with little need of mixing. How the shares divide is still being studied. See also [thermohaline circulation](thermohaline-circulation.md).

![Left: a layer with linear density is stirred to 50 m; the water column gains potential energy and a sharp step forms at the base. Right: temperature profile when uniform upwelling of 3 m per year balances downward diffusion, for two diffusivities. Both computed from the formulas in the text](../../../figures/oceanography/circulation/mixed-layer-and-advective-diffusive-profile.svg)

## Double diffusion and salt fingers

Mixing can happen even without a spoon. Heat diffuses in water about a hundred times faster than salt. Put warm salty water over cooler, fresher, denser water. A parcel displaced downwards soon loses its extra heat to its surroundings but keeps its salt. It becomes heavier than its neighbours and sinks further. The result is a carpet of **salt fingers**, narrow columns sinking and rising side by side.

A simple estimate gives the condition. Let a finger with vertical speed $w'$ and horizontal wavenumber $k$ be in balance between vertical advection and sideways diffusion:

$$
T' = -\frac{w'}{\kappa_Tk^2}\frac{\partial T}{\partial z},\qquad S' = -\frac{w'}{\kappa_Sk^2}\frac{\partial S}{\partial z}.
$$

The buoyancy is $g(\alpha T'-\beta S')$, where $\alpha$ and $\beta$ measure how density responds to temperature and salinity. It has the same sign as $w'$, and so drives the finger, if

$$
1 < R_\rho = \frac{\alpha\,\partial T/\partial z}{\beta\,\partial S/\partial z} < \frac{\kappa_T}{\kappa_S}\approx100 .
$$

The lower limit says that the water column is stable as a whole. Viscosity, ignored here, slows the fingers, and in a layer of finite thickness it makes the condition somewhat stricter. Fingers transport more salt, in density terms, than heat, so they make the lower water *denser* and the upper water lighter: the opposite of turbulent mixing. They live on the potential energy stored in the salt.

In the reverse case, cold fresh water above warm salty water, the *diffusive* regime forms stacks of uniform layers separated by thin steps. It occurs for example near melting ice.

## Worked example: heat through the thermocline

Where the temperature changes by $2\unit{K}$ in $100\unit{m}$ and $K=2\times10^{-5}\unit{m^2/s}$, the heat flux is $1025\times3990\times2\times10^{-5}\times0.020=1.6\unit{W/m^2}$. Molecular conduction alone would give $0.01\unit{W/m^2}$. *Check:* sunlight and heat exchange at the surface are of order $100\unit{W/m^2}$, so the thermocline is a good insulator, and most heat absorbed in summer stays near the surface.

## Measurement and common mistakes

Probes falling freely through the water measure velocity shear at scales of centimetres, from which $\varepsilon$ and then $K$ are obtained. Dye or tracer released on a density surface gives $K$ from the rate at which it thickens. Over smooth topography the two methods have agreed; over rough topography they can differ tenfold, as in the case above, because each samples differently. Turbulence is also intermittent, and a few strong events can dominate the mean.

- **Confusing stirring and mixing.** Stirring sharpens contrasts; only molecular diffusion erases them.
- **Treating $K$ as a property of water.** It is a property of the flow, and varies by orders of magnitude.
- **Using one $K$ for heat and salt.** It is reasonable for turbulence and wrong for salt fingers.
