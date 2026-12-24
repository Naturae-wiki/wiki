---
id: electromagnetism/electronics/transistors
title: Transistors
summary: Three-terminal semiconductor devices used as switches and amplifiers, including bipolar and field-effect types.
prerequisites:
- electromagnetism/electronics/diodes
tags: [electromagnetism, electronics, transistor, amplifier, mosfet, bipolar-junction-transistor]
aliases: [transistor, transistor a giunzione bipolare, transistor a effetto di campo]
references:
  - title: "Switched Mode Four-Quadrant Power Converters"
    author: "Y. Thurel"
    url: https://arxiv.org/abs/1607.01565
    license: CC-BY-4.0
    note: "Field-effect transistor only: checked the current source set by the gate voltage, the controlled resistance, the threshold, and the gate capacitance."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A tap lets a finger control the flow of a river of water. The finger doesn't push the water; the pressure in the pipe does that. A **transistor** is a tap for electric current. It has three terminals. A weak signal at one of them controls a much stronger current between the other two, and the energy of that current comes from a power supply, not from the signal.

Turn the tap only fully on or fully off, and you have a *switch*: billions of them make a computer. Turn it a little to and fro about a middle position, and you have an *amplifier*: the output is a larger copy of the input. Two families do the same job by different means. In the **bipolar** transistor the control is a small current. In the **field-effect** transistor it is the electric field of a charged plate, which in the steady state takes almost no current at all.

## The bipolar transistor

Take two junctions like that of the [diode](diodes.md), back to back, sharing a very thin middle layer. In the *npn* type the layers are the n-type **emitter** (E), the thin p-type **base** (B) and the n-type **collector** (C). In normal use the base-emitter junction is forward biased, $V_{BE}\approx0.7\unit V$ for silicon, and the base-collector junction is reverse biased, so the collector is the most positive terminal. All potentials are in volts, and we count currents in amperes: $I_B$ and $I_C$ into the device, $I_E$ out of it. By Kirchhoff's current law

$$
I_E = I_C + I_B
$$

**How it works.** The forward junction injects electrons from the emitter into the base, as in any diode. In an isolated diode they would stay on the p side until they recombined with holes. Here the base is so thin that nearly all of them wander across it before that can happen, and arrive at the second junction. That junction is reverse biased for the mobile charges of its own two sides, but for electrons coming from the p side the step leads downhill. They are swept into the collector.

**The collector current.** Let the base have thickness $w$ (m) and area $A$ ($\mathrm{m^2}$), and let $n(x)$ be the number density of injected electrons in it. At the emitter side, $x = 0$, a forward voltage multiplies the small equilibrium density $n_0$ by the Boltzmann factor $e^{V_{BE}/V_T}$, where $V_T = k_BT/e = 25.9\unit{mV}$ at $300\unit K$. At the collector side they are carried away at once, so $n(w)\approx0$. If few are lost on the way, the current is the same at each $x$. It is due to diffusion, which is proportional to the slope of $n$, so the slope is constant and

$$
I_C = eAD\,\frac{n(0) - n(w)}{w} = \frac{eADn_0}{w}\,e^{V_{BE}/V_T} = I_Se^{V_{BE}/V_T}
$$

$D$, in $\mathrm{m^2/s}$, is the diffusion coefficient of the electrons. The collector current depends exponentially on $V_{BE}$ and, in this approximation, not at all on the collector voltage.

**The base current** has two parts: holes injected from the base into the emitter, and holes that replace those lost when an electron recombines in the base. Both are proportional to $e^{V_{BE}/V_T}$ too, so to a good approximation the ratio is a constant,

$$
\beta = \frac{I_C}{I_B}
$$

the **current gain**. It is large if the base is thin and the emitter much more heavily doped than the base. Typical small transistors have $\beta$ between about $100$ and $500$. It varies from one specimen to the next and with temperature.

In a *pnp* transistor the layers, the voltages and the currents are all reversed.

## Three regions of operation

- **Cut-off.** $V_{BE}$ is well below $0.6\unit V$: both currents are negligible, and the switch is open.
- **Active.** $V_{BE}\approx0.7\unit V$ and $V_{CE}$ is larger than a few tenths of a volt: $I_C = \beta I_B$.
- **Saturation.** The external circuit can't supply $\beta I_B$. $V_{CE}$ falls to $0.1$ or $0.2\unit V$, the base-collector junction becomes forward biased too, and $I_C < \beta I_B$. The switch is closed.

![Left: an npn transistor with a resistor in the collector lead. Centre: its collector current against collector-emitter voltage for five base currents, computed for a current gain of 150, and the load line (dashed) of a 10 V supply with 2 kilohm; the dot is the working point of the example. Right: drain current of a field-effect transistor for four gate voltages, with a threshold of 0.7 V; the dashed curve marks where saturation begins](../../../figures/electromagnetism/electronics/transistor-characteristics.svg)

## Worked example: a switch

A logic output of $5.0\unit V$ that can deliver only a few milliamperes must light a lamp of $100\unit\Omega$ fed from $5.0\unit V$. Put the lamp between supply and collector, and the emitter at ground. With the transistor saturated, $V_{CE}\approx0.2\unit V$ and

$$
I_C = \frac{(5.0 - 0.2)\unit V}{100\unit\Omega} = 48\unit{mA}
$$

If $\beta$ is at least $100$, saturation needs $I_B > 0.48\unit{mA}$. To be safe, allow five times as much, $2.4\unit{mA}$. The base resistor is

$$
R_B = \frac{(5.0 - 0.7)\unit V}{2.4\unit{mA}} = 1.8\unit{k\Omega}
$$

The lamp receives $0.23\unit W$, while the transistor turns into heat only $V_{CE}I_C + V_{BE}I_B \approx 11\unit{mW}$. A switch is efficient because in one state the voltage is small, and in the other the current is. A relay or motor in place of the lamp has an inductance, and needs a diode in parallel, connected so as to carry its current when the transistor opens.

## Worked example: an amplifier

Let $V_{CC} = 10\unit V$, $R_C = 2.0\unit{k\Omega}$ in the collector lead, $\beta = 150$, and a constant base current of $20\unit{\mu A}$. Then $I_C = 3.0\unit{mA}$ and

$$
V_{CE} = V_{CC} - R_CI_C = 4.0\unit V
$$

This is the dot in the figure, where the characteristic for $20\unit{\mu A}$ meets the load line.

Now add a small signal $v_\text{in}$ to $V_{BE}$. Differentiating the exponential,

$$
\delta I_C = g_mv_\text{in},\qquad g_m = \frac{\dd I_C}{\dd V_{BE}} = \frac{I_C}{V_T} = 0.116\unit S
$$

$g_m$ is the **transconductance**. The output voltage changes by $-R_C\,\delta I_C$, so the voltage gain is

$$
\frac{v_\text{out}}{v_\text{in}} = -g_mR_C = -\frac{R_CI_C}{V_T} = -232
$$

The minus sign says that when the input rises the output falls. The result holds for $|v_\text{in}|\ll V_T$. With $10\unit{mV}$ the exponential already gives a rise of $47\%$ in the current where the linear formula says $39\%$, and the copy is distorted.

**Making it dependable.** With $\beta = 200$ and the same $I_B$ the voltage $V_{CE}$ would be $2.0\unit V$, with $\beta = 100$ it would be $6.0\unit V$. A design should not rest on $\beta$. A resistor $R_E$ between emitter and ground helps. If the current rises, so does the voltage on $R_E$, which reduces $V_{BE}$ and opposes the change. For signals, $v_\text{in} = v_{BE} + R_E\,\delta I_E$ with $\delta I_C = g_mv_{BE}$ and $\delta I_E\approx\delta I_C$, so

$$
\frac{v_\text{out}}{v_\text{in}} = -\frac{R_C}{R_E + 1/g_m}
$$

For $R_E = 100\unit\Omega$ this is $-18$, close to $-R_C/R_E = -20$ and nearly independent of the transistor. (With $R_E$ added, the bias is assumed to be readjusted to keep $I_C = 3.0\unit{mA}$.) Gain has been traded for stability. This is *negative feedback*.

## The field-effect transistor

In the most common type, the **MOSFET**, a metal or highly doped **gate** (G) lies on a very thin insulating layer over a p-type semiconductor, between two n-type regions, **source** (S) and **drain** (D). Gate, insulator and semiconductor form a capacitor. With no gate voltage no current passes from drain to source: one of the two junctions is always reversed. A positive gate voltage $V_{GS}$ attracts electrons to the surface. Above a **threshold** $V_\text{th}$ they form a conducting *channel* that joins source and drain.

**The current.** Let $C_\text{ox}$ be the capacitance per unit area ($\mathrm{F/m^2}$), $W$ and $\ell$ the width and length of the channel, $\mu_n$ the mobility of its electrons ($\mathrm{m^2/(V\,s)}$), defined by speed $= \mu_n\times$ field. The source is at zero potential. Where the channel has potential $V$, the voltage across the insulator is $V_{GS} - V$, and the mobile charge per unit area has magnitude $C_\text{ox}(V_{GS} - V_\text{th} - V)$. Current is charge per unit length times speed:

$$
I_D = W\,C_\text{ox}(V_{GS} - V_\text{th} - V)\,\mu_n\frac{\dd V}{\dd x}
$$

$I_D$ is the same at every $x$. Integrate from source ($V = 0$) to drain ($V = V_{DS}$) along the length $\ell$ and divide by $\ell$:

$$
I_D = k\left[(V_{GS} - V_\text{th})V_{DS} - \tfrac12V_{DS}^2\right],\qquad k = \mu_nC_\text{ox}\frac W\ell
$$

This holds for $V_{DS}\le V_{GS} - V_\text{th}$. At equality the channel is exhausted at the drain end. Increasing $V_{DS}$ further hardly changes the current, which *saturates* at

$$
I_D = \tfrac12k(V_{GS} - V_\text{th})^2
$$

For $\mu_n = 0.050\unit{m^2/(V\,s)}$, a silicon dioxide layer $10\unit{nm}$ thick (relative permittivity $3.9$, so $C_\text{ox} = 3.45\times10^{-3}\unit{F/m^2}$) and $W/\ell = 10$, $k = 1.73\unit{mA/V^2}$. With $V_\text{th} = 0.7\unit V$ and $V_{GS} = 2.0\unit V$ the saturation current is $1.46\unit{mA}$. For small $V_{DS}$ the device is a resistor of $1/[k(V_{GS} - V_\text{th})] = 446\unit\Omega$, controlled by the gate.

Beware of a clash of names. The *saturation* of a MOSFET is the flat part of its curves, used for amplifying, and corresponds to the *active* region of a bipolar transistor.

## Checks

- **Dimensions.** $eADn_0/w$ is in $\mathrm{C\cdot m^2\cdot(m^2/s)\cdot m^{-3}/m = A}$. $k$ is in $\mathrm{(m^2/V\,s)(F/m^2) = A/V^2}$, because $\mathrm{F = A\,s/V}$.
- **Continuity.** At $V_{DS} = V_{GS} - V_\text{th}$ the two MOSFET formulas agree, and $\dd I_D/\dd V_{DS} = 0$ there.
- **Thick base.** For $w\to\infty$ the diffusion current goes to zero: two separate diodes back to back are not a transistor.
- **Energy.** The signal power at the output is taken from the supply. The transistor itself, on average, only absorbs power.

## Common mistakes and limits

- **Applying $I_C = \beta I_B$ in saturation.** There the circuit outside sets $I_C$.
- **Driving the base from a voltage source without a resistor.** It is a diode: a few tenths of a volt too many destroy it.
- **Saying that the gate draws no current.** It draws none in the steady state, but its capacitance has to be charged and discharged at every switching, which costs energy.
- **Trusting flat characteristics.** Real curves rise slightly with $V_{CE}$ or $V_{DS}$. In very short channels the speed of the carriers saturates, and the square law fails.
- **Ignoring heat.** $V_{CE}I_C$ must be carried away. At fixed $V_{BE}$ the current of a bipolar transistor grows with temperature, which can lead to runaway.

The first transistor, with metal points pressed on germanium, was made by John Bardeen and Walter Brattain at Bell Laboratories in December 1947. William Shockley conceived the junction transistor soon after.

## Connections

The page adds a control terminal to the [diode](diodes.md). Transistors combined with feedback make *operational amplifiers*, and used as switches they make the gates of *digital electronics*. The physics of bands, doping and junctions belongs to *semiconductor devices* in condensed matter.
