---
id: acoustics/acoustics/architectural-acoustics
title: "Architectural acoustics"
summary: "Sound behavior in rooms, with reverberation time, absorption and sound insulation."
prerequisites: [acoustics/acoustics/acoustic-impedance]
tags: [acoustics, reverberation, sound-absorption, sound-insulation, rooms]
aliases: [acustica architettonica, tempo di riverberazione, formula di Sabine]
references:
  - title: "Reverberation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Reverberation"
    license: "CC-BY-SA-4.0"
    note: "Definition of the 60 dB decay time, variables in the Sabine and Eyring equations, dates of Sabine and Eyring (1930), shorter times for speech than for music."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Clap your hands in an empty stone church and the sound lingers for seconds. Clap in a furnished bedroom and it is gone at once. The clap is the same; the difference is how often the sound meets a surface and what the surface does to it. In a classroom, sound meets a surface roughly every hundredth of a second, and each meeting removes some of its energy. Hard surfaces remove little, so the sound is reflected hundreds of times before it fades. Soft ones remove much.

Architectural acoustics asks two separate questions about this. How does sound behave *inside* a room: how long does it last and how loud does it become? And how much of it passes *through* a wall into the next room? The first is governed by absorption, the second by the mass of the wall, and materials that do well at one are often bad at the other.

## Absorption at a surface

When sound of intensity $I_i$ (in $\mathrm{W/m^2}$) falls on a surface, a fraction returns to the room. The **absorption coefficient** $\alpha$ is the fraction that does not:

$$
\alpha = 1-\frac{I_r}{I_i}.
$$

It is a pure number between $0$ and $1$ and depends on frequency. For a plane wave at normal incidence on a surface of specific impedance $z_w$, the [reflection coefficient](acoustic-impedance.md) of the pressure is $r=(z_w-z_0)/(z_w+z_0)$, with $z_0=\rho_0c$ the characteristic impedance of air, so $\alpha=1-|r|^2$. A heavy hard wall has $|z_w|\gg z_0$ and reflects almost everything. An open window reflects almost nothing and counts as $\alpha=1$.

A room has surfaces of areas $S_j$ with coefficients $\alpha_j$. Its **total absorption** is

$$
A=\sum_j\alpha_jS_j ,
$$

in square metres: the area of open window that would remove the same energy.

## The diffuse field and the reverberation time

After many reflections the sound in a room of irregular shape has been thoroughly mixed. The model of the **diffuse field** assumes that the acoustic energy density $w$ (in $\mathrm{J/m^3}$) is the same everywhere and that sound travels equally in all directions.

**Step 1: power falling on a wall.** Consider the energy travelling within a small solid angle $\dd\Omega$ at angle $\theta$ to the normal of the wall. Its share of the density is $w\,\dd\Omega/4\pi$, and it crosses unit area of wall at the rate $c\cos\theta\,w\,\dd\Omega/4\pi$, where $c$ is the speed of sound. With $\dd\Omega=2\pi\sin\theta\,\dd\theta$, summing over the hemisphere that points towards the wall gives

$$
I_w=\frac{cw}{4\pi}\int_0^{\pi/2}2\pi\cos\theta\sin\theta\,\dd\theta=\frac{cw}{4\pi}\cdot\pi=\frac{cw}{4}.
$$

**Step 2: energy balance.** The walls absorb the power $I_wA$. If a source supplies a power $W$ in watts, the energy $Vw$ in a room of volume $V$ changes as

$$
V\frac{\dd w}{\dd t}=W-\frac{cA}{4}\,w .
$$

**Step 3: steady level.** While the source runs, $w$ settles at $w_0=4W/(cA)$. Doubling the absorption halves the energy density, which lowers the level by $3\unit{dB}$.

**Step 4: decay.** When the source stops, $W=0$ and

$$
w(t)=w_0\,e^{-cAt/4V}.
$$

An exponential decay is a straight line in decibels. The **reverberation time** $T_{60}$ is the time in which the level falls by $60\unit{dB}$, a factor $10^6$ in energy. Setting $cAT_{60}/4V=\ln10^6=6\ln10$,

$$
T_{60}=\frac{24\ln10}{c}\,\frac{V}{A}\approx0.161\unit{s/m}\times\frac{V}{A},
$$

where the number holds for $c=343\unit{m/s}$. This is **Sabine's formula**, which Wallace Clement Sabine found by experiment at Harvard in the 1890s.

## High absorption: Eyring's correction

Sabine's formula has a flaw. If every surface absorbed everything, $\alpha=1$, the sound would vanish at the first reflection, yet the formula still gives a finite time. The derivation treated absorption as continuous, while it happens in steps.

From step 1, the power hitting all walls, of total area $S$, is $cwS/4$, and the energy in the room is $Vw$. Each portion of sound therefore strikes a wall $cS/4V$ times per second on average, so the mean distance between reflections is $4V/S$. If each reflection multiplies the energy by $1-\bar\alpha$, where $\bar\alpha=A/S$ is the mean coefficient, then after a time $t$

$$
w=w_0(1-\bar\alpha)^{cSt/4V}=w_0\exp\!\left[\frac{cS\ln(1-\bar\alpha)}{4V}\,t\right],
$$

and the same steps as before give

$$
T_{60}=\frac{24\ln10}{c}\,\frac{V}{-S\ln(1-\bar\alpha)} .
$$

Carl Eyring proposed this form in 1930. For small $\bar\alpha$, $-\ln(1-\bar\alpha)\approx\bar\alpha$ and Sabine's result returns. For $\bar\alpha\to1$ the time goes to zero, as it should.

## Sound insulation and the mass law

Now consider a wall as a barrier. Model it as a limp sheet of mass $m$ per unit area (in $\mathrm{kg/m^2}$), with air on both sides, and send in a plane wave at normal incidence. Incident, reflected and transmitted pressures have amplitudes $p_i$, $p_r$, $p_t$ and time dependence $e^{-i\omega t}$. The sheet moves with velocity $v$, and so does the air touching it on both sides:

$$
\frac{p_i-p_r}{z_0}=v=\frac{p_t}{z_0}.
$$

The difference of pressure accelerates the sheet: $p_i+p_r-p_t=-i\omega m\,v=-i\omega m\,p_t/z_0$. The first relation gives $p_r=p_i-p_t$. Inserting it in the second,

$$
2p_i=p_t\left(2-\frac{i\omega m}{z_0}\right)
\quad\Longrightarrow\quad
\tau=\left|\frac{p_t}{p_i}\right|^2=\frac{1}{1+\left(\dfrac{\omega m}{2z_0}\right)^2}.
$$

The **transmission loss** is $\mathrm{TL}=10\log_{10}(1/\tau)$ in decibels. When $\omega m\gg2z_0$, with $f=\omega/2\pi$ the frequency,

$$
\mathrm{TL}\approx20\log_{10}\frac{\pi fm}{z_0}.
$$

This is the **mass law**: each doubling of the mass, or of the frequency, adds $6\unit{dB}$. Low notes are the ones that come through the wall.

![(a) Sound level in the classroom of the example after the source stops, relative to the steady level with the bare ceiling. The absorbing ceiling (dashed) lowers the starting level by 9 dB and makes the decay much steeper. Dots mark a drop of 60 dB from each start. (b) Transmission loss from the mass law at normal incidence, against frequency on a logarithmic scale, for a light board and a heavy wall.](../../../figures/acoustics/acoustics/reverberation-and-mass-law.svg)

## Worked example: treating a classroom

A classroom measures $10\times7\times3\unit{m}$. Its volume is $V=210\unit{m^3}$, the floor and ceiling have $70\unit{m^2}$ each and the walls $102\unit{m^2}$, in all $S=242\unit{m^2}$. The mean path between reflections is $4V/S=3.5\unit{m}$, about $99$ reflections per second.

**Hard surfaces.** With an illustrative $\alpha=0.03$ everywhere, $A=0.03\times242=7.26\unit{m^2}$ and $T_{60}=0.161\times210/7.26=4.7\unit{s}$. Each syllable is buried under the previous ones.

**Absorbing ceiling.** Give the ceiling $\alpha=0.70$. Now $A=0.03\times172+0.70\times70=54.2\unit{m^2}$, and Sabine's formula gives $T_{60}=0.62\unit{s}$. The mean coefficient is $\bar\alpha=0.224$, and Eyring's formula gives $0.55\unit{s}$. The gap between the two indicates how far to trust either. With one absorbing surface out of six the field is not really diffuse, and sound travelling horizontally may last longer than both predict.

**Loudness.** The steady level drops by $10\log_{10}(54.2/7.26)=8.7\unit{dB}$.

**Through the wall.** At $500\unit{Hz}$, with $z_0=413\unit{Pa\,s/m}$, a board of $12\unit{kg/m^2}$ has $\omega m/2z_0=45.6$, so $\mathrm{TL}=33\unit{dB}$. A wall of $240\unit{kg/m^2}$ gives $59\unit{dB}$. At $125\unit{Hz}$ both lose $12\unit{dB}$ of that.

**A gap.** Take a partition with $\mathrm{TL}=40\unit{dB}$, so $\tau=10^{-4}$, and leave an opening over $1\,\%$ of its area. In the simplest estimate the opening transmits everything that falls on it, and the average is $\tau\approx0.99\times10^{-4}+0.01\approx0.0101$. The insulation falls to $20\unit{dB}$: the gap decides, not the wall.

## Checks

- **Dimensions.** $V/(cA)$ is $\mathrm{m^3/(m\,s^{-1}\,m^2)}=\mathrm{s}$. In the mass law, $\omega m$ is in $\mathrm{kg\,m^{-2}\,s^{-1}}$, the unit of $z_0$.
- **No absorption.** $A\to0$ gives $T_{60}\to\infty$: energy cannot leave.
- **No wall.** $m\to0$ gives $\tau=1$.
- **Mean path.** For the classroom, averaging the exact reflection rate over random directions numerically gives a mean path of $3.47\unit{m}$, equal to $4V/S$.

## Common mistakes and limits

- **Using absorbers to insulate.** A foam panel makes the room itself quieter and less reverberant. It has little mass, so it hardly stops sound from crossing to the neighbours.
- **Placing a thin porous layer on a wall and expecting bass absorption.** Porous materials work by friction on moving air, and at a rigid wall the air does not move. The velocity is largest a quarter wavelength away: $0.69\unit{m}$ at $125\unit{Hz}$.
- **Using Sabine's formula at low frequency.** A room is a resonator, and at low frequency its modes are few and separate. The number of modes per hertz is about $4\pi Vf^2/c^3$, and each has a width of about $2.2/T_{60}$. Asking for three modes within one width gives a lower limit of roughly $2000\sqrt{T_{60}/V}$ in hertz, with $T_{60}$ in seconds and $V$ in cubic metres. For the treated classroom that is about $110\unit{Hz}$.
- **Believing that shorter is always better.** Speech needs a shorter reverberation time than music, and a very dead room is unpleasant for both.
- **Trusting the mass law everywhere.** Real walls have stiffness and are struck at all angles. At frequencies where bending waves in the wall match the sound along its surface, insulation drops well below the mass law. Air absorption, important in large halls at high frequency, is also missing from the decay formulas above.

## Connections

The page applies the boundary conditions of [acoustic impedance](acoustic-impedance.md) to walls, and the exponential decay is the same as that of a [damped oscillator](../../mechanics/oscillations/damped-oscillator.md), whose energy falls as $e^{-2\beta t}$, here with $2\beta=6\ln10/T_{60}$. *Acoustic resonators* supply the tuned absorbers used at low frequencies. The balance of energy density between a source and absorbing walls returns in the theory of radiation in a cavity, where $cw/4$ is again the power falling on unit area of wall.
