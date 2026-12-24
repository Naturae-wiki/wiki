---
id: electromagnetism/radiation/radiation-reaction
title: Radiation reaction
summary: The recoil force on an accelerated charge due to its own emitted radiation, and the Abraham-Lorentz equation.
prerequisites:
- electromagnetism/radiation/larmor-formula
tags: [electromagnetism, radiation, abraham-lorentz-force, self-force, radiation-damping, runaway-solutions]
aliases: [reazione di radiazione, forza di Abraham-Lorentz, smorzamento per irraggiamento]
references:
  - title: "Abraham–Lorentz force"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Abraham%E2%80%93Lorentz_force"
    license: "CC-BY-SA-4.0"
    note: "Force proportional to charge squared times jerk, derivation from Larmor's formula over a period, runaways, pre-acceleration, Landau-Lifshitz approximation. Value of tau not checked."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Shake a charged ball and it radiates. The energy it sends out has to come from somewhere, so your hand must do a little more work than for a neutral ball of the same mass. You feel an extra resistance. Something must be pushing back on the charge, and the only thing available is its own electromagnetic field.

This push is the **radiation reaction**. For everyday charges it is tiny, and it is usually enough to compute the motion first and the radiation afterwards. But it explains why an excited oscillator dies out, and why the light it emits is not perfectly monochromatic. It also leads to one of the strangest equations of classical physics, one that, taken literally, predicts charges that accelerate themselves for ever. We derive the force from the energy balance, see what goes wrong, and find the form that can be used safely.

## The force from the energy balance

A charge $q$ of mass $m$ moves with speed much less than $c$. Its velocity is $\vec v$ and its acceleration $\vec a$. The [Larmor formula](larmor-formula.md) gives the radiated power

$$
P = \frac{q^2a^2}{6\pi\varepsilon_0c^3} = m\tau a^2,\qquad \tau = \frac{q^2}{6\pi\varepsilon_0mc^3}
$$

The constant $\tau$ collects everything about the particle. It is a time; for an electron $\tau = 6.27\times10^{-24}\unit s$. Light covers in it $1.9\times10^{-15}\unit m$, two thirds of the classical electron radius.

We look for a force $\vec F_\text{rad}$ whose work accounts for the loss. It would be too much to ask this at each instant, because the field that travels with the charge also stores energy, which can be lent and returned. We ask it over an interval from $t_1$ to $t_2$ such that the charge is in the same state at both ends, for example one period of a periodic motion:

$$
\int_{t_1}^{t_2}\vec F_\text{rad}\cdot\vec v\,\dd t = -m\tau\int_{t_1}^{t_2}\vec a\cdot\frac{\dd\vec v}{\dd t}\,\dd t
$$

Integrate the right side by parts:

$$
-m\tau\Big[\vec a\cdot\vec v\Big]_{t_1}^{t_2} + m\tau\int_{t_1}^{t_2}\dot{\vec a}\cdot\vec v\,\dd t
$$

The boundary term vanishes, since $\vec a\cdot\vec v$ has the same value at both ends. The balance is satisfied if

$$
\vec F_\text{rad} = m\tau\,\dot{\vec a} = \frac{q^2}{6\pi\varepsilon_0c^3}\,\dot{\vec a}
$$

This is the **Abraham-Lorentz force**. It is proportional to the *rate of change of the acceleration*. The argument shows only that this force is sufficient, not that it is the only one possible: a force that does no work on average could be added. A direct calculation settles the matter. Take a small charged spherical shell of radius $R$ and add up the forces that its parts exert on one another, with the delay due to the finite speed of light. For slow motion the result, quoted here without proof, is

$$
\vec F_\text{self} = -\frac{q^2}{6\pi\varepsilon_0c^2R}\,\vec a + \frac{q^2}{6\pi\varepsilon_0c^3}\,\dot{\vec a} + \dots
$$

where the omitted terms vanish as $R \to 0$. The first term acts like an additional mass, the inertia of the field. It is counted in the measured $m$. The second does not depend on $R$, and is the force just found.

## The equation of motion and its troubles

With an external force $\vec F$, Newton's law becomes the **Abraham-Lorentz equation**

$$
m\vec a = \vec F + m\tau\,\dot{\vec a}
$$

The extra term is small, but it changes the character of the equation. It now contains the third derivative of position, so position and velocity at the start no longer fix the motion: one must also give the acceleration.

**Runaway.** Without external force $\vec a = \tau\dot{\vec a}$, with the solution

$$
\vec a = \vec a_0\,e^{t/\tau}
$$

Unless $\vec a_0 = 0$, a free charge accelerates itself without limit, by a factor $e$ every $6\times10^{-24}\unit s$ for an electron. Nothing of the kind happens.

**Pre-acceleration.** One can reject these solutions by demanding that $\vec a$ stay bounded in the distant future. Multiply the equation by $e^{-t/\tau}$ to get $\frac{\dd}{\dd t}(\vec a\,e^{-t/\tau}) = -\vec F e^{-t/\tau}/m\tau$, and integrate from $t$ to infinity:

$$
\vec a(t) = \frac{1}{m\tau}\int_t^\infty\vec F(t')\,e^{-(t' - t)/\tau}\,\dd t'
$$

The acceleration now depends on the force in the *future*, over a time of order $\tau$. For a force $F$ that acts from $0$ to $T$, the charge begins to move before it is pushed: for $t < 0$, $a = (F/m)(1 - e^{-T/\tau})\,e^{t/\tau}$.

Both diseases live on the time scale $\tau$. For an electron, quantum effects appear already at times of about $\hbar/mc^2 = 1.3\times10^{-21}\unit s$, two hundred times longer. The equation misbehaves only where classical physics no longer applies.

![Left: acceleration of a charge under a force that is constant from t = 0 to 5 (time in units of tau) and zero otherwise. Without radiation reaction the acceleration follows the force (thin line). The bounded solution of the Abraham-Lorentz equation (solid) starts before the force; the solution without acceleration until t = 0 (dashed) runs away. Right: free oscillation of a charge on a spring, computed with the damping exaggerated to omega tau = 0.05, and its envelope](../../../figures/electromagnetism/radiation/runaway-and-damped-oscillator.svg)

## The form to use: reduction of order

If the force changes slowly over the time $\tau$, radiation reaction is a small correction. To leading order $\vec a = \vec F/m$, and this may be put into the small term:

$$
m\vec a \approx \vec F + \tau\,\frac{\dd\vec F}{\dd t}
$$

where $\dd\vec F/\dd t$ is the rate of change along the path of the particle. This is the low-speed form of the **Landau-Lifshitz equation**. It contains no derivative of the acceleration, needs only the initial position and velocity, and has neither runaways nor pre-acceleration. The error is of relative order $(\omega\tau)^2$ for a force of angular frequency $\omega$: a sinusoidal force, written as $e^{-i\omega t}$, gives $1 - i\omega\tau$ in place of the exact factor $1/(1 + i\omega\tau)$. For visible light $\omega\tau \approx 2\times10^{-8}$.

## Worked examples

**A charge on a spring.** With $\vec F = -m\omega_0^2\vec x$ the reduced equation is

$$
\ddot{\vec x} + \Gamma\dot{\vec x} + \omega_0^2\vec x = 0,\qquad \Gamma = \tau\omega_0^2
$$

This is an ordinary damped oscillator. Its amplitude falls as $e^{-\Gamma t/2}$ and its energy as $e^{-\Gamma t}$. For an electron that oscillates at the frequency of light of $500\unit{nm}$, $\omega_0 = 3.77\times10^{15}\unit{rad/s}$ and $\Gamma = 8.9\times10^7\unit{s^{-1}}$. The energy falls by a factor $e$ in $1/\Gamma = 11\unit{ns}$, some $6.7\times10^6$ cycles. Many excited atoms live for a time of this order.

A wave that dies out is not perfectly monochromatic. The width of its spectral line in angular frequency is $\Gamma$. In wavelength it is $\Delta\lambda = \lambda^2\Gamma/2\pi c$. With $\omega_0 = 2\pi c/\lambda$ this is $2\pi c\tau = 1.2\times10^{-14}\unit m$, the same for every $\lambda$. This is the classical *natural width*.

**A charge in a magnetic field.** Here $\vec F = q\vec v\times\vec B$, with $\vec B$ uniform and $\vec v$ perpendicular to it. Then

$$
\tau\,\frac{\dd\vec F}{\dd t} = \tau q\,\vec a\times\vec B = \frac{\tau q^2}{m}(\vec v\times\vec B)\times\vec B = -m\tau\omega_c^2\,\vec v,\qquad \omega_c = \frac{|q|B}{m}
$$

The reaction acts like friction. The kinetic energy falls as $e^{-2\tau\omega_c^2t}$. For an electron at $1.0\unit T$ the decay time is $1/2\tau\omega_c^2 = 2.6\unit s$, the value found directly from Larmor's formula.

**The push of light on a free electron.** A wave of field $E_0\cos\omega t$ along $x$, travelling along $z$, drives a free electron of charge $-e$. The reduced equation is integrated at once:

$$
v_x = -\frac{eE_0}{m}\left[\frac{\sin\omega t}{\omega} + \tau\cos\omega t\right]
$$

The magnetic field $B_y = (E_0/c)\cos\omega t$ gives the longitudinal force $-ev_xB_y$. The first term averages to zero over a period, the second does not:

$$
\langle F_z\rangle = \frac{e^2E_0^2\tau}{2mc} = \frac{\sigma_TI}{c}
$$

with $I = \tfrac12\varepsilon_0cE_0^2$ and $\sigma_T = \frac{8\pi}{3}(e^2/4\pi\varepsilon_0mc^2)^2$, the cross section of *Thomson scattering*. This is just the momentum that the electron removes from the wave each second.

## Checks

- **Dimensions.** $q^2/\varepsilon_0$ is in $\mathrm{J\,m}$, and $mc^3$ in $\mathrm{J\,m/s}$, so $\tau$ is in seconds.
- **Energy of the oscillator.** For weak damping the mean of $a^2$ is $\omega_0^4x_0^2/2$. Then $P = m\tau\omega_0^4x_0^2/2$, and divided by the energy $\tfrac12m\omega_0^2x_0^2$ it gives $\tau\omega_0^2 = \Gamma$, as it must.
- **Neutral particle.** $q = 0$ gives $\tau = 0$ and Newton's law. But the limit $\tau \to 0$ of the full third-order equation is singular: runaway solutions grow *faster*.

## Common mistakes and limits

- **Expecting $\vec F_\text{rad}$ to oppose the velocity.** For periodic motion it does so on average. In general it follows $\dot{\vec a}$.
- **Finding a paradox in constant acceleration.** There $\dot{\vec a} = 0$ and $\vec F_\text{rad} = 0$, yet $P \neq 0$. The energy comes, for the time being, from the field near the charge. The account closes when the acceleration starts and ends.
- **Solving the third-order equation numerically forward in time.** Rounding errors excite the runaway, and it soon swamps everything. Use the reduced form.
- **Using these formulas at high speed.** The relativistic form, called the Lorentz-Abraham-Dirac equation, has the same difficulties, and the same cure. For electrons of very high energy in intense fields the reaction becomes large, and photon emission must be treated by quantum theory.

## Connections

The page completes the energy account opened by the [Larmor formula](larmor-formula.md). The damping $\Gamma$ enters the *Lorentz oscillator model*, where it limits the absorption of light at resonance. The steady loss of electrons in rings, *synchrotron radiation*, is the relativistic version of the example in a magnetic field. The self-energy of a point charge, hidden here inside $m$, returns in *quantum electrodynamics*, where it is dealt with by *renormalization*.
