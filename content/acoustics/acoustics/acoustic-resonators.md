---
id: acoustics/acoustics/acoustic-resonators
title: "Acoustic resonators"
summary: "Cavities and pipes that support standing waves at characteristic frequencies, such as Helmholtz resonators."
prerequisites: [acoustics/acoustics/acoustic-impedance]
tags: [acoustics, resonance, standing-waves, helmholtz-resonator, pipes]
aliases: [risonatori acustici, risonatore di Helmholtz, tubi sonori]
references:
  - title: "Helmholtz resonance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Helmholtz_resonance"
    license: "CC-BY-SA-4.0"
    note: "Roles of neck area, effective neck length and cavity volume; Helmholtz's 1863 book; Koenig's sound analyser made of resonators."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Blow across the mouth of an empty bottle and it answers with one deep note. Blow across a drinking straw and you hear a much higher one. In both cases the breath supplies a disordered push containing many frequencies, and the enclosed air picks out the few at which it moves easily. An **acoustic resonator** is a body of air (or another fluid), partly shut in by walls, that has such preferred frequencies.

There are two pictures to keep in mind. In a *pipe* whose length is comparable to the wavelength, sound runs to the far end, is reflected, and comes back; at certain frequencies the reflections add up into a [standing wave](../../mechanics/mechanical-waves/standing-waves.md). In a *bottle*, much smaller than the wavelength, there is no room for a wave. The air in the neck moves as a plug, and the air in the belly acts as a spring. The [acoustic impedance](acoustic-impedance.md) describes both in one language.

## What resonance means for an impedance

At an opening of area $S$, let $p$ be the acoustic pressure in pascals and $U$ the volume velocity into the resonator in $\mathrm{m^3/s}$, both complex amplitudes with time dependence $e^{-i\omega t}$. The input impedance is $Z=p/U$, in $\mathrm{Pa\,s/m^3}$.

A mouth open to the atmosphere is held at almost zero acoustic pressure, because the outside air offers little resistance to being pushed. A free oscillation of the air inside therefore needs a large flow with almost no pressure at the mouth:

$$
Z(\omega)=0 .
$$

The frequencies that satisfy this condition are the **resonance frequencies** of a resonator driven at an open mouth. If the mouth is instead closed by a rigid piston or a vibrating reed, the flow there is small, and the resonances are the frequencies at which $Z\to\infty$. The same pipe has different resonances in the two cases, so the condition at the driven end must always be stated.

## Pipes: impedance and resonance frequencies

Take a straight pipe of length $L$ and section $S$, narrow compared with the wavelength, so that the wave inside is plane. The mouth is at $x=0$ and the far end at $x=L$. Newton's law for the fluid, $\rho_0\,\partial v/\partial t=-\partial p/\partial x$, becomes for complex amplitudes

$$
v=\frac{1}{i\omega\rho_0}\,\frac{\dd p}{\dd x},
$$

where $\rho_0$ is the density of the fluid, $c$ the speed of sound and $k=\omega/c$ the wavenumber.

**Far end closed.** At a rigid wall $v=0$, so $\dd p/\dd x=0$ there. The solution of the wave equation with this property is $p=P\cos k(L-x)$. Then $\dd p/\dd x=kP\sin k(L-x)$, and since $k/(\omega\rho_0)=1/(\rho_0c)$,

$$
v=-\frac{iP}{\rho_0c}\sin k(L-x),
\qquad
Z_\text{closed}=\frac{p(0)}{S\,v(0)}=\frac{i\rho_0c}{S}\cot kL .
$$

**Far end open.** Now $p=0$ at $x=L$, so $p=P\sin k(L-x)$ and $\dd p/\dd x=-kP\cos k(L-x)$. This gives

$$
v=\frac{iP}{\rho_0c}\cos k(L-x),
\qquad
Z_\text{open}=-\frac{i\rho_0c}{S}\tan kL .
$$

Setting $Z=0$ at the open mouth gives the resonances. For the pipe open at both ends, $\tan kL=0$, so $kL=n\pi$. For the pipe closed at the far end, $\cot kL=0$, so $kL=(2n-1)\pi/2$. With $k=2\pi f/c$,

$$
f_n^\text{open}=\frac{nc}{2L},\qquad
f_n^\text{closed}=\frac{(2n-1)c}{4L},\qquad n=1,2,3,\dots
$$

The open pipe has all the multiples of its lowest frequency. The closed pipe sounds an octave lower for the same length and has only the odd multiples. The figure shows why: a closed end is a place of maximum pressure and an open end a place of zero pressure, so the closed pipe holds an odd number of quarter wavelengths.

![(a) A Helmholtz resonator: the plug of air in the neck, of area $S$, moves together with a little air beyond each end (effective length $L'$), like a mass on the spring formed by the air in the cavity of volume $V$. (b) Pressure amplitude along a pipe of length $L$ for the first three resonances, with the pipe open at both ends (left) and closed at the right-hand end (right). The solid and dashed curves are half a period apart.](../../../figures/acoustics/acoustics/helmholtz-and-pipe-resonances.svg)

## The Helmholtz resonator as mass and spring

Now let the resonator be much smaller than the wavelength, and expand the two impedances for $kL\ll1$.

A short open tube, a **neck** of length $L$, has $\tan kL\approx kL$, so

$$
Z\approx-\frac{i\rho_0ckL}{S}=-i\omega M,\qquad M=\frac{\rho_0L}{S}.
$$

This is the impedance of a mass. The plug of mass $\rho_0SL$ feels a force $Sp$ and has velocity $U/S$, so $Sp=\rho_0L\,\dd U/\dd t$, which is the same statement. The constant $M$ is called the *acoustic inertance*.

A short closed tube, a **cavity** of volume $V=SL$, has $\cot kL\approx1/(kL)$, so

$$
Z\approx\frac{i\rho_0c}{SkL}=\frac{i}{\omega C},\qquad C=\frac{V}{\rho_0c^2}.
$$

This is a spring. Pushing a volume $\Delta V$ of air into the cavity raises its density by the fraction $\Delta V/V$, and its pressure by $\rho_0c^2\,\Delta V/V$. The constant $C$ is the *acoustic compliance*. Only the volume matters, not the shape, because the pressure is uniform throughout a cavity much smaller than the wavelength.

In a bottle the same air flows through the neck and into the cavity, so the two impedances add. Resonance requires

$$
-i\omega M+\frac{i}{\omega C}=0
\quad\Longrightarrow\quad
\omega_0^2=\frac{1}{MC}=\frac{S}{\rho_0L}\cdot\frac{\rho_0c^2}{V},
$$

and hence the **Helmholtz frequency**

$$
f_0=\frac{c}{2\pi}\sqrt{\frac{S}{VL'}} .
$$

The length has been written $L'$ for a reason. The moving plug does not stop at the ends of the neck: some air just outside is carried along and adds inertia. For a circular opening of radius $a$ this adds about $0.61\,a$ at an end that stands free in space, and about $0.85\,a$ at an end set in a wide wall. The **effective length** $L'$ is the geometric length plus one such *end correction* for each open end. The same correction applies to the open ends of pipes.

## Damping by radiation and sharpness

An ideal resonator would ring for ever. A real one loses energy to friction at the walls and to the sound it sends out. The second loss can be calculated.

Close to a small source in open space, the [acoustic wave equation](acoustic-wave-equation.md) page gives $|v|=|p|/(\rho_0c\,kr)$ for $kr\ll1$. With $|p|=A/r$, the volume velocity through a small sphere is $|U|=4\pi r^2|v|=4\pi A/(\rho_0ck)$. Far away the power is

$$
W=4\pi r^2\,\frac{p_\text{rms}^2}{\rho_0c}=\frac{4\pi A_\text{rms}^2}{\rho_0c}=\frac{\rho_0ck^2}{4\pi}\,U_\text{rms}^2 .
$$

A mouth in free space therefore has a radiation resistance $R_\text{rad}=\rho_0ck^2/(4\pi)$. The [quality factor](../../mechanics/oscillations/quality-factor.md) of a mass $M$ with resistance $R_\text{rad}$ is $\omega_0M/R_\text{rad}$. Inserting $M=\rho_0L'/S$ and $k_0^2=S/(VL')$,

$$
Q_\text{rad}=\frac{4\pi L'}{Sk_0}=4\pi\sqrt{V\left(\frac{L'}{S}\right)^3} .
$$

A long thin neck radiates poorly and gives a sharp resonance. This is an upper limit for $Q$, since friction in the neck is not included.

## Worked examples

Take air at $20^\circ\mathrm{C}$, with $c=343.2\unit{m/s}$ and $\rho_0=1.204\unit{kg/m^3}$.

**A bottle.** The cavity has $V=0.75\unit{L}=7.5\times10^{-4}\unit{m^3}$. The neck is $80\unit{mm}$ long with radius $a=9.0\unit{mm}$, so $S=2.54\times10^{-4}\unit{m^2}$. The outer end stands free and the inner end opens into the wide cavity, so

$$
L'\approx80+(0.61+0.85)\times9.0=93\unit{mm}.
$$

Then

$$
f_0=\frac{343.2}{2\pi}\sqrt{\frac{2.54\times10^{-4}}{7.5\times10^{-4}\times0.0931}}\approx104\unit{Hz}.
$$

The wavelength is $3.3\unit{m}$, far longer than the bottle, as the model requires. Without the end corrections the result would be $112\unit{Hz}$. The plug has a mass of only $\rho_0SL'\approx29\unit{mg}$. If water fills half the cavity, $V$ halves and the note rises by a factor $\sqrt2$, to $147\unit{Hz}$. The formula gives $Q_\text{rad}\approx2400$. A real bottle rings for a far shorter time, which shows that friction, not radiation, limits it.

**A pipe.** A pipe of length $0.600\unit{m}$ and radius $10\unit{mm}$, open at both free ends, has $L'=0.600+2\times0.0061=0.612\unit{m}$. Its first resonances are $280$, $561$ and $841\unit{Hz}$. Close one end, and $L'=0.606\unit{m}$ gives $142$, $425$ and $708\unit{Hz}$, in the ratio $1:3:5$.

## Checks

- **Dimensions.** $S/(VL')$ has units $\mathrm{m^2/m^4}=\mathrm{m^{-2}}$. Its root times $c$ is a frequency. In $Q_\text{rad}$, $V(L'/S)^3$ has units $\mathrm{m^3\,m^{-3}}$, a pure number.
- **Beyond the small-size limit.** Joining a neck of section $S$ to a cylindrical cavity of section $S_c$ and depth $H$ without approximations gives $\tan kL'\,\tan kH=S/S_c$. For the bottle above, with a cavity of radius $37\unit{mm}$, this yields $102\unit{Hz}$ instead of $104\unit{Hz}$. For small arguments it reduces to $k^2L'H=S/S_c$, the Helmholtz formula.
- **Large cavity.** As $V\to\infty$ the spring becomes infinitely soft and $f_0\to0$.

## Common mistakes

- **Treating a bottle as a closed pipe.** A quarter-wave formula applied to a bottle gives a much higher frequency than the one heard. A bottle has no nodes inside at its lowest resonance.
- **Confusing pressure and displacement.** An open end has zero acoustic pressure and maximum motion; a closed end is the reverse. A diagram of a pipe mode is ambiguous until it says which quantity is drawn.
- **Thinking that a resonator amplifies energy.** It stores energy from a source over many cycles and exchanges it efficiently at one frequency. It creates none.
- **Leaving out the end correction.** It is small for a long thin pipe, but for a hole in a thin wall it is the whole effective length.
- **Using plane waves in a wide pipe.** When the diameter is no longer small compared with the wavelength, the pressure varies across the pipe as well, and further families of resonances appear.

## Connections

The page turns the closed-end and open-end limits of [acoustic impedance](acoustic-impedance.md) into resonance conditions, and the bottle is an ordinary [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md). Hermann von Helmholtz described these resonators in his 1863 book on the sensations of tone. Because each answers strongly to one low frequency, a set of them could split a sound into its components, and Rudolph Koenig built an analyser on that principle. *Musical acoustics* uses the pipe series to explain why a flute and a clarinet of similar length sound so different. *Architectural acoustics* uses Helmholtz resonators as absorbers for low frequencies, and treats a room as a resonator with a very large number of modes.
