---
id: electromagnetism/radiation/antennas
title: Antennas
summary: Radiating structures such as the half-wave dipole, with radiation pattern, gain and radiation resistance.
prerequisites:
- electromagnetism/radiation/oscillating-dipole-radiation
tags: [electromagnetism, radiation, half-wave-dipole, directivity, antenna-gain, radiation-resistance]
aliases: [antenne, antenna a mezz'onda, dipolo a mezz'onda]
references:
  - title: "Physics of radio antennas"
    author: "Mohammad Ful Hossain Seikh"
    url: https://arxiv.org/abs/2411.07507
    license: CC-BY-4.0
    note: "Checked the half-wave field, 73 ohm, directivity 1.64 (2.15 dB), effective area, Friis equation, far-field distance, and resonance slightly below half a wavelength."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An antenna is a converter. On one side there is a cable with a current in it, on the other a wave in open space. A good antenna passes nearly all the power from one to the other, and sends it where it is wanted. The same piece of metal, held in a passing wave, does the reverse.

A very short rod is a poor converter: its [radiation resistance](oscillating-dipole-radiation.md) is so small that most of the power may be lost as heat in the circuit. The cure is to make the antenna comparable with the wavelength. Then it can no longer be treated as a point. Waves from its different parts arrive with different phases, and their interference shapes the beam. That is the main idea of this page: *an antenna is a set of small dipoles, and its pattern is their interference*.

## What describes an antenna

Consider an antenna in vacuum, fed with a sinusoidal current of amplitude $I_0$, angular frequency $\omega$ and wavelength $\lambda$. Let $k = \omega/c = 2\pi/\lambda$. In the far zone, at a distance $r$ much greater than both $\lambda$ and the size of the antenna (more exactly, than $2b^2/\lambda$ for a large antenna of width $b$), the mean energy flux falls as $1/r^2$. Four quantities describe what is seen there.

- The **radiation pattern**: the mean power per unit solid angle $U(\theta, \varphi) = r^2\langle S\rangle$, in $\mathrm{W/sr}$.
- The **directivity** $D$: the greatest value of $U$ divided by its average over all directions,

$$
D = \frac{4\pi\,U_\text{max}}{\langle P\rangle},\qquad \langle P\rangle = \int U\,\dd\Omega
$$

- The **gain** $G = \eta D$, where the efficiency $\eta \le 1$ is the fraction of the input power that is radiated. In decibels, $10\log_{10}G$ is given in *dBi*, relative to an ideal isotropic source.
- The **radiation resistance** $R_\text{rad}$, defined by $\langle P\rangle = \tfrac12R_\text{rad}I_0^2$, where $I_0$ is the current at the feeding point.

For the short dipole $U \propto \sin^2\theta$, whose mean over the sphere is $\tfrac23$. Its directivity is $1.5$.

## The half-wave dipole

Take a straight thin wire of total length $\lambda/2$ along $z$, cut in the middle and fed there. The charges can't leave the ends, so the current must vanish at $z = \pm\lambda/4$. For a thin wire of negligible resistance the current is, to a good approximation, a standing wave:

$$
I(z, t) = I_0\cos(kz)\cos\omega t,\qquad -\frac\lambda4 \le z \le \frac\lambda4
$$

This form is an assumption. It is accurate in the limit of a very thin wire.

**Field of one element.** A piece $\dd z$ with current amplitude $I$ is a short dipole with $p_0 = I\,\dd z/\omega$. In the far zone its field, along $\vers\theta$, has the amplitude

$$
\dd E = \frac{p_0\omega^2\sin\theta}{4\pi\varepsilon_0c^2r} = \frac{Z_0k\,I\,\dd z\,\sin\theta}{4\pi r},\qquad Z_0 = \frac{1}{\varepsilon_0c} = 376.7\unit\Omega
$$

**Adding them.** Seen from the direction $\theta$, the element at $z$ is closer than the centre by $z\cos\theta$. Its wave is ahead by the phase $kz\cos\theta$. In the amplitude the difference in distance does not matter; in the phase it does. The parts at $+z$ and $-z$ have opposite phases, and their sum contains $\cos(kz\cos\theta)$:

$$
E_0 = \frac{Z_0kI_0\sin\theta}{4\pi r}\int_{-\lambda/4}^{\lambda/4}\cos(kz)\cos(kz\cos\theta)\,\dd z
$$

With $u = kz$ and $\cos u\cos(u\cos\theta) = \tfrac12\cos[u(1 + \cos\theta)] + \tfrac12\cos[u(1 - \cos\theta)]$, the integral from $-\pi/2$ to $\pi/2$ is

$$
\frac1k\left[\frac{\sin(\frac\pi2 + \frac\pi2\cos\theta)}{1 + \cos\theta} + \frac{\sin(\frac\pi2 - \frac\pi2\cos\theta)}{1 - \cos\theta}\right] = \frac{2}{k}\,\frac{\cos(\frac\pi2\cos\theta)}{\sin^2\theta}
$$

since both sines equal $\cos(\frac\pi2\cos\theta)$ and $\frac{1}{1 + \cos\theta} + \frac{1}{1 - \cos\theta} = \frac{2}{\sin^2\theta}$. Hence

$$
E_0 = \frac{Z_0I_0}{2\pi r}\,\frac{\cos(\frac\pi2\cos\theta)}{\sin\theta}
$$

The length has disappeared. The field is greatest at right angles to the wire, where all parts are in step, and zero along it.

**Power.** With $\langle S\rangle = E_0^2/2Z_0$,

$$
\langle P\rangle = \frac{Z_0I_0^2}{8\pi^2}\,2\pi\int_0^\pi\frac{\cos^2(\frac\pi2\cos\theta)}{\sin\theta}\,\dd\theta = \frac{Z_0I_0^2}{4\pi}\times1.219
$$

The integral, computed numerically, is $1.219$. Therefore

$$
R_\text{rad} = \frac{Z_0}{2\pi}\times1.219 = 73.1\unit\Omega,\qquad D = \frac{2}{1.219} = 1.64
$$

or $2.15\unit{dBi}$. The directivity is hardly better than that of a short dipole, and the beam between the directions of half power is $78^\circ$ wide instead of $90^\circ$. The great advantage is the resistance. Seventy-three ohms are far more than the ohmic resistance of a normal rod, so $\eta \approx 1$, and they suit common cables well.

At exactly $\lambda/2$ the antenna also has an inductive reactance, about $43\unit\Omega$ for a very thin wire. Real dipoles are cut a few per cent shorter, which makes the impedance purely resistive.

![Left: current along a half-wave dipole (dotted, drawn as distance from the wire) and its radiated power by direction (solid), compared with a short dipole (dashed); each pattern is scaled to the same maximum. Right: patterns, in the plane perpendicular to the wires, of two parallel antennas at the marked points: half a wavelength apart and in phase (solid), and a quarter wavelength apart with the right one a quarter cycle late (dashed)](../../../figures/electromagnetism/radiation/half-wave-dipole-and-pairs.svg)

## Shaping the beam with several antennas

Put two equal parallel antennas at a distance $d$. In the plane perpendicular to them, let $\psi$ be the angle from the line that goes from the first to the second, and let the current of the second lag by the phase $\delta$. In direction $\psi$ the second is closer by $d\cos\psi$, so its wave is ahead by $kd\cos\psi - \delta$. If the mutual influence on the currents is already included in the given values, the two amplitudes add to

$$
E = 2E_1\left|\cos\frac{kd\cos\psi - \delta}{2}\right|
$$

- **$d = \lambda/2$, $\delta = 0$:** $E = 2E_1|\cos(\frac\pi2\cos\psi)|$. The waves add up across the line and cancel along it.
- **$d = \lambda/4$, $\delta = 90^\circ$:** $E = 2E_1|\cos[\frac\pi4(\cos\psi - 1)]|$. In the direction of the late antenna the delay in the current and the shorter path compensate. In the opposite direction they add to half a cycle and the field is zero. The pair radiates to one side.

More elements make narrower beams, and changing the phases turns the beam without moving anything. A dish does the same with a continuous surface: with an effective area $A$ much greater than $\lambda^2$, its beam has a width of order $\lambda/b$ in radians, where $b$ is the diameter.

## Receiving

In a wave with field amplitude $E_0$ parallel to it, a short dipole of length $\ell$ with uniform current acts as a source of voltage amplitude $E_0\ell$ and internal resistance $R_\text{rad}$. The power it can deliver is greatest when the load is equal to that resistance, namely $(E_0\ell)^2/8R_\text{rad}$. Divide it by the flux $E_0^2/2Z_0$ to get an **effective area**, and use $R_\text{rad} = \frac{2\pi}{3}Z_0(\ell/\lambda)^2$:

$$
A = \frac{Z_0\ell^2}{4R_\text{rad}} = \frac{3\lambda^2}{8\pi} = 1.5\,\frac{\lambda^2}{4\pi}
$$

The length of the rod has cancelled, and $1.5$ is just its directivity. This is a case of a general law, quoted here without proof, for any matched antenna made of ordinary (reciprocal) materials and for the matching polarization:

$$
A = \frac{G\lambda^2}{4\pi}
$$

An antenna that sends well in one direction receives well from it. If power $P_1$ is sent, the flux at the distance $r$ is $P_1G_1/4\pi r^2$, and the received power is

$$
P_2 = P_1G_1G_2\left(\frac{\lambda}{4\pi r}\right)^2
$$

This is the *Friis equation*, valid in the far zone, in free space and without reflections.

## Worked example: a radio link

At $f = 100\unit{MHz}$, $\lambda = 3.00\unit m$ and a half-wave dipole is about $1.5\unit m$ long. With $I_0 = 1.0\unit A$ it radiates $\tfrac12\times73.1\unit W = 37\unit W$.

At $10\unit{km}$ in the best direction $E_0 = Z_0I_0/2\pi r = 6.0\unit{mV/m}$ and $\langle S\rangle = 4.8\times10^{-8}\unit{W/m^2}$. An identical dipole, parallel and matched, has $A = 1.64\lambda^2/4\pi = 1.17\unit{m^2}$, although its metal covers only a small part of that. It delivers $5.6\times10^{-8}\unit W$. This is ample: radio receivers work with much less.

**A dish.** For a diameter of $3.0\unit m$ at $12\unit{GHz}$ ($\lambda = 25\unit{mm}$), with an effective area of $60\%$ of the geometrical one, $G = 4\pi A/\lambda^2 = 8.5\times10^4$, or $49\unit{dBi}$.

## Checks and limiting cases

- **Dimensions.** $Z_0I_0/r$ is in $\mathrm{\Omega\,A/m} = \mathrm{V/m}$. The formula for $P_2$ contains only pure numbers besides $P_1$.
- **Two antennas very close.** For $d \to 0$ and $\delta = 0$, $E = 2E_1$ in all directions, and the pair behaves as one antenna with twice the current.
- **Near the axis.** As $\theta \to 0$, $\cos(\frac\pi2\cos\theta) \approx \frac{\pi}{4}\theta^2$, so $E_0 \propto \theta \to 0$, with no singularity.

## Common mistakes and limits

- **Thinking that gain creates power.** It concentrates the same power in fewer directions.
- **Reading $R_\text{rad}$ as heat.** It stands for power that leaves as waves.
- **Giving $R_\text{rad}$ without the point of feeding.** It refers to the current there. Fed far from the centre, the same wire shows a much higher resistance.
- **Ignoring polarization.** Two dipoles at right angles, each perpendicular to the line joining them, exchange almost nothing.
- **Forgetting the ground.** Reflection from the ground changes the pattern and the resistance. Over a perfectly conducting plane, a vertical quarter-wave rod has the same field above it as a half-wave dipole, radiates only half the power, and has $R_\text{rad} = 36.5\unit\Omega$.
- **Using the Friis equation nearby.** At small $r$ it would even predict $P_2 > P_1$; there it does not apply.

## Connections

The page adds up the fields of [oscillating dipoles](oscillating-dipole-radiation.md) with their phases, as in every problem of interference. *Transmission lines* carry the power to the antenna, and their matching needs the resistance found here. *Waveguides* feed horns and dishes. The width of the beam of a dish is the same diffraction limit found in optics for a [round aperture](../../optics/wave-optics/huygens-fresnel-principle.md), and the choice of direction by interference is the principle of *diffraction gratings*.
