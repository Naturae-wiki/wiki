---
id: electromagnetism/electric-current/joule-heating
title: Joule heating
summary: The power dissipated per unit volume in a conductor carrying current, equal to the product of current density and field.
prerequisites:
- electromagnetism/electric-current/ohms-law
tags: [electromagnetism, electric-current, joule-heating, dissipation, electric-power, resistance]
aliases: [effetto Joule, legge di Joule, potenza dissipata per effetto Joule]
references:
- title: Joule heating
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Joule_heating
  license: CC-BY-SA-4.0
  note: Checked the I squared R law, the local form J·E and its versions with conductivity and resistivity, the microscopic picture, the average for alternating current, and high-voltage transmission.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A toaster wire glows, an extension lead gets warm, a fuse melts when the current is too large. All three are the same effect: a current flowing through a material with resistance turns electrical energy into heat. This is Joule heating. Sometimes it is the purpose, as in a kettle; more often it is the price paid for moving energy or information with electric currents.

The picture is one of a push without acceleration. The field pulls the charge carriers forward and does work on them, yet in a steady current they do not go faster and faster. They keep handing over what they gain to the atoms of the material, in collisions. The atoms vibrate more strongly, and that is what a higher temperature is. The question for this page is how much energy per second is delivered, first at a point of the material and then in a whole device.

## Power per unit volume

Consider carriers of charge $q$ and number density $n$, moving with drift velocity $\vec v_\text{d}$ in a field $\vec E$. We compute the work done by the field on the carriers inside a small volume $\dd V$, step by step.

1. The [electric force](../electrostatics-in-vacuum/electric-field.md) on one carrier is $q\vec E$.
2. The power that a force delivers is force times velocity. A carrier's velocity is the drift plus a random part, but the random part averages to zero over many carriers, so the average power per carrier is $q\vec E\cdot\vec v_\text{d}$.
3. The volume contains $n\,\dd V$ carriers, so the power delivered in it is $\dd P = nq\,\vec v_\text{d}\cdot\vec E\,\dd V$.
4. The [current density](current-density.md) is $\vec J = nq\,\vec v_\text{d}$. Dividing by $\dd V$,

$$
p = \frac{\dd P}{\dd V} = \vec J\cdot\vec E
$$

With several kinds of carrier, each contributes a term $n_kq_k\vec v_k\cdot\vec E$, and the sum is again $\vec J\cdot\vec E$. The quantity $p$ is the power per unit volume, in $\mathrm{W/m^3}$. Dimensional check: $(\mathrm{A/m^2})(\mathrm{V/m}) = \mathrm{A\,V/m^3} = \mathrm{W/m^3}$.

So far this is only the work done by the field. In a steady state the average kinetic energy of the carriers does not change, so in a plain conductor at rest all this energy must pass to the material as heat. In a conductor that obeys [Ohm's law](ohms-law.md), $\vec J = \sigma\vec E$, where $\sigma$ is the conductivity (not a surface charge density) and $\rho = 1/\sigma$ the resistivity (not a charge density). Then

$$
p = \sigma E^2 = \rho J^2
$$

Since $\sigma > 0$, $p$ is never negative. Reverse the current and the heat is still released: the process is irreversible, and no choice of direction makes a resistor cool down.

## From the local law to a whole device

The total power is the integral of $p$ over the conductor. For a uniform wire of length $\ell$ and section $A$ it is immediate: $P = JE\,A\ell = (JA)(E\ell) = I\,V$, where $V = E\ell$ is the voltage between the ends. (In $\dd V$ the letter means volume; standing alone, on this page, it is always the voltage.)

The result $P = IV$ holds for a conductor of any shape. In a steady state the field is minus the gradient of the potential $\phi$, and $\nabla\cdot\vec J = 0$. The product rule for the [divergence](../../geometry/vector-and-tensor-calculus/divergence.md) gives $\nabla\cdot(\phi\vec J) = \nabla\phi\cdot\vec J + \phi\,\nabla\cdot\vec J = -\vec E\cdot\vec J$. Integrating over the conductor and using the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md),

$$
P = \int \vec J\cdot\vec E\,\dd V = -\oint \phi\,\vec J\cdot\vers n\,\dd A
$$

Current crosses the surface only at the two contacts. At the first, held at potential $\phi_1$, the current $I$ enters, so $\int\vec J\cdot\vers n\,\dd A = -I$; at the second, at $\phi_2$, it leaves, and the integral is $+I$. Therefore

$$
P = \phi_1I - \phi_2I = I\,V,\qquad V = \phi_1 - \phi_2
$$

If the device has resistance $R$, so that $V = RI$, this can be written in two more ways:

$$
P = IV = RI^2 = \frac{V^2}{R}
$$

The first form holds for the electrical power entering any two-terminal device, including a motor or a charging battery, where only part of it becomes heat. The other two hold for a resistor.

## Which form to use: fixed current or fixed voltage

One form says that the power grows with $R$, another that it falls with $R$. There is no contradiction, because they hold different things constant.

![Left: power in a resistor against its resistance, at a fixed current of 2 A (dashed, rising) and at a fixed voltage of 12 V (solid, falling); the two agree at the dot, where the voltage equals resistance times current. Right: share of 10 MW lost as heat in a line of 5 ohm against the line voltage, on logarithmic axes; ten times the voltage means a hundred times less loss](../../../figures/electromagnetism/electric-current/power-against-resistance-and-line-loss.svg)

Resistors in series share the same current, so the larger resistance receives more power: this is why the heating element glows while its supply cable stays cool. Appliances plugged into the mains share the same voltage, so the *smaller* resistance takes more power. A $2000\unit W$ kettle at $230\unit V$ has $R = V^2/P = 26.5\unit\Omega$, while a $60\unit W$ lamp has $882\unit\Omega$ when lit.

**Alternating current.** If $I(t) = I_0\cos\omega t$, the instantaneous power is $RI_0^2\cos^2\omega t$. The average of $\cos^2$ over a period is $\tfrac12$, so the mean power is $\tfrac12RI_0^2 = RI_\text{rms}^2$, with $I_\text{rms} = I_0/\sqrt2$. This is the meaning of the root mean square value: the steady current that would release the same heat.

## Worked examples

**A house cable.** A copper wire of section $1.5\unit{mm^2}$ carries $10\unit A$. With $\rho = 1.68\times10^{-8}\unit{\Omega\,m}$:

- $J = 10/(1.5\times10^{-6}) = 6.67\times10^6\unit{A/m^2}$ and $E = \rho J = 0.112\unit{V/m}$;
- $p = JE = 7.47\times10^5\unit{W/m^3}$, which is $p A = 1.12\unit W$ for each metre of wire.

If no heat escaped, the temperature would rise at the rate $p/(dc)$, where $d = 8.94\times10^3\unit{kg/m^3}$ is the density and $c = 385\unit{J/(kg\,K)}$ the [specific heat](../../thermodynamics/temperature-and-heat/heat-capacity.md) of copper. This gives $0.22\unit{K/s}$: slow, and in practice the wire settles at the temperature where it loses $1.12\unit W$ per metre to its surroundings. A short circuit with $100\unit A$ heats it a hundred times faster, $22\unit{K/s}$, and the insulation is soon in danger. That square is why fuses and circuit breakers are needed.

**Why power lines use high voltage.** A line of resistance $R = 5\unit\Omega$ is fed with $10\unit{MW}$. The current is $I = P/V$ and the loss $RI^2 = RP^2/V^2$.

- At $V = 10\unit{kV}$: $I = 1000\unit A$, loss $5\unit{MW}$, half of the power.
- At $V = 100\unit{kV}$: $I = 100\unit A$, loss $50\unit{kW}$, or $0.5\%$.

Raising the voltage tenfold cuts the loss a hundredfold, as the right panel shows. Transformers make the change of voltage easy, which is a main reason why most grids use alternating current.

## Common mistakes and limits

- **Putting the supply voltage into $V^2/R$ for a cable.** The $V$ in this formula is the voltage across the resistor itself. In the example the line has $100\unit{kV}$ to ground, but only $RI = 500\unit V$ between its two ends.
- **Assuming that all electrical power is heat.** $IV$ is the energy delivered. In a motor part becomes work, in a charging battery part becomes chemical energy.
- **Averaging the current instead of its square.** An alternating current has zero mean but not zero heating.
- **Holding $R$ constant when it is not.** Resistance rises with temperature in metals, so a cold lamp draws a much larger current for an instant after it is switched on.
- **Mixing it up with thermoelectric effects.** At the junction of two metals heat can be absorbed or released in proportion to $I$, and it changes sign with the current (Peltier effect). Joule heat goes as $I^2$ and appears throughout the conductor.

Two limits complete the picture. In a perfect insulator $J = 0$ and nothing is dissipated. In a superconductor $E = 0$ for a steady current, so $p = 0$ even though $J$ is not zero.

## Connections

This page combines the [current density](current-density.md) with [Ohm's law](ohms-law.md). The values of $\rho$ come from *resistivity*, and the *Drude model* follows the energy through individual collisions. *Kirchhoff's laws* express the energy balance of a complete circuit, *power in AC circuits* extends the average to coils and capacitors, and *Poynting's theorem* finds $\vec J\cdot\vec E$ again, as the energy per unit time and volume that the electromagnetic field gives to matter. Resistance also makes a circuit fluctuate: *electronic noise* starts from there.
