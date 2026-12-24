---
id: acoustics/acoustics/ultrasound
title: "Ultrasound"
summary: "Sound above human hearing, used for imaging, sensing and material processing."
prerequisites: [acoustics/acoustics/acoustic-impedance]
tags: [acoustics, ultrasound, attenuation, transducers, nondestructive-testing, cavitation]
aliases: [ultrasuoni, onde ultrasonore]
references:
  - title: "Ultrasound"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ultrasound"
    license: "CC-BY-SA-4.0"
    note: "20 kHz limit, bands for cleaning, welding and testing, bat experiments (1794), Langevin's quartz transducer, animal hearing, cavitation above 10 W/cm2."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Nothing special happens to sound at $20\unit{kHz}$. That is roughly where the hearing of a healthy young adult ends, and sound above it is called **ultrasound**. The waves obey the same [acoustic wave equation](acoustic-wave-equation.md) as a voice. A dog hears up to about $45\unit{kHz}$, and some bats beyond $100\unit{kHz}$.

What changes with frequency is the wavelength, and with it what sound can be used for. A voice has wavelengths from centimetres to metres, so it bends round furniture and fills a room. At $5\unit{MHz}$ the wavelength in water is $0.3\unit{mm}$. Such a wave can be formed into a narrow beam, and small objects throw back distinct echoes. An intense wave can also tear a liquid apart, because in part of each cycle its pressure puts the liquid under tension. Three questions decide every application: how narrow is the beam, how far does it reach, and how intense is it?

## Why short wavelengths make beams

An ultrasonic source is usually a **transducer**: a disc of piezoelectric material, which changes thickness when a voltage is applied and produces a voltage when squeezed. Paul Langevin used quartz in this way for underwater detection around the First World War. A disc vibrates most strongly when its thickness is half a wavelength of sound in the disc, since both faces are then free to move, as at the open ends of a pipe.

Model the face as a flat circular piston of radius $a$ in a rigid plane, moving with velocity amplitude $v_0$, in a fluid of density $\rho_0$ and sound speed $c$. Let $k=2\pi/\lambda$ be the wavenumber.

**Field of a small element.** An element of area $\dd S$ pushes out a volume velocity $\dd U=v_0\,\dd S$ into the half-space in front of it. Close to a small source, the spherical wave $p=Be^{ikr}/r$ has radial velocity $v_r=ip/(\rho_0ckr)$ for $kr\ll1$ (time dependence $e^{-i\omega t}$). The flow through a small hemisphere is $2\pi r^2v_r=2\pi iB/(\rho_0ck)$. Setting this equal to $\dd U$ gives $B=-i\rho_0ck\,\dd U/2\pi$.

**Sum on the axis.** At distance $z$ on the axis, an element at radius $\rho$ on the disc is at a distance $s=\sqrt{z^2+\rho^2}$. A ring has area $2\pi\rho\,\dd\rho=2\pi s\,\dd s$, so with $s_a=\sqrt{z^2+a^2}$,

$$
p(z)=-i\rho_0ck\,v_0\int_z^{s_a}\frac{e^{iks}}{s}\,s\,\dd s
=\rho_0c\,v_0\left(e^{ikz}-e^{iks_a}\right),
$$

$$
|p(z)|=2\rho_0c\,v_0\left|\sin\frac{k(s_a-z)}{2}\right|.
$$

Close to the disc the pressure swings between zero and twice the plane-wave value $\rho_0cv_0$, because contributions from different rings alternately reinforce and cancel. This region is the **near field**. The last maximum lies where the path difference $s_a-z$ is half a wavelength. Squaring $s_a=z+\lambda/2$ gives $z=(a^2-\lambda^2/4)/\lambda$, so for $a\gg\lambda$

$$
N\approx\frac{a^2}{\lambda}.
$$

Beyond the **near-field length** $N$ the oscillations stop. For $z\gg a$, $s_a-z\approx a^2/2z$. Once also $z\gg N$, the sine is nearly equal to its argument and $|p|\approx\rho_0cv_0\,\pi a^2/(\lambda z)$, a spherical decrease. In this **far field** the beam is a cone. The edge is the first zero of the diffraction pattern of a circular aperture, as in *Fraunhofer diffraction* of light:

$$
\sin\theta=0.61\,\frac{\lambda}{a}.
$$

A small ratio $\lambda/a$ gives a long near field and a narrow cone. An audible source of the same size, with $\lambda\gg a$, has no beam at all.

![(a) Pressure amplitude on the axis of a circular transducer, divided by the plane-wave value, against distance in units of the near-field length $a^2/\lambda$, for a radius of five wavelengths. The oscillations end at the last maximum. The dashed curve is the far-field law. (b) Computed echo signal from the steel plate of the example: the flaw appears between the front-face pulse and the back-wall echo, with amplitudes chosen for illustration.](../../../figures/acoustics/acoustics/ultrasound-beam-and-echoes.svg)

## Attenuation: the price of high frequency

Real fluids absorb sound. A simple model adds viscosity to the wave equation. In a plane wave the fluid is stretched and squeezed along $x$, and the viscous stress adds a term proportional to the rate of compression:

$$
\frac{\partial^2p}{\partial t^2}=c^2\,\frac{\partial^2p}{\partial x^2}+\nu'\,\frac{\partial}{\partial t}\frac{\partial^2p}{\partial x^2},\qquad \nu'=\frac{4\eta}{3\rho_0},
$$

with $\eta$ the shear viscosity in $\mathrm{Pa\,s}$. Insert $p=p_0e^{i(\kappa x-\omega t)}$ with a complex wavenumber $\kappa$:

$$
\omega^2=\kappa^2\left(c^2-i\omega\nu'\right)
\quad\Longrightarrow\quad
\kappa=\frac{\omega}{c}\left(1-\frac{i\omega\nu'}{c^2}\right)^{-1/2}\approx\frac{\omega}{c}+\frac{i\omega^2\nu'}{2c^3},
$$

where the last step uses $(1-x)^{-1/2}\approx1+x/2$ for $\omega\nu'\ll c^2$. The amplitude falls as $e^{-\alpha x}$ with

$$
\alpha=\frac{\omega^2\nu'}{2c^3}=\frac{2\eta\,\omega^2}{3\rho_0c^3}.
$$

This is **Stokes's result**, in $\mathrm{m^{-1}}$. In decibels the loss is $20\log_{10}(e)\,\alpha x=8.69\,\alpha x$. It is a lower bound: heat conduction and internal relaxation of the molecules add to it, so measured values are larger. The main message is the factor $\omega^2$. Going from $1\unit{kHz}$ to $5\unit{MHz}$ multiplies the loss by $2.5\times10^7$. In biological tissue the loss grows more nearly in proportion to $f$, as described on the page on [ultrasound imaging](../../medical-physics/medical-physics/ultrasound-imaging.md).

Fine detail needs a short wavelength, and long range needs a low frequency. Every instrument is a compromise between the two.

## Echoes: finding a flaw in steel

A pulse sent into a solid returns from every boundary where the [impedance changes](acoustic-impedance.md). An echo from depth $d$ arrives after a time $t=2d/c$. A crack filled with air reflects almost completely, because the impedance of air is about $10^5$ times smaller than that of steel. This is the basis of *non-destructive testing*, which commonly uses $2$ to $10\unit{MHz}$ in metals. Wood and concrete, which are coarse-grained, need $50$ to $500\unit{kHz}$.

**Example.** A transducer of radius $a=6.0\unit{mm}$ works at $5.0\unit{MHz}$ on a steel plate $40\unit{mm}$ thick, with $c=5912\unit{m/s}$.

- **Wavelength.** $\lambda=5912/(5.0\times10^6)=1.18\unit{mm}$. Flaws much smaller than this scatter very little.
- **Beam.** $N\approx a^2/\lambda=(6.0)^2/1.18=30\unit{mm}$, and $\sin\theta=0.61\times1.18/6.0=0.12$, so $\theta\approx6.9^\circ$.
- **Back wall.** The echo returns after $2\times0.040/5912=13.5\unit{\mu s}$.
- **Flaw.** An additional echo at $8.46\unit{\mu s}$ comes from the depth $d=5912\times8.46\times10^{-6}/2=25\unit{mm}$.
- **Resolution.** A pulse two wavelengths long separates two boundaries only if they are at least one wavelength apart, about $1.2\unit{mm}$, since the second echo travels the gap twice.

## Strong ultrasound: motion and cavitation

At low power ultrasound reports on a material; at high power it changes it. In a plane wave with pressure amplitude $P$, the intensity is $I=P^2/(2\rho_0c)$, the velocity amplitude is $P/(\rho_0c)$, and the displacement and acceleration amplitudes are $v/\omega$ and $\omega v$.

**Example.** Water ($\rho_0c=1.48\times10^6\unit{Pa\,s/m}$) carries $10\unit{W/cm^2}=10^5\unit{W/m^2}$ at $40\unit{kHz}$, a frequency used in cleaning baths.

- $P=\sqrt{2\times1.48\times10^6\times10^5}=5.4\times10^5\unit{Pa}$, more than five times atmospheric pressure.
- $v=0.37\unit{m/s}$, and the displacement is only $v/\omega=1.5\unit{\mu m}$.
- The acceleration is $\omega v=9.2\times10^4\unit{m/s^2}$, over nine thousand times that of gravity.

During more than two fifths of each cycle the total pressure is negative: the liquid is under tension. It can rupture at tiny gas pockets, forming bubbles that collapse violently when the pressure returns. This is **cavitation**. In a plane wave the total pressure first touches zero when $P=1.01\times10^5\unit{Pa}$, at only $0.35\unit{W/cm^2}$, though a clean liquid can withstand some tension. The collapsing bubbles scrub surfaces in cleaning baths, which run at $20$ to $40\unit{kHz}$. In plastic welding, at $15$ to $40\unit{kHz}$, vibration heats and melts the joint.

## Checks

- **Dimensions.** $\eta\omega^2/(\rho_0c^3)$ has units $\mathrm{(kg\,m^{-1}s^{-1})(s^{-2})/(kg\,m^{-3}\,m^3s^{-3})=m^{-1}}$. The near-field length $a^2/\lambda$ is a length.
- **Small source.** The far-field law can be written $|p|=\rho_0ck\,(\pi a^2v_0)/(2\pi z)$. It depends on the disc only through its volume velocity $\pi a^2v_0$, as it must for a source seen from far away.
- **Air.** Stokes's formula with $\eta=1.81\times10^{-5}\unit{Pa\,s}$ gives $0.14\unit{dB/m}$ at $40\unit{kHz}$ but over $2000\unit{dB/m}$ at $5\unit{MHz}$. Parking sensors in air use tens of kilohertz; sound of several megahertz fades in air within about a centimetre.

## Common mistakes

- **Confusing ultrasonic with supersonic.** Ultrasonic refers to frequency. Supersonic refers to a speed above that of sound. Ultrasound travels at the ordinary speed of sound.
- **Assuming that a beam is narrowest at the transducer and only spreads.** Within the near field an unfocused beam stays roughly within the width of the disc, and it is narrowest near $N$. It spreads beyond that.
- **Expecting a higher frequency to be better.** It sharpens the picture and shortens the reach.
- **Forgetting the coupling.** A film of air between transducer and object stops almost all the sound, so a gel, oil or water is used.
- **Using the linear formulas for intense waves.** At high amplitude the waveform distorts as it travels and harmonics appear, the subject of *nonlinear acoustics*.

## Connections

The echoes are the reflections of [acoustic impedance](acoustic-impedance.md), and the beam is the [Huygens-Fresnel principle](../../optics/wave-optics/huygens-fresnel-principle.md) applied to a vibrating disc: the on-axis formula is the one for light behind a circular hole. [Ultrasound imaging](../../medical-physics/medical-physics/ultrasound-imaging.md) develops the medical use, including the Doppler measurement of blood flow. Nature came first. In the 1790s Lazzaro Spallanzani found that blinded bats still avoid obstacles, and concluded that they use their ears. That their calls are ultrasonic was shown only in 1938, when Donald Griffin brought bats to an ultrasonic detector built by George Pierce.
