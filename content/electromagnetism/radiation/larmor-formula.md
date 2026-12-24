---
id: electromagnetism/radiation/larmor-formula
title: Larmor formula
summary: The power radiated by an accelerated non-relativistic charge.
prerequisites:
- electromagnetism/maxwells-equations/poynting-theorem
- electromagnetism/radiation/retarded-potentials
tags: [electromagnetism, radiation, larmor-formula, accelerated-charge, radiated-power]
aliases: [formula di Larmor, potenza irraggiata da una carica accelerata]
references:
  - title: "High-Intensity Synchrotron Radiation Effects"
    author: "Y. Suetsugu"
    url: https://arxiv.org/abs/1608.02462
    license: CC-BY-4.0
    note: "Checked the relativistic power on a circular path, which reduces to the Larmor formula at low speed, and the narrow forward beam."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A charge at rest has a field that points straight away from it in all directions. A charge in uniform motion carries its field along. Neither sends energy away for ever. Now jerk the charge. Close by, the field soon points away from its new position. Far away the news has not yet arrived, and the field still points away from the old one. In between, the field lines must join up, so there is a kink in them, a thin shell of sideways field that runs outwards at the speed of light.

That shell is electromagnetic radiation. Its field weakens with distance only as $1/r$, not $1/r^2$, so the energy in it does not fade as it spreads. The Larmor formula, named after Joseph Larmor, tells how much energy per second leaves the charge. It depends on one feature of the motion alone, the acceleration, and on its square.

## Statement

A point charge $q$ (in $\mathrm C$) moves in vacuum with speed much less than $c$ and acceleration $\vec a$ (in $\mathrm{m/s^2}$), seen from an inertial frame. The power it radiates, in watts, is

$$
P = \frac{q^2a^2}{6\pi\varepsilon_0c^3} = \frac{\mu_0q^2a^2}{6\pi c}
$$

This is the energy per unit time that crosses a sphere of radius $r$ centred near the charge, in the limit of large $r$. It crosses at time $t$ if it left at the retarded time $t - r/c$, and $a$ is the acceleration at that earlier time.

The energy does not go equally in all directions. If $\theta$ is the angle between $\vec a$ and the direction of observation, the power per unit solid angle is

$$
\frac{\dd P}{\dd\Omega} = \frac{q^2a^2}{16\pi^2\varepsilon_0c^3}\,\sin^2\theta
$$

It is greatest at right angles to the acceleration and zero along it. The direction of the *velocity* plays no part, as long as the speed is small.

## Derivation

**Step 1: the magnetic field far away.** Start from the fields of the [retarded potentials](retarded-potentials.md). Of the two terms in $\vec B$, only the one with $\dot{\vec J}$ falls as $1/d$. Let the charge stay close to the origin, and observe it from the distance $r$ in the direction $\vers r$, with $r$ much larger than the region of motion. Then $d \approx r$ and $\vers d \approx \vers r$. A slow charge covers a small distance while light crosses the region, so in $\dot{\vec J}$ the same retarded time $t_r = t - r/c$ can be used everywhere. For a point charge $\int\vec J\,\dd V' = q\vec v$, so $\int\dot{\vec J}\,\dd V' = q\vec a$, and

$$
\vec B = \frac{\mu_0q}{4\pi cr}\,\vec a(t_r)\times\vers r
$$

**Step 2: the electric field.** Two terms fall as $1/d$, one with $\dot\rho$ and one with $\dot{\vec J}$. The second gives $-q\vec a/(4\pi\varepsilon_0c^2r)$. The first needs care: with a single retarded time $\int\dot\rho\,\dd V'$ would vanish, since the total charge is constant. A small difference in retarded time across the source is what counts. For a source point $\vec r\,'$, $d \approx r - \vers r\cdot\vec r\,'$, so it is read at $t_r + \vers r\cdot\vec r\,'/c$. Expand to first order:

$$
\int\dot\rho\,\dd V' \approx \frac{\dd}{\dd t}\int\rho\,\dd V' + \frac{\dd^2}{\dd t^2}\int\rho\,\frac{\vers r\cdot\vec r\,'}{c}\,\dd V' = 0 + \frac{q}{c}\,\vers r\cdot\vec a
$$

because $\int\rho\,\vec r\,'\,\dd V'$ is $q$ times the position of the charge. Adding the two terms,

$$
\vec E = \frac{q}{4\pi\varepsilon_0c^2r}\left[(\vers r\cdot\vec a)\,\vers r - \vec a\right] = -\frac{q\,\vec a_\perp(t_r)}{4\pi\varepsilon_0c^2r}
$$

where $\vec a_\perp$ is the part of $\vec a$ perpendicular to the line of sight, of size $a\sin\theta$. The terms left out are smaller by factors of order $v/c$, or fall faster with $r$. This field is transverse. It satisfies $\vec B = \vers r\times\vec E/c$, as in a plane wave, since $\vers r\times\vec a_\perp = \vers r\times\vec a$ and $\mu_0 = 1/\varepsilon_0c^2$.

**Step 3: the energy flux.** For fields related in this way [Poynting's vector](../maxwells-equations/poynting-theorem.md) is $\vec S = \varepsilon_0cE^2\,\vers r$, so

$$
S = \varepsilon_0c\left(\frac{qa\sin\theta}{4\pi\varepsilon_0c^2r}\right)^2 = \frac{q^2a^2\sin^2\theta}{16\pi^2\varepsilon_0c^3r^2}
$$

The Coulomb field, falling as $1/r^2$, adds to $\vec S$ only terms that fall faster than $1/r^2$, and nothing remains of them on a large sphere.

**Step 4: add up over the sphere.** Multiplying $S$ by $r^2$ gives $\dd P/\dd\Omega$. With $\dd\Omega = 2\pi\sin\theta\,\dd\theta$,

$$
\int\sin^2\theta\,\dd\Omega = 2\pi\int_0^\pi\sin^3\theta\,\dd\theta = 2\pi\int_{-1}^1(1 - u^2)\,\dd u = \frac{8\pi}{3}
$$

where $u = \cos\theta$. Hence $P = \frac{q^2a^2}{16\pi^2\varepsilon_0c^3}\cdot\frac{8\pi}{3} = \frac{q^2a^2}{6\pi\varepsilon_0c^3}$.

![Left: field lines of a charge that was at rest, was pushed to the right for a short time and now moves at 0.2 c. Outside the outer circle they point away from the starting point, inside the inner circle away from the present position; between the two they are kinked. Right: radiated power per unit solid angle as distance from the centre, for an acceleration along the arrow: none along it, most at right angles](../../../figures/electromagnetism/radiation/kinked-field-and-pattern.svg)

## The same result from the kink

The picture at the start gives the transverse field without any potential. Let the charge be accelerated for a short time $\Delta t$ up to the small speed $v = a\Delta t$, and look after a much longer time $t$. The shell has radius $r = ct$ and thickness $c\Delta t$. A field line at angle $\theta$ must shift sideways across the shell by $vt\sin\theta$, the distance between the two centres seen from that direction. The ratio of transverse to radial field in the shell equals that of the two displacements:

$$
\frac{E_\perp}{E_r} = \frac{vt\sin\theta}{c\Delta t} = \frac{a\,r\sin\theta}{c^2}
$$

By Gauss's law $E_r = q/(4\pi\varepsilon_0r^2)$ in the shell too. So $E_\perp = qa\sin\theta/(4\pi\varepsilon_0c^2r)$, exactly the size found in step 2. The factor $r$ in the ratio is what turns $1/r^2$ into $1/r$.

## Worked examples

For an electron the constant is $e^2/6\pi\varepsilon_0c^3 = 5.71\times10^{-54}\unit{W\,s^4/m^2}$. Only very large accelerations radiate noticeably.

**Stopping an electron.** An electron of $10\unit{keV}$ has $v \approx 0.20c$. Suppose it is brought to rest uniformly in $1.0\unit{\mu m}$ of metal. Then $a = v^2/2d = 1.8\times10^{21}\unit{m/s^2}$ and $P = 1.8\times10^{-11}\unit W$, for a time $2d/v = 3.4\times10^{-14}\unit s$. The energy radiated is $3.7\times10^{-6}\unit{eV}$, a fraction $4\times10^{-10}$ of the total. X-ray tubes do far better than this, because the real motion isn't uniform: close to a nucleus the acceleration is enormously greater for a very short time, and $P$ grows as $a^2$.

**An electron in a magnetic field.** In $B = 1.0\unit T$ a slow electron circles at $\omega = eB/m = 1.76\times10^{11}\unit{rad/s}$, with $a = \omega v$. Its kinetic energy $K = \tfrac12mv^2$ of motion across the field is lost at the rate

$$
-\frac{\dd K}{\dd t} = \frac{e^2\omega^2v^2}{6\pi\varepsilon_0c^3} = \frac{K}{\tau},\qquad \tau = \frac{3\pi\varepsilon_0mc^3}{e^2\omega^2} = 2.6\unit s
$$

so $K$ falls exponentially in a few seconds, after some $10^{11}$ turns.

**The collapse of the classical atom.** Treat the electron of hydrogen as a classical particle on a circular orbit of radius $r_0 = 0.0529\unit{nm}$. Its acceleration is $e^2/(4\pi\varepsilon_0mr_0^2) = 9.0\times10^{22}\unit{m/s^2}$, and $P = 4.7\times10^{-8}\unit W$, or $290\unit{GeV/s}$. The energy of the orbit is $-e^2/(8\pi\varepsilon_0r)$. Setting its rate of decrease equal to $P$, and writing $r_e = e^2/(4\pi\varepsilon_0mc^2) = 2.82\times10^{-15}\unit m$,

$$
\frac{\dd r}{\dd t} = -\frac{4r_e^2c}{3r^2}\quad\Rightarrow\quad t = \frac{r_0^3}{4r_e^2c} = 1.6\times10^{-11}\unit s
$$

Matter would collapse at once. That it does not shows that classical physics fails inside atoms.

## Checks

- **Dimensions.** $q^2/\varepsilon_0$ is in $\mathrm{N\,m^2}$, so $q^2a^2/\varepsilon_0c^3$ is in $\mathrm{N\,m^2\,(m^2/s^4)/(m^3/s^3)} = \mathrm{N\,m/s} = \mathrm W$.
- **No acceleration.** $a = 0$ gives $P = 0$. It must: in the frame moving with the charge there is only a static field.
- **Sign.** $P$ depends on $q^2$ and $a^2$. Slowing down radiates like speeding up, and positive charges like negative ones.
- **Mass.** For equal force $a \propto 1/m$ and $P \propto 1/m^2$. A proton radiates $1836^2 = 3.4\times10^6$ times less than an electron.

## High speeds

For speeds near $c$ the formula fails. The general result, due to Alfred-Marie Liénard and stated here without proof, is

$$
P = \frac{q^2\gamma^6}{6\pi\varepsilon_0c^3}\left[a^2 - \left|\frac{\vec v\times\vec a}{c}\right|^2\right],\qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}}
$$

where $P$ is the energy lost per unit time of the charge. For $v \ll c$ it returns to Larmor's. For circular motion the bracket is $a^2/\gamma^2$ and $P$ grows as $\gamma^4$ at given $a$. The pattern changes too: it is thrown forward into a narrow cone.

## Common mistakes and limits

- **Adding powers of several charges.** Fields add, not powers. $N$ charges that move together within much less than a wavelength radiate $N^2$ times the power of one. Two equal and opposite charges with the same acceleration radiate almost nothing.
- **Expecting a steady current in a ring to radiate.** Each electron is accelerated, but the uniform stream has constant $\rho$ and $\vec J$, and the fields cancel at large distances.
- **Using the present acceleration.** The field at distance $r$ belongs to the time $t - r/c$.
- **Subtracting $P$ from the kinetic energy at each instant.** Near the charge, energy is also exchanged with the field that travels with it. The balance is right on average, over a period or between states without acceleration. The force that accounts for the loss is a subtle matter.
- **Applying it to quanta.** When the energy of a typical photon is comparable with that of the charge, or in a stationary state of an atom, quantum theory is needed.

## Connections

The formula joins the $1/r$ fields of the [retarded potentials](retarded-potentials.md) with the energy flux of [Poynting's theorem](../maxwells-equations/poynting-theorem.md). For a charge driven by a light wave it leads to *Thomson scattering*, for one deflected by a nucleus to *bremsstrahlung*, and at high speed in a magnetic field to *synchrotron radiation*. An oscillating charge is the simplest case of *oscillating dipole radiation*, and the recoil due to the lost energy is *radiation reaction*.
