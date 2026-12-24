---
id: experimental-methods/instrumentation/vacuum-technology
title: "Vacuum technology"
summary: "Pumps, gauges and techniques used to produce and measure low pressures."
prerequisites: []
tags: [experimental-methods, instrumentation, vacuum, pressure, vacuum-pumps, vacuum-gauges]
aliases: [tecnica del vuoto, tecnologia del vuoto, pompe da vuoto]
references:
  - title: "Vacuum"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Vacuum"
    license: "CC-BY-SA-4.0"
    note: "ISO 3529-1 vacuum ranges, mean free path of air at atmospheric pressure, torr = 133.322 Pa, Torricelli 1643, von Guericke 1654."
  - title: "Vacuum pump"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Vacuum_pump"
    license: "CC-BY-SA-4.0"
    note: "Positive displacement, momentum transfer and entrapment pumps; rotary vane limit near 0.1 Pa; backing of turbomolecular pumps; base pressure set by gas load; baking."
  - title: "Pressure measurement"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pressure_measurement"
    license: "CC-BY-SA-4.0"
    note: "Vacuum gauges: capacitance manometer, Pirani and thermocouple gauges, hot- and cold-cathode ionization gauges, their ranges and gas dependence."
  - title: "Molecular flow"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Molecular_flow"
    license: "CC-BY-SA-4.0"
    note: "Knudsen number and the limits of continuum, transitional and free molecular flow."
  - title: "Langmuir (unit)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Langmuir_(unit)"
    license: "CC-BY-SA-4.0"
    note: "One langmuir is an exposure of 1e-6 Torr for one second, giving roughly one monolayer."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Many experiments need the air out of the way. An electron beam in a microscope or an accelerator must travel metres without hitting a gas molecule; a freshly cleaned crystal surface must stay clean for hours; a cryostat needs empty space around its cold parts so that gas cannot carry heat in. **Vacuum technology** is the set of pumps, gauges, materials and habits used to produce such low pressures and to know how low they are. The idea to keep in mind is that a vacuum system is never empty: it is a balance between the gas the pumps remove and the gas that keeps arriving, from leaks and above all from the walls themselves.

## How empty is empty?

Pressure is measured in pascal; the older unit torr, one millimetre of mercury, is $133.322\unit{Pa}$, and atmospheric pressure is $101\,325\unit{Pa}$. The standard ISO 3529-1 names the ranges: **low** (rough) vacuum from atmosphere down to $100\unit{Pa}$, **medium** down to $0.1\unit{Pa}$, **high** vacuum down to $10^{-6}\unit{Pa}$, **ultra-high** vacuum down to $10^{-9}\unit{Pa}$, and **extreme-high** vacuum below that. The first laboratory vacuum was Torricelli's mercury barometer of 1643; Otto von Guericke built the first vacuum pump and demonstrated his Magdeburg hemispheres in 1654.

Three quantities from the *[kinetic theory of gases](../../thermodynamics/kinetic-theory-of-gases/molecular-model-of-an-ideal-gas.md)* tell what a pressure means physically.

**Number density.** From the *[ideal gas law](../../thermodynamics/temperature-and-heat/ideal-gas-law.md)*, $n = p/(k_\text{B}T)$. At room temperature even $10^{-8}\unit{Pa}$ leaves about $2.5\times10^{12}$ molecules per cubic metre.

**Mean free path.** The *[mean free path](../../thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules.md)* $\lambda = k_\text{B}T/(\sqrt2\,\pi d^2 p)$ is inversely proportional to pressure. For air at room temperature it is about $66\unit{nm}$ at one atmosphere, so $\lambda p \approx 6.7\times10^{-3}\unit{Pa\,m}$: about $7\unit{cm}$ at $0.1\unit{Pa}$ and $67\unit{m}$ at $10^{-4}\unit{Pa}$. The ratio of $\lambda$ to the size $D$ of the apparatus, the **Knudsen number** $\mathrm{Kn} = \lambda/D$, decides how the gas flows. Below about $\mathrm{Kn} = 0.001$ the gas is a continuous fluid (viscous flow); above about $10$ the molecules fly from wall to wall without meeting each other (**molecular flow**). Most high-vacuum engineering happens in the molecular regime.

**Wall flux.** The number of molecules striking a unit area per unit time is $\Phi = \tfrac14 n\bar v$, where $\bar v = \sqrt{8k_\text{B}T/(\pi m)}$ is the mean speed (see *[distribution of molecular speeds](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md)*). Combining with $n = p/(k_\text{B}T)$ gives

$$
\Phi = \frac{p}{\sqrt{2\pi m k_\text{B} T}} .
$$

For nitrogen at $293\unit{K}$ and $10^{-4}\unit{Pa}$ this is $2.9\times10^{18}$ molecules per square metre per second. A surface offers of order $10^{19}$ adsorption sites per square metre, so if every molecule sticks, a clean surface is covered in a few seconds. This is the origin of the surface scientist's unit, the langmuir: an exposure of $10^{-6}$ torr for one second, roughly one monolayer. To keep a surface clean for hours, the pressure must be in the ultra-high vacuum range.

## The pumping equation

Gas quantities in vacuum work are measured as $pV$ (in $\mathrm{Pa\,m^3}$), proportional to the number of molecules at fixed temperature. A pump is described by its **pumping speed** $S$, the volume of gas per second it removes at its inlet, in $\mathrm{m^3/s}$ or litres per second. The flow of gas through it, the **throughput**, is $Q = Sp$. Gas also enters the chamber at a rate $Q_\text{in}$, from leaks, permeation and desorption from the walls (outgassing). Conservation of molecules in a chamber of volume $V$ gives

$$
V\frac{\dd p}{\dd t} = -Sp + Q_\text{in} .
$$

With $Q_\text{in}$ constant, the solution is

$$
p(t) = \frac{Q_\text{in}}{S} + \left(p_0 - \frac{Q_\text{in}}{S}\right) e^{-St/V},
$$

an exponential decay with time constant $V/S$ towards the **ultimate pressure** $p_\text{ult} = Q_\text{in}/S$. Early in the pump-down the gas in the volume dominates; late, the gas load does.

**Conductance.** Pipes and openings limit the speed a pump can deliver. A component with pressures $p_1$ and $p_2$ at its ends passes a throughput $Q = C(p_1 - p_2)$, where $C$ is its **conductance**. For a thin opening of area $A$ in molecular flow, molecules cross from each side at the wall-flux rate, so the net number per second is $\tfrac14\bar v A(n_1 - n_2)$; multiplied by $k_\text{B}T$ this is $Q = \tfrac14\bar v A\,(p_1 - p_2)$, so

$$
C_\text{aperture} = \tfrac14 \bar v A ,
$$

independent of pressure. For air at $20^\circ\mathrm{C}$, $\bar v = 463\unit{m/s}$, and an opening of $1\unit{cm^2}$ has $C = 11.6\unit{L/s}$. A long tube conducts much less, because most molecules that enter are bounced back. Putting a conductance $C$ between a chamber and a pump of speed $S$, the throughput is the same through both: $Q = C(p_1 - p_2) = Sp_2$. Eliminating $p_2$ gives $Q = S_\text{eff}\,p_1$ with

$$
\frac{1}{S_\text{eff}} = \frac{1}{S} + \frac{1}{C},
$$

like resistors in series: the effective speed is always smaller than both.

## Worked example: pumping a chamber

A chamber of $V = 100\unit{L}$ is evacuated by a rotary pump of $S = 5\unit{L/s}$, starting at $10^5\unit{Pa}$. Neglecting the gas load, the time to reach $10\unit{Pa}$ is

$$
t = \frac{V}{S}\ln\frac{p_0}{p} = 20\unit{s}\times\ln 10^4 \approx 184\unit{s} .
$$

A turbomolecular pump of $250\unit{L/s}$ then takes over through a circular opening of diameter $10\unit{cm}$, area $78.5\unit{cm^2}$, so $C = 78.5 \times 11.6\unit{L/s} \approx 908\unit{L/s}$ and $S_\text{eff} = 1/(1/250 + 1/908)\unit{L/s} \approx 196\unit{L/s}$. If the walls release $Q_\text{in} = 10^{-6}\unit{Pa\,m^3/s}$, the ultimate pressure is $10^{-6}/0.196\unit{Pa} \approx 5.1\times10^{-6}\unit{Pa}$, still in the high-vacuum range, five times above the ultra-high boundary.

![Pump-down of the 100-litre chamber on a logarithmic pressure axis: the rotary pump lowers the pressure exponentially to 10 Pa in 184 s, then the turbomolecular pump drives it down to the level Q/S of about 5e-6 Pa, while without gas load it would keep falling; bars on the right show the ranges of capacitance, Pirani and hot-cathode ionization gauges](../../../figures/experimental-methods/instrumentation/vacuum-pump-down.svg)

The figure plots this model. In a real chamber the last stage is much slower than the model suggests, because the outgassing rate is not constant: it falls slowly, over hours or days, as water and other adsorbed gases leave the walls.

**Check.** $V/S$ has units $\mathrm{m^3}/(\mathrm{m^3/s}) = \mathrm{s}$; $Q_\text{in}/S$ has units $(\mathrm{Pa\,m^3/s})/(\mathrm{m^3/s}) = \mathrm{Pa}$. If $C \to \infty$, $S_\text{eff} \to S$; if $C \ll S$, $S_\text{eff} \approx C$, and buying a bigger pump does nothing.

## Pumps

No single pump covers thirteen decades of pressure, so pumps work in stages.

- **Positive-displacement pumps** (rotary vane, scroll, diaphragm, Roots) trap a volume of gas and push it out at a higher pressure, to the atmosphere or, for a Roots pump, usually to a backing pump. A clean oil-sealed rotary vane pump reaches about $0.1\unit{Pa}$.
- **Momentum-transfer pumps** give molecules a push towards the exhaust: in a **turbomolecular pump** fast-spinning bladed rotors hit molecules, and in a **diffusion pump** a jet of oil vapour does. They work only in molecular flow and must exhaust into a rough vacuum kept by a backing pump.
- **Entrapment pumps** hold the gas inside the system: **cryopumps** condense it on surfaces cooled to a few tens of kelvin or less (see *Cryogenics*), **getters** bind it chemically, and **ion pumps** ionize it and bury the ions in a cathode. They have no exhaust and are the usual pumps for ultra-high vacuum.

Because outgassing sets the ultimate pressure, materials are chosen for low vapour pressure (stainless steel, copper, ceramics; few plastics), joints are sealed with metal gaskets, and ultra-high vacuum systems are **baked**: heated for many hours while pumping, so adsorbed gas leaves quickly and is pumped away instead of trickling out for weeks.

## Gauges

No single gauge covers the range either.

- **Mechanical gauges**, such as the capacitance manometer, measure the force on a thin diaphragm. They read true pressure, independent of the gas, from atmosphere down to a fraction of a pascal and below.
- **Thermal-conductivity gauges** (Pirani, thermocouple) measure how fast gas cools a heated wire. In the molecular regime the heat carried is proportional to the wall flux, hence to $p$; they work from roughly $0.1$ to $1000\unit{Pa}$ and depend on the gas.
- **Ionization gauges** ionize a fraction of the gas with electrons and measure the ion current, proportional to $n$. Hot-cathode (Bayard–Alpert) gauges cover about $0.1$ down to $10^{-8}\unit{Pa}$; cold-cathode (Penning) gauges use a discharge in a magnetic field instead of a filament. Their calibration depends on the gas.

## Common mistakes

- **Reading a gauge as true pressure for any gas.** Pirani and ionization gauges are calibrated for nitrogen or air; helium or hydrogen read wrong by large factors.
- **Blaming the pump for a slow pump-down.** In high vacuum the walls, not the volume, are usually the gas source; a fingerprint or a plastic part can dominate.
- **Ignoring conductance.** A large pump behind a long narrow pipe performs like the pipe.
- **Thinking vacuum "sucks".** A pump only removes molecules that wander into it; nothing pulls gas from the far corners in molecular flow.

## Connections

Vacuum technology applies the kinetic theory of gases: *[pressure from molecular motion](../../thermodynamics/kinetic-theory-of-gases/pressure-from-molecular-motion.md)*, the mean free path and the speed distribution. It provides the insulation that *Cryogenics* relies on, and it is the environment of particle accelerators, electron microscopes and surface science. Its gauges are *Sensors and transducers* that turn a pressure into an electrical signal.
