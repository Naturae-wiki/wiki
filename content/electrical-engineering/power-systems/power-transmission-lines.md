---
id: electrical-engineering/power-systems/power-transmission-lines
title: "Overhead lines and cables"
summary: "Why power is sent at high voltage, line resistance, inductance and capacitance, voltage drop, and when direct current is the better choice."
prerequisites: [electrical-engineering/circuit-analysis/three-phase-circuits, electromagnetism/electromagnetic-waves/transmission-lines]
tags: [power-systems, transmission-lines, cables, voltage-drop, hvdc]
aliases: [linee elettriche di trasmissione, linee aeree e in cavo, trasmissione dell'energia elettrica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Performance and modelling of AC transmission"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Performance_and_modelling_of_AC_transmission
    license: CC-BY-SA-4.0
    note: "Compared: inductance formula with r' and mean distance, characteristic impedance, nominal pi circuit up to 250 km, 6000 km wavelength, Ferranti effect growing as length squared."
  - title: "Electric power transmission"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Electric_power_transmission
    license: CC-BY-SA-4.0
    note: "Compared: loss falling as 1/V², bundles and corona, transposition, reactive power above and below the natural load, cable capacitance, reasons for direct current."
---

A power line has to carry energy over a long distance without wasting much of it. Power is voltage times current, so the same power can travel as a large current at low voltage or as a small current at high voltage. The conductors are heated by the current, whatever the voltage is. Sending power at **high voltage** therefore reduces the loss, and transformers make the change of voltage easy.

Resistance is only part of the story. The current surrounds the conductors with a magnetic field, and the voltage fills the space between them with an electric field. The line behaves as if it contained inductors and capacitors, and on long alternating-current lines these, more than the resistance, decide how much power can be delivered.

## Why the voltage is high

Consider a balanced [three-phase](../circuit-analysis/three-phase-circuits.md) line that delivers active power $P$ (in $\mathrm{W}$) at line voltage $V$ (in $\mathrm{V}$, rms, between two conductors) and power factor $\cos\varphi$. The current in each conductor is $I = P/(\sqrt3\,V\cos\varphi)$, in $\mathrm{A}$. With a resistance $R$ (in $\Omega$) per conductor, the [Joule heating](../../electromagnetism/electric-current/joule-heating.md) of the three conductors is

$$
P_\text{loss} = 3RI^2 = \frac{R\,P^2}{V^2\cos^2\varphi} .
$$

For a given power and conductor, the loss falls as $1/V^2$. Take $P = 500\unit{MW}$ at unity power factor and $R = 6\unit{\Omega}$. At $400\unit{kV}$ the current is $722\unit{A}$ and the loss is $9.4\unit{MW}$, about 1.9% of the power. At $132\unit{kV}$ the current would be $2187\unit{A}$ and the loss $86\unit{MW}$, about 17%. The price of a high voltage is thicker insulation, taller towers and more expensive transformers and switchgear, so short lines with little power use lower voltages.

## Inductance and capacitance per metre

Let three long parallel conductors of radius $r$ stand at equal distances $D \gg r$ from each other, with currents that satisfy $i_a + i_b + i_c = 0$. By [Ampère's law](../../electromagnetism/magnetostatics/amperes-law.md), a current $i$ produces a field $\mu_0 i/2\pi x$ at distance $x$. Integrate it from each conductor out to a large distance $x_0$, the same for all three. The flux linked with conductor $a$, per metre, is

$$
\lambda_a = \frac{\mu_0}{2\pi}\left[i_a\ln\frac{x_0}{r'} + (i_b + i_c)\ln\frac{x_0}{D}\right]
= \frac{\mu_0}{2\pi}\,i_a\ln\frac{D}{r'} ,
$$

where the second step uses $i_b + i_c = -i_a$, which also removes $x_0$. The effective radius $r' = r\,e^{-1/4} = 0.779\,r$ includes the flux inside a round conductor with uniform current. The electric potential of a line charge is logarithmic too, and the same steps for charges that add up to zero give the capacitance to neutral. Per metre of line,

$$
L' = \frac{\mu_0}{2\pi}\ln\frac{D}{r'}\ \left(\mathrm{H/m}\right), \qquad
C' = \frac{2\pi\varepsilon_0}{\ln(D/r)}\ \left(\mathrm{F/m}\right) .
$$

If the distances differ and the conductors exchange positions along the route (transposition), $D$ is replaced by the geometric mean of the three distances. If each phase is a **bundle** of two conductors at distance $d$, then $r'$ and $r$ are replaced by $\sqrt{r'd}$ and $\sqrt{rd}$. A bundle therefore has less inductance. It also has a weaker field at its surface, which reduces corona, the ionisation of the surrounding air.

For $r = 15\unit{mm}$, $d = 0.40\unit{m}$ and conductors in a row $10\unit{m}$ apart, the mean distance is $D = 12.6\unit{m}$. The formulas give $L' = 1.04\unit{mH/km}$ and $C' = 10.9\unit{nF/km}$. At $50\unit{Hz}$ the reactance is $0.328\unit{\Omega/km}$. With a resistance of $0.03\unit{\Omega/km}$ it is about 11 times larger than the resistance.

In a **cable** the conductor is separated from an earthed screen by a few centimetres or less of solid insulation. The smaller distance and the higher permittivity both raise $C'$. A typical order of magnitude is $0.2\unit{\mu F/km}$, about 18 times the value just found.

## The line as a circuit

For a line much shorter than the wavelength, about $6000\unit{km}$ at $50\unit{Hz}$, the full [transmission line](../../electromagnetism/electromagnetic-waves/transmission-lines.md) equations can be replaced by one lumped circuit per phase. The **nominal $\pi$ circuit** has the total series impedance $R + \mathrm{j}X$, with $X = \omega L'\ell$ for length $\ell$. Half of the total susceptance $B = \omega C'\ell$ (in $\mathrm{S}$) stands at each end. Here $\mathrm{j}$ is the imaginary unit and $\omega = 2\pi f$. This circuit is commonly used up to roughly $250\unit{km}$.

![Top: nominal pi circuit of one phase. Bottom left: receiving-end voltage of the 200 km line of the example against load, up to the maximum power; at no load it is 2.3 percent above the sending end. Bottom right: largest active power of a cable with 0.2 microfarads per kilometre, as a fraction of its thermal rating, when the charging current comes from one end.](../../../figures/electrical-engineering/power-systems/line-pi-circuit-and-limits.svg)

Let $V_p$ be the phase voltage at the receiving end, taken as the phase reference. Let the current in the series branch be $I_a - \mathrm{j}I_r$, where $I_r > 0$ for a lagging current. The sending-end voltage is

$$
V_{s,p} = V_p + (R + \mathrm{j}X)(I_a - \mathrm{j}I_r)
= V_p + (RI_a + XI_r) + \mathrm{j}\,(XI_a - RI_r) .
$$

The imaginary part mostly rotates the phasor. If it is small compared with $V_p$, the difference in magnitude is close to the real part. Substitute $I_a = P/3V_p$, $I_r = Q/3V_p$ and $V = \sqrt3\,V_p$. In line voltages this gives

$$
\Delta V = V_s - V \approx \frac{RP + XQ}{V} ,
$$

where $P$ and $Q$ are the three-phase powers leaving the series branch at the receiving end. The dimensions are $\Omega\cdot\mathrm{W/V} = \mathrm{V}$. Since $X \gg R$ on such lines, the drop depends mainly on the **reactive** power. This is a reason for [power factor correction](../circuit-analysis/power-factor-correction.md) near the load.

**Worked example.** The line above is $200\unit{km}$ long, so $R = 6\unit{\Omega}$, $X = 65.5\unit{\Omega}$ and $B/2 = 343\unit{\mu S}$. It delivers $500\unit{MW}$ at $400\unit{kV}$ and power factor $0.95$ lagging.

1. The load takes $Q = 500\tan(\arccos 0.95) = 164\unit{Mvar}$. The capacitance at the receiving end supplies $BV^2/2 = 55\unit{Mvar}$, so $109\unit{Mvar}$ come through the series branch.
2. The approximate drop is $(6\times500 + 65.5\times109)/400 = 25\unit{kV}$.
3. The exact phasor calculation gives a series current of $739\unit{A}$, $V_s = 433\unit{kV}$ and a drop of $33\unit{kV}$. The estimate is low because the imaginary part, $80\unit{kV}$ between lines, is not negligible here.
4. The loss is $3RI^2 = 9.8\unit{MW}$, so the efficiency is 98.1%.

**No load.** With no load the formula has $P = 0$ and $Q = -BV^2/2$, so the drop is negative: the far end rises above the sending end. This is the **Ferranti effect**. On this line it is 2.3%, and it grows roughly as $\ell^2$.

## The natural load and the limit of cables

The magnetic field absorbs reactive power $3\omega L'I^2$ per metre, and the electric field supplies $\omega C'V^2$. On a lossless line with unity power factor they balance when $V/(\sqrt3\,I) = \sqrt{L'/C'} = Z_c$, the characteristic impedance. The power is then the **natural load**, or surge impedance loading,

$$
P_0 = \frac{V^2}{Z_c} .
$$

Here $Z_c = 309\unit{\Omega}$ and $P_0 = 518\unit{MW}$. Below $P_0$ the line is a net source of reactive power, and above it a net consumer.

Cables have a large $C'$, so their charging current is a serious burden. At $400\unit{kV}$ and $0.2\unit{\mu F/km}$ it is $\omega C'V/\sqrt3 = 14.5\unit{A}$ for each kilometre. If one end supplies it all, a cable rated at $1500\unit{A}$ is filled by its own charging current after $\ell_c = 1500/14.5 = 103\unit{km}$. For a shorter cable feeding a load at unity power factor, the two currents add at right angles at the feeding end. The load can then use only the fraction $\sqrt{1 - (\ell/\ell_c)^2}$ of the rating, with voltage drop neglected. Shunt reactors, and feeding the charging current from both ends, extend the usable length.

## When direct current is better

With a constant voltage the capacitance is charged once, and there is no steady charging current. The inductance causes no steady drop, and there is no skin effect. A conductor insulated for a given peak voltage can also work at that peak all the time: at equal current and equal conductor loss it carries $\sqrt2$ times the power of an alternating-current conductor at unity power factor.

The disadvantage is the converter station needed at each end, which is expensive and has its own losses. Direct current is therefore chosen when the savings along the route exceed the cost of the stations: for very long overhead lines, and for submarine cables from some tens of kilometres upwards. It is also the way to connect two grids of different frequency, or grids that are not synchronised.

## Common mistakes and limits

- **Using $V^2/R$ for the line loss.** The line voltage $V$ is not the voltage along the conductor. Use $3RI^2$.
- **Mixing phase and line values.** The circuit is per phase. The formula for $\Delta V$ above uses line voltages and three-phase powers.
- **Assuming that voltage always falls along a line.** At light load it can rise.
- **Taking the thermal rating as the limit of every line.** The figure shows that voltage drop, and a maximum deliverable power, can limit a long line first.
- **Using one resistance for all conditions.** It rises with temperature, and the skin effect raises it in thick conductors.

A real grid joins many such circuits, and their voltages are found together by [power flow analysis](power-flow-analysis.md). What happens when the insulation fails is the subject of [faults and protection](faults-and-protection.md).
