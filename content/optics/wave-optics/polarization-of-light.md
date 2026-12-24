---
id: optics/wave-optics/polarization-of-light
title: Polarization of light
summary: Linear, circular and elliptical polarization states of light, polarizers and Malus's law.
prerequisites: []
tags: [optics, polarization, electromagnetic-waves, malus-law]
aliases: [polarizzazione della luce, legge di Malus]
references:
  - title: "Polarization (waves)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Polarization_(waves)"
    license: "CC-BY-SA-4.0"
    note: "Linear, circular and elliptical states, ellipse orientation and ellipticity, handedness conventions, quarter-wave plate at 45 degrees, Brewster reflection."
  - title: "Polarizer"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Polarizer"
    license: "CC-BY-SA-4.0"
    note: "Malus's law, half transmission of unpolarized light, dichroic and wire-grid polarizers, Brewster angle about 57 degrees for glass, extinction ratios."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Light is a transverse electromagnetic wave: its electric field oscillates at right angles to the direction in which it travels. That leaves a freedom that a sound wave in air does not have, the direction of the oscillation within the transverse plane. The **polarization** of a wave describes what that direction does. Fix one point in space and watch the tip of the electric field vector: it may swing back and forth along a line (linear polarization), go round a circle (circular polarization), or, in general, trace an ellipse (elliptical polarization). Light from the Sun or a lamp is a jumble of many independent wave trains whose patterns change randomly in a few femtoseconds, and is called unpolarized. Polarization matters because matter responds to it: a polarizer passes one direction and blocks the other, reflection favours one direction, and crystals send different polarizations at different speeds, which is the subject of *birefringence*. The electric field is the one that counts, because it is the field that pushes on the electrons of the material.

## Polarization states

Take a monochromatic plane wave of angular frequency $\omega$ and wavenumber $k$ travelling along $+z$. Its electric field (in $\mathrm{V/m}$) has components only along $x$ and $y$:

$$
E_x=A_x\cos(kz-\omega t),\qquad E_y=A_y\cos(kz-\omega t+\delta),
$$

with amplitudes $A_x,A_y\ge0$ and a relative phase $\delta$. At the point $z=0$ these read $E_x=A_x\cos\omega t$ and $E_y=A_y\cos(\omega t-\delta)$. Three cases:

- **Linear:** $\delta=0$ or $\pi$. The two components rise and fall together, and the field stays along a line at angle $\alpha$ to the $x$ axis with $\tan\alpha=\pm A_y/A_x$.
- **Circular:** $A_x=A_y=A$ and $\delta=\pm\pi/2$. For $\delta=+\pi/2$, $E_y=A\sin\omega t$, so the tip goes round a circle of radius $A$ from $+x$ towards $+y$: counterclockwise for a receiver looking back at the source.
- **Elliptical:** anything else.

In complex notation the state is the **Jones vector**, the pair of complex amplitudes $(A_x,\,A_y e^{i\delta})$, usually normalized so that $|A_x|^2+|A_y|^2=1$: for example $(1,0)$ is linear along $x$, $(\cos\alpha,\sin\alpha)$ linear at angle $\alpha$, and $(1,\pm i)/\sqrt2$ the two circular states. The intensity (in $\mathrm{W/m^2}$) is proportional to $A_x^2+A_y^2$, the time average of $|\vec E|^2$.

The name of the circular sense is a matter of convention, and the two conventions in use are opposite. Many optics books name it as seen by the receiver, so the counterclockwise state above is *left*-circular; the engineering (IEEE) convention names it by the right-hand rule with the thumb along the direction of travel, which makes the same wave *right*-handed. Say which convention is meant.

## The polarization ellipse

To see that the general path is an ellipse, write $\tau=\omega t$ and expand $E_y/A_y=\cos(\tau-\delta)=\cos\tau\cos\delta+\sin\tau\sin\delta$. Since $E_x/A_x=\cos\tau$,

$$
\frac{E_y}{A_y}-\frac{E_x}{A_x}\cos\delta=\sin\tau\,\sin\delta,\qquad \frac{E_x}{A_x}\sin\delta=\cos\tau\,\sin\delta .
$$

Squaring both and adding removes the time:

$$
\left(\frac{E_x}{A_x}\right)^2+\left(\frac{E_y}{A_y}\right)^2-2\,\frac{E_xE_y}{A_xA_y}\cos\delta=\sin^2\delta ,
$$

a quadratic curve that stays inside the rectangle $|E_x|\le A_x$, $|E_y|\le A_y$, hence an ellipse. For $\delta=0$ the left side is $(E_x/A_x-E_y/A_y)^2=0$, the straight line of linear polarization; for $A_x=A_y$, $\delta=\pi/2$ it is the circle $E_x^2+E_y^2=A^2$. The major axis makes an angle $\psi$ with the $x$ axis given by $\tan2\psi=2A_xA_y\cos\delta/(A_x^2-A_y^2)$. Two invariants follow from the motion: the semi-axes $a$ and $b$ satisfy $a^2+b^2=A_x^2+A_y^2$ (the intensity does not depend on the axes chosen) and $ab=A_xA_y|\sin\delta|$ (the area of the ellipse, $\pi ab$, is $\pi A_xA_y|\sin\delta|$).

## Polarizers and Malus's law

An ideal **polarizer** transmits the component of the field along its transmission axis and removes the perpendicular one. Dichroic sheet polarizers absorb the unwanted component in aligned long molecules; wire-grid polarizers reflect it; crystal prisms send it in a different direction. Real ones leak a little: the extinction ratio ranges from about one part in five hundred for plastic sheet to about one in a million for crystal prisms.

If linearly polarized light of amplitude $E_0$ meets a polarizer whose axis makes an angle $\theta$ with the polarization, only the projection $E_0\cos\theta$ passes. Intensity goes as the square of the amplitude, so

$$
I(\theta)=I_0\cos^2\theta ,
$$

**Malus's law**, with $I_0$ the incident intensity. The light that comes out is polarized along the polarizer's axis. For unpolarized light the angle $\theta$ is random and the average of $\cos^2\theta$ over all angles is $1/2$, so an ideal polarizer passes half the intensity, whatever its orientation.

## Worked examples

**Three polarizers.** Unpolarized light of $100\unit{W/m^2}$ meets a polarizer with a vertical axis: $50\unit{W/m^2}$ emerges, vertically polarized. A second polarizer with a horizontal axis would pass $50\cos^290^\circ=0$. Now insert a third polarizer between them, at $45^\circ$: it passes $50\cos^245^\circ=25\unit{W/m^2}$, polarized at $45^\circ$, and the horizontal polarizer then passes $25\cos^245^\circ=12.5\unit{W/m^2}$. Adding a filter has let light through. With the middle polarizer at a general angle $\theta$, the output is $\tfrac12I_0\cos^2\theta\sin^2\theta=\tfrac18I_0\sin^22\theta$, largest at $45^\circ$ (panel b of the figure).

**An elliptical state.** For $A_x=1$, $A_y=0.6$ and $\delta=45^\circ$ (panel a), $\tan2\psi=2\times0.6\times0.707/(1-0.36)=1.326$, so $2\psi=53.0^\circ$ and the major axis is at $\psi=26.5^\circ$. Solving $a^2+b^2=1.36$ and $ab=0.6\times0.707=0.424$ gives $a=1.101$ and $b=0.385$, an axis ratio of $2.86$. A polarizer rotated through all angles would pass between $b^2/(a^2+b^2)=11\%$ and $a^2/(a^2+b^2)=89\%$ of the light.

**Glare.** Light reflected from glass or water at Brewster's angle, $\tan\theta_\text{B}=n_2/n_1$, is fully polarized parallel to the surface; for glass with $n=1.50$, $\theta_\text{B}=\arctan1.50=56.3^\circ$. Glare from a road or a lake is therefore largely horizontally polarized, and sunglasses with vertical transmission axes remove much of it.

![(a) Path of the electric field tip at a fixed point for a linear state at 30 degrees, a circular state and an elliptical state with phase 45 degrees; arrows give the sense of rotation. (b) Malus's law $\cos^2\theta$, and the output of three polarizers, $\tfrac18\sin^22\theta$](../../../figures/optics/wave-optics/polarization-states-and-malus.svg)

## Checks

- **Limits of Malus's law.** At $\theta=0$ all the light passes, at $\theta=90^\circ$ none; the light absorbed or reflected is $I_0\sin^2\theta$, so the two add to $I_0$.
- **Circular light through a polarizer.** For $(1,i)/\sqrt2$ the projection on any axis has magnitude $1/\sqrt2$, so half the intensity passes at every angle, exactly as for unpolarized light. A single polarizer cannot tell the two apart; a *quarter-wave plate* first, which turns circular into linear, can.
- **Dimensions.** $\cos^2\theta$ is a pure number, so $I$ and $I_0$ have the same units; in the ellipse equation each term is dimensionless.

## Common mistakes

- **Taking the magnetic field as the polarization direction.** By convention it is $\vec E$; $\vec B$ is perpendicular to it.
- **Using $\cos\theta$ for the intensity.** The amplitude goes as $\cos\theta$, the intensity as $\cos^2\theta$.
- **Thinking a polarizer rotates the light.** It removes a component; the third polarizer in the example works by projection, not rotation.
- **Mixing sign conventions.** With $e^{i(\omega t-kz)}$ in place of $e^{i(kz-\omega t)}$ the sign of $\delta$ flips, and with it the name of the circular sense.
- **Calling circular light unpolarized.** It is fully polarized, with a fixed phase between the components; unpolarized light has none.

## Connections

The page assumes light is a transverse wave and needs nothing else. It sets up *birefringence*, where a crystal changes $\delta$ between two components and so turns one state into another (a quarter-wave plate at $45^\circ$ makes linear light circular); the *Fresnel equations*, which give the different reflectances for the two polarizations and Brewster's angle; and optical activity, the rotation of linear polarization in sugar solutions. The ray picture of [Fermat's principle](../geometrical-optics/fermats-principle.md) ignores polarization altogether, which is one of the limits of geometrical optics.
