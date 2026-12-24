---
id: electromagnetism/electric-current/drude-model
title: Drude model
summary: A classical model of electrons scattering in a metal that explains Ohm's law and gives the conductivity.
prerequisites:
- electromagnetism/electric-current/resistivity
tags: [electromagnetism, electric-current, drude-model, conductivity, relaxation-time, metals]
aliases: [modello di Drude, teoria di Drude-Lorentz]
references:
- title: Drude model
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Drude_model
  license: CC-BY-SA-4.0
  note: Checked the dates (Drude 1900, Lorentz 1905), the assumptions, Poisson collisions, the lag of the current at high frequency, and the failures on heat capacity and Hall sign.
- title: Free electron model
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Free_electron_model
  license: CC-BY-SA-4.0
  note: Checked that the quantum model lowers the heat capacity about a hundredfold, lengthens the mean free path at least tenfold and gives a Lorenz number closer to experiment.
- title: Charge carrier density
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Charge_carrier_density
  license: CC-BY-SA-4.0
  note: Checked the free-electron density of copper, 8.47e22 per cubic centimetre, with one valence electron per atom.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Ohm's law hides a puzzle. An electric field pulls on the electrons of a metal with a constant force, and a constant force should make them go faster and faster. The current should grow without limit; instead it settles at once to a steady value. Something must act as a brake.

In 1900, when the electron had only just been discovered, Paul Drude proposed a simple answer. The outer electrons of the atoms are free to roam through the metal like the molecules of a gas. They dart about at random at high speed, and every so often each one hits something and flies off in a random direction, forgetting how it was moving before. Between two collisions the field gives it a small push; the next collision wipes the push out. The result is a slow average drift on top of a fast random motion, like a ball rolling down a slope studded with pins. The drift is proportional to the field, and that is Ohm's law.

## The assumptions

1. The metal contains $n$ mobile electrons per unit volume, each of charge $-e$ and mass $m$, on a background of fixed positive ions that keeps it neutral.
2. Between collisions an electron feels only the applied field. Its interactions with the other electrons and with the ions are ignored.
3. Collisions are instantaneous and random. In a short time $\dd t$ each electron has a probability $\dd t/\tau$ of colliding, whatever happened before. The constant $\tau$, in seconds, is the **relaxation time**.
4. Just after a collision the velocity points in a random direction, so its average is zero.

From assumption 3, the probability that an electron has *not* collided for a time $t$ satisfies $\dd S/\dd t = -S/\tau$, so $S(t) = e^{-t/\tau}$. The mean time between collisions is $\int_0^\infty S\,\dd t = \tau$.

## The equation for the average momentum

Let $\vec p(t)$ be the momentum averaged over all electrons and $\vec F$ the force on each. We compute $\vec p(t + \dd t)$ by separating two groups.

- A fraction $1 - \dd t/\tau$ does not collide. Their average momentum becomes $\vec p + \vec F\,\dd t$.
- A fraction $\dd t/\tau$ collides. They restart with zero average momentum and gain at most $\vec F\,\dd t$, which contributes a term of order $(\dd t)^2$.

Therefore

$$
\vec p(t + \dd t) = \left(1 - \frac{\dd t}{\tau}\right)\left(\vec p + \vec F\,\dd t\right) + O(\dd t^2) = \vec p + \vec F\,\dd t - \frac{\vec p}{\tau}\,\dd t + O(\dd t^2)
$$

Subtracting $\vec p$, dividing by $\dd t$ and letting $\dd t\to0$,

$$
\frac{\dd\vec p}{\dd t} = \vec F - \frac{\vec p}{\tau}
$$

On average, collisions act like a [viscous drag](../../mechanics/newtonian-dynamics/drag-forces.md) proportional to the velocity. This is the missing brake.

## Ohm's law and the conductivity

Put $\vec F = -e\vec E$ and $\vec p = m\vec v_\text{d}$, where $\vec v_\text{d}$ is the drift velocity. In a steady state $\dd\vec p/\dd t = 0$, so

$$
\vec v_\text{d} = -\frac{e\tau}{m}\vec E
$$

The [current density](current-density.md) is $\vec J = -ne\vec v_\text{d}$. The two minus signs cancel:

$$
\vec J = \sigma_0\vec E,\qquad \sigma_0 = \frac{ne^2\tau}{m}
$$

This is [Ohm's law](ohms-law.md) with a formula for the conductivity $\sigma_0$ (not a surface charge). The [resistivity](resistivity.md) is $\rho = m/(ne^2\tau)$. More carriers and rarer collisions mean a better conductor. The proportionality holds because $\tau$ does not depend on $E$, which is reasonable as long as the drift is tiny compared with the random speed. The factor $\mu = e\tau/m$, drift speed per unit field, is called the **mobility**.

*Dimensional check:* $\mathrm{m^{-3}\,C^2\,s/kg}$. Using $1\unit V = 1\unit{kg\,m^2/(s^2\,C)}$, the unit $\mathrm{A/(V\,m)} = (\mathrm{C/s})\,\mathrm{s^2\,C/(kg\,m^3)} = \mathrm{C^2\,s/(kg\,m^3)}$ is the same.

**Switching on.** If $\vec E$ is applied at $t = 0$, the solution of the equation is $\vec v_\text{d}(t) = -\frac{e\tau}{m}\vec E\left(1 - e^{-t/\tau}\right)$. The current reaches its final value within a few $\tau$. If the field is then removed, the drift dies away as $e^{-t/\tau}$, hence the name relaxation time.

![Left: velocity along the electric force, in units of the drift velocity, with the random thermal part left out. One electron (thin saw-tooth) accelerates and restarts at each collision, while the average of 4000 simulated electrons (circles) follows the solution of the momentum equation (thick line). Right: real part (solid) and imaginary part (dashed) of the conductivity against angular frequency times relaxation time](../../../figures/electromagnetism/electric-current/drude-drift-and-ac-conductivity.svg)

**Where the energy goes.** An electron that has been accelerated for a time $t$ has gained the momentum $eEt$, and on average the kinetic energy $(eEt)^2/2m$, which it hands over at the collision. Free times are distributed as $e^{-t/\tau}/\tau$, for which the mean of $t^2$ is $2\tau^2$, so the average loss per collision is $(eE\tau)^2/m$. There are $n/\tau$ collisions per unit volume and time, giving $ne^2\tau E^2/m = \sigma_0E^2$: precisely the *Joule heating* per unit volume.

## Worked example: copper

Copper has $n = 8.47\times10^{28}\unit{m^{-3}}$, one electron per atom, and $\rho = 1.68\times10^{-8}\unit{\Omega\,m}$ at $20\,^\circ\mathrm C$. The model does not predict $\tau$; we extract it from the measured resistivity:

$$
\tau = \frac{m}{ne^2\rho} = \frac{9.109\times10^{-31}}{8.47\times10^{28}\times(1.602\times10^{-19})^2\times1.68\times10^{-8}}\unit s = 2.5\times10^{-14}\unit s
$$

Each electron collides about $4\times10^{13}$ times a second. In a cable with $J = 6.67\times10^6\unit{A/m^2}$ the field is $E = \rho J = 0.112\unit{V/m}$, and the drift speed $eE\tau/m = 4.9\times10^{-4}\unit{m/s}$, half a millimetre per second.

For a classical gas the typical random speed follows from $\tfrac12m\langle v^2\rangle = \tfrac32k_BT$, which gives $1.2\times10^5\unit{m/s}$ at room temperature, over a hundred million times the drift speed. The distance travelled between collisions, the **mean free path**, would be $v\tau = 2.9\unit{nm}$, about 11 times the distance between neighbouring atoms ($0.256\unit{nm}$ in copper).

The electrons in a real metal are faster. They obey quantum statistics, and those that carry the current move at the Fermi speed, $1.57\times10^6\unit{m/s}$ in copper (see [free Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md)). The mean free path is then $39\unit{nm}$, some 150 atomic spacings. Electrons evidently do not bump into every ion they meet, as Drude imagined.

## Alternating fields

Let the field oscillate as the real part of $\vec E_0e^{-i\omega t}$ and look for a momentum of the same form. The equation gives $-i\omega\vec p = -e\vec E - \vec p/\tau$, so $\vec p = -e\tau\vec E/(1 - i\omega\tau)$ and

$$
\sigma(\omega) = \frac{\sigma_0}{1 - i\omega\tau}
$$

The limits make sense. For $\omega\tau\ll1$ the electrons collide many times in each cycle and $\sigma\to\sigma_0$. For $\omega\tau\gg1$ collisions hardly matter, $\sigma\to ine^2/(m\omega)$ is imaginary, and the electrons simply shake back and forth, their velocity a quarter of a cycle out of step with the field, absorbing no energy on average. In copper $\omega\tau = 1$ corresponds to a frequency of $6.4\times10^{12}\unit{Hz}$, in the infrared. For mains and radio frequencies the static value is excellent.

## Successes, failures and common mistakes

The model explains why Ohm's law holds, links conductivity to microscopic quantities, and gives a natural reason why good electrical conductors also [conduct heat](../../thermodynamics/temperature-and-heat/thermal-conduction.md) well: the same electrons do both. It fails where quantum mechanics matters.

- **Heat capacity.** A classical electron gas would add $\tfrac32k_B$ per electron to the heat capacity of a metal. The electronic contribution actually found at room temperature is about a hundred times smaller.
- **Temperature dependence.** With a fixed mean free path $\ell$, $\tau = \ell/v$ and $v\propto\sqrt T$ would give $\rho\propto\sqrt T$. Near room temperature the measured resistivities of pure metals grow roughly in proportion to $T$, because what scatters electrons is not the ions themselves but their vibrations, and defects.
- **Sign of the carriers.** The *Hall effect* reveals the sign of the moving charges. In some metals it comes out positive, which free electrons cannot explain.

Mistakes to avoid:

- **Writing $v_\text{d} = eE\tau/2m$.** It seems that one should average the velocity over an interval of length $\tau$. But an electron picked at random at a given moment had its last collision, on average, a full time $\tau$ earlier, since long intervals are more likely to be caught than short ones.
- **Confusing the three speeds.** Drift ($10^{-4}\unit{m/s}$), random motion ($10^5$ to $10^6\unit{m/s}$) and the propagation of the electric signal (comparable with the speed of light) are three different things.
- **Taking $\tau$ as a prediction.** It is a parameter fitted to the data.

## Connections

The model gives a microscopic origin to [Ohm's law](ohms-law.md) and to the [resistivity](resistivity.md), whose temperature dependence becomes that of $1/\tau$; Matthiessen's rule says that the rates $1/\tau$ of independent scattering processes add. Arnold Sommerfeld kept the equation of motion and replaced classical statistics with quantum statistics, obtaining the [free Fermi gas](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md) picture of a metal. The conductivity $\sigma(\omega)$ is the starting point for *waves in conductors* and for the shine of metals.
