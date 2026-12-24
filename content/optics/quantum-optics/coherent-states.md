---
id: optics/quantum-optics/coherent-states
title: Coherent states
summary: Minimum-uncertainty states of the field that most closely resemble classical light, with Poissonian photon statistics.
prerequisites: [optics/quantum-optics/fock-states]
tags: [quantum-optics, coherent-states, poisson-statistics, minimum-uncertainty, laser-light, displacement-operator]
aliases: [stati coerenti, stati di Glauber]
references:
  - title: "Coherent state"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Coherent_state"
    license: "CC-BY-SA-4.0"
    note: "Eigenstate of the annihilation operator, Poissonian photon number with variance equal to mean, minimum uncertainty, displaced vacuum, non-orthogonality; Schrödinger 1926, Glauber 1963. Prose only."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The [number states](fock-states.md) are a strange kind of light: the energy is exact, the phase does not exist, and the mean field is always zero. But the field of a radio transmitter or a laser does oscillate, with an amplitude and a phase that can be measured. Which quantum state describes it?

It must be a superposition of different photon numbers, since a phase needs a spread of numbers. Among all superpositions one family stands out: the **coherent states**. The picture to keep in mind is the vacuum moved to another place. In the vacuum the field fluctuates around zero, equally in all directions of the plane of cosine and sine amplitudes. In a coherent state it fluctuates in exactly the same way, around a value that oscillates like a classical wave. Schrödinger found such wave packets for the harmonic oscillator in 1926, and Roy Glauber made them the basis of the quantum theory of optical coherence in 1963.

## Definition

Let $a$ be the annihilation operator of one mode of angular frequency $\omega$, and $|n\rangle$ its number states. A coherent state $|\alpha\rangle$ is a normalized eigenstate of $a$:

$$
a|\alpha\rangle = \alpha|\alpha\rangle .
$$

The eigenvalue $\alpha = |\alpha|e^{i\varphi}$ is a dimensionless complex number, and any value is allowed, since $a$ is not Hermitian. The physical content is that removing a photon leaves the state unchanged.

**Expansion in number states.** Write $|\alpha\rangle = \sum_nc_n|n\rangle$. Since $a|n\rangle = \sqrt n\,|n-1\rangle$, the coefficient of $|n\rangle$ in $a|\alpha\rangle$ is $\sqrt{n+1}\,c_{n+1}$. It must equal $\alpha c_n$, so

$$
c_{n+1} = \frac{\alpha}{\sqrt{n+1}}\,c_n \quad\Rightarrow\quad c_n = \frac{\alpha^n}{\sqrt{n!}}\,c_0 .
$$

Normalization requires $|c_0|^2\sum_n|\alpha|^{2n}/n! = |c_0|^2e^{|\alpha|^2} = 1$. Choosing $c_0$ real and positive,

$$
|\alpha\rangle = e^{-|\alpha|^2/2}\sum_{n=0}^\infty\frac{\alpha^n}{\sqrt{n!}}\,|n\rangle .
$$

For $\alpha = 0$ this is the vacuum, the only state that is both a number state and a coherent state.

## Photon statistics

The probability of finding $n$ photons is

$$
P(n) = |c_n|^2 = e^{-\bar n}\,\frac{\bar n^{\,n}}{n!}, \qquad \bar n = |\alpha|^2 .
$$

This is a [Poisson distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md), the law of independent events at a constant average rate. The mean follows directly from the definition: $\langle a^\dagger a\rangle = \alpha^*\alpha$. For the variance, use $\hat n^2 = a^\dagger aa^\dagger a = a^\dagger a^\dagger aa + a^\dagger a$, so that $\langle\hat n^2\rangle = |\alpha|^4 + |\alpha|^2$, and

$$
(\Delta n)^2 = \langle\hat n^2\rangle - \langle\hat n\rangle^2 = \bar n, \qquad \frac{\Delta n}{\bar n} = \frac{1}{\sqrt{\bar n}} .
$$

The relative fluctuation vanishes for strong light. In a detector it appears as **shot noise**. The correlation at a beam splitter, defined for number states, is $g^{(2)} = \langle a^\dagger a^\dagger aa\rangle/\bar n^2 = 1$: clicks on the two sides are independent, exactly the limit reached by a classical wave of constant intensity.

## The field

**Time evolution.** Each number state acquires the phase $e^{-i(n+1/2)\omega t}$. Combining $e^{-in\omega t}$ with $\alpha^n$,

$$
|\psi(t)\rangle = e^{-i\omega t/2}\,\left|\alpha e^{-i\omega t}\right\rangle .
$$

A coherent state remains coherent. Its label moves on a circle, like the point that represents a classical oscillator.

**Mean field.** With the quadratures $X_1 = \tfrac12(a+a^\dagger)$ and $X_2 = \tfrac1{2i}(a-a^\dagger)$, the definition gives at once $\langle X_1\rangle = \mathrm{Re}\,\alpha$ and $\langle X_2\rangle = \mathrm{Im}\,\alpha$. The field of a standing wave, $E_x = 2\mathcal E_0(X_1\cos\omega t + X_2\sin\omega t)\sin kz$, has the mean

$$
\langle E_x(z,t)\rangle = 2\mathcal E_0|\alpha|\cos(\omega t - \varphi)\sin kz .
$$

This is the classical wave with amplitude $2\mathcal E_0|\alpha|$ and phase $\varphi$. Here $\mathcal E_0 = \sqrt{\hbar\omega/(\varepsilon_0V)}$, in $\mathrm{V/m}$, is the vacuum field.

**Noise.** For the square of $X_1$, bring the creation operators to the left with $aa^\dagger = a^\dagger a + 1$:

$$
\langle X_1^2\rangle = \tfrac14\langle a^2 + a^{\dagger2} + 2a^\dagger a + 1\rangle = \tfrac14\left[(\alpha+\alpha^*)^2 + 1\right] = \langle X_1\rangle^2 + \tfrac14 .
$$

The same holds for $X_2$, so for every $\alpha$

$$
\Delta X_1 = \Delta X_2 = \tfrac12 .
$$

From $[X_1,X_2] = i/2$ the uncertainty relation is $\Delta X_1\Delta X_2 \ge \tfrac14$. Coherent states reach the minimum, with equal noise in the two quadratures. The noise of the field, $\mathcal E_0|\sin kz|$, is that of the vacuum, whatever the amplitude.

![A coherent state with 9 photons on average. Left: in the plane of the two quadratures it is a disc of noise displaced from the origin; the vacuum has the same disc, centred. Middle: the field at an antinode against time, in units of twice the vacuum field; the band is one standard deviation on each side and has constant width. Right: the photon number follows a Poisson distribution (bars), much narrower than that of a single mode of thermal light with the same mean (dots).](../../../figures/optics/quantum-optics/coherent-state-field-and-counts.svg)

**Phase.** Seen from the origin, the disc of radius $\tfrac12$ at distance $\sqrt{\bar n}$ covers an angle of about

$$
\Delta\varphi \approx \frac{1}{2\sqrt{\bar n}} \qquad (\bar n \gg 1),
$$

so that $\Delta n\,\Delta\varphi \approx \tfrac12$. As the light becomes stronger, amplitude and phase are both relatively better defined, and the wave approaches a classical one.

## How a coherent state is produced

Consider a mode that starts in the vacuum and is driven by a *classical* oscillating current, one whose motion is not affected by the field. The coupling is linear in the field. Keeping it in the general form,

$$
H = \hbar\omega\left(a^\dagger a + \tfrac12\right) + \hbar\left[f(t)\,a^\dagger + f^*(t)\,a\right] ,
$$

where $f(t)$, in $\mathrm{s^{-1}}$, is a function proportional to the current. In the Heisenberg picture, in which operators carry the time dependence, $\dot a = \tfrac i\hbar[H,a]$. With $[a^\dagger a,a] = -a$ and $[a^\dagger,a] = -1$,

$$
\dot a = -i\omega a - if(t) \quad\Rightarrow\quad a(t) = a(0)\,e^{-i\omega t} + \alpha(t), \qquad \alpha(t) = -i\int_0^tf(t')\,e^{-i\omega(t-t')}\,\dd t' .
$$

Differentiating confirms the solution. Acting on the vacuum, $a(0)|0\rangle = 0$, and so $a(t)|0\rangle = \alpha(t)|0\rangle$. The state at time $t$ is an eigenstate of $a$ with the eigenvalue $\alpha(t)$, a coherent state, and $\alpha(t)$ is just the amplitude of a classical oscillator under the same force.

Apart from a phase factor, the evolution from the vacuum is the action of the **displacement operator**: $|\alpha\rangle = D(\alpha)|0\rangle$, with

$$
D(\alpha) = e^{\alpha a^\dagger - \alpha^*a}, \qquad D^\dagger(\alpha)\,a\,D(\alpha) = a + \alpha .
$$

The second relation holds because $[a,\alpha a^\dagger - \alpha^*a] = \alpha$ is a number, so the series of nested commutators stops after one term. It justifies the image of the displaced vacuum.

**Losses.** A mirror of power transmission $\eta$ mixes the mode with a vacuum mode $b$: $a \to \sqrt\eta\,a + \sqrt{1-\eta}\,b$, apart from phases. Applied to $|\alpha\rangle|0\rangle$, this gives $\sqrt\eta\,\alpha$ times the same state. So attenuated coherent light is still coherent, only weaker. A number state, by contrast, is degraded by the first loss.

## Not orthogonal

Two coherent states are never perfectly distinguishable. From the expansion,

$$
\langle\alpha|\beta\rangle = e^{-|\alpha|^2/2-|\beta|^2/2}\sum_n\frac{(\alpha^*\beta)^n}{n!} = e^{-|\alpha|^2/2-|\beta|^2/2+\alpha^*\beta}, \qquad |\langle\alpha|\beta\rangle|^2 = e^{-|\alpha-\beta|^2} .
$$

The overlap is negligible once the discs are well separated: for $|\alpha-\beta| = 3$ it is $1.2\times10^{-4}$.

## Worked examples

**A laser pointer.** A beam of $1.0\unit{mW}$ at $632.8\unit{nm}$ carries $3.2\times10^{15}$ photons per second. In $1\unit{ns}$ there are on average $\bar n = 3.2\times10^6$. If the light is in a coherent state, $\Delta n = 1.8\times10^3$, a relative fluctuation of $5.6\times10^{-4}$, and $\Delta\varphi = 2.8\times10^{-4}\unit{rad}$. Real lasers often have additional noise.

**A weak pulse.** Attenuate a pulse to $\bar n = 0.10$. Then $P(0) = 0.905$, $P(1) = 0.0905$, and the probability of two or more is $0.0047$. Of the pulses that are not empty, $4.9\%$ contain more than one photon. Attenuation makes multiple photons rare, but never gives a single-photon state.

**In the cavity** of the previous pages, with $\mathcal E_0 = 1.77\unit{V/m}$, $\alpha = 3$ gives a mean field of amplitude $10.6\unit{V/m}$ at an antinode, with a noise of $1.77\unit{V/m}$.

## Checks and limiting cases

- **Energy.** $\langle H\rangle = \hbar\omega(\bar n + \tfrac12)$: the classical energy of the wave plus that of the vacuum.
- **Weak field.** For $|\alpha| \ll 1$, $|\alpha\rangle \approx |0\rangle + \alpha|1\rangle$.
- **Classical limit.** For $\hbar \to 0$ at fixed energy, $\bar n \to \infty$ and $\mathcal E_0 \to 0$: the noise disappears and the amplitude $2\mathcal E_0\sqrt{\bar n}$ stays finite.

## Common mistakes and limits

- **Thinking that Poisson statistics prove a coherent state.** They say nothing of the phase. A random mixture of all phases with the same $|\alpha|$ has the same $P(n)$.
- **Saying that a laser emits exactly $|\alpha\rangle$.** Far above threshold an ideal laser is well described by a coherent state with a phase that drifts slowly and is not known in advance. This is a model.
- **Confusing thermal and coherent light.** One mode of thermal light has $P(n) = \bar n^{\,n}/(1+\bar n)^{n+1}$, with the most probable number always zero and $g^{(2)} = 2$.
- **Looking for eigenstates of $a^\dagger$.** There are none: adding a photon always removes the lowest number present.
- **Taking coherent states as the least noisy light.** Their product of uncertainties is minimal, but one quadrature can be made quieter at the expense of the other.

## Connections

The page superposes the [Fock states](fock-states.md) to recover the oscillating wave of classical optics. *Squeezed states* deform the disc into an ellipse. *Photodetection* derives the statistics of the counts, and *photon correlations* uses $g^{(2)} = 1$ as the dividing line between bunched and antibunched light.
