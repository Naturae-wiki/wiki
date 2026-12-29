---
id: electrical-engineering/electrical-machines/synchronous-machines
title: "Synchronous machines"
summary: "The rotating magnetic field, the synchronous reactance and power angle, and how generators exchange active and reactive power with the grid."
prerequisites: [electrical-engineering/circuit-analysis/three-phase-circuits, electrical-engineering/electrical-machines/magnetic-circuits]
tags: [electrical-machines, synchronous-generator, rotating-field, power-angle, reactive-power]
aliases: ["macchina sincrona", "alternatore", "generatore sincrono"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Synchronous machine"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Synchronous_machine
    license: CC-BY-SA-4.0
    note: "Checked: rotating stator field, speed set by frequency and pole pairs, maximum torque and loss of synchronism at 90 degrees, starting by cage winding or variable frequency. Reactance is not covered."
---

Turn a magnet inside three fixed coils and each coil produces an alternating voltage. Feed the same three coils with balanced alternating currents and they produce a magnetic field that turns, as if a magnet were rotating there. A **synchronous machine** uses both effects at once: the rotor is a magnet, and it turns at exactly the speed of the field of the stator currents. The two fields are coupled by a force that acts like a spring. If a turbine pushes the rotor ahead, the machine is a generator. If a load holds the rotor back, it is a motor. The angle of the lead or lag sets the active power, and the strength of the rotor magnet sets the reactive power.

## The rotating magnetic field

The stator carries three identical windings $a$, $b$ and $c$, with axes $120^\circ$ apart around the air gap. Take one pair of poles, and suppose each winding makes a radial field that varies sinusoidally with the angle $\theta$ around the gap. With the balanced currents of a [three-phase system](../circuit-analysis/three-phase-circuits.md), at angular frequency $\omega$, the three fields are

$$
\begin{aligned}
B_a &= \hat B\cos\omega t\,\cos\theta, \\
B_b &= \hat B\cos(\omega t - 120^\circ)\cos(\theta - 120^\circ), \\
B_c &= \hat B\cos(\omega t + 120^\circ)\cos(\theta + 120^\circ),
\end{aligned}
$$

with $\hat B$ the peak field of one winding, in $\mathrm{T}$. Use $\cos x\cos y = \tfrac12[\cos(x-y) + \cos(x+y)]$ on each product. The difference is $\omega t - \theta$ in all three. The sums are $\omega t + \theta$, $\omega t + \theta - 240^\circ$ and $\omega t + \theta + 240^\circ$, whose cosines add up to zero. Therefore

$$
B = \frac32\,\hat B\cos(\theta - \omega t) .
$$

The peak lies at $\theta = \omega t$: the field has constant amplitude and turns at $\omega$. If the winding is arranged with $p$ pairs of poles, the field advances by one pole pair per period, so the **synchronous speed** is

$$
\omega_s = \frac{\omega}{p}, \qquad n_s = \frac{60\,f}{p} ,
$$

with $\omega_s$ in $\mathrm{rad/s}$, $f$ in $\mathrm{Hz}$ and $n_s$ in revolutions per minute. At $50\unit{Hz}$ a machine with $p = 1$ turns at $3000$ and one with $p = 2$ at $1500$. A steady torque needs a rotor field that turns at this same speed; otherwise the pull alternates in sign and averages to zero.

## Excitation and synchronous reactance

A direct current in the rotor winding, the **excitation current**, magnetises the rotor. As in any [magnetic circuit](magnetic-circuits.md), the flux is proportional to this current until the iron saturates. The turning rotor flux induces in each stator phase a voltage of rms value $E$, the **excitation voltage**, proportional to flux and speed.

When current flows, the stator field also links the windings. Let $L$ be the self-inductance of one phase, leaving leakage aside. The mutual inductance between two phases is $L\cos 120^\circ = -L/2$. The flux linkage of phase $a$ due to the stator currents is

$$
\lambda_a = L i_a - \frac L2\,(i_b + i_c) = \frac32\,L\,i_a ,
$$

because $i_b + i_c = -i_a$ in a balanced system. The effect of all three phases is thus an inductance $\tfrac32L$ in phase $a$ alone. Adding the leakage inductance $L_\ell$ gives the **synchronous reactance**

$$
X_s = \omega\left(\tfrac32\,L + L_\ell\right),
$$

in ohms. Count the current $I$ as positive when it leaves the machine (generator convention), write $\mathrm j$ for the imaginary unit, and neglect the small winding resistance. The terminal phase voltage $V$ then satisfies, with [phasors](../../electromagnetism/circuits/phasors.md) of rms magnitude,

$$
E = V + \mathrm jX_sI .
$$

This holds for a **round rotor**, whose air gap is uniform. A rotor with projecting poles needs two reactances, because $L$ then depends on the rotor position.

## Active power, reactive power and the power angle

Connect the machine to a grid so large that $V$ and $f$ do not react to it, an **infinite bus**. Take $V$ as the real reference, and let $E$ lead it by the **power angle** $\delta$. The current is

$$
I = \frac{E\cos\delta + \mathrm jE\sin\delta - V}{\mathrm jX_s}
= \frac{E\sin\delta}{X_s} - \mathrm j\,\frac{E\cos\delta - V}{X_s} .
$$

The [complex power](../../electromagnetism/circuits/ac-power.md) delivered to the grid by the three phases is $P + \mathrm jQ = 3VI^*$, so

$$
P = \frac{3VE}{X_s}\sin\delta, \qquad Q = \frac{3V}{X_s}\,(E\cos\delta - V) .
$$

- **Active power** ($P$, in $\mathrm W$) needs an angle. With $\delta > 0$ the machine generates; with $\delta < 0$ it is a motor. In steady state $P$ equals the mechanical power of the turbine, less the losses.
- **Reactive power** ($Q$, in $\mathrm{var}$) depends on the size of $E\cos\delta$. If it exceeds $V$, the machine is **over-excited** and delivers $Q$. If it is smaller, the machine is **under-excited** and absorbs $Q$.

So the operator has two controls: the turbine valve sets $P$, and the excitation current mainly sets $Q$. At fixed $P$, the product $E\sin\delta$ is fixed, and the tip of the phasor $E$ slides along a horizontal line as the excitation changes.

![A 100 MVA generator delivering 80 MW. Left: phasors per phase. The tip of E stays on the dotted line at constant active power; over-excited, the current lags V, and under-excited it leads. Right: active power against power angle. With weaker excitation the same 80 MW needs a larger angle and lies closer to the maximum.](../../../figures/electrical-engineering/electrical-machines/synchronous-generator-phasors-and-power-angle.svg)

The curve $P(\delta)$ has its maximum $3VE/X_s$ at $\delta = 90^\circ$. Below it, a small advance of the rotor raises the electrical power above the turbine power, and the rotor is braked back: the equilibrium is stable. Beyond $90^\circ$ an advance lowers the electrical power, the rotor accelerates further, and the machine **loses synchronism**.

## Worked example

A round-rotor generator is rated $100\unit{MVA}$, $15\unit{kV}$ (line voltage), $50\unit{Hz}$, with $p = 1$ and $X_s = 2.7\unit{\Omega}$. It delivers $P = 80\unit{MW}$ and $Q = 60\unit{Mvar}$.

1. Phase voltage: $V = 15/\sqrt3 = 8.66\unit{kV}$.
2. Current: $I = 100\unit{MVA}/(3\cdot8.66\unit{kV}) = 3.85\unit{kA}$, lagging $V$ by $\tan^{-1}(60/80) = 36.9^\circ$.
3. From the two power formulas, $E\cos\delta = V + X_sQ/(3V) = 8.66 + 6.24 = 14.90\unit{kV}$ and $E\sin\delta = X_sP/(3V) = 8.31\unit{kV}$.
4. Hence $E = 17.06\unit{kV}$ and $\delta = 29.2^\circ$. The maximum power at this excitation is $3VE/X_s = 164\unit{MW}$.
5. The speed is $314.2\unit{rad/s}$, so the electromagnetic torque is $80\times10^6/314.2 = 255\unit{kN\,m}$.

Now reduce the excitation with the turbine unchanged, until the machine absorbs $40\unit{Mvar}$. Then $E = 9.46\unit{kV}$, $\delta = 61.6^\circ$ and the maximum is $91\unit{MW}$. A turbine power above $91\unit{MW}$ would now push the machine out of step. At $E = 8.31\unit{kV}$ the angle would reach $90^\circ$ already at $80\unit{MW}$.

If instead the excitation stays at $17.06\unit{kV}$ and the turbine power rises to $100\unit{MW}$, the angle grows to $37.5^\circ$ and $Q$ falls to $46.8\unit{Mvar}$. The two controls are not fully independent. The current would also exceed its rated value, since $\sqrt{100^2 + 46.8^2} = 110\unit{MVA}$.

## Checks, mistakes and limits

- **Dimensions.** $VE/X_s$ is $\mathrm{V^2/\Omega = W}$.
- **Limiting case.** With $\delta = 0$ and $E = V$ the current is zero: the machine floats on the grid. This is the condition for connecting it: equal voltage, frequency, phase sequence and phase.
- **"More excitation gives more active power."** At a fixed turbine power it changes $\delta$ and $Q$. Active power comes from the shaft.
- **"More turbine power makes it turn faster."** On an infinite bus the rotor speeds up only briefly while $\delta$ grows, then returns to synchronous speed. On a real grid, a surplus of generation raises the [frequency](../power-systems/grid-frequency-control.md) of all the machines together.
- **Mixing phase and line voltages.** The factor 3 belongs with phase values. With line values the formula is $P = V_LE_L\sin\delta/X_s$.
- **Mechanical and electrical angles.** The power angle $\delta$ is electrical. The rotor shifts by the mechanical angle $\delta/p$.

The model is for a balanced steady state. Saturation lowers $X_s$ as the iron fills with flux. Just after a [short circuit](../power-systems/faults-and-protection.md) currents induced in the rotor oppose the change of flux, so the machine shows a much smaller transient reactance and its current is larger than $E/X_s$. Heating of the stator and rotor windings limits operation as well as the angle.

Unless it is very small, a synchronous motor fed directly from the grid cannot start by itself, since the inertia of the standing rotor keeps it from following a field that sweeps past. It needs a cage winding on the rotor, which starts it as an [induction motor](induction-motors.md), or an [inverter](../power-electronics/inverters-and-pulse-width-modulation.md) that raises the frequency from zero. The second method, with permanent magnets on the rotor, leads to [brushless motors](brushless-and-stepper-motors.md).
