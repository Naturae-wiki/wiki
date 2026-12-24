---
id: electromagnetism/electromagnetic-waves/waveguides
title: Waveguides
summary: Guided modes of electromagnetic waves in hollow conducting tubes, with cutoff frequencies.
prerequisites:
- electromagnetism/electromagnetic-waves/plane-waves
- electromagnetism/fields-in-matter/boundary-conditions-at-interfaces
tags: [electromagnetism, waveguides, guided-modes, cutoff-frequency, microwaves, group-velocity]
aliases: [guide d'onda, guida d'onda rettangolare, frequenza di taglio]
references:
- title: Waveguide (radio frequency)
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Waveguide_(radio_frequency)
  license: CC-BY-SA-4.0
  note: Checked mode names, no TEM mode in a hollow guide, size, band and cutoffs of WR-90, the lowest circular mode, and the history (Rayleigh 1897, Southworth and Barrow 1936).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Drive into a tunnel with the radio on. A station on medium wave fades within metres of the entrance, while an FM station can often be heard much farther in. The tunnel is a pipe with conducting walls, more or less, and a pipe lets through only waves that are short enough to fit across it.

A **waveguide** is such a pipe made on purpose: a hollow metal tube, often rectangular, that carries microwaves with little loss from a transmitter to an antenna. The wave travels along the tube by bouncing between the walls. The fields must vanish or line up at the walls in the right way, and this allows only certain patterns, the **modes**. Each mode has a lowest frequency, its **cutoff**, below which it does not travel.

## What the walls demand

Take a straight tube along $z$ with the same cross-section everywhere, vacuum inside, and walls that are perfect conductors. From the [boundary conditions](../fields-in-matter/boundary-conditions-at-interfaces.md), at the inner surface of the walls the oscillating fields satisfy

$$
E_\text{tangential} = 0,\qquad B_\text{normal} = 0
$$

We look for waves of angular frequency $\omega$ (in $\mathrm{rad/s}$) that keep their pattern as they travel:

$$
\vec E = \text{Re}\left[\vec{\mathcal E}(x, y)\,e^{i(k_zz - \omega t)}\right],\qquad \vec B = \text{Re}\left[\vec{\mathcal B}(x, y)\,e^{i(k_zz - \omega t)}\right]
$$

Here $k_z$, in $\mathrm{rad/m}$, is the wavenumber *along the tube*. It need not equal $\omega/c$.

**A plane wave does not fit.** Suppose that neither field has a component along $z$, as in a [plane wave](plane-waves.md). With $\mathcal B_z = 0$ the $z$ component of Faraday's law says that $\vec{\mathcal E}$ has no curl in the $xy$ plane, and with $\mathcal E_z = 0$ Gauss's law says that it has no divergence there. So it is an electrostatic field in two dimensions, with a potential that is constant on the wall. If the wall is a single closed conductor, the only such potential is constant inside too, and the field is zero. A coaxial cable, with *two* conductors, can carry such a transverse wave. A hollow tube cannot.

## Everything follows from the components along the tube

Two families are enough: **TE** modes (transverse electric), with $\mathcal E_z = 0$, and **TM** modes (transverse magnetic), with $\mathcal B_z = 0$. To see why, solve Maxwell's equations for the transverse components. For example, the $x$ component of Faraday's law and the $y$ component of the Ampere-Maxwell law are

$$
\frac{\partial\mathcal E_z}{\partial y} - ik_z\mathcal E_y = i\omega\mathcal B_x,\qquad ik_z\mathcal B_x - \frac{\partial\mathcal B_z}{\partial x} = -\frac{i\omega}{c^2}\mathcal E_y
$$

Take $\mathcal B_x$ from the first, put it in the second and multiply by $\omega$. With the definition

$$
k_\text{c}^2 = \frac{\omega^2}{c^2} - k_z^2
$$

the result is the second of these four, and the others follow in the same way:

$$
\mathcal E_x = \frac{i}{k_\text{c}^2}\left(k_z\frac{\partial\mathcal E_z}{\partial x} + \omega\frac{\partial\mathcal B_z}{\partial y}\right),\qquad \mathcal E_y = \frac{i}{k_\text{c}^2}\left(k_z\frac{\partial\mathcal E_z}{\partial y} - \omega\frac{\partial\mathcal B_z}{\partial x}\right)
$$

$$
\mathcal B_x = \frac{i}{k_\text{c}^2}\left(k_z\frac{\partial\mathcal B_z}{\partial x} - \frac{\omega}{c^2}\frac{\partial\mathcal E_z}{\partial y}\right),\qquad \mathcal B_y = \frac{i}{k_\text{c}^2}\left(k_z\frac{\partial\mathcal B_z}{\partial y} + \frac{\omega}{c^2}\frac{\partial\mathcal E_z}{\partial x}\right)
$$

So $\mathcal E_z$ and $\mathcal B_z$ determine the rest. Each component of the fields obeys the wave equation, which for our form of wave becomes

$$
\left(\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + k_\text{c}^2\right)\mathcal B_z = 0
$$

and the same for $\mathcal E_z$. Together with the walls, this equation allows only certain values of $k_\text{c}$.

## The rectangular guide

Let the inside be $0 \le x \le a$, $0 \le y \le b$, with $a \ge b$.

**TE modes.** The wall $x = 0$ or $x = a$ requires $\mathcal E_y = 0$, hence $\partial\mathcal B_z/\partial x = 0$ there. The walls $y = 0$ and $y = b$ require $\mathcal E_x = 0$, hence $\partial\mathcal B_z/\partial y = 0$. Separate the variables, $\mathcal B_z = X(x)Y(y)$. The equation divided by $XY$ is $X''/X + Y''/Y = -k_\text{c}^2$, so each term is a constant, and the functions are sines and cosines. The walls select the cosines:

$$
\mathcal B_z = B_0\cos\frac{m\pi x}{a}\cos\frac{n\pi y}{b},\qquad k_\text{c}^2 = \left(\frac{m\pi}{a}\right)^2 + \left(\frac{n\pi}{b}\right)^2
$$

with $m, n = 0, 1, 2, \dots$, not both zero. (Both zero would mean a uniform oscillating $\mathcal B_z$. By Faraday's law its flux would need an electric field along the walls.)

**TM modes.** Here $\mathcal E_z = 0$ on all walls, which selects sines: $\mathcal E_z = E_0\sin\frac{m\pi x}{a}\sin\frac{n\pi y}{b}$ with the same $k_\text{c}$. Now both $m$ and $n$ must be at least 1.

**Cutoff.** Solve the definition of $k_\text{c}$ for $k_z$:

$$
k_z = \frac1c\sqrt{\omega^2 - \omega_{mn}^2},\qquad f_{mn} = \frac{\omega_{mn}}{2\pi} = \frac c2\sqrt{\left(\frac ma\right)^2 + \left(\frac nb\right)^2}
$$

For $f > f_{mn}$, $k_z$ is real and the mode travels. For $f < f_{mn}$ it is imaginary, $k_z = i\sqrt{\omega_{mn}^2 - \omega^2}/c$, and the field dies away exponentially along the tube.

The lowest cutoff belongs to TE$_{10}$, the **dominant mode**: $f_{10} = c/2a$. At cutoff half a wavelength fits across the wide side.

![Left: strength of the electric field across the wide side of a rectangular guide for the modes TE10 (solid) and TE20 (dashed), and below it the zigzag path of the plane waves that make up TE10 at 10 GHz in a guide 22.86 mm wide. Right: frequency against wavenumber along the guide for the first modes of the same guide. The curves start at the cutoff frequencies and approach the line of light in free space (dotted). In the shaded band only TE10 travels](../../../figures/electromagnetism/electromagnetic-waves/waveguide-modes-and-dispersion.svg)

## The dominant mode as two bouncing waves

For $m = 1$, $n = 0$ the formulas give a single electric component, parallel to the short side:

$$
\mathcal E_y = E_0\sin\frac{\pi x}{a},\qquad \mathcal B_x = -\frac{k_z}{\omega}\mathcal E_y
$$

where all constants are collected in $E_0$. Write the sine with exponentials:

$$
\sin\frac{\pi x}{a}\,e^{ik_zz} = \frac{1}{2i}\left(e^{i(k_zz + \pi x/a)} - e^{i(k_zz - \pi x/a)}\right)
$$

These are two ordinary plane waves with wave vectors $(\pm\pi/a, 0, k_z)$ of length $\omega/c$. They travel at an angle $\theta$ to the axis, with $\cos\theta = ck_z/\omega = \sqrt{1 - (f_{10}/f)^2}$, and each is the reflection of the other in the side walls. At high frequency they run almost along the tube. As $f$ approaches the cutoff they bounce more and more steeply, until at $f_{10}$ they go straight from side to side and nothing moves forward.

**Two speeds.** The crests of the pattern move at the phase velocity, energy and signals at the group velocity:

$$
v_\text{ph} = \frac{\omega}{k_z} = \frac{c}{\sqrt{1 - (f_{mn}/f)^2}},\qquad v_\text{g} = \frac{\dd\omega}{\dd k_z} = c\sqrt{1 - (f_{mn}/f)^2}
$$

For the second, differentiate $\omega^2 = c^2k_z^2 + \omega_{mn}^2$ to get $v_\text{g} = c^2k_z/\omega$. So $v_\text{ph}v_\text{g} = c^2$. The phase velocity exceeds $c$, but no signal travels with it. The group velocity is $c\cos\theta$: light speed along the zigzag, projected on the axis. The wavelength in the guide is $\lambda_\text{g} = 2\pi/k_z = \lambda/\sqrt{1 - (f_{mn}/f)^2}$, longer than in free space.

**Power.** The mean energy flux along $z$ is $\frac{1}{2\mu_0}\frac{k_z}{\omega}E_0^2\sin^2\frac{\pi x}{a}$. Over the cross-section the mean of $\sin^2$ is $\tfrac12$, so

$$
P = \frac{ab\,E_0^2}{4\mu_0c}\sqrt{1 - \left(\frac{f_{10}}{f}\right)^2}
$$

## Worked examples

**A standard microwave guide.** The type WR-90 has $a = 22.86\unit{mm}$, $b = 10.16\unit{mm}$. The cutoffs are

| Mode | Cutoff |
|---|---|
| TE$_{10}$ | $6.56\unit{GHz}$ |
| TE$_{20}$ | $13.1\unit{GHz}$ |
| TE$_{01}$ | $14.8\unit{GHz}$ |
| TE$_{11}$, TM$_{11}$ | $16.1\unit{GHz}$ |

Between $6.56$ and $13.1\unit{GHz}$ only one mode travels. The recommended band, $8.2$ to $12.4\unit{GHz}$, keeps clear of both ends.

At $10\unit{GHz}$ the root is $\sqrt{1 - 0.6557^2} = 0.755$. The free wavelength is $30.0\unit{mm}$, the guide wavelength $39.7\unit{mm}$, $v_\text{ph} = 1.32c$, $v_\text{g} = 0.755c$ and $\theta = 41^\circ$. If the peak field is limited to $3\unit{MV/m}$, roughly where air breaks down, $P$ is at most $1.0\unit{MW}$.

**Below cutoff.** At $5\unit{GHz}$ the same guide gives $|k_z| = 1/(11.2\unit{mm})$. After $10\unit{cm}$ the amplitude is $1.4\times10^{-4}$ of its initial value. No energy is absorbed: the wave is reflected. The holes in the metal screen of a microwave oven door work in this way.

**The tunnel.** Treat a tunnel $8\unit m$ wide as a metal guide. The cutoff is $c/2a = 19\unit{MHz}$. A signal at $1\unit{MHz}$ falls by $1/e$ every $2.6\unit m$, while one at $100\unit{MHz}$ is far above cutoff. Rock is a poor conductor, so this is only a rough picture.

## Checks and limiting cases

- **Dimensions.** $c/2a$ is in $\mathrm{(m/s)/m} = \mathrm{Hz}$; $abE_0^2/\mu_0c$ is in $\mathrm{m^2\,(V/m)^2/\Omega = W}$.
- **High frequency.** For $f \gg f_{mn}$, $v_\text{ph}, v_\text{g} \to c$ and $\lambda_\text{g} \to \lambda$: the walls hardly matter.
- **At cutoff.** $k_z = 0$ and $v_\text{g} = 0$. The field oscillates across the tube without moving along it.
- **Parallel plates.** For $b \to \infty$ only the walls at $x = 0$ and $x = a$ remain, and the TE$_{m0}$ modes keep their cutoffs $mc/2a$. The two plates are now separate conductors, so a transverse wave without cutoff also exists, with $\vec E$ pointing from one plate to the other.

## Common mistakes and limits

- **Comparing the size with the wavelength in the guide.** The cutoff condition uses the free-space wavelength: $\lambda < 2a$.
- **Taking $v_\text{ph} > c$ as a violation of relativity.** It is the speed of a geometrical pattern.
- **Assuming that $\vec E$ and $\vec B$ are both transverse.** One of them always has a component along the tube.
- **Using a guide far above its cutoff.** Several modes then travel at different speeds, and a pulse breaks up.
- **Forgetting the walls.** Real metal has a finite *skin depth*, and the wall currents produce heat, usually a small fraction of the power per metre. The loss grows sharply near cutoff.
- **Carrying the formulas to other shapes.** The method is the same, the numbers are not. In a circular tube of radius $R$ the lowest mode is TE$_{11}$, with $f = 1.841\,c/2\pi R$, where 1.841 is the first zero of the derivative of the Bessel function $J_1$. With a dielectric inside, $c$ is replaced by $c/n$.

Lord Rayleigh analysed such waves in 1897. Practical guides came much later: George Southworth and Wilmer Barrow, working independently, presented theirs in 1936.

## Connections

The page adds metal walls, through the [boundary conditions](../fields-in-matter/boundary-conditions-at-interfaces.md), to the [plane waves](plane-waves.md) of free space. Closing the tube at both ends also fixes $k_z$, and only certain frequencies remain: these are *resonant cavities*. Guides made of glass, which hold light by *total internal reflection* instead of metal, are *optical fibers*. With two conductors a wave without cutoff exists, the subject of *transmission lines*.
