---
id: plasma-physics/kinetic-theory-of-plasmas/landau-damping
title: Landau damping
summary: Collisionless damping of plasma waves through resonant energy exchange with particles.
prerequisites: [plasma-physics/kinetic-theory-of-plasmas/vlasov-equation]
tags: [plasma-physics, kinetic-theory, plasma-waves, wave-particle-resonance, dispersion-relation, collisionless]
aliases: [smorzamento di Landau, smorzamento non collisionale]
references:
  - title: Landau damping
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Landau_damping
    license: CC-BY-SA-4.0
    note: Checked Landau 1946, the 1964 experiment of Malmberg and Wharton, the slower/faster particle argument, growth for a positive slope, trapping, Lynden-Bell's analogue and Mouhot and Villani 2011.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Disturb the electrons of a plasma and they oscillate, producing a wave of density and electric field. With no collisions there is no friction, so one might expect the wave to ring for ever. In 1946 Lev Landau showed from the Vlasov equation that it does not: the electric field dies away exponentially even in a perfectly collisionless plasma. Malmberg and Wharton confirmed the effect experimentally in 1964. The damping comes from the electrons that travel at nearly the speed of the wave.

## Surfers on the wave

Let the wave move at phase velocity $v_\text{ph} = \omega/k$. An electron much slower or faster than this sees the electric field flip sign again and again, and on average gains nothing. An electron with $v \approx v_\text{ph}$ stays near the same phase of the wave for a long time, so the field pushes it steadily one way. These are the **resonant** electrons.

Among them, those slightly slower than the wave are on average pulled along and gain energy; those slightly faster are held back and give energy up. Which effect wins depends on how many there are of each. In a Maxwellian plasma the number of electrons falls with speed, so the slower ones are more numerous, and the wave loses energy. Whether the wave is damped therefore depends on the sign of the *slope* of the velocity distribution at $v = v_\text{ph}$. Where the slope is positive, as when a fast beam crosses the plasma, the wave grows instead.

![Left: Maxwellian distribution of electron velocities; around the phase velocity (dashed) there are more slightly slower electrons, which gain energy, than slightly faster ones, which lose it. Right: computed size of a density ripple with wavenumber 0.5 divided by the Debye length, on a logarithmic scale. With the electric field on (solid) it oscillates under an exponentially falling envelope (dashed); with the field off (dotted) it simply mixes away](../../../figures/plasma-physics/kinetic-theory-of-plasmas/landau-damping-resonance.svg)

## Precise statement

Take electrons of mass $m$, charge $-e$ and mean density $n_0$, over a fixed background of ions. Let

$$
g(v) = \frac{e^{-v^2/2v_t^2}}{\sqrt{2\pi}\,v_t},\qquad v_t = \sqrt{\frac{k_BT_e}{m}},\qquad \omega_p = \sqrt{\frac{n_0e^2}{\varepsilon_0 m}},\qquad \lambda_D = \frac{v_t}{\omega_p}
$$

be the velocity distribution along the wave (in $\mathrm{s/m}$), the thermal speed, the plasma frequency (in $\mathrm{rad/s}$) and the [Debye length](../basic-concepts/debye-length.md). A small wave of wavenumber $k$ varies as $e^{ikx - i\omega t}$ with complex frequency $\omega = \omega_r + i\gamma$, so its field amplitude changes as $e^{\gamma t}$. For long waves, $k\lambda_D \ll 1$,

$$
\omega_r^2 \approx \omega_p^2 + 3k^2v_t^2,\qquad
\gamma \approx \frac{\pi}{2}\frac{\omega_p^3}{k^2}\,g'\!\left(\frac{\omega_r}{k}\right)
= -\sqrt{\frac{\pi}{8}}\,\frac{\omega_p}{(k\lambda_D)^3}\,\exp\left(-\frac{1}{2k^2\lambda_D^2} - \frac32\right).
$$

## Derivation

**Step 1: linearize.** Write $f = n_0g(v) + f_1(v,t)\,e^{ikx}$ and $E = E_1(t)\,e^{ikx}$ in the [Vlasov equation](vlasov-equation.md), and drop the product $E_1f_1$ of two small quantities. The acceleration is $-eE/m$, so

$$
\frac{\partial f_1}{\partial t} + ikv\,f_1 = \frac{en_0}{m}\,E_1\,g'(v).
$$

Gauss's law for a density ripple $n_1 = \int f_1\,\dd v$ is $ikE_1 = -en_1/\varepsilon_0$, that is, $E_1 = i e n_1/(\varepsilon_0k)$.

**Step 2: solve for the electrons.** This is a first-order linear equation in time at each $v$. With the integrating factor $e^{ikvt}$,

$$
f_1(v,t) = f_1(v,0)\,e^{-ikvt} + \frac{en_0}{m}\,g'(v)\int_0^t E_1(t-\tau)\,e^{-ikv\tau}\,\dd\tau.
$$

**Step 3: integrate over velocity.** The first term gives the freely streaming ripple $n_\text{free}(t)$ of the prerequisite page, which mixes away. For the second, integrate by parts and use the Gaussian integral:

$$
\int g'(v)\,e^{-ikv\tau}\,\dd v = ik\tau\int g(v)\,e^{-ikv\tau}\,\dd v = ik\tau\,e^{-k^2v_t^2\tau^2/2}.
$$

Insert this and $E_1$. The constants combine as $\frac{en_0}{m}\cdot\frac{ie}{\varepsilon_0k}\cdot ik = -\omega_p^2$, so

$$
n_1(t) = n_\text{free}(t) - \omega_p^2\int_0^t \tau\,e^{-k^2v_t^2\tau^2/2}\,n_1(t-\tau)\,\dd\tau.
$$

This equation can be solved step by step on a computer, which is how the right panel was drawn. The damping appears by itself.

**Step 4: the dispersion relation.** At late times $n_\text{free}$ is gone and the Gaussian has cut off the integral, whose upper limit can be moved to infinity. Try $n_1 \propto e^{-i\omega t}$. It is a solution if

$$
\varepsilon(\omega) \equiv 1 + \omega_p^2\int_0^\infty \tau\,e^{-k^2v_t^2\tau^2/2}\,e^{i\omega\tau}\,\dd\tau = 0.
$$

Thanks to the Gaussian, the integral converges for every complex $\omega$, including damped waves.

**Step 5: weak damping.** Evaluate $\varepsilon = \varepsilon_r + i\varepsilon_i$ at real $\omega \gg kv_t$. For the real part, expand the Gaussian in powers of $k^2v_t^2\tau^2$ and use $\int_0^\infty\tau^ne^{i\omega\tau}\dd\tau = n!/(-i\omega)^{n+1}$, understood as the limit of a vanishing damping factor:

$$
\varepsilon_r \approx 1 - \frac{\omega_p^2}{\omega^2} - \frac{3k^2v_t^2\,\omega_p^2}{\omega^4}.
$$

Setting it to zero, with $\omega \approx \omega_p$ in the small last term, gives $\omega_r^2 \approx \omega_p^2 + 3k^2v_t^2$. The imaginary part can be done exactly. Its integrand $\tau\sin(\omega\tau)\,e^{-k^2v_t^2\tau^2/2}$ is even in $\tau$, so it is half the integral over the whole line, which is minus the $\omega$-derivative of a Gaussian integral:

$$
\varepsilon_i = -\frac{\omega_p^2}{2}\frac{\dd}{\dd\omega}\left[\frac{\sqrt{2\pi}}{kv_t}\,e^{-\omega^2/2k^2v_t^2}\right]
= \sqrt{\frac{\pi}{2}}\,\frac{\omega_p^2\,\omega}{k^3v_t^3}\,e^{-\omega^2/2k^2v_t^2}
= -\frac{\pi\omega_p^2}{k^2}\,g'\!\left(\frac{\omega}{k}\right).
$$

Here the slope at the phase velocity appears, as the surfers suggested. For small $\gamma$, expanding $\varepsilon(\omega_r + i\gamma) = 0$ to first order gives $i\gamma\,\partial\varepsilon_r/\partial\omega + i\varepsilon_i = 0$. With $\partial\varepsilon_r/\partial\omega \approx 2\omega_p^2/\omega_r^3 \approx 2/\omega_p$,

$$
\gamma = -\frac{\varepsilon_i}{\partial\varepsilon_r/\partial\omega} \approx \frac{\pi}{2}\frac{\omega_p^3}{k^2}\,g'\!\left(\frac{\omega_r}{k}\right).
$$

Putting $\omega_r^2/(2k^2v_t^2) = 1/(2k^2\lambda_D^2) + \frac32$ in the exponential, and $\omega_r \approx \omega_p$ elsewhere, gives the explicit formula.

## Worked example

Take $n_0 = 10^{16}\unit{m^{-3}}$ and $k_BT_e = 2\unit{eV}$. Then $\omega_p = 5.64\times10^9\unit{s^{-1}}$, $v_t = 5.93\times10^5\unit{m/s}$ and $\lambda_D = 0.105\unit{mm}$. Solving $\varepsilon(\omega) = 0$ numerically for three wavelengths:

| $k\lambda_D$ | wavelength | $\omega_r/\omega_p$ | $v_\text{ph}/v_t$ | $-\gamma/\omega_p$ | damping time $1/\lvert\gamma\rvert$ |
|---|---|---|---|---|---|
| 0.2 | $3.30\unit{mm}$ | 1.064 | 5.32 | $5.5\times10^{-5}$ | $3.2\unit{\mu s}$ |
| 0.3 | $2.20\unit{mm}$ | 1.160 | 3.87 | $0.0126$ | $14\unit{ns}$ |
| 0.5 | $1.32\unit{mm}$ | 1.416 | 2.83 | $0.153$ | $1.2\unit{ns}$ |

Shortening the wavelength by a factor of 2.5 makes damping almost three thousand times faster, because the phase velocity slides from the nearly empty tail into the populated part of the distribution. At $k\lambda_D = 0.5$ the wave loses $74\%$ of its energy, which goes as $e^{2\gamma t}$, in one period.

The simple formula gives $6.5\times10^{-5}$, $0.020$ and $0.151$ for the three cases. It is good to about $20\%$ in the first and $60\%$ too large in the second. The agreement in the third is accidental: its assumption of weak damping no longer holds there.

## Checks and limits

- **Dimensions.** $\omega_p^3/k^2$ has units $\mathrm{m^2/s^3}$ and $g'$ has $\mathrm{s^2/m^2}$; the product is $\mathrm{s^{-1}}$.
- **Cold plasma.** As $v_t \to 0$, no electrons are resonant: $\gamma \to 0$ and $\omega_r \to \omega_p$, the undamped plasma oscillation.
- **Flat distribution.** If $g' = 0$ at the phase velocity, gains and losses balance and $\gamma = 0$.
- **Independent test.** Fitting the peaks of the computed ripple in the figure gives $\gamma = -0.1533\,\omega_p$ and $\omega_r = 1.415\,\omega_p$, in agreement with the root of $\varepsilon(\omega)$.
- **Small amplitude.** A strong wave traps resonant electrons in its potential troughs, where they bounce at a rate $\omega_b = \sqrt{eE_0k/m}$, with $E_0$ the field amplitude. The linear theory needs $\omega_b \ll |\gamma|$. In the example with $k\lambda_D = 0.3$ this means $E_0 \ll 10\unit{V/m}$.

## Common mistakes

- **Calling it friction.** No entropy is produced. The electric field decays, but $f_1$ does not: it keeps ever finer ripples in velocity, as in the free streaming example, and only rare collisions finally erase them.
- **Thinking the resonant electrons are trapped.** Damping occurs for arbitrarily small waves, in which trapping has no time to happen.
- **Reading the slope as the number of resonant electrons.** A distribution may hold many electrons at $v_\text{ph}$ and still give no damping. The difference between the two sides matters.
- **Solving $\varepsilon = 0$ with a naive velocity integral.** The usual form, $1 = \frac{\omega_p^2}{k^2}\int\frac{g'(v)}{v - \omega/k}\,\dd v$, has a pole on the path and is valid as written only for growing waves. Landau's insight was to treat it as an initial-value problem, as here, which fixes how to continue it to damped ones.
- **Expecting only damping.** The same formula gives growth wherever $g' > 0$.

## Connections

The page solves the [Vlasov equation](vlasov-equation.md) for a small wave; its phase mixing, coupled to the electric field, is the mechanism. The frequency found here is that of *Langmuir waves*, and the growing case is the basis of beam-driven instabilities such as the *two-stream instability*. *Coulomb collisions* describes the slower process that finally makes the damping irreversible. The idea reaches beyond plasmas: Lynden-Bell argued that a similar effect acts among the stars of galaxies. In 2011 Mouhot and Villani proved that damping survives in the full nonlinear equation for small enough and very smooth disturbances of a stable, uniform state.
