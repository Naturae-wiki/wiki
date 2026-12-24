---
id: experimental-methods/instrumentation/sensors-and-transducers
title: "Sensors and transducers"
summary: "Devices that convert a physical quantity into an electrical signal."
prerequisites: []
tags: [experimental-methods, instrumentation, sensors, transducers, strain-gauge, thermocouple, wheatstone-bridge]
aliases: [sensori e trasduttori, trasduttori, sensori]
references:
  - title: "Strain gauge"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Strain_gauge"
    license: "CC-BY-SA-4.0"
    note: "Gauge factor, a little over 2 for metal foil; semiconductor gauges; Simmons and Ruge, 1938; Wheatstone bridge readout; dummy-gauge temperature compensation."
  - title: "Resistance thermometer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Resistance_thermometer"
    license: "CC-BY-SA-4.0"
    note: "Pt100 with 100 ohm at 0 °C, alpha = 0.00385 per °C (IEC 60751), near-linear Callendar-Van Dusen behaviour, four-wire readout with 1 mA."
  - title: "Thermocouple"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermocouple"
    license: "CC-BY-SA-4.0"
    note: "Seebeck emf generated along the wires' temperature gradient, type K about 41 µV/°C from -200 to 1350 °C, cold-junction compensation."
  - title: "Responsivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Responsivity"
    license: "CC-BY-SA-4.0"
    note: "Responsivity of a photodetector in A/W and its relation to quantum efficiency and wavelength."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Almost every modern measurement ends as a voltage in a digitizer. Between the physical world and that voltage sits a **sensor**: a piece of material whose electrical behaviour changes in a known way with temperature, force, light, pressure or field. A **transducer**, strictly, is any device that converts energy from one form to another; a loudspeaker is one, and so is a microphone. In measurement the two words are used almost interchangeably for the element that turns the quantity of interest into an electrical signal. The picture to keep in mind is a chain: the physical quantity acts on a sensing element, the element changes a resistance, a charge or an electromotive force, and a circuit turns that change into a voltage large and clean enough to record. Every link has a gain, a range, a speed and a noise, and the measurement is only as good as the weakest link.

## Describing a sensor

Two broad kinds exist. **Self-generating** (active) sensors produce their own electrical output from the measured quantity: a thermocouple produces an electromotive force, a piezoelectric crystal a charge, a photodiode a current. **Modulating** (passive) sensors change a property, usually resistance or capacitance, and need an external excitation current or voltage to be read: strain gauges, resistance thermometers, thermistors and capacitive sensors.

**Static behaviour.** When the input $x$ is held steady, the output settles at $y = f(x)$, the **transfer characteristic**. Its slope is the **sensitivity** $K = \dd y/\dd x$, in output units per input unit (volts per kelvin, ohms per unit strain). Further figures of merit describe its quality: the **range** of inputs it handles; the **offset** $f(0)$; the **linearity**, how far $f$ departs from a straight line; **hysteresis**, a dependence on whether $x$ was rising or falling; and the **resolution**, the smallest change of $x$ that can be distinguished from noise. None of these is the **accuracy**, which is the closeness of the reading to the true value and needs a calibration against a standard.

**Dynamic behaviour.** A sensor cannot follow a change instantly. Many sensors store something, heat in a thermometer, charge in a capacitance, and behave like a **first-order system**:

$$
\tau\,\frac{\dd y}{\dd t} + y = K x(t),
$$

where $\tau$ is the **time constant**. For a thermometer of mass $m$ and specific heat $c$ exchanging heat with a fluid through area $A$ with coefficient $h$ (see *[convection](../../thermodynamics/temperature-and-heat/convection.md)*), the heat balance $mc\,\dd T/\dd t = hA\,(T_\text{fluid} - T)$ has exactly this form with $K = 1$ and $\tau = mc/(hA)$: a small, thin probe in stirred water is fast, a thick one in still air slow. For a step of size $\Delta x$ at $t = 0$, the solution of this *[first-order equation](../../differential-equations/ordinary-differential-equations/first-order-odes.md)* is

$$
y(t) = y_0 + K\Delta x\left(1 - e^{-t/\tau}\right).
$$

After one time constant the output has covered $1 - e^{-1} = 63.2\,\%$ of the step; it is within $1\,\%$ only after $t = \tau\ln 100 = 4.6\,\tau$. For a sinusoidal input of angular frequency $\omega$, substituting $x = x_0 e^{i\omega t}$ gives an output amplitude reduced by $1/\sqrt{1 + \omega^2\tau^2}$ and delayed in phase by $\arctan\omega\tau$. The sensor is a low-pass filter with cut-off frequency $f_c = 1/(2\pi\tau)$; this is where the page *Signals and signal processing* takes over.

![Readings of a fast thermometer with time constant 2 s and a slow one with 8 s, plunged from 20 °C into water at 80 °C; dots mark 63.2 per cent of the step at t equal to tau and squares mark 99 per cent at 4.6 tau](../../../figures/experimental-methods/instrumentation/sensor-step-response.svg)

The figure shows this for two thermometers plunged into hot water: both curves have the same shape, stretched in time by $\tau$. The slow one is still $60 e^{-25/8} \approx 2.6\unit{°C}$ low after $25\unit{s}$.

## Common sensing mechanisms

**Resistive strain gauges.** A wire or foil of resistivity $\rho$, length $L$ and cross-section $A$ has $R = \rho L/A$. Taking logarithmic differentials, $\dd R/R = \dd\rho/\rho + \dd L/L - \dd A/A$. A stretch by strain $\varepsilon = \dd L/L$ narrows the conductor: with Poisson's ratio $\nu$, each transverse dimension shrinks by $\nu\varepsilon$, so $\dd A/A = -2\nu\varepsilon$. The **gauge factor** is then

$$
\mathrm{GF} = \frac{\Delta R/R}{\varepsilon} = 1 + 2\nu + \frac{\Delta\rho/\rho}{\varepsilon}.
$$

With $\nu \approx 0.3$ geometry alone gives $1.6$; the change of resistivity adds the rest, and metal foil gauges have GF a little over $2$. Semiconductor gauges have much larger gauge factors, through the piezoresistive effect, but are more sensitive to temperature. Strain gauges were invented independently by Edward Simmons and Arthur Ruge in 1938, and are the sensing element of most load cells and many pressure sensors.

**Resistance thermometers and thermistors.** The resistance of platinum rises almost linearly with temperature. The industrial **Pt100** has $100\unit{\Omega}$ at $0\unit{°C}$ and a mean coefficient $\alpha = 0.00385\unit{°C^{-1}}$ between $0$ and $100\unit{°C}$ (IEC 60751), so $R \approx 100\unit{\Omega}\,(1 + \alpha T)$; small quadratic corrections are given by the Callendar–Van Dusen equation. Thermistors, made of semiconducting oxides, change much more per kelvin but strongly non-linearly. Both are treated alongside other thermometers on the page *[thermometry](../../thermodynamics/temperature-and-heat/thermometry.md)*.

**Thermocouples.** Two different metals joined at a hot point and read at a reference point produce an electromotive force through the Seebeck effect (see *[thermoelectric effects](../../thermodynamics/irreversible-thermodynamics/thermoelectric-effects.md)*). The common type K (chromel–alumel) gives about $41\unit{\mu V/°C}$ near and above room temperature and is used from about $-200$ to $1350\unit{°C}$, though its sensitivity falls to about $15\unit{\mu V/°C}$ at the cold end. The output depends on the temperature difference, so the reference junction's temperature must be known: an ice bath, or a separate sensor for **cold-junction compensation**.

**Photodiodes.** Each absorbed photon of energy $hc/\lambda$ frees, with probability $\eta$ (the quantum efficiency), one electron of charge $e$. A light power $P$ delivers $P\lambda/(hc)$ photons per second, so the current is $I = \eta e P\lambda/(hc)$ and the **responsivity** is

$$
\mathcal{R} = \frac{I}{P} = \frac{\eta e\lambda}{hc}.
$$

**Others** include piezoelectric crystals, which give a charge proportional to force (good for vibration, useless for static loads because the charge leaks away), Hall sensors for magnetic field, and capacitive sensors for displacement and humidity.

## Reading a resistance: the Wheatstone bridge

A change of $0.1\,\%$ in a resistance is hard to see on top of the full voltage across it. The **Wheatstone bridge** subtracts the large part. Four resistors form two voltage dividers across the excitation $V_\text{ex}$; the output is the difference between their midpoints. With the sensor $R(1 + \delta)$ in one arm and three fixed resistors $R$,

$$
V_\text{out} = V_\text{ex}\left(\frac{R(1+\delta)}{R(1+\delta) + R} - \frac{R}{R + R}\right) = V_\text{ex}\,\frac{\delta}{2(2 + \delta)} \approx \frac{V_\text{ex}\,\delta}{4}.
$$

The output is zero when the bridge is balanced and proportional to the fractional change for small $\delta$. A second, unstrained gauge of the same material in an adjacent arm cancels the effect of temperature, because both change together.

## Worked examples

**A strain gauge.** A $120\unit{\Omega}$ foil gauge with $\mathrm{GF} = 2.0$ on a steel bar strained by $\varepsilon = 500\times10^{-6}$ changes by $\Delta R = \mathrm{GF}\,\varepsilon R = 0.12\unit{\Omega}$, so $\delta = 10^{-3}$. In a quarter bridge with $V_\text{ex} = 5\unit{V}$, the exact formula gives $V_\text{out} = 1.2494\unit{mV}$, and the approximation $V_\text{ex}\,\mathrm{GF}\,\varepsilon/4 = 1.25\unit{mV}$, too high by only $0.05\,\%$. A millivolt signal is the typical scale, which is why bridges are followed by amplifiers.

**A Pt100 and its leads.** At $25\unit{°C}$ the linear model gives $R = 100\,(1 + 0.00385\times 25)\unit{\Omega} = 109.6\unit{\Omega}$; with a $1\unit{mA}$ measuring current the voltage is $109.6\unit{mV}$ and the dissipated power $I^2R \approx 0.11\unit{mW}$, small enough not to heat the sensor much. If it is read with two wires of $0.5\unit{\Omega}$ each, the extra $1\unit{\Omega}$ is read as $1/(100 \times 0.00385) = 2.6\unit{°C}$ of temperature. A four-wire connection, two wires carrying the current and two sensing the voltage, removes the error.

**A photodiode.** With $\eta = 0.8$ at $\lambda = 800\unit{nm}$, $\mathcal{R} = 0.8 \times 1.602\times10^{-19} \times 800\times10^{-9}/(6.626\times10^{-34}\times 2.998\times10^{8})\unit{A/W} = 0.52\unit{A/W}$: a microwatt of light gives about half a microampere.

**Check.** The responsivity has units $\mathrm{C\,m}/(\mathrm{J\,s\,m/s}) = \mathrm{C/J} = \mathrm{A/W}$, as it should. In the bridge, $\delta \to 0$ gives zero output; for $\delta > 0$ the exact factor $\delta/(2(2+\delta))$ is smaller than $\delta/4$, so the linear approximation overestimates slightly, as found.

## Common mistakes

- **Confusing resolution with accuracy.** A display with five digits can be wrong in the second.
- **Reading too early.** A sensor read before about five time constants reports a past value, not the present one.
- **Loading the measured system.** A thermometer draws heat from a small sample, a voltmeter draws current, a heavy accelerometer changes the vibration it measures.
- **Thinking a thermocouple's voltage arises at the tip.** It is generated along the wires wherever there is a temperature gradient; a junction at uniform temperature contributes nothing. With uniform wires only the end temperatures count, whatever the path between them; a strained or contaminated stretch of wire lying in a gradient falsifies the reading.
- **Forgetting self-heating and lead resistance** in resistive sensors.

## Connections

Sensors build on physics found elsewhere in the wiki: *[thermometry](../../thermodynamics/temperature-and-heat/thermometry.md)*, *[thermoelectric effects](../../thermodynamics/irreversible-thermodynamics/thermoelectric-effects.md)* and heat exchange. The pressure gauges of *Vacuum technology* and the thermometers of *Cryogenics* are special cases. The output of a sensor is a signal with a finite bandwidth and some noise, which the next pages of this section, *Signals and signal processing*, *Noise in measurements* and *Lock-in amplifier*, treat in turn.
