---
id: optics/nonlinear-optics/optical-solitons
title: Optical solitons
summary: Pulses that keep their shape by balancing dispersion with the Kerr nonlinearity.
prerequisites:
- optics/nonlinear-optics/kerr-effect
- optics/optics-of-media/optical-dispersion
tags: [optics, nonlinear-optics, solitons, nonlinear-schrodinger-equation, optical-fibers, ultrashort-pulses]
aliases: [solitoni ottici, solitoni temporali, solitoni in fibra ottica]
references:
  - title: Soliton (optics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Soliton_(optics)
    license: CC-BY-SA-4.0
    note: "Hasegawa and Tappert 1973, dark soliton in a fibre 1987, need for anomalous dispersion, periodic higher-order solitons, instability with two transverse dimensions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A short pulse sent along an optical fibre meets two enemies. **Dispersion** makes its colours travel at different speeds, so the pulse becomes longer and longer. The **Kerr effect** leaves its duration alone but shifts its colours: the front becomes redder and the back bluer. Each of them alone alters the pulse.

Together they can cancel. In a fibre where red light travels more slowly than blue, the reddened front is held back and the blue tail catches up. Dispersion, instead of spreading the pulse, squeezes it. For one particular shape, and one particular relation between power and duration, the squeezing exactly compensates the spreading at every instant and at every point. The pulse then travels without changing its shape: it is an **optical soliton**.

## Dispersion as an equation for the envelope

Consider a fibre with a single mode and a single polarization, without losses. The pulse has the carrier frequency $\omega_0$, and its field is an envelope $a$ times $e^{i(\beta_0z-\omega_0t)}$. We scale $a$ so that $|a|^2$ is the power, in watts.

Every component at $\omega = \omega_0+\Omega$ travels with its own propagation constant $\beta(\omega)$. Expand it around the carrier, with $\beta_1 = \dd\beta/\dd\omega$ and $\beta_2 = \dd^2\beta/\dd\omega^2$ calculated at $\omega_0$:

$$
\beta(\omega) \approx \beta_0+\beta_1\Omega+\tfrac12\beta_2\Omega^2 .
$$

$\beta_1$ is the inverse of the [group velocity](../optics-of-media/optical-dispersion.md) $v_g$. It only delays the whole pulse, and we eliminate it by measuring time in a frame that moves with the pulse, $T = t-z/v_g$. What is left is the phase $\tfrac12\beta_2\Omega^2z$:

$$
a(z,T) = \int\tilde a(\Omega)\,e^{i\beta_2\Omega^2z/2-i\Omega T}\,\dd\Omega .
$$

A derivative in $z$ multiplies each component by $i\beta_2\Omega^2/2$, and two derivatives in $T$ multiply it by $-\Omega^2$. Hence

$$
\frac{\partial a}{\partial z} = -\frac{i\beta_2}2\,\frac{\partial^2a}{\partial T^2} .
$$

The coefficient $\beta_2$, in $\mathrm{s^2/m}$, is the change of $1/v_g$ per unit of angular frequency. Since $1/v_g$ changes by $D$ per unit wavelength, and $\dd\lambda/\dd\omega = -\lambda^2/(2\pi c)$,

$$
\beta_2 = -\frac{\lambda^2}{2\pi c}\,D .
$$

For $D>0$, that is $\beta_2<0$, longer wavelengths are slower. This is called *anomalous* group-velocity dispersion, and standard silica fibres have it at wavelengths beyond about $1.3\unit{\mu m}$.

## The nonlinear Schrödinger equation

The [Kerr effect](kerr-effect.md) adds a phase that grows with the local power: $\partial a/\partial z = i\gamma|a|^2a$, with $\gamma = 2\pi n_2/(\lambda A_\text{eff})$ in $\mathrm{W^{-1}\,m^{-1}}$. Over a short distance $\dd z$ both changes are small and simply add:

$$
\frac{\partial a}{\partial z} = -\frac{i\beta_2}2\,\frac{\partial^2a}{\partial T^2}+i\gamma|a|^2a .
$$

This is the **nonlinear Schrödinger equation**. Compared with the [Schrödinger equation](../../differential-equations/partial-differential-equations/schrodinger-equation-as-a-pde.md) of a particle, distance and time have exchanged roles. For $\beta_2<0$ the power acts as an attractive potential, a well that the pulse digs for itself and in which it stays trapped.

Two lengths measure the strength of the terms, for a pulse of duration $T_0$ and peak power $P_0$:

$$
L_D = \frac{T_0^2}{|\beta_2|}, \qquad L_\text{NL} = \frac1{\gamma P_0} .
$$

Over the **dispersion length** $L_D$ dispersion alone would change the pulse appreciably. Over the **nonlinear length** the peak gains a nonlinear phase of 1 radian. If they are comparable, the two effects compete.

## The fundamental soliton

We look for a solution whose power does not depend on $z$, so that only a phase common to the whole pulse grows. Take $\beta_2 = -|\beta_2|$ and try

$$
a = \sqrt{P_0}\,\operatorname{sech}\left(\frac T{T_0}\right)e^{iqz}, \qquad \operatorname{sech}x = \frac1{\cosh x} = \frac2{e^x+e^{-x}} ,
$$

with an unknown constant $q$. We need the second derivative. With $s = \operatorname{sech}x$, $s' = -s\tanh x$ and

$$
s'' = s\tanh^2x-s\,\operatorname{sech}^2x = s(1-2s^2) ,
$$

because $\tanh^2x = 1-s^2$. Insert this in the equation and divide by $ia$:

$$
q = \frac{|\beta_2|}{2T_0^2}\,(1-2s^2)+\gamma P_0s^2 .
$$

The left side is a constant, while $s^2$ varies along the pulse. So the terms in $s^2$ must cancel, and the constant terms must agree:

$$
\gamma P_0 = \frac{|\beta_2|}{T_0^2}, \qquad q = \frac{|\beta_2|}{2T_0^2} = \frac{\gamma P_0}2 .
$$

The first condition is $L_D = L_\text{NL}$. It shows the balance point by point. At the peak the nonlinear phase is largest, and dispersion gives a phase of opposite sign. In the wings there is almost no nonlinear phase, and dispersion supplies the common value $q$. All parts of the pulse advance in phase together, so no chirp ever forms.

**A family of pulses.** The duration can be chosen, and the peak power follows as $1/T_0^2$. The energy is

$$
W = \int P_0\operatorname{sech}^2\frac T{T_0}\,\dd T = 2P_0T_0 = \frac{2|\beta_2|}{\gamma T_0} .
$$

A soliton with twice the energy is half as long and has four times the peak power. The full width at half maximum of the power is $\tau_\text{p} = 2\ln(1+\sqrt2)\,T_0 = 1.763\,T_0$.

![Computed evolution of a sech pulse in a lossless fibre with anomalous dispersion. Each curve is the power against time, and distance increases upwards. Left: with dispersion alone the pulse spreads and its peak falls. Centre: with the soliton power, N = 1, it does not change. Right: with four times that power, N = 2, it contracts, grows side lobes and returns to its initial shape after π/2 dispersion lengths. Each panel is scaled to its own highest peak.](../../../figures/optics/nonlinear-optics/soliton-propagation.svg)

## Other powers: robustness and higher orders

Real pulses never have exactly the right shape and power. The **soliton order** $N$ tells what happens:

$$
N^2 = \frac{L_D}{L_\text{NL}} = \frac{\gamma P_0T_0^2}{|\beta_2|} .
$$

The nonlinear Schrödinger equation can be solved exactly by a method called inverse scattering. We quote the results for an input $\operatorname{sech}(T/T_0)$ without chirp.

- **$N<\frac12$:** no soliton forms, and the pulse disperses.
- **$\frac12<N<\frac32$:** one fundamental soliton emerges. Its duration is $T_0/(2N-1)$, and it carries the energy fraction $(2N-1)/N^2$. The rest is shed as a weak, spreading wave. For $N = 1.2$ the final duration is $0.71\,T_0$ and $97\%$ of the energy remains. The soliton corrects the errors of the input by itself.
- **$N = 2, 3, \dots$:** a **higher-order soliton**. The pulse contracts, may split, and recovers its initial shape periodically, after $z_0 = \frac\pi2L_D$. For $N = 2$ the peak power becomes four times the initial one at $z_0/2$.

Two neighbouring solitons also act on each other through the overlap of their tails. In phase they attract, in opposite phase they repel.

**Dark solitons.** For $\beta_2>0$ the same calculation with $\tanh$ in place of $\operatorname{sech}$ gives $a = \sqrt{P_0}\tanh(T/T_0)\,e^{i\gamma P_0z}$, with $\gamma P_0 = \beta_2/T_0^2$. It is a dip that travels unchanged in a continuous background.

## Worked example: a telecommunication fibre

At $\lambda = 1550\unit{nm}$ a standard fibre has about $D = 17\unit{ps/(nm\,km)} = 1.7\times10^{-5}\unit{s/m^2}$ and $\gamma = 1.3\times10^{-3}\unit{W^{-1}\,m^{-1}}$.

**Dispersion.** $\beta_2 = -(1.55\times10^{-6})^2\times1.7\times10^{-5}/(2\pi c) = -2.17\times10^{-26}\unit{s^2/m}$, or $-21.7\unit{ps^2/km}$.

**A 10 ps pulse.** $T_0 = 10/1.763 = 5.67\unit{ps}$. The soliton power is $P_0 = |\beta_2|/(\gamma T_0^2) = 0.52\unit W$ and the energy $W = 5.9\unit{pJ}$. The lengths are $L_D = 1.48\unit{km}$ and $z_0 = 2.33\unit{km}$. A weak pulse of the same shape would be $49\unit{ps}$ long after $10\unit{km}$. Without losses the soliton would stay at $10\unit{ps}$.

**How small is the cause?** With $n_2 = 2.6\times10^{-20}\unit{m^2/W}$ and $A_\text{eff} = 80\unit{\mu m^2}$, the index at the peak rises by $1.7\times10^{-10}$. It is enough because the light travels over kilometres, that is, over billions of wavelengths.

**Shorter pulses.** For $1\unit{ps}$ the power is $52\unit W$ and $L_D = 15\unit m$. For $100\unit{fs}$ it would be $5.2\unit{kW}$ and $15\unit{cm}$, but there the simple equation begins to fail.

**Losses.** At $0.20\unit{dB/km}$ the energy falls by a factor $\mathrm e$ in $21.7\unit{km}$, many times $L_D$ for the $10\unit{ps}$ pulse. The soliton then adapts slowly. Its duration grows roughly as $1/W$ to preserve the balance. After $10\unit{km}$, with $63\%$ of the energy left, a numerical solution gives $15\unit{ps}$, still far less than the $49\unit{ps}$ of the weak pulse. Over longer distances amplifiers must restore the energy.

## Checks and limiting cases

- **Dimensions.** $|\beta_2|/T_0^2$ is in $\mathrm{m^{-1}}$, like $\gamma P_0$.
- **No nonlinearity.** For $\gamma\to0$ the required power goes to infinity, so no soliton exists.
- **No dispersion.** For $\beta_2\to0$ the power goes to zero. Any stronger pulse is dominated by self-phase modulation.
- **Sign.** For $\beta_2>0$ the condition would need a negative $P_0$. With $n_2>0$, bright solitons require anomalous dispersion.

## Common mistakes and limits

- **Thinking that the Kerr effect shortens the pulse.** Alone it changes only the spectrum. The compression comes from dispersion acting on the new frequencies.
- **Believing that the pulse has no dispersion.** Dispersion is always there; it is compensated.
- **Increasing the power to improve a soliton.** Power and duration are tied. More power gives a shorter soliton or a higher-order one.
- **Mixing $T_0$ and $\tau_\text{p}$.** The factor $1.763$ enters the power squared, as $3.1$.
- **Applying the equation to very short pulses.** Below roughly a picosecond the delayed response of the glass gradually shifts the soliton toward the red, and the next term of $\beta(\omega)$ makes higher-order solitons break up.
- **Extending the theory to beams.** In space, diffraction plays the role of dispersion. In a planar guide the same equation holds. In a beam with two transverse dimensions the balance is unstable, as shown for [self-focusing](kerr-effect.md).

## Connections

The page joins the group velocity and the parameter $D$ of [optical dispersion](../optics-of-media/optical-dispersion.md) with the self-phase modulation of the [Kerr effect](kerr-effect.md). Akira Hasegawa and Frederick Tappert proposed fibre solitons in 1973, and Linn Mollenauer and colleagues observed them in 1980; dark solitons followed in 1987. In *mode-locking*, a similar balance forms the pulses of many femtosecond lasers. [Solitons](../../quantum-field-theory/non-perturbative-solutions/solitons.md) of other equations also arise from a balance between spreading and nonlinearity, though not always for the same reasons.
