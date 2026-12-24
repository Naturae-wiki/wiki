---
id: electromagnetism/circuits/ac-power
title: Power in AC circuits
summary: Instantaneous, average and reactive power, power factor and complex power.
prerequisites:
- electromagnetism/circuits/impedance
tags: [electromagnetism, circuits, ac-power, reactive-power, power-factor, complex-power]
aliases: [potenza in corrente alternata, potenza attiva e reattiva, fattore di potenza]
references:
  - title: "AC power"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/AC_power"
    license: "CC-BY-SA-4.0"
    note: "Active, reactive, apparent and complex power with their units, S = P + jQ from voltage times conjugate current, power factor as cosine of the phase, positive reactance for inductors."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A motor on the mains draws $12.4\unit A$ at $230\unit V$. Multiply, and you expect $2.9\unit{kW}$. The meter says $2.0\unit{kW}$. Nothing is broken. For part of each cycle the motor *returns* energy to the network, because its coils store some and give it back. The current that carries this energy to and fro does no useful work, yet it flows through the wires and heats them as much as any other.

So in AC circuits there are two questions. How much energy is delivered, on average? And how much extra current is needed because energy sloshes back and forth? This page answers both with one complex number.

## Instantaneous power

Take a component or a network with two terminals, and let

$$
V(t) = V_0\cos(\omega t + \varphi_V),\qquad I(t) = I_0\cos(\omega t + \varphi_I)
$$

be the voltage drop along the arrow of the current, and the current, in the steady state. Both are sinusoids of the same angular frequency $\omega$. The power delivered at time $t$, in watts, is

$$
P(t) = V(t)\,I(t)
$$

Call $\theta = \varphi_V - \varphi_I$ the lead of the voltage, which for a passive network is the argument of its [impedance](impedance.md) $Z = R + iX$. By the identity $\cos\alpha\cos\beta = \tfrac12[\cos(\alpha - \beta) + \cos(\alpha + \beta)]$, and with $V_0I_0 = 2V_\text{rms}I_\text{rms}$,

$$
P(t) = V_\text{rms}I_\text{rms}\left[\cos\theta + \cos(2\omega t + \varphi_V + \varphi_I)\right]
$$

The power oscillates at *twice* the frequency of the voltage about a constant value. If $\theta\ne0$ it is negative for part of the time.

## Active and reactive power

The average over a period is the **active power**, in watts:

$$
P = V_\text{rms}I_\text{rms}\cos\theta
$$

To see what the rest is, write $2\omega t + \varphi_V + \varphi_I = 2(\omega t + \varphi_V) - \theta$ and expand the cosine of the difference:

$$
P(t) = P\left[1 + \cos2(\omega t + \varphi_V)\right] + Q\,\sin2(\omega t + \varphi_V),\qquad Q = V_\text{rms}I_\text{rms}\sin\theta
$$

The first term is never negative (for $P\geq0$): it pulsates between 0 and $2P$ and carries energy one way. The second averages to zero. It is energy that goes back and forth, and $Q$, whose modulus is the amplitude of this exchange, is called the **reactive power**. It has the same dimensions as $P$, but to keep the two apart its unit is called the **var** (volt-ampere reactive). (Here $Q$ is not a charge.)

The sign follows $\theta$. A coil, with the voltage in advance, has $Q > 0$ and is said to *absorb* reactive power. A capacitor has $Q < 0$ and *supplies* it. With $V_\text{rms} = |Z|I_\text{rms}$, $R = |Z|\cos\theta$ and $X = |Z|\sin\theta$,

$$
P = RI_\text{rms}^2,\qquad Q = XI_\text{rms}^2
$$

**Meaning of $Q$ in terms of stored energy.** For a coil $Q = \omega LI_\text{rms}^2$, and the average energy in it is $\langle W_L\rangle = \tfrac12LI_\text{rms}^2$, so $Q = 2\omega\langle W_L\rangle$. For a capacitor $Q = -\omega CV_\text{rms}^2 = -2\omega\langle W_C\rangle$. Reactive power adds over the parts of a network, as shown below, so for a passive network of such elements

$$
Q = 2\omega\left(\langle W_L\rangle - \langle W_C\rangle\right)
$$

It vanishes when the magnetic and electric energies are equal on average. Then the source supplies no reactive power: the capacitors supply all that the coils absorb.

## Complex power

With phasors $\tilde V$ and $\tilde I$ of peak length, define the **complex power**

$$
\mathcal S = \tfrac12\tilde V\tilde I^* = V_\text{rms}I_\text{rms}\,e^{i\theta} = P + iQ
$$

Its modulus $S = V_\text{rms}I_\text{rms}$ is the **apparent power**, in volt-amperes (VA). In the complex plane $P$, $Q$ and $S$ are the sides of a right triangle, $S^2 = P^2 + Q^2$. The ratio

$$
\text{PF} = \frac PS
$$

is the **power factor**. For sinusoids it is $\cos\theta$. Since the cosine doesn't show the sign of $\theta$, one adds "lagging" (current late, inductive) or "leading" (capacitive).

**Complex power is conserved.** In any network the sum of $\mathcal S$ over all branches, sources included, is zero, if each branch is given the same convention for the arrows. Proof: write the voltage of the branch from node $a$ to node $b$ as $\tilde V_a - \tilde V_b$. In the sum $\sum\tfrac12(\tilde V_a - \tilde V_b)\tilde I_{ab}^*$ collect the terms that contain the potential of one node. It is multiplied by the conjugate of the sum of all currents leaving that node, which is zero by [Kirchhoff's current law](kirchhoffs-laws.md). So $P$ and $Q$ balance separately. This is stronger than conservation of energy, which would guarantee only the balance of $P$. Apparent powers, being moduli, do *not* add.

## Worked example: a motor and its capacitor

A single-phase motor takes $P = 2.0\unit{kW}$ from the $230\unit V$, $50\unit{Hz}$ mains at a power factor of $0.70$, lagging. Then

$$
S = \frac{2000}{0.70}\unit{VA} = 2857\unit{VA},\qquad I_\text{rms} = \frac{S}{V_\text{rms}} = 12.4\unit A,\qquad Q = \sqrt{S^2 - P^2} = 2040\unit{var}
$$

The instantaneous power swings between $P + S = 4.86\unit{kW}$ and $P - S = -0.86\unit{kW}$.

**Correction.** Put a capacitor in parallel. It doesn't change the voltage of the motor, nor its $P$ and $Q$, but it supplies reactive power on the spot. For a power factor of $0.95$ the network may still provide $Q' = P\tan(\arccos0.95) = 657\unit{var}$. The capacitor must supply the difference, $1383\unit{var} = \omega CV_\text{rms}^2$:

$$
C = \frac{1383\unit{var}}{314\unit{s^{-1}}\times(230\unit V)^2} = 83\unit{\mu F}
$$

The current in the line falls to $2000/(0.95\times230) = 9.15\unit A$. If the line has a resistance of $0.50\unit\Omega$, its loss goes from $77\unit W$ to $42\unit W$, in the ratio $(0.70/0.95)^2 = 0.54$. The motor notices nothing.

![Left: power taken by the motor during one period (solid) and its average (dashed); in the shaded intervals voltage and current have opposite signs and energy goes back to the network. Below, voltage (solid) and current (dotted) divided by their peaks. Right: the power triangle. The capacitor cancels most of the reactive power, and the apparent power shrinks from the solid to the dashed side](../../../figures/electromagnetism/circuits/instantaneous-power-and-triangle.svg)

This is why suppliers care about the power factor of large users. Their cables, transformers and generators must be built for the current, that is for $S$, while the energy sold depends on $P$.

## Worked example: getting the most out of a source

A source is described by a voltage phasor $\tilde V_\text s$ in series with an impedance $Z_\text s = R_\text s + iX_\text s$, both fixed, with $R_\text s > 0$. Which load $Z = R + iX$ takes the greatest active power from it? The current is $\tilde V_\text s/(Z_\text s + Z)$, so

$$
P = \tfrac12|\tilde I|^2R = \frac{|\tilde V_\text s|^2}{2}\,\frac{R}{(R_\text s + R)^2 + (X_\text s + X)^2}
$$

For any $R$ the best reactance is $X = -X_\text s$, which cancels that of the source. Then the derivative of $R/(R_\text s + R)^2$ with respect to $R$ is $(R_\text s - R)/(R_\text s + R)^3$, zero at $R = R_\text s$ and changing there from positive to negative. The best load is

$$
Z = Z_\text s^*,\qquad P_\text{max} = \frac{|\tilde V_\text s|^2}{8R_\text s}
$$

This is **conjugate matching**. The source resistance then absorbs as much as the load, an efficiency of one half. For a weak signal from an aerial that is a good bargain. For a power station it would be absurd: networks are run with a load impedance much greater than that of the source.

## Three phases

In a balanced three-phase supply three loads of equal impedance have voltages of equal size, shifted by $120^\circ$. The total power is

$$
P_\text{tot}(t) = 3P + S\sum_{k=0}^{2}\cos\left(2\omega t + \varphi_V + \varphi_I - k\,240^\circ\right) = 3P
$$

The three cosines are the real parts of three phasors at the corners of an equilateral triangle, and their sum is zero. The pulsation at $2\omega$ has disappeared. A three-phase motor receives constant power and can turn with constant torque, one of the reasons for using three phases.

## Checks

- **Dimensions.** $\omega CV^2$ is in $\mathrm{s^{-1}\,(A\,s/V)\,V^2 = V\,A}$.
- **Resistor.** $\theta = 0$, $Q = 0$, $P = V_\text{rms}I_\text{rms}$.
- **Ideal coil or capacitor.** $\theta = \pm90^\circ$, $P = 0$, $S = |Q|$.
- **Direct check.** A coil with $20\unit\Omega$ and $31.4\unit\Omega$ of reactance on $230\unit V$ draws $6.18\unit A$: $P = 763\unit W$, $Q = 1198\unit{var}$, and $\sqrt{P^2 + Q^2} = 1.42\unit{kVA}$, equal to $V_\text{rms}I_\text{rms}$.

## Common mistakes and limits

- **Thinking that reactive power is wasted.** It averages to zero. What is wasted is the extra heat in the wires.
- **Forgetting the conjugate.** $\tfrac12\tilde V\tilde I$ depends on the moment when the clock is started and has no physical meaning.
- **Mixing peak and RMS phasors.** With RMS phasors the factor $\tfrac12$ disappears.
- **Correcting beyond need.** Too large a capacitor makes the current lead, and it grows again.
- **Assuming sinusoids.** A rectifier draws current in short pulses. If the voltage is a pure sinusoid, only the part of the current at the same frequency contributes to $P$, while all of it contributes to $I_\text{rms}$. Then $\text{PF} = P/S$ is less than one even if nothing is out of phase, and a capacitor doesn't cure it.
- **Changing sign convention.** With $\tfrac12\tilde V^*\tilde I$ the sign of $Q$ is reversed. The one used here, positive for coils, is usual in engineering.

## Connections

The page develops the remark on the real part of the [impedance](impedance.md), and uses the product rule of [phasors](phasors.md). At *resonance* $Q = 0$ and the source supplies active power only. The source with an internal impedance used above is not a special case: *network analysis and theorems* shows that every linear network behaves in this way at its terminals. Matching of a load to a line is taken up with *transmission lines*.
