---
id: quantum-mechanics/origins/compton-scattering
title: Compton scattering
summary: Scattering of an X-ray photon off a free electron, with a wavelength shift that demonstrates photon momentum.
prerequisites:
  - quantum-mechanics/origins/photoelectric-effect
tags: [quantum-mechanics, photon, scattering, x-rays]
aliases: [effetto Compton, diffusione Compton]
references:
  - title: Compton scattering
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Compton_scattering
    license: CC-BY-SA-4.0
    note: Checked the 1923 paper, the 1927 Nobel Prize, the photon energy of about 17 keV, the Compton wavelength, the unshifted line and the range of the shift.
  - title: BKS theory
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/BKS_theory
    license: CC-BY-SA-4.0
    note: Checked the 1924 proposal of statistical energy conservation and the 1925 coincidence experiments of Bothe-Geiger and Compton-Simon.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

When X-rays pass through matter, some of them are deflected, and part of the deflected radiation has a longer wavelength than the original. The increase depends on the angle of deflection and on nothing else: not on the material, nor on the initial wavelength. Arthur Compton explained this in 1923 by treating the process as a collision between two particles, a photon and an electron. The photon loses energy and momentum to the electron, exactly as one billiard ball does to another, and a photon with less energy has a longer wavelength.

## The idea in words

The [photoelectric effect](photoelectric-effect.md) shows that light of frequency $f$ is absorbed in quanta of energy $hf$, where $h$ is the Planck constant. If a photon is a real particle it should also carry momentum. Special relativity fixes how much: for anything that moves at the speed of light $c$, the momentum is the energy divided by $c$.

Now let the photon hit an electron at rest. The electron recoils, so it gains kinetic energy, and this energy must come from the photon. The photon leaves with a lower frequency. A glancing collision transfers little, and a head-on collision, in which the photon bounces straight back, transfers the most.

A classical wave gives a different answer. It would shake the electron at its own frequency $f$, and an electron oscillating at $f$ radiates at $f$. For a weak wave the scattered light should have the same wavelength as the incoming light.

## Precise statement

Let a photon of wavelength $\lambda$ hit a free electron at rest. Let $\theta$ be the **scattering angle**, between the photon's directions before and after, and let $\lambda'$ be the wavelength afterwards. Then
$$
\lambda' - \lambda = \frac{h}{m_\text{e}c}\,(1-\cos\theta)
$$
Here $m_\text{e} = 9.109\times10^{-31}\unit{kg}$ is the electron mass. The combination
$$
\lambda_\text{C} = \frac{h}{m_\text{e}c} = 2.426\times10^{-12}\unit{m} = 2.426\unit{pm}
$$
is the **Compton wavelength** of the electron. The shift goes from zero in the forward direction ($\theta=0$) to $2\lambda_\text{C} = 4.853\unit{pm}$ for backscattering ($\theta = 180^\circ$).

![Left: the momenta of the incoming photon p, of the photon p′ scattered at θ = 90° and of the electron, drawn to scale for 17.48 keV; the electron recoils at φ = 44.0° and the momenta close a triangle. Right: wavelength shift against scattering angle, from 0 to 4.85 pm, with the values at 45°, 90° and 135° marked; the dashed line at zero is the classical prediction](../../../figures/quantum-mechanics/origins/compton-scattering.svg)

## Derivation

We use conservation of energy and momentum, with relativistic formulas because the recoil can be fast. Two facts are needed.

- A photon has energy $E = hf = hc/\lambda$ and momentum $p = E/c = h/\lambda$.
- An electron of momentum $p_\text{e}$ has total energy $E_\text{e}$ with $E_\text{e}^2 = p_\text{e}^2c^2 + m_\text{e}^2c^4$. At rest this is $m_\text{e}c^2 = 511\unit{keV}$.

Call $p = h/\lambda$ and $p' = h/\lambda'$ the photon's momentum before and after.

**Momentum.** The electron takes what the photon loses, $\vec p_\text{e} = \vec p - \vec p\,'$. Squaring, and using $\vec p\cdot\vec p\,' = pp'\cos\theta$,
$$
p_\text{e}^2 = p^2 + p'^2 - 2pp'\cos\theta
$$

**Energy.** Before the collision the total is $pc + m_\text{e}c^2$, and afterwards it is $p'c + E_\text{e}$. Solving for $E_\text{e}$ and dividing by $c$,
$$
\frac{E_\text{e}}{c} = (p - p') + m_\text{e}c
$$
Square this and replace the left side by $p_\text{e}^2 + m_\text{e}^2c^2$. The term $m_\text{e}^2c^2$ cancels, which leaves
$$
p_\text{e}^2 = (p-p')^2 + 2m_\text{e}c\,(p-p') = p^2 + p'^2 - 2pp' + 2m_\text{e}c\,(p-p')
$$

**Combine.** Setting the two expressions for $p_\text{e}^2$ equal, $p^2 + p'^2$ cancels and
$$
pp'\,(1-\cos\theta) = m_\text{e}c\,(p-p')
$$
Divide both sides by $m_\text{e}c\,pp'$. The right side becomes $1/p' - 1/p$, so
$$
\frac{1}{p'} - \frac{1}{p} = \frac{1-\cos\theta}{m_\text{e}c}
$$
Multiplying by $h$ and using $h/p = \lambda$ gives the stated formula. The electron's unknown energy and direction have been eliminated, which is why only the photon needs to be measured.

**Energy form.** Since $E = pc$, the same relation gives the scattered photon energy
$$
E' = \frac{E}{1 + \dfrac{E}{m_\text{e}c^2}(1-\cos\theta)}
$$
and the electron's kinetic energy is $K = E - E'$.

**Recoil direction.** Let $\varphi$ be the angle between the electron and the incoming photon. The components of momentum give $p_\text{e}\cos\varphi = p - p'\cos\theta$ and $p_\text{e}\sin\varphi = p'\sin\theta$. Dividing them and inserting $p/p' = 1 + (E/m_\text{e}c^2)(1-\cos\theta)$,
$$
\cot\varphi = \frac{p/p' - \cos\theta}{\sin\theta} = \Big(1+\frac{E}{m_\text{e}c^2}\Big)\tan\frac\theta2
$$
where $(1-\cos\theta)/\sin\theta = \tan(\theta/2)$ was used. The electron therefore always goes forward, $\varphi \le 90^\circ$.

## Worked example: molybdenum X-rays

Compton used X-rays of about $17\unit{keV}$. Take the strong molybdenum line at $\lambda = 70.93\unit{pm}$, whose photons have $E = 17.48\unit{keV}$. The formulas give:

| $\theta$ | $\lambda'-\lambda$ (pm) | $\lambda'$ (pm) | $E'$ (keV) | $K$ (keV) | $\varphi$ |
|---|---|---|---|---|---|
| $45^\circ$ | 0.711 | 71.64 | 17.31 | 0.173 | $66.8^\circ$ |
| $90^\circ$ | 2.426 | 73.36 | 16.90 | 0.578 | $44.0^\circ$ |
| $135^\circ$ | 4.142 | 75.07 | 16.52 | 0.964 | $21.8^\circ$ |
| $180^\circ$ | 4.853 | 75.78 | 16.36 | 1.119 | $0^\circ$ |

At $90^\circ$ the wavelength grows by $3.4\%$, easily resolved by diffraction from a crystal. The electron is fairly slow: $0.578\unit{keV}$ is about a thousandth of its rest energy.

Now take the gamma rays of caesium-137, $E = 661.7\unit{keV}$. Backscattering gives $E' = 661.7/(1 + 2\times661.7/511.0) = 184\unit{keV}$, and the electron receives $477\unit{keV}$. The shift in picometres is the same as before, yet the photon has now lost $72\%$ of its energy, because its initial wavelength was only $1.87\unit{pm}$. In a gamma-ray detector, this largest electron energy appears as a sharp drop in the spectrum called the *Compton edge*.

## Checks

**Dimensions.** $h/(m_\text{e}c)$ has units $\mathrm{J\,s/(kg\,m\,s^{-1})}$. With $\mathrm J = \mathrm{kg\,m^2\,s^{-2}}$ this is $\mathrm m$.

**Long wavelengths.** For green light, $\lambda = 500\unit{nm}$, the largest relative shift is $2\lambda_\text{C}/\lambda = 9.7\times10^{-6}$. The classical result, no change of wavelength, is recovered when $\lambda\gg\lambda_\text{C}$, that is when $E\ll m_\text{e}c^2$. This is why X-rays were needed to see the effect.

**High energies.** For $E\gg m_\text{e}c^2$, a backscattered photon has $E'\to m_\text{e}c^2/2 = 255.5\unit{keV}$, whatever its initial energy.

**Heavy target.** Replacing $m_\text{e}$ by a very large mass $M$ sends the shift to zero: a ball thrown at a wall bounces back with its energy unchanged.

## The unshifted line and the limits of the model

The scattered spectrum contains a second peak at the *original* wavelength. It comes from photons that scatter without tearing an electron from its atom. The momentum is then taken up by the whole atom. For a carbon atom, $h/(Mc) = 1.1\times10^{-16}\unit{m}$, some twenty thousand times smaller than $\lambda_\text{C}$, and the shift is invisible.

The derivation assumes a free electron at rest. In real matter electrons are bound and moving. The binding can be ignored when the energy transferred is much larger than the binding energy, as it is for the outer electrons of light atoms. The motion of the electrons spreads the shifted peak over a range of wavelengths around the predicted value.

Conservation laws fix the wavelength at each angle, but not how many photons go to each angle. That distribution needs a dynamical theory; quantum electrodynamics gives it as the Klein-Nishina formula.

## Common mistakes

- **Expecting a constant energy loss.** It is the wavelength shift that is independent of $\lambda$. The energy loss depends strongly on the initial energy.
- **Mixing up the angles.** $\theta$ belongs to the photon and $\varphi$ to the electron.
- **Confusing $\lambda_\text{C}$ with the electron's own wave.** The Compton wavelength is a constant. The *de Broglie wavelength* $h/p_\text{e}$ depends on the electron's momentum.
- **Confusing it with the photoelectric effect.** There the photon disappears and the electron must be bound. Here a photon survives, and the electron may be free.
- **Thinking that photons always lose energy.** That holds for an electron at rest. A fast electron can give energy to a photon, a process called inverse Compton scattering that matters in astrophysics.

## Connections

The effect settled a debate. In 1924 Bohr, Kramers and Slater proposed that energy and momentum are conserved only on average in such processes. In 1925 Bothe and Geiger, and Compton and Simon, detected the scattered photon and the recoiling electron from single events, and found that conservation holds each time. Compton shared the 1927 Nobel Prize in Physics.

The collision is a relativistic version of the [elastic collision](../../mechanics/newtonian-dynamics/elastic-collisions.md), and it rests on the [postulates of special relativity](../../relativity/special-relativity/postulates-of-special-relativity.md). The relation $p = h/\lambda$, tested here for light, is the one that the *de Broglie hypothesis* extends to matter.
