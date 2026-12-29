---
id: electrical-engineering/electrical-machines/brushless-and-stepper-motors
title: "Brushless and stepper motors"
summary: "Permanent-magnet motors commutated by electronics, field-oriented control in outline, and stepper motors that move by fixed angles."
prerequisites: [electrical-engineering/electrical-machines/dc-motors, electrical-engineering/electrical-machines/synchronous-machines, electrical-engineering/power-electronics/inverters-and-pulse-width-modulation]
tags: [electrical-machines, brushless-motor, stepper-motor, field-oriented-control, commutation]
aliases: ["motore brushless", "motore a magneti permanenti", "motore passo-passo"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Stepper motor"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Stepper_motor
    license: CC-BY-SA-4.0
    note: "Checked: 200 full steps per revolution (1.8 degrees) for many hybrid motors, open-loop counting and missed steps, pull-out torque, chopper drives, resonance, limits of microstepping."
---

A [DC motor](dc-motors.md) uses brushes to switch the current from coil to coil as the rotor turns. The brushes wear, spark and add friction. Turn the machine inside out: put the magnets on the rotor and the coils on the stator. The coils no longer move, so transistors can switch them. The controller only needs to know where the rotor is, and it always feeds the coils that pull at a right angle to the magnet. This is a **brushless motor**.

A **stepper motor** uses similar parts with the opposite logic. The controller does not ask where the rotor is. It sets up a field in a chosen direction and trusts the rotor to follow. Each change of the currents moves the equilibrium by a fixed angle, so counting the changes gives the position.

## Six-step commutation

The brushless motor is a [synchronous machine](synchronous-machines.md) with permanent magnets, fed by a three-phase [inverter](../power-electronics/inverters-and-pulse-width-modulation.md). Let the rotor have $p$ pole pairs. If the shaft turns by $\theta$, the magnetic conditions seen by a coil repeat $p$ times per turn, so we use the **electrical angle** $\theta_e = p\,\theta$ and the electrical angular frequency $\omega_e = p\,\omega$, with $\omega$ the shaft speed in $\mathrm{rad/s}$.

Some motors are wound so that the back electromotive force of each phase is roughly a trapezoid, with a flat top about $120^\circ$ wide. The controller then lets current $I$ enter one phase whose voltage is at its positive top and leave by another at its negative top, while the third is off. Every $60^\circ$ electrical it changes one of the two phases. Three Hall sensors in the stator are enough to find the right sector.

If each flat top has the value $E_\text{ph}$, the two active phases in series absorb the power $2E_\text{ph}I$. This becomes mechanical power $T\omega$. Since $E_\text{ph}$ is proportional to speed, write $2E_\text{ph} = K\omega$. Then

$$
T = KI, \qquad V = RI + K\omega ,
$$

where $V$ is the voltage applied to the pair, on average over the switching, and $R$ the resistance of the two phases in series. These are the equations of the DC motor. The straight speed-torque line, the large starting current and the need for a current limit all carry over. In practice the current takes time to pass from one phase to the next, which leaves a small torque ripple at each commutation.

![Top left: six-step commutation, with the ideal back electromotive force of phases a, b and c (solid) and the phase currents (dashed). Top right: rotor-frame vectors at one instant, for the field-oriented motor of the example, with the voltage arrows to scale. Bottom: torque of a stepper motor against rotor angle for three successive full steps. Circles are the equilibria without load, squares those with a load of 0.10 N m.](../../../figures/electrical-engineering/electrical-machines/six-step-field-orientation-and-stepper-torque.svg)

## Field-oriented control

Other motors are wound for a sinusoidal back electromotive force and need sinusoidal currents. The convenient description uses axes that turn with the rotor: the **d axis** along the magnet and the **q axis** $90^\circ$ electrical ahead of it.

Let $\lambda$ be the peak flux linkage of the magnet with one phase, in $\mathrm{Wb}$. For phase $a$ it is $\lambda\cos\theta_e$, so the back electromotive force is $e_a = -\omega_e\lambda\sin\theta_e$. A stator current vector with components $i_d$ and $i_q$ (peak values, in $\mathrm{A}$) corresponds to the phase current

$$
i_a = i_d\cos\theta_e - i_q\sin\theta_e ,
$$

and phases $b$ and $c$ have the same expressions with $\theta_e - 120^\circ$ and $\theta_e + 120^\circ$. The power converted is $e_ai_a + e_bi_b + e_ci_c$. Over the three phases, $\sum\sin^2 = \tfrac32$ and $\sum\sin\cos = 0$, so $i_d$ drops out:

$$
T\omega = \frac32\,\omega_e\lambda\,i_q
\quad\Longrightarrow\quad
T = \frac32\,p\,\lambda\,i_q .
$$

The torque is constant in time and proportional to $i_q$ alone. **Field-oriented control** exploits this:

1. Measure the phase currents and the rotor angle $\theta_e$, with an encoder or an estimate from the voltages.
2. Convert the currents to $i_d$ and $i_q$. In steady rotation these are constant numbers, not sinusoids.
3. Two [PI controllers](../../control-engineering/classical-control/pid-control.md) compare them with the wanted values, usually $i_d = 0$ and $i_q$ set by the torque request, and give the voltages $v_d$ and $v_q$.
4. Convert these back to three phase voltages and send them to the inverter as PWM references.

With equal inductance $L$ on both axes, the steady voltages are $v_d = Ri_d - \omega_eLi_q$ and $v_q = Ri_q + \omega_e(Li_d + \lambda)$, where $R$ is now the resistance of one phase. At high speed $\omega_e\lambda$ uses up the available voltage. A negative $i_d$ then reduces $v_q$ and extends the speed range. This is **field weakening**, paid for with extra copper loss.

## Stepper motors

Consider a two-phase motor whose rotor has $N_r$ teeth, so that the magnetic pattern repeats $N_r$ times per turn. Its phases give torques $-K_ti_a\sin N_r\theta$ and $K_ti_b\cos N_r\theta$. Feed them with $i_a = I\cos\varphi$ and $i_b = I\sin\varphi$:

$$
T = K_tI\,(\sin\varphi\cos N_r\theta - \cos\varphi\sin N_r\theta) = T_h\sin(\varphi - N_r\theta), \qquad T_h = K_tI .
$$

The rotor is at a stable equilibrium at $\theta = \varphi/N_r$, and $T_h$ is the **holding torque**: the largest load that the standing motor can resist. A full step changes $\varphi$ by $90^\circ$, for example from phase $a$ alone to phase $b$ alone. The rotor moves by

$$
\Delta\theta = \frac{360^\circ}{4N_r} .
$$

Common hybrid motors have $N_r = 50$, hence $1.8^\circ$ per step and 200 steps per turn. **Microstepping** changes $\varphi$ in smaller increments with nearly sinusoidal currents, which makes the motion smoother.

A load torque $T_L$ shifts the rest position back by $\arcsin(T_L/T_h)/N_r$. This error does not accumulate from step to step. But if the load exceeds the available torque, the rotor slips to another equilibrium. In full steps it ends a multiple of four steps away, and a controller without a sensor does not notice.

## Worked examples

**Brushless motor.** Take $p = 4$, $\lambda = 0.010\unit{Wb}$, $R = 0.050\unit{\Omega}$, $L = 0.10\unit{mH}$, at $3000$ revolutions per minute with $i_d = 0$ and $i_q = 10\unit{A}$.

- Torque: $T = 1.5\times4\times0.010\times10 = 0.60\unit{N\,m}$.
- Speed: $\omega = 314.2\unit{rad/s}$ and $\omega_e = 1257\unit{rad/s}$, so the currents have a frequency of $200\unit{Hz}$.
- Voltages: $v_d = -1.26\unit{V}$ and $v_q = 0.50 + 12.57 = 13.07\unit{V}$. The phase peak is $13.1\unit{V}$. A $48\unit{V}$ supply with sinusoidal PWM can give $24\unit{V}$, which would be reached at about $5600$ revolutions per minute with the same current.
- Power: $T\omega = 188.5\unit{W}$ and the copper loss is $\tfrac32Ri_q^2 = 7.5\unit{W}$. The sum, $196\unit{W}$, equals $\tfrac32v_qi_q$. The efficiency before iron and friction losses is 96%.

**Stepper.** Take $N_r = 50$ and $T_h = 0.40\unit{N\,m}$, with a load of $0.10\unit{N\,m}$. The rest position shifts by $\arcsin(0.25)/50 = 14.5^\circ/50 = 0.29^\circ$, about a sixth of a step. Near equilibrium the motor is a spring of stiffness $N_rT_h = 20\unit{N\,m/rad}$. With a total inertia of $2.0\times10^{-5}\unit{kg\,m^2}$ it rings at $\sqrt{20/(2.0\times10^{-5})} = 1000\unit{rad/s}$, or $159\unit{Hz}$. Full steps at about this rate, $48$ revolutions per minute, excite [resonance](../../mechanics/oscillations/resonance.md) and may lose steps.

Speed is also limited by the winding inductance. For $3\unit{mH}$, $1.5\unit{\Omega}$ and $1.7\unit{A}$, a supply of just $2.55\unit{V}$ needs $9.2\unit{ms}$ to bring the current within 1% of its final value. A $24\unit{V}$ supply reaches $1.7\unit{A}$ in $0.22\unit{ms}$. Hence the usual **chopper drive**: a high voltage, switched off and on to hold the current at its rated value.

## Checks, mistakes and limits

- **Dimensions.** $\mathrm{Wb\,A} = \mathrm{V\,s\,A} = \mathrm{J}$, the dimension of a torque.
- **Limiting case.** If the angle sensor is wrong by $\varepsilon$ electrical, the torque per ampere falls by $\cos\varepsilon$. At $\varepsilon = 90^\circ$ there is none. With $p = 4$, a mounting error of $5^\circ$ on the shaft is $20^\circ$ electrical and costs 6% of the torque.
- **"A brushless DC motor runs on direct current."** Its supply is direct, but its windings carry alternating currents made by the inverter.
- **"Microstepping multiplies the accuracy."** It multiplies the commanded positions. One sixteenth of a step produces at first only $T_h\sin5.6^\circ = 0.1\,T_h$, so friction can absorb several microsteps.
- **Using the holding torque at speed.** The torque available in motion, the **pull-out torque**, falls with speed because the current has less time to rise.
- **Saving current at rest without thought.** A stepper draws its current even when it does no work. It gets hot, and reducing the current reduces $T_h$.

The model assumes linear iron and equal inductance on the two axes. With magnets buried in the rotor the inductances differ, and $i_d$ also contributes to the torque. The [induction motor](induction-motors.md) can be controlled in rotating axes too, but there the direction of the rotor flux must be estimated.
