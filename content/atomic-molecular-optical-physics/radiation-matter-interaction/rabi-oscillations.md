---
id: atomic-molecular-optical-physics/radiation-matter-interaction/rabi-oscillations
title: Rabi oscillations
summary: Periodic population transfer between two levels of an atom driven by a resonant field.
prerequisites: [atomic-molecular-optical-physics/radiation-matter-interaction/electric-dipole-transitions]
tags: [rabi-oscillations, two-level-atom, rotating-wave-approximation, detuning, coherent-control]
aliases: [oscillazioni di Rabi]
references:
  - title: Rabi cycle
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Rabi_cycle
    license: CC-BY-SA-4.0
    note: Checked the definition, the Rabi frequency as dipole moment times field amplitude, the generalized frequency with detuning, full transfer only on resonance, and the pi pulse.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Shine a steady laser on an atom, tuned exactly to one of its transitions. One might expect the atom to be lifted to the upper level and to stay there while the light is on. Instead the light first raises it, then brings it down again, then raises it again, in a regular cycle. These **Rabi oscillations**, named after Isidor Isaac Rabi, are what a strong coherent field does to two levels when nothing disturbs them. Interrupting the cycle at a chosen moment leaves the atom in a chosen state, which is how single quantum systems are controlled.

## The idea in words

Two pendulums joined by a weak spring exchange their motion: one stops while the other swings, then the roles are reversed. The two states of a driven atom behave similarly, with the light in the role of the spring. Absorption transfers amplitude from the lower to the upper state, and [stimulated emission](../../optics/lasers/stimulated-emission.md) brings it back.

If the light is slightly off resonance, the two amplitudes drift out of step. The transfer reverses before it is complete, so the oscillation is faster but smaller.

The page on [electric dipole transitions](electric-dipole-transitions.md) treats the field as a weak perturbation, and finds a probability that on resonance grows without limit as $t^2$. Here the two-level problem is solved without assuming that the probability is small.

## Precise statement

Consider two states, $a$ (lower) and $b$ (upper), with $E_b-E_a=\hbar\omega_{ba}$, and a field $\vec E=E_0\,\hat\varepsilon\cos\omega t$ of amplitude $E_0$, polarization $\hat\varepsilon$ and angular frequency $\omega$. Define the **detuning** and the **Rabi frequency**

$$
\Delta=\omega-\omega_{ba},\qquad \Omega=\frac{|\vec d_{ba}\cdot\hat\varepsilon|\,E_0}{\hbar},
$$

both in $\mathrm{s^{-1}}$, where $\vec d_{ba}=\langle b|\vec d|a\rangle$ is the transition dipole moment. The detuning is positive when the light frequency is *above* the atomic one ("blue") and negative when it is below ("red"). If the atom is in $a$ at $t=0$, the probability of finding it in $b$ is

$$
P_b(t)=\frac{\Omega^2}{\Omega'^2}\,\sin^2\!\Big(\frac{\Omega't}{2}\Big),\qquad \Omega'=\sqrt{\Omega^2+\Delta^2},
$$

where $\Omega'$ is the **generalized Rabi frequency**. The result assumes that the light is close to resonance, $\Omega$ and $|\Delta|$ both much smaller than $\omega_{ba}$, that no other level takes part, and that spontaneous emission is negligible during the time considered.

## Derivation

**Equations for the amplitudes.** The interaction is $H'=-\vec d\cdot\vec E$. Its diagonal elements vanish for states of definite parity. The phase of the state $b$ is arbitrary, and we choose it so that $-\vec d_{ba}\cdot\hat\varepsilon\,E_0=+\hbar\Omega$. Write the state as

$$
|\psi(t)\rangle=e^{-iE_at/\hbar}\big[c_a(t)\,|a\rangle+c_b(t)\,e^{-i\omega t}\,|b\rangle\big].
$$

Taking out the factor $e^{-i\omega t}$, at the frequency of the light and not of the atom, is called going to the **rotating frame**. The probability of being in $b$ is $|c_b|^2$. Inserting this state in the Schrödinger equation gives

$$
i\dot c_a=\Omega\cos(\omega t)\,e^{-i\omega t}\,c_b,\qquad
i\dot c_b=-\Delta\,c_b+\Omega\cos(\omega t)\,e^{i\omega t}\,c_a .
$$

**Rotating-wave approximation.** Expand $\cos(\omega t)\,e^{\pm i\omega t}=\tfrac12\big(1+e^{\pm2i\omega t}\big)$. The second term oscillates at twice the optical frequency. The amplitudes change only over times of order $1/\Omega$, during which this term goes through many cycles and averages almost to zero. Dropping it leaves equations with constant coefficients:

$$
i\dot c_a=\tfrac12\Omega\,c_b,\qquad i\dot c_b=-\Delta\,c_b+\tfrac12\Omega\,c_a .
$$

**Solution.** Differentiate the second equation and use the first to eliminate $\dot c_a$:

$$
\ddot c_b-i\Delta\,\dot c_b+\tfrac14\Omega^2\,c_b=0 .
$$

Trying $c_b\propto e^{i\lambda t}$ gives $\lambda^2-\Delta\lambda-\tfrac14\Omega^2=0$, so $\lambda=\tfrac12(\Delta\pm\Omega')$. The initial conditions are $c_b(0)=0$ and, from the second equation, $\dot c_b(0)=-\tfrac{i}{2}\Omega$. They select

$$
c_b(t)=-\,i\,\frac{\Omega}{\Omega'}\,e^{i\Delta t/2}\sin\!\Big(\frac{\Omega't}{2}\Big).
$$

Its squared modulus is the stated $P_b(t)$.

## What the formula says

**On resonance**, $\Delta=0$ and $P_b=\sin^2(\Omega t/2)$. The population is transferred completely at $\Omega t=\pi$, and the atom is back in $a$ at $\Omega t=2\pi$. A pulse of duration $\pi/\Omega$ is a **π pulse**. A **π/2 pulse** lasts half as long and leaves an equal superposition of the two states.

**Off resonance** the largest probability is $\Omega^2/(\Omega^2+\Delta^2)$. It is one half at $|\Delta|=\Omega$. As a function of detuning it is a peak of full width $2\Omega$, so stronger light addresses a wider range of frequencies.

![Left: probability of the upper state against time, in units of 1/Ω. On resonance, solid, it swings between 0 and 1; for a detuning equal to Ω, dashed, it reaches 0.5 and for 2Ω, dotted, 0.2, with faster oscillation. Right: against detuning, the largest probability ever reached, dashed, and the probability after a time π/Ω, solid, which vanishes at a detuning of 1.73 Ω](../../../figures/atomic-molecular-optical-physics/radiation-matter-interaction/rabi-oscillations.svg)

After a pulse of fixed duration $\pi/\Omega$ the probability against detuning is narrower than the envelope. It first vanishes where $\Omega'=2\Omega$, at $|\Delta|=\sqrt3\,\Omega$, because the detuned atom has then completed one full cycle.

## Worked example: a π pulse on sodium

Take the sodium D2 line, $\omega_{ba}=3.197\times10^{15}\unit{s^{-1}}$ ($\lambda=589.2\unit{nm}$). Circularly polarized light can be made to drive one pair of sublevels, those with the largest angular momentum projection, $F=2,m_F=2$ in the ground level and $F=3,m_F=3$ in the upper one ($F$ is the total angular momentum including the nucleus). From this upper state the atom can decay only to the same lower state, so the two form a good two-level system. Here $|\vec d_{ba}\cdot\hat\varepsilon|=2.50\,ea_0=2.12\times10^{-29}\unit{C\,m}$, from a calculated atomic matrix element.

**Rabi frequency.** Let the intensity be $I=100\unit{W/cm^2}=1.0\times10^6\unit{W/m^2}$, and define $E_0$ through $I=\tfrac12\varepsilon_0cE_0^2$. For circular polarization $\hat\varepsilon$ is complex, and the field is the real part of $E_0\,\hat\varepsilon\,e^{-i\omega t}$; the same relation between $I$ and $E_0$ holds. Then $E_0=2.74\times10^4\unit{V/m}$ and

$$
\Omega=\frac{2.12\times10^{-29}\unit{C\,m}\times2.74\times10^{4}\unit{V/m}}{1.055\times10^{-34}\unit{J\,s}}=5.51\times10^9\unit{s^{-1}},
$$

or $\Omega/2\pi=877\unit{MHz}$.

**Pulse length.** The π pulse lasts $\pi/\Omega=0.570\unit{ns}$. The upper level lives $16.2\unit{ns}$, so spontaneous decay is a correction of a few percent at most. The ratio $\Omega/\omega_{ba}=1.7\times10^{-6}$ justifies the rotating-wave approximation.

**Sensitivity.** A pulse $5\,\%$ too long gives $\sin^2(1.05\,\pi/2)=0.994$, a small loss. A detuning of $\Omega/2$ lowers the probability to $0.77$, and $\Delta=\Omega$ to $0.32$. In a gas at $300\unit{K}$ the typical Doppler shift, for a velocity of $329\unit{m/s}$ along the beam, is $0.64\,\Omega$. Different atoms would then oscillate at different rates and the average signal would wash out. Cold atoms avoid the problem.

## Checks

**Dimensions.** $dE_0$ is $\mathrm{C\,m\times V/m=J}$, so $\Omega$ is in $\mathrm{s^{-1}}$.

**Weak field.** For $\Omega\ll|\Delta|$, $\Omega'\to|\Delta|$ and $P_b\to\Omega^2\sin^2(\Delta t/2)/\Delta^2$. This is exactly the first-order probability of the page on dipole transitions. On resonance the first-order result $\Omega^2t^2/4$ agrees with $\sin^2(\Omega t/2)$ only while $\Omega t\ll1$.

**Conservation.** From the two equations, $\frac{\dd}{\dd t}(|c_a|^2+|c_b|^2)=0$, so the probabilities always add to one.

**The approximation itself.** Solving the equations numerically with the fast terms kept, for $\Delta=0$, $\Omega$ and $2\Omega$ over two resonant cycles, changes $P_b$ by at most $0.008$ when $\Omega=0.01\,\omega_{ba}$ and by up to $0.07$ when $\Omega=0.1\,\omega_{ba}$.

## Common mistakes

- **Losing factors of two.** The probability oscillates at the angular frequency $\Omega'$, the amplitude at $\Omega'/2$. Some authors call $\Omega/2$ the Rabi frequency. Check what a "π pulse" means in each text.
- **Taking $\Omega$ as proportional to intensity.** It is proportional to the field, so to $\sqrt I$. Four times the intensity gives twice the frequency.
- **Believing that more light gives more excitation.** After a time $2\pi/\Omega$ on resonance the atom is back in its lower state.
- **Confusing $\Omega$ with $\omega$.** The optical field oscillates about $6\times10^5$ times during one Rabi cycle of the example.
- **Mixing sign conventions for the detuning.** Some texts use $\omega_{ba}-\omega$. Here $P_b$ contains only $\Delta^2$ and does not change, but the phase of $c_b$ does.
- **Looking for the oscillation in ordinary light.** Broadband light has many frequencies with unrelated phases. Its effect is a constant transition rate, as in Einstein's description.

## Limits and connections

Spontaneous emission interrupts the cycle at random. Over times comparable with the lifetime $1/\Gamma$ of the upper level, where $\Gamma$ is its decay rate, the oscillations are damped and the atom settles into a steady mixture. Many cycles are visible before that only if $\Omega\gg\Gamma$. The *optical Bloch equations* describe this, starting from the amplitudes found here.

The same mathematics applies to any two-level system with a coherent drive. A spin one-half in an oscillating magnetic field, as in [magnetic resonance imaging](../../medical-physics/medical-physics/magnetic-resonance-imaging.md), is rotated by π/2 and π pulses. Many gates of a *qubit* and the pulses of *atom interferometry* are timed parts of a Rabi cycle. For light treated as [quantized](../../optics/quantum-optics/field-quantization.md), an atom in a good cavity can exchange a single photon back and forth in the same way.
