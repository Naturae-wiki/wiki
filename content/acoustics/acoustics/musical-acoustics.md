---
id: acoustics/acoustics/musical-acoustics
title: "Musical acoustics"
summary: "Physics of musical sound: pitch, harmonics, timbre and the behavior of strings, pipes and percussion."
prerequisites: [acoustics/acoustics/acoustic-resonators]
tags: [acoustics, music, harmonics, timbre, strings, pipes]
aliases: [acustica musicale, fisica della musica]
references:
  - title: "Inharmonicity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Inharmonicity"
    license: "CC-BY-SA-4.0"
    note: "Partials of stiff strings run sharp, quantities that set the coefficient, stretched piano octaves, mode locking in bowed and reed instruments, inharmonic percussion."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A flute, a clarinet and a violin can play the same note equally loudly, and no one mistakes one for another. A drum of the same size may have no clear note at all. All of them set the air vibrating; they differ in *which* frequencies are present and in what proportion. Musical acoustics explains these recipes from the mechanics of the instrument.

The picture to keep in mind has three parts. A source supplies energy: a bow, a finger, a jet of breath. A resonator, such as a string, a column of air or a membrane, decides which frequencies are strong. A radiating surface or opening passes the vibration to the air. The page on [acoustic resonators](acoustic-resonators.md) supplies the central fact, that a resonator has a discrete list of frequencies. This page asks how that list becomes a musical sound.

## Pitch, intervals and timbre

A sound that repeats itself after a time $T_0$ is periodic. By the [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) it is a sum of sinusoids at multiples of $f_1=1/T_0$:

$$
p(t)=\sum_{n=1}^{\infty}a_n\cos(2\pi nf_1t+\varphi_n),
$$

where $p$ is the acoustic pressure in pascals, and $a_n$ and $\varphi_n$ are the amplitude and phase of component $n$. The components are called **harmonics**, and $f_1$, in hertz, is the **fundamental**. A resonator whose frequencies are not exact multiples produces **partials** that are *inharmonic*, and its sound does not repeat exactly.

**Pitch** is the sensation of high or low, and for a harmonic sound it follows $f_1$. The ear judges *ratios* of frequency: going from $110$ to $220\unit{Hz}$ is heard as the same step, an octave, as going from $440$ to $880\unit{Hz}$. An interval between $f_a$ and $f_b$ is therefore measured on a logarithmic scale, in **cents**:

$$
I=1200\,\log_2\frac{f_b}{f_a}.
$$

An octave is $1200$ cents. In equal temperament it is divided into twelve equal semitones of $100$ cents, each a ratio $2^{1/12}\approx1.0595$.

**Timbre**, the colour of a sound, depends mainly on the relative amplitudes $a_n$ and on how the sound begins and dies away.

## Strings: a harmonic resonator

A flexible string of length $L$, tension $F$ in newtons and mass per unit length $\mu$ in $\mathrm{kg/m}$, fixed at both ends, has the [normal modes](../../mechanics/mechanical-waves/normal-modes-of-a-string.md)

$$
y_n(x)=\sin\frac{n\pi x}{L},\qquad f_n=\frac{n}{2L}\sqrt{\frac{F}{\mu}}=nf_1 .
$$

All the partials are harmonics, which is why strings give a clear pitch.

**Where you pluck decides the timbre.** Pull the string aside by $h$ at the point $x=qL$, with $0<q<1$, and let go from rest. The initial shape $y(x)$ is a triangle, and the amplitude of mode $n$ is the Fourier coefficient

$$
b_n=\frac{2}{L}\int_0^Ly(x)\sin\frac{n\pi x}{L}\,\dd x .
$$

Integrate by parts twice. The boundary terms vanish because $y$ and the sine are both zero at the ends, and what remains is

$$
b_n=-\frac{2}{L}\left(\frac{L}{n\pi}\right)^2\int_0^Ly''(x)\sin\frac{n\pi x}{L}\,\dd x .
$$

The shape is made of straight pieces, so $y''$ is zero except at the kink, where the slope jumps from $h/(qL)$ to $-h/((1-q)L)$. That is a change of $-h/(q(1-q)L)$. The integral picks out the value of the sine at the kink:

$$
b_n=\frac{2h}{\pi^2q(1-q)}\,\frac{\sin(n\pi q)}{n^2}.
$$

Every mode with a node at the plucking point is missing. Plucking in the middle, $q=\tfrac12$, removes all the even harmonics and gives a hollow sound. Plucking near the end makes $\sin(n\pi q)$ grow with $n$ at first, so high harmonics are relatively strong and the sound is bright. The string itself moves too little air to be heard well. It pulls on the bridge with a force $F\,\partial y/\partial x$, whose harmonics go as $n\,b_n\propto\sin(n\pi q)/n$, and the bridge drives the body of the instrument.

![(a) Harmonics of the force on the bridge for a string plucked in the middle and at one fifth of its length, relative to the first harmonic: a mode with a node at the plucking point is absent. (b) Positions of the first partials, as multiples of the lowest, for a string or a pipe open at both ends, a cylinder closed at one end, and an ideal circular membrane.](../../../figures/acoustics/acoustics/musical-partials.svg)

## Real strings are slightly stiff

A steel wire resists bending as well as stretching. Bending adds a restoring term, and the equation of motion becomes

$$
\mu\frac{\partial^2y}{\partial t^2}=F\frac{\partial^2y}{\partial x^2}-EJ\frac{\partial^4y}{\partial x^4},
$$

where $E$ is Young's modulus and $J=\pi d^4/64$ is the second moment of area of a round wire of diameter $d$. For ends that can pivot, $\sin(n\pi x/L)$ still satisfies the boundary conditions. Inserting it with frequency $f_n$ and $k=n\pi/L$ gives $4\pi^2f_n^2\mu=Fk^2+EJk^4$, or

$$
f_n=nf_0\sqrt{1+Bn^2},\qquad f_0=\frac{1}{2L}\sqrt{\frac{F}{\mu}},\qquad B=\frac{\pi^2EJ}{FL^2}=\frac{\pi^3Ed^4}{64FL^2}.
$$

The partials are sharp, and increasingly so at high $n$. Piano tuners allow for this by making octaves slightly wider than $2:1$, so that the upper note agrees with the second partial of the lower one.

## Pipes: flute, clarinet, saxophone

The player drives the air column at one end, and the way it is driven fixes the condition there.

- **Flute.** The mouth hole is open to the air, so the pressure there is nearly zero, as at the far end. The resonances are $f_n=nc/2L$, all the harmonics.
- **Clarinet.** The reed nearly closes the pipe, so it is a place of maximum pressure. The resonances are $f=(2n-1)c/4L$: a note an octave lower than a flute of the same length, with weak even harmonics in the low register. Made to sound at its next resonance, the flute jumps by a factor $2$, an octave, and the clarinet by a factor $3$, an octave and a fifth.
- **Saxophone.** It also has a reed, but its bore is a cone. In a cone the wave is spherical, $p=B\sin(kr)/r$, where $r$ is the distance from the apex and $B$ a constant; the sine keeps the pressure finite at $r=0$. The open end at $r=L$ requires $\sin kL=0$, so $f_n=nc/2L$. A complete cone closed at the tip has the same resonances as an open cylinder, and the saxophone jumps by an octave.

A blown or bowed instrument is not merely a resonator ringing down. The reed, jet or bow feeds energy in a repeating cycle, which in a steady note locks the partials into exact harmonics even when the resonances are slightly out of tune.

## Drums: an inharmonic resonator

For a circular membrane of radius $a$, with tension $F_\ell$ per unit length and mass $\sigma$ per unit area, the modes are Bessel functions. The edge must stay still, which requires $J_m(ka)=0$, so

$$
f_{mn}=\frac{j_{mn}}{2\pi a}\sqrt{\frac{F_\ell}{\sigma}},
$$

where $j_{mn}$ is the $n$-th zero of the Bessel function of order $m$, and $m$ counts the nodal diameters. The lowest values are $2.405$, $3.832$, $5.136$, $5.520$ and $6.380$, in the ratios

$$
1:1.593:2.136:2.295:2.653 .
$$

They are not multiples of a common frequency, so an ideal drum has only a vague pitch. Makers of some drums shift the partials towards a harmonic series, by adding mass at the centre as in the tabla, or with the help of the air as in the kettledrum, where the skin has to move the air around it and this lowers the lowest partials most.

## Worked examples

**A guitar string.** The top string sounds $f_1=329.6\unit{Hz}$ with $L=0.648\unit{m}$. It is steel, $\rho=7850\unit{kg/m^3}$, with diameter $0.254\unit{mm}$, so $\mu=\rho\pi d^2/4=3.98\times10^{-4}\unit{kg/m}$. The tension is $F=4\mu L^2f_1^2=72.6\unit{N}$. With $E=2.0\times10^{11}\unit{Pa}$, $B=1.3\times10^{-5}$: stiffness is negligible.

**A piano-like wire.** Take $d=1.0\unit{mm}$, $L=0.40\unit{m}$, tuned to $440\unit{Hz}$. Now $\mu=6.17\times10^{-3}\unit{kg/m}$, $F=764\unit{N}$ and $B=7.9\times10^{-4}$. The second partial lies above twice the first by $600\log_2\frac{1+4B}{1+B}=2.1$ cents. The eighth is $43$ cents sharp of $8f_0$, nearly half a semitone.

**A tempered fifth.** The pure fifth is the ratio $3/2$, or $702.0$ cents; the tempered one is $700$. For the notes A ($440\unit{Hz}$) and the E above it ($440\times2^{7/12}=659.26\unit{Hz}$), the third harmonic of A is $1320.0\unit{Hz}$ and the second harmonic of E is $1318.5\unit{Hz}$. They beat about $1.5$ times per second, and a tuner listens for that beat.

## Checks

- **Dimensions.** $\sqrt{F/\mu}$ has units $\sqrt{\mathrm{N\,m/kg}}=\mathrm{m/s}$, and dividing by a length gives hertz. In $B$, $Ed^4/(FL^2)$ is $\mathrm{(N/m^2)\,m^4/(N\,m^2)}$, a pure number.
- **Flexible limit.** As $d\to0$ at fixed $F$ and $L$, $B\to0$ and the harmonic series returns.
- **Symmetry.** The coefficients $|b_n|$ are unchanged when $q$ becomes $1-q$: plucking near either end excites the same modes.

## Common mistakes

- **Counting harmonics and overtones alike.** The second harmonic is the first overtone. For a clarinet the first overtone is the third harmonic.
- **Saying that the body of a violin or guitar amplifies.** It adds no energy. It has a large surface, which transfers the energy of the string to the air much faster.
- **Identifying pitch with the lowest frequency present.** The ear follows the rate at which the whole pattern repeats: a sound with harmonics at $400$, $600$ and $800\unit{Hz}$ repeats $200$ times a second, and is heard with the pitch of $200\unit{Hz}$.
- **Explaining timbre by the steady spectrum alone.** Attack and decay matter greatly, as a piano recording played backwards shows.
- **Forgetting temperature.** Pipe frequencies follow the speed of sound, which grows as the square root of the absolute temperature. A warming of $1\unit{K}$ near room temperature raises them by about $3$ cents.

## Connections

The page combines the pipe resonances of [acoustic resonators](acoustic-resonators.md) with the [normal modes of a string](../../mechanics/mechanical-waves/normal-modes-of-a-string.md) and Fourier analysis. The body of a guitar is itself close to a Helmholtz resonator, which strengthens its low notes. Once the sound has left the instrument, the room shapes it too, which is the subject of *architectural acoustics*.
