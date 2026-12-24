---
id: experimental-methods/modern-physics-laboratory/electron-charge-to-mass-ratio
title: Electron charge-to-mass ratio
summary: Measurement of e/m from the deflection of electrons in electric and magnetic fields.
prerequisites: []
tags: [modern-physics-laboratory, electron, magnetic-field, charged-particle-motion, helmholtz-coils]
aliases: [rapporto carica/massa dell'elettrone, carica specifica dell'elettrone]
references:
  - title: Teltron tube
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Teltron_tube
    license: CC-BY-SA-4.0
    note: Checked the low-pressure hydrogen or helium that makes the beam visible, the smaller radius at higher coil current, and the use of e/m with Millikan's charge to obtain the mass.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A single electron is far too light to put on a balance, yet a beam of electrons in a glass tube reveals something about its mass in a few minutes. Push the beam sideways with a known field and watch how much it bends. A large charge makes the push stronger; a large mass makes the beam harder to turn. The bending therefore depends on the charge and the mass only through their ratio, $e/m$. This page describes two ways to measure it: the circular beam of the teaching laboratory, and the crossed fields with which J. J. Thomson studied cathode rays in 1897.

Here $e$ is the magnitude of the electron's charge, so the charge itself is $-e$, and $m$ is the electron's mass. The accepted ratio is

$$
\frac em = 1.7588\times10^{11}\unit{C/kg}.
$$

## Why only the ratio can be measured

An electron with velocity $\vec v$ in an electric field $\vec E$ and a magnetic field $\vec B$ feels the *Lorentz force*. [Newton's second law](../../mechanics/newtonian-dynamics/newtons-laws.md) gives

$$
m\frac{\dd\vec v}{\dd t} = -e\left(\vec E+\vec v\times\vec B\right)\qquad\Rightarrow\qquad
\frac{\dd\vec v}{\dd t} = -\frac em\left(\vec E+\vec v\times\vec B\right).
$$

After division by $m$, charge and mass appear only as $e/m$. A particle with twice the charge and twice the mass would follow exactly the same path. No experiment that merely watches trajectories in known fields can separate the two; that takes an independent measurement of $e$, such as the *Millikan oil-drop experiment*.

## The fine-beam tube: a circle in a uniform field

A heated cathode releases electrons, and an accelerating voltage $V$ between cathode and anode gives them speed. They start almost at rest, so the energy gained, $eV$, equals the final kinetic energy:

$$
eV = \tfrac12mv^2 .
$$

The beam leaves the gun at right angles to a uniform magnetic field $B$. The magnetic force $evB$ is always perpendicular to the velocity. It leaves the speed unchanged and provides the [centripetal acceleration](../../mechanics/kinematics/uniform-circular-motion.md) $v^2/r$ of a circle of radius $r$:

$$
evB = \frac{mv^2}{r}\qquad\Rightarrow\qquad v = \frac{eBr}{m}.
$$

The speed is not measured, so we eliminate it. Substituting into the energy equation,

$$
eV = \frac m2\,\frac{e^2B^2r^2}{m^2} = \frac{e^2B^2r^2}{2m}\qquad\Rightarrow\qquad
\boxed{\frac em = \frac{2V}{B^2r^2}}
$$

with $V$ in volts, $B$ in teslas and $r$ in metres. The tube contains hydrogen or helium at a pressure of about $1\unit{Pa}$. Some electrons hit gas atoms, which glow, and the path becomes visible as a thin luminous ring.

![Left: a fine-beam tube seen along the magnetic field, to scale. Electrons leave the gun to the right and circle back to it; a higher accelerating voltage gives a larger circle. Right: Thomson's method. The electric field alone bends the beam towards the positive plate, along a parabola between the plates and a straight line after them; adding the right magnetic field brings the beam back to the straight dashed path. The vertical deflection is stretched by two](../../../figures/experimental-methods/modern-physics-laboratory/electron-beam-deflection.svg)

## The field of the Helmholtz coils

The field must be uniform over the whole circle, and the ring must stay visible. A pair of **Helmholtz coils** meets both needs: two equal circular coils of radius $R$ with $N$ turns each, on the same axis, a distance $R$ apart, carrying the same current $I$ in the same sense. By the *Biot–Savart law*, one coil gives on its axis, at distance $z$ from its centre,

$$
B_1(z) = \frac{\mu_0NIR^2}{2\left(R^2+z^2\right)^{3/2}} .
$$

Midway between the coils $z = R/2$ for both, $R^2+z^2 = \tfrac54R^2$, and the two contributions add:

$$
B = 2\,\frac{\mu_0NIR^2}{2\left(\tfrac54\right)^{3/2}R^3} = \left(\frac45\right)^{3/2}\frac{\mu_0NI}{R}.
$$

The spacing $R$ is special because the curvature of $B_1$ along the axis vanishes there. Differentiating twice, $B_1''$ is proportional to $4z^2-R^2$, which is zero at $z = R/2$. The slopes of the two coils cancel by symmetry, so near the centre the field changes only at fourth order in the displacement.

## Worked example

The coils have $N = 130$ turns and $R = 0.150\unit{m}$, with $I = 1.40\unit{A}$. Then

$$
B = 0.7155\times\frac{4\pi\times10^{-7}\times130\times1.40}{0.150}\unit{T} = 1.09\times10^{-3}\unit{T}.
$$

The diameter $d = 2r$ of the ring is read for four voltages (illustrative data):

| $V$ (V) | 150 | 200 | 250 | 300 |
|---|---|---|---|---|
| $d$ (mm) | 75 | 88 | 97 | 107 |
| $r^2$ ($10^{-3}\unit{m^2}$) | 1.406 | 1.936 | 2.352 | 2.862 |
| $e/m$ ($10^{11}\unit{C/kg}$) | 1.79 | 1.74 | 1.79 | 1.76 |

The formula says that $r^2$ is proportional to $V$, with slope $2/[(e/m)B^2]$. A straight line through the origin, fitted by *least squares* with equal weights, has slope $9.51\times10^{-6}\unit{m^2/V}$, which gives

$$
\frac em = \frac{2}{(1.091\times10^{-3})^2\times9.51\times10^{-6}}\unit{C/kg} = 1.77\times10^{11}\unit{C/kg}.
$$

**Uncertainty.** Suppose the diameters are good to $1\unit{mm}$. The slope is then known to $1.1\,\%$. If the field is known to $1.5\,\%$, its square contributes $3\,\%$. Adding in quadrature gives $3.2\,\%$, or $\pm0.06\times10^{11}\unit{C/kg}$: the result agrees with the accepted value. The field dominates because it enters squared and shifts all the points together, so taking more points would hardly help.

**Speed.** At $250\unit{V}$ the electrons move at $\sqrt{2(e/m)V} = 9.4\times10^6\unit{m/s}$, about $3\,\%$ of the speed of light. The relativistic correction to $e/m$ is $eV/(2mc^2) = 2.4\times10^{-4}$, invisible here.

## Thomson's crossed fields

Thomson's arrangement does not require the accelerating voltage to be known, because the fields themselves measure the speed. The beam passes between plates of length $L$ with an electric field $E$. The acceleration $eE/m$ across the beam acts for a time $L/v$, so the beam leaves at an angle $\theta$ with

$$
\tan\theta = \frac{v_\perp}{v} = \frac{eE}{m}\,\frac Lv\,\frac1v = \frac{eEL}{mv^2}.
$$

Next a magnetic field perpendicular to both is switched on and adjusted until the beam is straight again. The forces balance, $eE = evB$, so $v = E/B$ whatever the charge and mass. Inserting this,

$$
\frac em = \frac{E\tan\theta}{B^2L}.
$$

For example, $E = 1.5\times10^4\unit{V/m}$ and $B = 6.0\times10^{-4}\unit{T}$ mean $v = 2.5\times10^7\unit{m/s}$. If the electric field alone deflects the beam by $\tan\theta = 0.21$ in $L = 5.0\unit{cm}$, then $e/m = 1.75\times10^{11}\unit{C/kg}$.

## Checks

- **Dimensions.** $\mathrm{T} = \mathrm{V\,s/m^2}$, so $V/(B^2r^2)$ has units $\mathrm{V\,m^2/(V^2s^2)} = \mathrm{m^2/(V\,s^2)}$. Since $\mathrm{V} = \mathrm{J/C} = \mathrm{kg\,m^2/(C\,s^2)}$, this is $\mathrm{C/kg}$.
- **Weak field.** As $B\to0$, $r\to\infty$ and the beam goes straight.
- **Heavier particles.** At the same $V$ and $B$, $r\propto\sqrt{m/e}$. A hydrogen ion, about $1836$ times heavier, would circle with a radius $43$ times larger. The small ring shows that the beam particles are not ions.

## Sources of error and common mistakes

- **The Earth's field.** At about $0.05\unit{mT}$ it can be $5\,\%$ of the applied field, hence up to $9\,\%$ of $e/m$. Repeat the measurement with the coil current reversed, turning the tube by half a turn so that the ring again fits inside the bulb. Then average $1/r$, which is proportional to the total field: the component of the Earth's field along the coil axis adds in one case, subtracts in the other, and cancels in the average.
- **Parallax.** The ring floats inside a bulb, away from any ruler. A mirror behind the tube lets you align the beam with its image.
- **Energy lost in the gas.** Electrons that have collided move more slowly and on tighter circles. They blur the inner edge, so the outer edge of the ring is the better one to measure.
- **A beam that is not perpendicular to the field.** It traces a helix. Rotate the tube until the ring closes on itself.
- **Mixing diameter and radius.** The mistake changes the answer by a factor of four.
- **Using the central field everywhere.** For these coils the field in the mid-plane is $0.6\,\%$ lower at $5\unit{cm}$ from the axis, but $12\,\%$ lower at $10\unit{cm}$. Large circles give biased results.

## Connections

The experiment applies the *Lorentz force* and [uniform circular motion](../../mechanics/kinematics/uniform-circular-motion.md) to a real beam. Combined with the elementary charge from the *Millikan oil-drop experiment*, it gives the electron's mass, $m = e/(e/m) = 9.11\times10^{-31}\unit{kg}$. The same bending in a magnetic field is used to sort ions by mass in mass spectrometers and to measure momentum in particle detectors, where the relativistic form $r = p/(eB)$ replaces the one used here.
