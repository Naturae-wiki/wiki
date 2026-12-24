---
id: electromagnetism/electromagnetic-waves/transmission-lines
title: Transmission lines
summary: Voltage and current waves on paired conductors, with characteristic impedance and reflections at mismatches.
prerequisites:
- electromagnetism/electromagnetic-waves/plane-waves
- electromagnetism/circuits/kirchhoffs-laws
tags: [electromagnetism, transmission-lines, characteristic-impedance, telegraphers-equations, reflection, coaxial-cable]
aliases: [linee di trasmissione, equazioni dei telegrafisti, impedenza caratteristica]
references:
- title: Transmission line
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Transmission_line
  license: CC-BY-SA-4.0
  note: Checked the history (Kelvin 1855, Heaviside 1885), typical impedances of coaxial cable and twisted pair, the half-wave, matched, shorted and open cases, and when a line can be treated as a plain wire.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Connect a battery to a lamp with two wires and close the switch. Ordinary circuit theory says that the current starts everywhere at once. It cannot: nothing travels faster than light. For a short time after the switch closes, the battery does not "know" whether there is a lamp at the far end, a short circuit or nothing at all. Yet it delivers a definite current. How much?

The answer is a property of the pair of wires, its **characteristic impedance**. A change of voltage travels along the pair as a wave, and with it goes a proportional current. When the wave reaches the end, part of it may come back. In a room at $50\unit{Hz}$ none of this can be noticed. In a computer, in an antenna cable or on a power line hundreds of kilometres long it decides how things work.

## Two conductors, cut into short pieces

Take two long parallel conductors, uniform along $z$: a pair of wires, or the core and the shield of a coaxial cable. At each $z$ let $V(z, t)$ be the voltage between them, in volts, and $I(z, t)$ the current in the first one towards $+z$, in amperes. The same current flows back in the second.

Two constants describe the pair:

- $C'$, the **capacitance per unit length**, in $\mathrm{F/m}$: a length $\Delta z$ holds the charge $C'\Delta z\,V$;
- $L'$, the **inductance per unit length**, in $\mathrm{H/m}$: the magnetic flux between the conductors over the length $\Delta z$ is $L'\Delta z\,I$.

Assume for now that the line is **lossless**: the metal has no resistance and the insulator does not leak. Assume also that the distance between the conductors is much smaller than the wavelength, so that at each $z$ the fields lie across the line. [Kirchhoff's laws](../circuits/kirchhoffs-laws.md) fail for the line as a whole, but they hold for a piece short enough.

**Voltage.** Go round the thin loop between $z$ and $z + \Delta z$. The changing flux through it gives an electromotive force, so the voltages at the two ends differ:

$$
V(z + \Delta z, t) - V(z, t) = -L'\Delta z\,\frac{\partial I}{\partial t}
$$

**Current.** The charge on the first conductor of the piece changes because more current enters than leaves:

$$
I(z + \Delta z, t) - I(z, t) = -C'\Delta z\,\frac{\partial V}{\partial t}
$$

Divide by $\Delta z$ and let $\Delta z \to 0$:

$$
\frac{\partial V}{\partial z} = -L'\frac{\partial I}{\partial t},\qquad \frac{\partial I}{\partial z} = -C'\frac{\partial V}{\partial t}
$$

These are the **telegrapher's equations** of a lossless line. They have the same form as the equations that link $E_x$ and $B_y$ in a [plane wave](plane-waves.md).

## Waves and characteristic impedance

Differentiate the first equation with respect to $z$ and insert the second:

$$
\frac{\partial^2V}{\partial z^2} = L'C'\,\frac{\partial^2V}{\partial t^2},\qquad v = \frac{1}{\sqrt{L'C'}}
$$

This is the wave equation with speed $v$. Its general solution is a wave of any shape towards $+z$ plus one towards $-z$:

$$
V = V_+(z - vt) + V_-(z + vt)
$$

For the first part, $\partial V_+/\partial z = V_+'$. If its current is $I_+(z - vt)$, then $\partial I_+/\partial t = -vI_+'$, and the first equation gives $V_+' = L'vI_+'$. So the two are proportional (a constant would be a steady current, not part of the wave). For the other part the sign is reversed. Hence

$$
I = \frac{V_+ - V_-}{Z_0},\qquad Z_0 = L'v = \sqrt{\frac{L'}{C'}}
$$

$Z_0$, in ohms, is the characteristic impedance. It is the ratio of voltage to current **in a single travelling wave**. It is not a resistance of the metal: a lossless line has none. A wave entering a line of $50\unit\Omega$ draws power like a $50\unit\Omega$ resistor, but the energy is carried along, not turned into heat.

**A coaxial cable.** Let the core have radius $a$, the shield inner radius $b$, and the insulator permittivity $\varepsilon_r\varepsilon_0$. A charge $\lambda$ per unit length gives $E = \lambda/2\pi\varepsilon_r\varepsilon_0r$ and the voltage $\frac{\lambda}{2\pi\varepsilon_r\varepsilon_0}\ln\frac ba$. The current gives $B = \mu_0I/2\pi r$ and the flux per unit length $\frac{\mu_0I}{2\pi}\ln\frac ba$ (at high frequency the current runs on the surfaces of the metal). So

$$
C' = \frac{2\pi\varepsilon_r\varepsilon_0}{\ln(b/a)},\qquad L' = \frac{\mu_0}{2\pi}\ln\frac ba,\qquad v = \frac{c}{\sqrt{\varepsilon_r}},\qquad Z_0 = \frac{60.0\unit\Omega}{\sqrt{\varepsilon_r}}\ln\frac ba
$$

where $60.0\unit\Omega = \mu_0c/2\pi$. The speed is that of light in the insulator, whatever the size of the conductors.

## Reflection at the end

Let the line end at a resistor $R_L$. There $V = R_LI$ must hold. For an arriving wave $V_+$ alone, $V = Z_0I$. If $R_L \ne Z_0$ a wave $V_-$ must appear:

$$
V_+ + V_- = R_L\,\frac{V_+ - V_-}{Z_0}
$$

Solve for the ratio, the **reflection coefficient**:

$$
\Gamma = \frac{V_-}{V_+} = \frac{R_L - Z_0}{R_L + Z_0}
$$

- **Matched**, $R_L = Z_0$: $\Gamma = 0$. All the power is absorbed, as if the line went on for ever.
- **Open**, $R_L \to \infty$: $\Gamma = +1$. The voltage at the end doubles and the current is zero.
- **Shorted**, $R_L = 0$: $\Gamma = -1$. The voltage is zero and the current doubles.

The wave carries the power $V_+^2/Z_0$, so the fraction $\Gamma^2$ comes back and $1 - \Gamma^2$ is delivered.

![Top: a short piece of the line as a circuit, with its inductance in series and its capacitance across. Bottom: amplitude of the voltage along a 50 ohm line against the distance from the load, in units of the incident amplitude, for a matched load (solid, constant), a 100 ohm load (dashed) and a short circuit (dotted). A mismatch makes a pattern that repeats every half wavelength](../../../figures/electromagnetism/electromagnetic-waves/line-element-and-standing-waves.svg)

## Sinusoidal signals

For one frequency use *phasors*, with the time factor $e^{i\omega t}$ that is usual for circuits. (Pages on waves use $e^{-i\omega t}$; this changes the sign of every $i$.) Then a load can have any complex impedance $Z_L$, and $\Gamma = (Z_L - Z_0)/(Z_L + Z_0)$. With $k = \omega/v = 2\pi/\lambda$, at a distance $d$ from the load

$$
\tilde V = \tilde V_+\left(e^{ikd} + \Gamma e^{-ikd}\right),\qquad \tilde I = \frac{\tilde V_+}{Z_0}\left(e^{ikd} - \Gamma e^{-ikd}\right)
$$

where $\tilde V_+$ is the incident phasor at the load. The size of $\tilde V$ oscillates along the line between $1 + |\Gamma|$ and $1 - |\Gamma|$ times $|\tilde V_+|$. The ratio of the two is the **standing wave ratio**.

The impedance seen at the input of a line of length $\ell$ is $\tilde V/\tilde I$ at $d = \ell$. Insert $\Gamma$, multiply above and below by $Z_L + Z_0$, and collect $\cos k\ell$ and $\sin k\ell$:

$$
Z_\text{in} = Z_0\,\frac{Z_L + iZ_0\tan k\ell}{Z_0 + iZ_L\tan k\ell}
$$

Three cases are worth remembering.

- $\ell = \lambda/2$: $Z_\text{in} = Z_L$. The line is invisible.
- $\ell = \lambda/4$: the tangent is infinite and $Z_\text{in} = Z_0^2/Z_L$. A short looks like an open circuit, and the other way round.
- Shorted end: $Z_\text{in} = iZ_0\tan k\ell$, purely reactive. A piece of line can replace a coil or a capacitor.

## Worked examples

**A $50\unit\Omega$ cable.** Take $a = 0.45\unit{mm}$, $b = 1.57\unit{mm}$ and polyethylene with $\varepsilon_r = 2.25$. Then $C' = 100\unit{pF/m}$, $L' = 250\unit{nH/m}$, $Z_0 = 49.9\unit\Omega$, nominally $50\unit\Omega$, and $v = 2.00\times10^8\unit{m/s}$. A signal needs $5.0\unit{ns}$ per metre.

**A step into a mismatch.** A $10\unit V$ source with internal resistance $50\unit\Omega$ is switched onto $10\unit m$ of this cable, ending in $100\unit\Omega$. At first the source sees $50\unit\Omega$, whatever the load, so a step of $5.0\unit V$ and $0.10\unit A$ sets out. It arrives after $50\unit{ns}$. There $\Gamma = 50/150 = 1/3$, and $1.67\unit V$ is reflected. The load is now at $6.67\unit V$, and so is the input after $100\unit{ns}$. The returning wave meets $50\unit\Omega$ at the source and is absorbed. The final value agrees with the ordinary voltage divider, $10\unit V\times100/150 = 6.67\unit V$: circuit theory is what remains when the echoes have died out.

**Finding a fault.** A pulse sent into a damaged cable of this type returns inverted after $330\unit{ns}$. The inversion points to a low resistance, and the distance is $\tfrac12\times2.00\times10^8\unit{m/s}\times330\unit{ns} = 33\unit m$.

**Quarter-wave matching.** To connect a $75\unit\Omega$ line to a $300\unit\Omega$ antenna without reflection, insert a quarter wavelength of line with $Z_0 = \sqrt{75\times300}\unit\Omega = 150\unit\Omega$. At $100\unit{MHz}$ and $v = 2.00\times10^8\unit{m/s}$ this is $0.50\unit m$. It works only near that frequency.

## Losses

Real lines have a series resistance $R'$ ($\mathrm{\Omega/m}$) and a leakage conductance $G'$ ($\mathrm{S/m}$) per unit length. In phasor form $i\omega L'$ becomes $R' + i\omega L'$, and $i\omega C'$ becomes $G' + i\omega C'$. The waves vary as $e^{\mp\gamma z}$ with

$$
\gamma = \sqrt{(R' + i\omega L')(G' + i\omega C')},\qquad Z_0 = \sqrt{\frac{R' + i\omega L'}{G' + i\omega C'}}
$$

If the losses are small, expanding the root to first order gives the attenuation $\alpha = R'/2Z_0 + G'Z_0/2$, in $\mathrm{m^{-1}}$. For the cable above at $100\unit{MHz}$, with copper conductors and the current confined to the skin, $R' = 1.2\unit{\Omega/m}$. The amplitude falls by $1/e$ in $85\unit m$.

In general different frequencies travel at different speeds and fade differently, so pulses spread. Lord Kelvin had described this spreading for submarine telegraph cables in 1855, with a model without inductance. Oliver Heaviside added the inductance, and in 1885 published the equations in their modern form. They contain a remarkable case: if $R'/L' = G'/C'$, then $\gamma = \sqrt{L'C'}\,(R'/L' + i\omega)$. The attenuation and the speed are then the same at all frequencies, and pulses become weaker but keep their shape.

## Checks

- **Dimensions.** $\mathrm{H/F} = \mathrm{(V\,s/A)/(A\,s/V)} = \Omega^2$, so $\sqrt{L'/C'}$ is in ohms; $L'C'$ is in $\mathrm{s^2/m^2}$.
- **Short line.** For $k\ell \to 0$, $Z_\text{in} \to Z_L$: ordinary wires. How short is short enough depends on the load. The two terms with $\tan k\ell$ are negligible if $k\ell$ is much smaller than both $|Z_L|/Z_0$ and $Z_0/|Z_L|$.
- **Matched line.** $Z_L = Z_0$ gives $Z_\text{in} = Z_0$ for any length.
- **Energy.** With $V = Z_0I$, $\tfrac12L'I^2 = \tfrac12C'V^2$: the two energies are equal, as in a plane wave.

## Common mistakes and limits

- **Measuring $Z_0$ with an ohmmeter.** On a steady current it shows the metal and whatever is at the far end. $Z_0$ appears only for changing signals, before echoes return.
- **Taking $V/I = Z_0$ everywhere.** This holds for one wave. With a reflected wave the ratio changes from place to place.
- **Confusing the speed of the signal with that of the electrons,** which drift extremely slowly.
- **Ignoring the line because the circuit is "small".** What counts is length against wavelength, or delay against the rise time of the signal.
- **Pushing the frequency too high.** When the wavelength becomes comparable to the spacing of the conductors, other field patterns can travel too, and a single $V(z)$ no longer describes the line.

## Connections

The page applies [Kirchhoff's laws](../circuits/kirchhoffs-laws.md) piece by piece and finds the [plane waves](plane-waves.md) again, guided by metal. The reflection formula has the same form as that for [waves on joined strings](../../mechanics/mechanical-waves/reflection-and-transmission-of-waves.md) and as the *Fresnel equations* at normal incidence. A hollow pipe has only one conductor and no such $V$ and $I$; its waves are those of *waveguides*. A line open at the end and bent outwards is a first picture of *antennas*.
