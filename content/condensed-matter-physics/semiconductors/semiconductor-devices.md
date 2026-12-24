---
id: condensed-matter-physics/semiconductors/semiconductor-devices
title: Semiconductor devices
summary: Operating principles of diodes, bipolar and field-effect transistors, LEDs and solar cells based on junctions and gates.
prerequisites:
  - condensed-matter-physics/semiconductors/pn-junction
tags: [condensed-matter, semiconductors, transistors, solar-cells, light-emitting-diodes]
aliases: [dispositivi a semiconduttore]
references:
  - title: MOSFET
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/MOSFET
    license: CC-BY-SA-4.0
    note: Checked the definition of threshold and overdrive voltage, the inversion layer, the operating regions, weak inversion and the 1959 invention by Atalla and Kahng.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A copper wire carries the current that the applied voltage dictates. In a semiconductor the number of carriers can be changed, by a voltage, by a current or by light, and it can differ from place to place. Semiconductor devices exploit this freedom. This page explains five of them with two ideas: the injection of carriers across a [p-n junction](pn-junction.md), and the attraction of carriers to a surface by a gate.

## The idea in words

In a **diode**, one junction, forward bias injects minority carriers and the current grows exponentially. The other four devices differ in what happens next, or in how the carriers are supplied.

- **Bipolar transistor:** a second junction, very close, collects the injected carriers before they recombine. A small voltage then controls a large current in another circuit.
- **Light-emitting diode (LED):** the injected carriers recombine and give their energy to photons.
- **Solar cell:** the process runs backwards. Photons create the pairs, and the field of the junction separates them.
- **Field-effect transistor:** no injection across a junction is needed. A metal plate, insulated from the crystal, attracts carriers and creates a conducting channel under it.

![Top: cross-sections of an n-p-n bipolar transistor, with electrons crossing the thin base, and of a MOSFET, with the channel under the gate. Bottom left: drain current of an ideal MOSFET for three overdrive voltages; the dotted curve marks where saturation begins. Bottom right: current density delivered by an ideal solar cell against voltage, with the rectangle of largest power](../../../figures/condensed-matter-physics/semiconductors/transistors-and-solar-cell.svg)

## Precise statement

Let $V_T = k_\text{B}T/e$ be the thermal voltage, $25.85\unit{mV}$ at $300\unit K$, and $J_0$ the saturation current density of a junction, in $\mathrm{A/m^2}$.

- **Diode:** $J = J_0(e^{V/V_T}-1)$, with $V$ the forward voltage.
- **Bipolar transistor**, n-p-n, base-emitter voltage $V_\text{BE}\gg V_T$ and collector junction in reverse bias:

$$
J_C = \frac{eD_Bn_i^2}{N_Bw_B}\,e^{V_\text{BE}/V_T},\qquad \beta = \frac{J_C}{J_B} = \frac{D_BN_Ew_E}{D_EN_Bw_B} .
$$

$J_C$ and $J_B$ are the collector and base current densities, and $\beta$ is the **current gain**. The layers have doping $N_E$, $N_B$ and neutral widths $w_E$, $w_B$. $D_B$ and $D_E$ are the diffusion coefficients of the minority carriers: electrons in the base, holes in the emitter.

- **MOSFET** (metal-oxide-semiconductor field-effect transistor) with an n-type channel of width $Z$ and length $L$, electron mobility $\mu_n$ in $\mathrm{m^2/(V\,s)}$, and oxide capacitance per unit area $C_\text{ox}$. Let $V_\text{ov} = V_\text{GS}-V_\text{th}$ be the excess of the gate-source voltage over a **threshold** $V_\text{th}$. For $V_\text{ov}>0$ the drain current is

$$
I_D = \mu_nC_\text{ox}\frac ZL\left(V_\text{ov}V_\text{DS}-\frac{V_\text{DS}^2}2\right)\quad(0\le V_\text{DS}\le V_\text{ov}),
$$

and it keeps the value $\frac12\mu_nC_\text{ox}\frac ZLV_\text{ov}^2$ for larger drain-source voltages $V_\text{DS}$. This is **saturation**.

- **Solar cell:** light adds a current $J_L$ in the reverse direction. The density delivered to the load is $J = J_L-J_0(e^{V/V_T}-1)$.
- **LED:** the photon energy is close to the gap, $h\nu\approx E_g$, so the wavelength is about $hc/E_g$.

## Derivation: the bipolar transistor

The base is a p layer so thin that few electrons recombine while crossing it. At its emitter side the forward bias raises the electron density to $(n_i^2/N_B)\,e^{V_\text{BE}/V_T}$, as shown on the junction page. At its collector side the reverse-biased junction sweeps every arriving electron away, so the density there is nearly zero.

Without recombination the diffusion current is the same at every depth, so the density falls linearly across the width $w_B$. The current density is $eD_B$ times the slope, which gives $J_C$. In this model it does not depend on the collector voltage: the collector takes whatever the base delivers. In a real transistor a larger collector voltage widens the depletion region, which shortens $w_B$, so the current rises slightly.

The base current has another origin. The same forward bias injects holes from the base into the emitter. If they recombine at the far contact, at distance $w_E$, the same argument gives $J_B = eD_En_i^2\,e^{V_\text{BE}/V_T}/(N_Ew_E)$. The exponentials cancel in the ratio $\beta$. A high gain therefore needs an emitter doped much more heavily than the base, and a thin base.

## Derivation: the MOSFET

The body is p-type, and the n-type source and drain are separated by two junctions back to back, so without a gate voltage almost no current flows. A positive gate first repels holes, leaving a depletion region. Beyond the threshold it attracts electrons to the surface in a density equal to that of the holes in the body. The surface has become n-type, an **inversion layer**, and it connects source to drain.

Above threshold, gate and channel act as a capacitor. Where the channel has potential $\varphi(x)$ relative to the source, its mobile charge per unit area has magnitude $Q = C_\text{ox}(V_\text{ov}-\varphi)$. The current is charge times drift velocity times width, $I_D = Z\,Q\,\mu_n\,\dd\varphi/\dd x$, and in the steady state it is the same at every $x$. Integrating along the channel,

$$
I_DL = \mu_nC_\text{ox}Z\int_0^{V_\text{DS}}(V_\text{ov}-\varphi)\,\dd\varphi = \mu_nC_\text{ox}Z\left(V_\text{ov}V_\text{DS}-\frac{V_\text{DS}^2}2\right) .
$$

At $V_\text{DS} = V_\text{ov}$ the charge at the drain end falls to zero in this model. Extra voltage then falls across a short depleted stretch near the drain, and the current stays constant.

## Worked examples

**Bipolar transistor.** Assume silicon with $n_i = 10^{16}\unit{m^{-3}}$, $N_E = 10^{24}\unit{m^{-3}}$, $N_B = 5\times10^{22}\unit{m^{-3}}$, $w_E = w_B = 0.4\unit{\mu m}$, $D_B = 2\times10^{-3}\unit{m^2/s}$ and $D_E = 3\times10^{-4}\unit{m^2/s}$. The gain is $\beta = 6.67\times20 = 133$. At $V_\text{BE} = 0.70\unit V$, $J_C = 9.2\times10^5\unit{A/m^2}$. Through an area of $100\unit{\mu m^2}$ this is $92\unit{\mu A}$, for a base current of $0.69\unit{\mu A}$. A change of $1\unit{mV}$ in $V_\text{BE}$ changes the collector current by $1/25.85 = 3.9\%$. That is amplification.

**MOSFET.** An oxide $10\unit{nm}$ thick, with relative permittivity $3.9$, has $C_\text{ox} = 3.45\times10^{-3}\unit{F/m^2}$. With $\mu_n = 0.03\unit{m^2/(V\,s)}$, $Z/L = 10$ and $V_\text{ov} = 1\unit V$, the saturation current is $0.52\unit{mA}$. The channel then holds $C_\text{ox}V_\text{ov}/e = 2.2\times10^{16}$ electrons per square metre near the source. In the steady state the gate draws almost no current, because the oxide insulates it.

**Solar cell.** Use the junction of the previous page, $J_0 = 6.3\times10^{-8}\unit{A/m^2}$, and $J_L = 350\unit{A/m^2}$, a plausible value for silicon in sunlight of $1000\unit{W/m^2}$. With no load $J = 0$, and the open-circuit voltage is

$$
V_\text{oc} = V_T\ln\left(\frac{J_L}{J_0}+1\right) = 0.58\unit V .
$$

The product $JV$ is largest at $0.50\unit V$ and $333\unit{A/m^2}$: $167\unit{W/m^2}$, an efficiency of $16.7\%$.

**LED.** A gap of $1.42\unit{eV}$ (gallium arsenide) gives $873\unit{nm}$, in the infrared. Blue light at $459\unit{nm}$ needs $2.7\unit{eV}$, more than twice the gap of silicon.

## Checks

**Dimensions.** $\mu_nC_\text{ox}V^2$ has units $\mathrm{\frac{m^2}{V\,s}\cdot\frac{C}{V\,m^2}\cdot V^2} = \mathrm{C/s}$, an ampere.

**Small drain voltage.** For $V_\text{DS}\ll V_\text{ov}$ the MOSFET is a resistor whose value the gate sets. In the example it is $1/(\mu_nC_\text{ox}V_\text{ov}Z/L) = 965\unit\Omega$.

**No light.** For $J_L = 0$, $V_\text{oc} = 0$ and the solar cell is a diode.

**A limit on solar cells.** A photon with $h\nu<E_g$ is mostly not absorbed, and one with $h\nu>E_g$ usually loses the excess as heat. The cell must also emit light itself. Counting only these losses, for a black body at $5778\unit K$ scaled to $1000\unit{W/m^2}$ and a cell at $300\unit K$, the best efficiency we compute for one junction is $30\%$, at a gap near $1.3\unit{eV}$. This argument is known as the Shockley-Queisser limit.

## Common mistakes and limits

- **Treating a transistor as two diodes in series.** Two separate diodes would not amplify. The effect needs a base thinner than the diffusion length.
- **Saying that transistors create energy.** The larger output power comes from the supply. The input only controls it.
- **Saying that a MOSFET is completely off below threshold.** A small diffusion current remains and falls exponentially with $V_\text{GS}$. At $300\unit K$ a reduction by ten needs at least $V_T\ln10 = 60\unit{mV}$ in a conventional MOSFET.
- **Making LEDs from any semiconductor.** In silicon the lowest conduction states and the highest valence states have different wave vectors. A photon carries too little momentum to bridge the difference, so a lattice vibration must take part, and recombination without light usually wins.
- **Applying these formulas to very small transistors.** In short channels the drift velocity stops growing with the field, and the drain influences the barrier at the source. Very heavy emitter doping narrows the gap and reduces $\beta$ below the formula.

## Connections

All the devices here rest on the [p-n junction](pn-junction.md) and on [doping](doping.md). The first working MOSFET was made at Bell Laboratories by Mohamed Atalla and Dawon Kahng, who invented it in 1959 and demonstrated it in 1960. *Heterostructures* improves LEDs, lasers and bipolar transistors by combining materials with different gaps. In the inversion layer of a MOSFET the electrons can move in only two dimensions when the layer is thin enough, which leads to the *two-dimensional electron gas*. The page on the [physics of energy](../../geophysics/climate-and-energy/physics-of-energy.md) places photovoltaic cells among other energy converters.
