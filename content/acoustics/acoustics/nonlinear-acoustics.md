---
id: acoustics/acoustics/nonlinear-acoustics
title: "Nonlinear acoustics"
summary: "Finite-amplitude sound waves, with waveform distortion, shock formation and harmonic generation."
prerequisites: [acoustics/acoustics/acoustic-wave-equation]
tags: [acoustics, sound, nonlinear-waves, shock-waves, harmonics]
aliases: [acustica non lineare, onde acustiche di ampiezza finita]
references:
  - title: "Nonlinear acoustics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nonlinear_acoustics"
    license: "CC-BY-SA-4.0"
    note: "Parameter B/A from the Taylor series of the pressure-density relation, B/A = 5.2 for water and 0.67 for a monatomic gas, sawtooth distortion, Burgers equation, applications."
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
---
The [acoustic wave equation](acoustic-wave-equation.md) is obtained by dropping every product of small quantities from the equations of a fluid. It predicts that a sound wave of any shape travels at one speed $c_0$ without changing its form. For loud enough sound, or over a long enough path, this is not what happens: the crests of the pressure wave travel slightly faster than the troughs, the waveform leans forward, and a pure tone gradually acquires overtones until it becomes a train of shocks. **Nonlinear acoustics** is the study of these finite-amplitude effects. The picture to keep in mind is a crowd of points on the waveform, each running at its own speed: the higher the pressure at a point, the faster it goes.

## Why the crests travel faster

Consider a plane wave moving towards $+x$ in a fluid with equilibrium density $\rho_0$ and small-signal sound speed $c_0$; let $v$ be the particle velocity and $\rho$ the density. Two effects, both discarded in the linear theory, change the speed at which a given point of the waveform advances.

- **Convection.** Sound travels relative to the fluid, and in a compression the fluid itself moves forwards with velocity $v$. This adds $v$ to the speed.
- **Stiffening.** A compressed fluid is harder to compress further, so the local sound speed $c(\rho) = \sqrt{(\partial p/\partial\rho)_s}$ is larger where the density is larger.

Both effects have the same sign, so a compression (where $v > 0$) outruns a rarefaction (where $v < 0$).

The size of the second effect depends on the equation of state. Expanding the pressure at constant entropy in the relative density change $s = (\rho - \rho_0)/\rho_0$,

$$
p = p_0 + A\,s + \frac{B}{2}\,s^2 + \dots, \qquad A = \rho_0 c_0^2 ,
$$

the dimensionless ratio $B/A$ is the **nonlinearity parameter** of the fluid. Differentiating, $c^2 = \partial p/\partial\rho = (A + B s)/\rho_0 = c_0^2\,(1 + (B/A)\,s)$, so to first order $c = c_0\,(1 + (B/2A)\,s)$. In a forward plane wave $s = v/c_0$ to this order (a result of the linear theory), hence $c = c_0 + (B/2A)\,v$ and

$$
\text{speed of a point of the waveform} = v + c = c_0 + \beta v, \qquad \beta = 1 + \frac{B}{2A}.
$$

The number $\beta$ is the **coefficient of nonlinearity**. For an ideal gas, $p \propto \rho^\gamma$ gives $B/A = \gamma - 1$ and $\beta = (\gamma + 1)/2$: $1.2$ for air ($\gamma = 1.4$), and $B/A = 0.67$ for a monatomic gas. For water $B/A \approx 5.2$, so $\beta \approx 3.6$: in a liquid, stiffening matters more than convection.

## The simple-wave equation

The result above does not need the expansion in $s$. Without viscosity and heat conduction, the exact one-dimensional equations of mass and momentum are

$$
\frac{\partial\rho}{\partial t} + \frac{\partial(\rho v)}{\partial x} = 0, \qquad \frac{\partial v}{\partial t} + v\,\frac{\partial v}{\partial x} + \frac{c^2(\rho)}{\rho}\,\frac{\partial\rho}{\partial x} = 0 ,
$$

where $\partial p/\partial x = c^2\,\partial\rho/\partial x$ was used. Look for a wave travelling in one direction only, in which the velocity is a function of the density alone, $v = V(\rho)$. The mass equation becomes $\partial_t\rho + (V + \rho V')\,\partial_x\rho = 0$, and the momentum equation becomes $V'\,\partial_t\rho + (V V' + c^2/\rho)\,\partial_x\rho = 0$. Substituting $\partial_t\rho$ from the first into the second leaves $\rho V'^2 = c^2/\rho$, that is

$$
\frac{\dd v}{\dd\rho} = \pm\frac{c(\rho)}{\rho} ,
$$

with the plus sign for a wave moving towards $+x$. Putting $\rho V' = c$ back into the mass equation, and multiplying by $V'$, gives

$$
\frac{\partial v}{\partial t} + (v + c)\,\frac{\partial v}{\partial x} = 0 .
$$

This is a first-order equation that the [method of characteristics](../../differential-equations/partial-differential-equations/method-of-characteristics.md) solves at once: $v$ is constant along each line $\dd x/\dd t = v + c$. For an ideal gas, $c = c_0(\rho/\rho_0)^{(\gamma-1)/2}$ and integrating $\dd v = c\,\dd\rho/\rho$ gives $c = c_0 + \tfrac{1}{2}(\gamma - 1)\,v$, so $v + c = c_0 + \beta v$ exactly, with the same $\beta = (\gamma+1)/2$ as before. If the source at $x = 0$ imposes $v(0, t) = f(t)$, the solution is implicit:

$$
v(x, t) = f\!\left(t - \frac{x}{c_0 + \beta v}\right).
$$

Check: as $\beta v/c_0 \to 0$ this is $f(t - x/c_0)$, the undistorted travelling wave of linear acoustics.

## Shock formation distance

Differentiate the implicit solution with respect to $t$, writing $\phi$ for the argument of $f$:

$$
\frac{\partial v}{\partial t} = f'(\phi)\left[1 + \frac{\beta x}{(c_0 + \beta v)^2}\,\frac{\partial v}{\partial t}\right]
\quad\Longrightarrow\quad
\frac{\partial v}{\partial t} = \frac{f'(\phi)}{1 - \beta x f'(\phi)/(c_0 + \beta v)^2} .
$$

The slope of the waveform grows with distance wherever $f' > 0$ and becomes infinite when the denominator vanishes. For a weak wave ($|v| \ll c_0$) this first happens at the point where $f'$ is largest. For a pure tone $f(t) = v_0\sin\omega t$ the largest slope is $\omega v_0$, and the **shock formation distance** is

$$
\bar x = \frac{c_0^2}{\beta\,\omega\,v_0} = \frac{1}{\beta\,\varepsilon\,k}, \qquad \varepsilon = \frac{v_0}{c_0} = \frac{p_0'}{\rho_0 c_0^2}, \quad k = \frac{\omega}{c_0},
$$

where $p_0' = \rho_0 c_0 v_0$ is the pressure amplitude and $\varepsilon$ the **acoustic Mach number**. Dimensional check: $[c_0^2/(\omega v_0)] = [L]^2[T]^{-2}\,/\,([T]^{-1}[L][T]^{-1}) = [L]$. Limiting case: $\varepsilon \to 0$ gives $\bar x \to \infty$, so an infinitely weak wave never steepens. In units of the wavelength $\lambda$, $\bar x/\lambda = 1/(2\pi\beta\varepsilon)$: the distortion is a *cumulative* effect, built up over many wavelengths from a tiny difference in speed.

Beyond $\bar x$ the implicit solution would be multivalued, which is impossible for a velocity. In reality viscosity and heat conduction, negligible elsewhere, become important in the thin steep region and hold it together as a **shock**, across which the pressure jumps and sound energy is turned into heat. At a few times $\bar x$ the wave has become a sawtooth whose amplitude decays with distance even in a fluid with negligible ordinary absorption.

## Harmonic generation

A distorted periodic wave is no longer a pure tone: its [Fourier components](../../mechanics/mechanical-waves/superposition-of-waves.md) at $2\omega, 3\omega, \dots$ have grown at the expense of the fundamental. For a weak wave, expand $1/(c_0 + \beta v) \approx 1/c_0 - \beta v/c_0^2$ in the implicit solution and use the retarded time $\tau = t - x/c_0$ and the dimensionless distance $\sigma = x/\bar x$:

$$
\frac{v}{v_0} = \sin\!\left(\omega\tau + \sigma\,\frac{v}{v_0}\right).
$$

For $\sigma < 1$ the Fourier series of this function is known in closed form (the Fubini solution),

$$
\frac{v}{v_0} = \sum_{n=1}^{\infty} B_n(\sigma)\,\sin(n\omega\tau), \qquad B_n(\sigma) = \frac{2\,J_n(n\sigma)}{n\sigma},
$$

with $J_n$ the [Bessel functions](../../differential-equations/special-functions/bessel-functions.md). Using $J_n(z) \approx (z/2)^n/n!$ for small $z$, the fundamental starts at $B_1 \approx 1 - \sigma^2/8$ and the second harmonic grows linearly, $B_2 \approx \sigma/2$: its amplitude is proportional to the distance travelled and to the *square* of the source amplitude, since $B_2 v_0 = \beta k x\,v_0^2/(2c_0)$. At $\sigma = 1$ the amplitudes are $B_1 = 0.88$, $B_2 = 0.35$, $B_3 = 0.21$.

![Left: one period of a wave that leaves the source as a pure tone, plotted against retarded time at the source (dashed), halfway to the shock distance (dash-dotted) and at the shock distance (solid), where the slope at the zero crossing becomes vertical. Right: amplitudes of the first three harmonics as functions of the distance, from the Fubini solution.](../../../figures/acoustics/acoustics/nonlinear-acoustics-steepening.svg)

Check: before the shock nothing dissipates energy, so the mean square of $v$ over a period must stay the same, which requires $\sum_n B_n^2 = 1$ at every $\sigma < 1$. At $\sigma = 1$ the first three terms give $0.775 + 0.124 + 0.042 = 0.94$; the rest is in the higher harmonics. Energy moves up the spectrum but is not lost until a shock forms.

## Worked examples

**A very loud tone in air.** A $1\unit{kHz}$ plane wave with a level of $140$ dB SPL in air at $20^\circ\mathrm{C}$ ($c_0 = 343\unit{m/s}$, $\rho_0 = 1.21\unit{kg/m^3}$, $\beta = 1.2$). The rms pressure is $20\unit{\mu Pa} \times 10^{140/20} = 200\unit{Pa}$, so $p_0' = 283\unit{Pa}$ and $v_0 = p_0'/(\rho_0 c_0) = 283/415 = 0.68\unit{m/s}$. Then $\varepsilon = 0.68/343 = 2.0 \times 10^{-3}$, $k = 2\pi \cdot 1000/343 = 18.3\unit{m^{-1}}$ and

$$
\bar x = \frac{1}{1.2 \times 2.0\times10^{-3} \times 18.3\unit{m^{-1}}} \approx 23\unit{m},
$$

about $67$ wavelengths. The crest travels only $\beta v_0 \approx 0.8\unit{m/s}$ faster than the zero crossing, $0.24\,\%$ of $c_0$, yet that is enough. At $2.3\unit{m}$ from the source ($\sigma = 0.1$) the second harmonic already has $5\,\%$ of the amplitude of the fundamental.

**Conversation.** At $60$ dB SPL the pressure is $10^4$ times smaller, so $\bar x \approx 2.3 \times 10^{5}\unit{m}$. Long before $230\unit{km}$, spreading and absorption have reduced the wave to nothing: everyday sound is linear, as the prerequisite page concluded.

**Ultrasound in water.** A $1\unit{MHz}$ plane wave of pressure amplitude $1\unit{MPa}$ in water ($\rho_0 = 998\unit{kg/m^3}$, $c_0 = 1481\unit{m/s}$, $\beta = 3.6$): $v_0 = 10^6/(998 \times 1481) = 0.68\unit{m/s}$, $\varepsilon = 4.6\times10^{-4}$, $k = 4.24\times10^{3}\unit{m^{-1}}$, and $\bar x = 1/(3.6 \times 4.6\times10^{-4} \times 4.24\times10^{3}) \approx 0.14\unit{m}$. Here $p_0'$ is ten atmospheres but only $0.05\,\%$ of $\rho_0 c_0^2 = 2.2\unit{GPa}$: a wave can be "small" in the sense of the linear theory and still distort within centimetres, because the wavelength is only $1.5\unit{mm}$.

## Limits of the model and common mistakes

- **The plane, lossless model is an idealisation.** Ordinary absorption grows with frequency, so it removes the harmonics as they are generated; a spherically spreading wave loses amplitude as $1/r$ and steepens more slowly. A shock forms only if nonlinearity wins this competition. The simplest equation containing both nonlinearity and dissipation is the Burgers equation, which adds to the simple-wave equation a term proportional to the second derivative of $v$ with respect to $\tau$; beams also need diffraction.
- **"Nonlinear" does not mean "large compared with atmospheric pressure".** What matters is the distance in units of $\bar x$, as the ultrasound example shows.
- **The wave speed and the particle velocity are different things.** The fluid moves at $v \sim 1\unit{m/s}$ or less; the waveform moves at $c_0 + \beta v$.
- **Convection alone gives the wrong coefficient.** Using $c_0 + v$ instead of $c_0 + \beta v$ underestimates the effect by $20\,\%$ in air and by a factor $3.6$ in water.
- **Superposition fails.** Two waves of frequencies $\omega_1$ and $\omega_2$ generate sum and difference frequencies $\omega_1 \pm \omega_2$, which the linear theory forbids. Solutions can no longer be added.
- **The Fubini series holds only for $\sigma < 1$.** After the shock forms, energy is dissipated and $\sum B_n^2$ falls below one.

## Connections

This page takes over where the [acoustic wave equation](acoustic-wave-equation.md) stops, keeping the second-order terms that page discards; all its relations between $p'$, $v$ and $\rho'$ are the $\varepsilon \to 0$ limit of the ones here. The steepening is the same mechanism by which any first-order nonlinear wave equation develops crossing characteristics. The growth of overtones from a single frequency has a mechanical counterpart in [anharmonic oscillations](../../mechanics/oscillations/anharmonic-oscillations.md). Among the uses of these effects are the sharpening of a sonic boom into an N-shaped pulse, the parametric array, in which two intense high-frequency beams generate a narrow low-frequency beam at their difference frequency, and ultrasound imaging with the harmonics generated in tissue, whose $B/A$ values (about $6$ to $10$) exceed that of water.
