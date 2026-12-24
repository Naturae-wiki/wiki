---
id: experimental-methods/classical-laboratory/electromagnetism-experiments
title: Electromagnetism experiments
summary: Typical laboratory measurements with circuits, fields and magnetic induction.
prerequisites: []
tags: [laboratory, measurement, circuits, resistance, rc-circuit, magnetic-field, induction, uncertainty]
aliases: [esperienze di laboratorio di elettromagnetismo, misure elettriche, ponte di Wheatstone]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: "Wheatstone bridge"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Wheatstone_bridge"
    license: "CC-BY-SA-4.0"
    note: "Invented by S. H. Christie (1833), popularized by C. Wheatstone (1843); balance condition and use for an unknown resistance."
  - title: "Electrical resistivity and conductivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Electrical_resistivity_and_conductivity"
    license: "CC-BY-SA-4.0"
    note: "Resistivities and temperature coefficients at 20 °C of copper and constantan."
  - title: "Helmholtz coil"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Helmholtz_coil"
    license: "CC-BY-SA-4.0"
    note: "Coil separation equal to the radius makes the central field most uniform; named after H. von Helmholtz."
  - title: "Faraday's law of induction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Faraday%27s_law_of_induction"
    license: "CC-BY-SA-4.0"
    note: "Faraday's iron-ring experiment of 29 August 1831; emf of an N-turn coil; Lenz's law (1834)."
---

Electrical measurements are the most precise a teaching laboratory has. A cheap digital multimeter reads voltages to about half a percent, a good one ten times better, and clocks are better still, so in electromagnetism the limit on a result is rarely the reading. It is the circuit: the meter itself draws current, wires and contacts add resistance, a capacitor leaks, a field is not quite uniform. The classic experiments of a first course, the current–voltage curve of a resistor, the Wheatstone bridge, the charging and discharging of a capacitor, the field of a pair of coils and the voltage induced in a small coil, each teach one way of dealing with this. They are also the place where the laws of circuits and fields stop being formulas and become something that can be checked to better than a percent.

## Meters disturb what they measure

An ideal ammeter has zero resistance and an ideal voltmeter infinite resistance. Real ones have a resistance $R_\text{A}$ (often a fraction of an ohm to a few ohms) and $R_\text{V}$ (typically $10\unit{M\Omega}$ for a digital meter, much less for an old moving-coil one). To find a resistance $R$ from Ohm's law $R=V/I$, the two meters can be connected in two ways, and neither is exact.

- **Voltmeter directly across the resistor**, ammeter outside both. The voltmeter reads the true voltage, but the ammeter also counts the current $V/R_\text{V}$ through the voltmeter. The ratio of the readings is the parallel combination,
  $$
  R_\text{meas}=\frac{R\,R_\text{V}}{R+R_\text{V}}\approx R\left(1-\frac{R}{R_\text{V}}\right),
  $$
  too low by a fraction $R/R_\text{V}$.
- **Voltmeter across resistor and ammeter together.** The ammeter reads the true current, but the voltmeter also counts the voltage across the ammeter, so $R_\text{meas}=R+R_\text{A}$, too high by a fraction $R_\text{A}/R$.

The first connection is better for small resistances, the second for large ones; the two errors are equal when $R=\sqrt{R_\text{A}R_\text{V}}$. Both are systematic errors: repeating the reading does not reduce them, but knowing the meter resistances corrects them. Plotting $V$ against $I$ for several currents, rather than using one pair, also shows whether the resistor heats up: a metal's resistance rises with temperature, by about $0.4\%$ per kelvin for copper, so a curve that bends upwards means the current is too large.

## Null methods: the Wheatstone bridge

A better way around meter errors is to measure nothing at all. In a **Wheatstone bridge**, first described by Samuel Hunter Christie in 1833 and popularized by Charles Wheatstone in 1843, a battery of voltage $V$ feeds two branches in parallel: $R_1$ above $R_2$ in one, $R_3$ above the unknown $R_x$ in the other. A sensitive galvanometer joins the two midpoints. The potential of each midpoint above the bottom of the bridge follows from the voltage divider,

$$
V_\text{left}=V\,\frac{R_2}{R_1+R_2},\qquad V_\text{right}=V\,\frac{R_x}{R_3+R_x},
$$

and no current flows through the galvanometer when they are equal. Setting them equal and inverting both sides, $1+R_1/R_2=1+R_3/R_x$, so

$$
R_x=R_3\,\frac{R_2}{R_1} .
$$

The battery voltage has dropped out, and so has the galvanometer's resistance: it only has to show whether a current flows, not how large it is. The precision is that of the known resistors and of the zero, which can be very sensitive. The same idea, comparing an unknown with a standard until a detector reads zero, appears in the potentiometer, in AC bridges for capacitance and inductance, and in many modern instruments.

## The RC circuit

A capacitor $C$ charged to $V_0$ and discharged through a resistor $R$ loses charge $Q=CV$ at the rate of the current $I=V/R$, so $C\,\dd V/\dd t=-V/R$. This [first-order equation](../../differential-equations/ordinary-differential-equations/first-order-odes.md) gives

$$
V(t)=V_0\,e^{-t/RC},\qquad \ln V=\ln V_0-\frac{t}{RC},
$$

where the time constant $RC$ is in seconds ($\Omega\cdot\mathrm{F}=\frac{\mathrm{V}}{\mathrm{A}}\cdot\frac{\mathrm{C}}{\mathrm{V}}=\mathrm{s}$). With a large capacitor and resistor the time constant is tens of seconds, and the voltage can be read by eye on a digital voltmeter every ten seconds; with small ones, an oscilloscope or a data logger does it. Plotting $\ln V$ against $t$ turns the exponential into a straight line, which tests the model (a curved line means leakage or a voltmeter that loads the circuit) and gives $RC$ from the slope.

![(a) Illustrative voltmeter readings every 10 s while a 470 microfarad capacitor discharges from 9 V through 100 kilohms, with the exponential; the voltage falls to V0 divided by e after one time constant. (b) The logarithm of the same readings against time, with the least-squares line whose slope gives RC](../../../figures/experimental-methods/classical-laboratory/rc-discharge-time-constant.svg)

## Magnetic fields and induction

**A uniform field.** A circular coil of $N$ turns and radius $R$ carrying a current $I$ produces on its axis, at a distance $z$ from its centre, the field $B=\mu_0NIR^2/\bigl(2(R^2+z^2)^{3/2}\bigr)$, where $\mu_0\approx1.2566\times10^{-6}\unit{N/A^2}$. Two such coils on the same axis, a distance $R$ apart and carrying the same current in the same sense, form a **Helmholtz pair**, named after Hermann von Helmholtz. That spacing makes the field near the midpoint as uniform as possible. At the midpoint each coil is at $z=R/2$, so $R^2+z^2=\tfrac54R^2$, and adding the two contributions,

$$
B_0=2\cdot\frac{\mu_0NIR^2}{2\left(\tfrac54R^2\right)^{3/2}}=\left(\frac45\right)^{3/2}\frac{\mu_0NI}{R}\approx0.716\,\frac{\mu_0NI}{R}.
$$

Such coils supply a known field for calibrating a magnetometer, or for bending an electron beam in the measurement of the charge-to-mass ratio of the electron. The field can be mapped with a Hall probe, whose output voltage is proportional to the field component perpendicular to its sensing chip.

**Induction.** Faraday found in 1831 that a changing magnetic flux induces an emf: in his notebook entry of 29 August he describes two coils wound on an iron ring, and a galvanometer on one that twitched when the other was connected to a battery. For a coil of $N$ turns the emf is $\mathcal E=-N\,\dd\Phi/\dd t$, with $\Phi$ the flux through one turn and the sign expressing Lenz's law (1834): the induced current opposes the change. A small **search coil** of area $A$ placed in a field $B_0\sin\omega t$, with its axis along the field, has $\Phi=AB_0\sin\omega t$ and so an emf of amplitude

$$
\mathcal E_0=NA\omega B_0 ,
$$

which an oscilloscope reads. Turning the coil until the emf is largest finds the field's direction; moving it maps the field's strength. A magnet dropped through a coil gives, on a data logger, two pulses of opposite sign, and the area under each, $\int\mathcal E\,\dd t=-N\Delta\Phi$, depends only on the change of flux, not on how fast the magnet falls.

## Worked examples

**Meter loading.** A $10.0\unit{k\Omega}$ resistor is measured with a voltmeter of $1.00\unit{M\Omega}$ connected directly across it: $R_\text{meas}=10.0\times1000/1010\approx9.90\unit{k\Omega}$, $1\%$ low. A $10.0\unit{\Omega}$ resistor measured with the voltmeter across both it and an ammeter of $1.0\unit{\Omega}$ reads $11.0\unit{\Omega}$, $10\%$ high. With these meters the crossover is at $\sqrt{1.0\times10^6}=1000\unit{\Omega}$.

**Resistivity.** A constantan wire $1.000\unit{m}$ long and $0.30\unit{mm}$ in diameter has cross-section $\pi(0.15\times10^{-3})^2\approx7.07\times10^{-8}\unit{m^2}$. With $\rho=4.90\times10^{-7}\unit{\Omega\,m}$ its resistance should be $\rho L/A\approx6.93\unit{\Omega}$. A $1\%$ error in the diameter gives a $2\%$ error in $\rho$, because $A$ goes as the diameter squared: the micrometer reading matters more than the ohmmeter's.

**Bridge.** With $R_1=100\unit{\Omega}$ and $R_3=1000\unit{\Omega}$, the bridge balances at $R_2=472\unit{\Omega}$, so $R_x=1000\times472/100=4720\unit{\Omega}$.

**Time constant.** For $R=100\unit{k\Omega}$ and $C=470\unit{\mu F}$, $RC=47.0\unit{s}$ and the voltage halves every $RC\ln2\approx32.6\unit{s}$. The least-squares line through the thirteen readings of panel (b) has slope $-0.02132\unit{s^{-1}}$, so $RC=46.9\pm0.1\unit{s}$, and an intercept giving $V_0=9.02\unit{V}$. Electrolytic capacitors often have wide tolerances, commonly $\pm20\%$, so a measured time constant tells more about $C$ than its label does.

**Helmholtz coils and a search coil.** Coils of $N=130$ turns and radius $0.150\unit{m}$ carrying $1.00\unit{A}$ give $B_0=0.716\times1.2566\times10^{-6}\times130/0.150\approx7.79\times10^{-4}\unit{T}$. On the axis, this falls by only $0.18\%$ at $3\unit{cm}$ from the midpoint and by $5.4\%$ at the plane of either coil. With an alternating current of amplitude $1.00\unit{A}$ at $50\unit{Hz}$, a search coil of $500$ turns and area $1.0\unit{cm^2}$ at the centre gives $\mathcal E_0=500\times10^{-4}\times2\pi\times50\times7.79\times10^{-4}\approx12.2\unit{mV}$.

## Checks

- **Dimensions.** $\mu_0NI/R$ is $\mathrm{(N/A^2)\,A/m}=\mathrm{N/(A\,m)}=\mathrm{T}$; $NA\omega B$ is $\mathrm{m^2\,s^{-1}\,T}=\mathrm{V}$, since $1\unit{T}=1\unit{V\,s/m^2}$.
- **Limits.** For $R_\text{V}\to\infty$ and $R_\text{A}\to0$ both meter connections give $R$. For $z\gg R$ the coil field falls as $\mu_0NIR^2/(2z^3)$, the field of a magnetic dipole. A bridge with $R_1=R_2$ balances at $R_x=R_3$, as symmetry requires.
- **Consistency.** The time constant found from $\ln V$ should agree with the one from the time to fall to $V_0/e\approx0.368\,V_0$, read straight off panel (a).

## Common mistakes

- **Ignoring the meter.** A voltmeter of $10\unit{M\Omega}$ connected directly across a $10\unit{M\Omega}$ resistor makes it appear to be $5\unit{M\Omega}$; the same meter across the $100\unit{k\Omega}$ of an RC circuit shortens the time constant by $1\%$.
- **Fitting $\ln V$ with equal weights.** An error $\delta V$ becomes $\delta V/V$ in $\ln V$, so the small late readings are the least reliable and should count less, or be left out once they approach the meter's resolution.
- **Too much current,** which heats the resistor and makes the $V$–$I$ curve bend.
- **Stray fields.** The Earth's field and nearby iron add to a measured field; reversing the coil current and averaging the two readings removes a constant background.
- **Treating a Hall probe or search coil as measuring the whole field:** each measures one component, along its sensitive axis.

## Connections

These experiments test Ohm's law, the voltage-divider rule, the charging of capacitors and Faraday's law in the conditions of a real bench. The data are treated like those of the *Mechanics experiments* and of the [thermodynamics experiments](thermodynamics-experiments.md): a law is linearized, fitted, and its residual errors are split into random ones, which the [Gaussian distribution](../../probability-and-statistics/probability/gaussian-distribution.md) and the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md) describe, and systematic ones, which only a change of method removes. Electrical measurement also underlies most other laboratories: a thermocouple, for instance, turns a temperature into a small voltage through the [thermoelectric effects](../../thermodynamics/irreversible-thermodynamics/thermoelectric-effects.md), and the electrical calorimeter supplies heat as $VIt$.
