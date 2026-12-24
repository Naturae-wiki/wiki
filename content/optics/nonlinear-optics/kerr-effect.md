---
id: optics/nonlinear-optics/kerr-effect
title: Optical Kerr effect
summary: Intensity-dependent refractive index, leading to self-focusing and self-phase modulation.
prerequisites: [optics/nonlinear-optics/third-order-susceptibility]
tags: [optics, nonlinear-optics, nonlinear-refractive-index, self-focusing, self-phase-modulation, ultrashort-pulses]
aliases: [effetto Kerr ottico, effetto Kerr, automodulazione di fase]
references:
  - title: "refractiveindex.info database: fused silica (n2, compilation)"
    author: M. N. Polyanskiy and contributors (data of D. Milam)
    url: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/main/database/data/main/SiO2/n2/Milam.yml
    license: CC0-1.0
    note: Nonlinear index 2.74e-20 m2/W at 1053 nm, the upper end of the range quoted for silica.
  - title: "refractiveindex.info database: fused silica (n2, Z-scan)"
    author: M. N. Polyanskiy and contributors (data of R. DeSalvo et al.)
    url: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/main/database/data/main/SiO2/n2/DeSalvo.yml
    license: CC0-1.0
    note: Nonlinear index 2.14e-20 m2/W at 1064 nm, the lower end of the range quoted for silica.
  - title: "refractiveindex.info database: argon (n2)"
    author: M. N. Polyanskiy and contributors (data of S. Zahedpour et al.)
    url: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/main/database/data/main/Ar/n2/Zahedpour.yml
    license: CC0-1.0
    note: Nonlinear index about 1e-23 m2/W at atmospheric pressure, from 0.4 to 2.4 micrometres.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Send a weak beam through a block of glass, and the glass acts on the light but the light does not act on the glass. With a strong beam this is no longer true. The refractive index rises a little where the light is intense, and the light then travels through a medium that it has itself modified. It is as if a runner's feet changed the track.

What follows depends on where, or when, the intensity varies. A beam is brighter at its centre than at its edge. The centre is slowed more, and the glass behaves like a converging lens made by the beam for its own use. A pulse is stronger at its peak than at its beginning and end. The peak is delayed more, the wave is stretched on one side and compressed on the other, and new colours appear. These two effects, **self-focusing** and **self-phase modulation**, have the same cause. One acts in space and the other in time.

## The nonlinear index

For one linearly polarized wave in a transparent medium of index $n_0$, the [third-order susceptibility](third-order-susceptibility.md) $\chi^{(3)}$ gives the index change $\Delta n = 3\chi^{(3)}|A|^2/(8n_0)$, where $A$ is the field amplitude in $\mathrm{V/m}$. With the intensity $I = \tfrac12n_0\varepsilon_0c|A|^2$, in $\mathrm{W/m^2}$, this becomes

$$
n = n_0+n_2I, \qquad n_2 = \frac{3\chi^{(3)}}{4n_0^2\varepsilon_0c} .
$$

$n_2$, in $\mathrm{m^2/W}$, is the **nonlinear refractive index**. For fused silica in the near infrared, measurements give between about $2.1$ and $2.8\times10^{-20}\unit{m^2/W}$, depending on method and wavelength; we use $2.6\times10^{-20}\unit{m^2/W}$. Some special glasses have values many times larger. Argon at atmospheric pressure has about $1\times10^{-23}\unit{m^2/W}$, some thousands of times less. We assume $n_2$ real, positive and instantaneous: the index at a point follows the intensity at that point and moment.

The name recalls the older *electro-optic* Kerr effect, studied by John Kerr in the 1870s, in which a static field makes a material birefringent. There the change is proportional to the square of the applied field. Here the field is that of the light.

**The phase.** Over a length $L$ in which the intensity stays constant, the wave gains, beyond the usual $k_0n_0L$, the **nonlinear phase**

$$
\varphi_\text{NL} = k_0n_2IL, \qquad k_0 = \frac{2\pi}\lambda ,
$$

with $\lambda$ the vacuum wavelength. If $I$ varies along the path, $IL$ becomes $\int I\,\dd z$. The effects are strong when $\varphi_\text{NL}$ is of the order of 1 or more.

A *second* wave, with the same polarization and a different frequency, sees the index change $2n_2I$, twice as large, because of the factor $\tfrac32$ against $\tfrac34$ in the cubic response. This is **cross-phase modulation**.

## Self-phase modulation

Let a pulse with the intensity $I(t)$ pass a fixed point, with $t$ measured from its peak. Assume that its shape does not change along $L$, so dispersion is negligible. With the factor $e^{-i\omega_0t}$ the phase at the exit is $\varphi_\text{NL}(t)-\omega_0t$, plus a constant. The instantaneous frequency is minus its time derivative:

$$
\omega(t) = \omega_0-\frac{\dd\varphi_\text{NL}}{\dd t} = \omega_0-k_0n_2L\,\frac{\dd I}{\dd t} .
$$

For $n_2>0$ the frequency is lowered on the leading edge, where $I$ grows, and raised on the trailing edge. In the central part of the pulse it increases with time: the pulse has an up-**chirp**.

For a Gaussian pulse, $I = I_0e^{-t^2/T_0^2}$, and with $\varphi_\text{max} = k_0n_2I_0L$,

$$
\omega-\omega_0 = \varphi_\text{max}\,\frac{2t}{T_0^2}\,e^{-t^2/T_0^2} .
$$

The extremes are where the derivative $(2/T_0^2)(1-2t^2/T_0^2)e^{-t^2/T_0^2}$ vanishes, at $t = \pm T_0/\sqrt2$:

$$
|\omega-\omega_0|_\text{max} = \sqrt{\frac2{\mathrm e}}\,\frac{\varphi_\text{max}}{T_0} = 0.86\,\frac{\varphi_\text{max}}{T_0} .
$$

So the spectrum broadens in proportion to $\varphi_\text{max}$, while the intensity *in time* does not change at all. The spectrum is not smooth. Every shift between zero and the maximum is produced at two different instants of the same edge, and the two contributions interfere. The result is a row of peaks, about $\varphi_\text{max}/\pi+\tfrac12$ of them, with the outermost the strongest.

![Left: a Gaussian pulse (solid) and the shift of its instantaneous frequency (dashed), negative on the leading edge and positive on the trailing one; vertical scales are arbitrary. Centre: power spectrum before (dotted) and after (solid) the pulse has gained a peak nonlinear phase of 3.5π, each scaled to its own maximum. Right: root-mean-square radius of a Gaussian beam that enters the medium at its waist. A weak beam spreads by diffraction; at the balance power P₀ this radius stays constant; at twice that power it shrinks, until the centre of the beam collapses (cross) at 0.58 Rayleigh ranges.](../../../figures/optics/nonlinear-optics/self-phase-modulation-and-self-focusing.svg)

**In a fibre.** Light in a single-mode fibre keeps its transverse profile, and only the power $P$ matters. If $a(z)$ is an amplitude such that $|a|^2 = P$,

$$
\frac{\dd a}{\dd z} = i\gamma|a|^2a, \qquad \gamma = \frac{2\pi n_2}{\lambda A_\text{eff}} ,
$$

where $A_\text{eff}$ is the effective area of the mode, in $\mathrm{m^2}$, and $\gamma$ is in $\mathrm{W^{-1}\,m^{-1}}$. The equation says that $|a|^2$ is constant and that the phase grows as $\gamma Pz$.

## The Kerr lens

Let a Gaussian beam, $I = I_0e^{-2r^2/w^2}$, of radius $w$ and power $P$, cross a plate so thin that $w$ does not change inside it. Integrating the intensity over the cross-section gives $P = \tfrac12\pi w^2I_0$. Near the axis $I \approx I_0(1-2r^2/w^2)$, so the phase depends on $r$ as

$$
\varphi_\text{NL} \approx \varphi_\text{max}-2k_0n_2I_0L\,\frac{r^2}{w^2} .
$$

A thin lens of focal length $f$ gives the phase $-k_0r^2/(2f)$. Comparing,

$$
f = \frac{w^2}{4n_2I_0L} = \frac{\pi w^4}{8n_2PL} .
$$

The dependence on $w^4$ is steep: halving the radius makes the focal length sixteen times shorter. Only the central part of the beam sees a good lens; farther out the profile is not a parabola.

## Self-focusing and the critical power

In a thick medium the lens acts all along the path, against diffraction. Which one wins? Both effects bend the wavefronts. Call $k = k_0n_0$. For a Gaussian beam at its waist, diffraction spreads the light at a rate governed by $1/(kw^2)$, and the index change contracts it at a rate governed by $k_0n_2I_0 = 2k_0n_2P/(\pi w^2)$. Both go as $1/w^2$. So the outcome does not depend on the size of the beam, nor on its intensity, but only on its **power**.

To find the number, start from the paraxial equation of the envelope, scaled so that $|A|^2 = I$, and write $\nabla_\perp$ for the gradient in the transverse plane:

$$
i\frac{\partial A}{\partial z}+\frac1{2k}\nabla_\perp^2A+k_0n_2|A|^2A = 0 .
$$

It conserves the power and also the quantity

$$
H = \int\left(\frac{|\nabla_\perp A|^2}{2k}-\frac{k_0n_2}2|A|^4\right)\dd S .
$$

A known theorem for this equation, which we quote, says that the mean square radius $\langle r^2\rangle$ of the beam, weighted by the intensity, obeys

$$
\frac{\dd^2\langle r^2\rangle}{\dd z^2} = \frac{4H}{kP} .
$$

If $H>0$, $\langle r^2\rangle$ finally grows. If $H<0$, $\langle r^2\rangle$ would become negative at a finite distance, which is impossible, so the solution must break down before: the beam **collapses**.

For $A = \sqrt{I_0}\,e^{-r^2/w^2}$, $|\nabla_\perp A|^2 = (4r^2/w^4)I$ and $\langle r^2\rangle = w^2/2$, so the first integral is $P/(kw^2)$. The second contains $\int I^2\,\dd S = I_0^2\pi w^2/4 = P^2/(\pi w^2)$. Therefore

$$
H = \frac P{w^2}\left(\frac1k-\frac{k_0n_2P}{2\pi}\right) ,
$$

which vanishes at

$$
P_0 = \frac{2\pi}{k_0^2n_0n_2} = \frac{\lambda^2}{2\pi n_0n_2} \approx 0.159\,\frac{\lambda^2}{n_0n_2} .
$$

Above $P_0$ a Gaussian beam that starts with flat wavefronts is certain to collapse in this model. Collapse is possible at a slightly lower power, because the centre of the beam can contract while the outer part carries the rest of the light away. The beam profile that balances exactly, found numerically, carries $P_\text{cr} = 0.148\,\lambda^2/(n_0n_2)$, and below this **critical power** no beam collapses.

Integrating the equation for $\langle r^2\rangle$, with $z_\text{R} = kw_0^2/2$ the Rayleigh range in the medium, gives for the radius defined by $w^2 = 2\langle r^2\rangle$

$$
\frac{w^2}{w_0^2} = 1+\left(1-\frac P{P_0}\right)\frac{z^2}{z_\text{R}^2} ,
$$

the curves on the right of the figure. For $P > P_0$ this reaches zero at $z_\text{R}/\sqrt{P/P_0-1}$. That distance is only an upper limit. The formula describes the average radius, while the centre, where the intensity is highest, contracts faster than the edges. Solving the envelope equation numerically for a Gaussian beam, we find that the intensity on the axis diverges already at $0.58\,z_\text{R}$ for $P = 2P_0$ and at $0.15\,z_\text{R}$ for $P = 10P_0$, where the formula gives $z_\text{R}$ and $0.33\,z_\text{R}$.

## Worked examples

**Fused silica at $1064\unit{nm}$.** With $n_0 = 1.45$, $P_0 = 4.8\unit{MW}$ and $P_\text{cr} = 4.4\unit{MW}$. Ordinary continuous lasers are far below this. A pulse of $1\unit{mJ}$ lasting $100\unit{ps}$ has $10\unit{MW}$, and does. With $w_0 = 1\unit{mm}$, $z_\text{R} = 4.3\unit{m}$. The beam collapses after $0.58\,z_\text{R} = 2.5\unit{m}$ for $P = 2P_0$, and after $0.15\,z_\text{R} = 0.64\unit{m}$ for $10P_0$. In a short window the beam leaves before focusing. In a long amplifier it may not, and self-focusing destroys the glass.

**A lens in a laser.** A pulse with a peak power of $1.0\unit{MW}$ crosses $3.0\unit{mm}$ of silica with $w = 50\unit{\mu m}$. Then $I_0 = 2.5\times10^{14}\unit{W/m^2}$, $\Delta n = 6.6\times10^{-6}$, $\varphi_\text{max} = 0.12\unit{rad}$ and $f = 31\unit{mm}$. An index change in the sixth decimal place makes a lens that is far from negligible, but only while the pulse is there. A continuous wave of $1\unit{W}$ would see $f = 31\unit{km}$. A laser cavity arranged so that this lens reduces the losses favours short pulses.

**A pulse in a fibre.** At $\lambda = 1550\unit{nm}$ with $A_\text{eff} = 80\unit{\mu m^2}$, $\gamma = 1.3\times10^{-3}\unit{W^{-1}\,m^{-1}}$. A Gaussian pulse with $T_0 = 10\unit{ps}$ and a peak power of $1.0\unit{kW}$ gains $\varphi_\text{max} = 13\unit{rad}$ in $10\unit{m}$. The frequency shifts by up to $0.86\times13.2/(2\pi\times10\unit{ps}) = 0.18\unit{THz}$ to either side. The initial spectrum was $0.027\unit{THz}$ wide at half height. The computed spectrum has five peaks.

## Checks and limiting cases

- **Dimensions.** $n_2I$ and $k_0n_2IL$ are pure numbers, and $\lambda^2/n_2$ is a power.
- **Weak light.** For $P \to 0$, $w^2 = w_0^2(1+z^2/z_\text{R}^2)$, the ordinary spreading of a Gaussian beam.
- **Constant intensity.** If $\dd I/\dd t = 0$ no new frequency appears, only a constant phase.
- **Negative $n_2$.** The lens becomes diverging, and no power causes a collapse.

## Common mistakes and limits

- **Calculating the threshold from the intensity.** Self-focusing of the whole beam depends on the power. Focusing less tightly does not avoid it, although it moves the collapse farther away.
- **Believing in a point of infinite intensity.** Before that, ionization, other nonlinear effects and the failure of the paraxial approximation stop the collapse. Often the beam breaks into thin filaments.
- **Thinking that self-phase modulation shortens or stretches the pulse.** Alone it changes only the spectrum. With dispersion, the chirp is converted into a change of duration, in either direction.
- **Using the electronic $n_2$ for long pulses.** Molecular rotation, compression of the material by the light and heating add slower contributions, which may be larger.
- **Applying the formula for silica in every polarization.** Circular light of equal intensity sees only $\tfrac23$ of $n_2I$ when the response is instantaneous and isotropic.

## Connections

The page follows the term at frequency $\omega$ of [third-order susceptibility](third-order-susceptibility.md). *Optical solitons* appear when the chirp of self-phase modulation is cancelled by dispersion. *Mode-locking* uses the Kerr lens to favour pulses over continuous light. The self-guided beam at the critical power resembles a *dielectric waveguide* written by the light itself, though an unstable one.
