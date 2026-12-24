---
id: plasma-physics/basic-concepts/single-particle-motion-in-fields
title: "Single-particle motion in fields"
summary: "How one charged particle moves in given electric and magnetic fields: it circles around the field lines, slides freely along them, and drifts sideways when an electric field is added."
prerequisites: [plasma-physics/basic-concepts/plasma-state]
tags: [plasma-physics, plasma, lorentz-force, gyration, larmor-radius, cyclotron-frequency, e-cross-b-drift]
aliases: [moto di una particella carica in un campo magnetico, moto di ciclotrone, raggio di Larmor]
references:
  - title: "Gyroradius"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gyroradius"
    license: "CC-BY-SA-4.0"
    note: "Radius proportional to mass and perpendicular speed, inverse in charge and field; frequency independent of speed and radius; relativistic form with the Lorentz factor."
  - title: "Guiding center"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Guiding_center"
    license: "CC-BY-SA-4.0"
    note: "Fast gyration plus slow drift of the guiding centre; E cross B drift equal for ions and electrons; drift of a general force perpendicular to force and field."
  - title: "Lorentz force"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lorentz_force"
    license: "CC-BY-SA-4.0"
    note: "The magnetic force does no work; circular or helical motion in a uniform field; history of the force law."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A plasma is a crowd of charges, and its behaviour is the sum of what each charge does. Before tackling the crowd, it pays to follow a single charge through fields that are simply given, ignoring the fields that the particle itself and its neighbours produce. The answer is surprisingly simple. A magnetic field cannot speed a charge up or slow it down; it only bends its path. A charge therefore circles around the magnetic field lines while sliding freely along them, tracing a helix, as if threaded on the line like a bead on a wire. An electric field along the line accelerates it; an electric field across the line does something stranger: it makes the circle creep sideways, at right angles to both fields, at the same speed for every particle. This page works out these three motions. They are the alphabet in which the rest of plasma physics, from magnetic confinement to the radiation belts, is written.

## The equation of motion

A particle of charge $q$ and mass $m$, moving with velocity $\vec v$ through an electric field $\vec E$ and a magnetic field $\vec B$, feels the Lorentz force, and Newton's second law reads

$$
m\frac{\dd\vec v}{\dd t} = q\left(\vec E + \vec v\times\vec B\right).
$$

Here $q$ is in coulombs (positive for ions, $-e$ for electrons), $\vec E$ in $\mathrm{V/m}$, $\vec B$ in tesla and $\vec v$ in $\mathrm{m/s}$. The magnetic part involves the [cross product](../../geometry/vector-algebra/cross-product.md), so it is always perpendicular to $\vec v$. Dotting the equation with $\vec v$ gives

$$
\frac{\dd}{\dd t}\left(\tfrac12 mv^2\right) = q\,\vec v\cdot\vec E ,
$$

because $\vec v\cdot(\vec v\times\vec B)=0$. The magnetic field does no work: by the [work-energy theorem](../../mechanics/work-and-energy/work-energy-theorem.md), only $\vec E$ can change the kinetic energy. This holds for any $\vec B$, uniform or not. Throughout this page the fields are uniform and constant, speeds are much less than the speed of light, and the particle's own radiation is neglected.

## Gyration in a uniform magnetic field

Take $\vec E=0$ and $\vec B = B\uK$. The component $v_\parallel$ along $\vec B$ feels no force and stays constant. Across the field, with $\Omega = qB/m$ (a signed quantity), the equation gives

$$
\dot v_x = \Omega\, v_y, \qquad \dot v_y = -\Omega\, v_x .
$$

Differentiating the first and using the second, $\ddot v_x = -\Omega^2 v_x$: each component is a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md). A compact way to solve both at once is to combine them into the complex number $w = v_x + i v_y$; then $\dot w = -i\Omega w$, so

$$
w(t) = v_\perp\,e^{-i(\Omega t - \varphi)} ,
$$

where $v_\perp=|w|$ is the constant perpendicular speed and $\varphi$ fixes the initial direction. The velocity rotates at a constant rate, so the particle moves on a circle, which is [uniform circular motion](../../mechanics/kinematics/uniform-circular-motion.md). The **cyclotron frequency** (or gyrofrequency) and the **Larmor radius** (or gyroradius) are

$$
\omega_c = \frac{|q|B}{m}, \qquad r_L = \frac{v_\perp}{\omega_c} = \frac{m v_\perp}{|q|B} .
$$

The centre of the circle is called the **guiding centre**. Three features matter for everything that follows.

- **The frequency does not depend on the speed.** A fast particle runs a larger circle in the same time. Only the charge-to-mass ratio and the field set $\omega_c$. (At relativistic speeds $m$ is replaced by $\gamma m$, where $\gamma$ is the Lorentz factor, and this independence is lost.)
- **The sense of rotation depends on the sign of the charge.** For $q>0$ the phase in $w$ decreases, so, seen with $\vec B$ pointing towards the viewer, ions turn clockwise and electrons anticlockwise.
- **The orbit opposes the field.** The circulating charge is a small current loop. In both cases its magnetic field inside the loop points against $\vec B$, so a plasma of gyrating particles is *diamagnetic*. The loop carries the current $|q|\omega_c/2\pi$ around the area $\pi r_L^2$, so its magnetic moment is
$$
\mu = \frac{|q|\omega_c}{2\pi}\,\pi r_L^2 = \frac{m v_\perp^2}{2B} ,
$$
the perpendicular kinetic energy divided by the field strength.

With $v_\parallel\ne0$ the circle is stretched along $\vec B$ into a helix whose pitch, the distance travelled along the field in one turn, is $2\pi v_\parallel/\omega_c$.

## Adding an electric field: the E cross B drift

Now let a uniform $\vec E$ act as well. Its component along $\vec B$ accelerates the particle along the field line, with $m\dot v_\parallel = qE_\parallel$, exactly as if $\vec B$ were absent. In a plasma such a component is usually small, because the mobile electrons short it out.

The perpendicular component $\vec E_\perp$ has a surprising effect. Look for a velocity $\vec v_E$ such that, in a frame moving with $\vec v_E$, the electric field disappears. Since $\vec v = \vec v_E + \vec v'$, the force becomes $q(\vec E_\perp + \vec v_E\times\vec B + \vec v'\times\vec B)$, and the first two terms cancel if

$$
\vec v_E = \frac{\vec E\times\vec B}{B^2} .
$$

To check this, use $(\vec a\times\vec b)\times\vec c = \vec b(\vec a\cdot\vec c) - \vec a(\vec b\cdot\vec c)$: then $\vec v_E\times\vec B = [\vec B(\vec E\cdot\vec B) - \vec E B^2]/B^2 = -\vec E_\perp$. In the moving frame (a [Galilean transformation](../../mechanics/kinematics/galilean-transformations.md), valid while $v_E\ll c$) only $\vec B$ acts, and the particle simply gyrates. In the laboratory, the guiding centre moves at $\vec v_E$.

The striking fact is that $\vec v_E$ contains neither $q$ nor $m$. Ions and electrons, heavy and light, drift together in the same direction at the same speed, so the drift moves the plasma as a whole without producing a current. The mechanism is visible in the figure: on the half-turn where an ion moves along $\vec E$ it gains energy and its circle widens; on the return half it loses energy and the circle tightens. The mismatch of radii shifts each loop sideways. An electron gains energy on the opposite half-turn but also turns the opposite way, and the two reversals cancel.

![Left: an ion and an electron gyrating in a magnetic field that points out of the page. With equal kinetic energy the ion, being heavier, runs the larger circle, and it turns clockwise while the electron turns anticlockwise. Right: a uniform electric field E is added, pointing up, and both particles start at rest. The ion swings up and the electron down, each tracing a cycloid, and both advance to the right at the same drift velocity E × B / B². The ion-to-electron mass ratio is set to 4 instead of 1836 so that both orbits can be seen.](../../../figures/plasma-physics/basic-concepts/gyration-and-exb-drift.svg)

The same argument works for any constant force $\vec F$ perpendicular to $\vec B$: replace $q\vec E$ by $\vec F$ to get the drift $\vec v_F = \vec F\times\vec B/(qB^2)$. Unlike the electric drift, this one depends on the sign of $q$, so ions and electrons separate and a current flows. For gravity, $\vec F = m\vec g$, a proton in a field of $3\times10^{-5}\unit{T}$, roughly that of the Earth at the equator, drifts at only about $3\unit{mm/s}$.

## Worked example: a fusion-scale magnetic field

A tokamak magnet produces $B = 5.0\unit{T}$. Consider an electron and a deuteron (mass $3.34\times10^{-27}\unit{kg}$), each with $1.0\unit{keV}$ of kinetic energy, all of it perpendicular to the field.

- **Speeds.** From $v_\perp = \sqrt{2K/m}$ with $K = 1.0\times10^3\times1.602\times10^{-19}\unit{J}$: the electron moves at $1.88\times10^7\unit{m/s}$ (about $6\,\%$ of the speed of light, so $\gamma\approx1.002$ and the non-relativistic formulas are fine), the deuteron at $3.10\times10^5\unit{m/s}$.
- **Cyclotron frequencies.** For the electron, $\omega_c = eB/m_e = 8.79\times10^{11}\unit{s^{-1}}$, so $f = \omega_c/2\pi = 140\unit{GHz}$: one turn every $7.1\unit{ps}$. For the deuteron, $\omega_c = 2.40\times10^8\unit{s^{-1}}$ and $f = 38\unit{MHz}$.
- **Larmor radii.** For the electron, $r_L = v_\perp/\omega_c = 2.1\times10^{-5}\unit{m} = 21\unit{\mu m}$; for the deuteron, $1.3\unit{mm}$. At equal energy $r_L = \sqrt{2mK}/(|q|B)$ grows as $\sqrt m$, so the ratio is $\sqrt{m_D/m_e}\approx61$. Both are tiny compared with a vessel a few metres across, which is why a strong field can hold a hot plasma away from the walls across the field.
- **Magnetic moments.** Both have $\mu = K/B = 3.2\times10^{-17}\unit{J/T}$, the same because their energies are equal.

Now add a radial electric field of $1.0\times10^3\unit{V/m}$ in a region where $B = 0.10\unit{T}$. Both species drift at $v_E = E/B = 1.0\times10^4\unit{m/s}$, perpendicular to both fields. A proton moving at this speed would have a Larmor radius of about $1\unit{mm}$ in that field.

## Checks

- **Dimensions.** $qB/m$ has units $\mathrm{C\,T/kg}$, and $1\unit{T} = 1\unit{kg\,C^{-1}\,s^{-1}}$, so $\omega_c$ is in $\mathrm{s^{-1}}$. $E/B$ has units $(\mathrm{N/C})/(\mathrm{N\,s\,C^{-1}\,m^{-1}}) = \mathrm{m/s}$, a speed, as it must be.
- **Weak field.** As $B\to0$, $r_L\to\infty$ and $\omega_c\to0$: the circle opens into a straight line, the free motion of [Newton's first law](../../mechanics/newtonian-dynamics/newtons-laws.md). The drift $E/B$ grows without limit, a reminder that the Galilean argument needs $E/B\ll c$; when $E$ approaches $cB$ the full relativistic treatment is required.
- **Known numbers.** The electron cyclotron frequency per tesla is $e/(2\pi m_e) = 28.0\unit{GHz/T}$ and that of the proton is $15.2\unit{MHz/T}$, the figures used to tune heating systems and cyclotrons.
- **Energy.** In the right half of the figure each particle comes back to rest at every cusp: the electric field gives energy and takes it back, as $\vec v\cdot\vec E$ changes sign over each turn.

## Common mistakes

- **"The magnetic field speeds the particle up."** It never changes the speed, only the direction. Any change of energy comes from an electric field, possibly one induced by a changing $\vec B$.
- **Using the whole speed in $r_L$.** The radius depends only on $v_\perp$; a particle moving exactly along $\vec B$ does not gyrate at all.
- **Expecting faster particles to turn more often.** $\omega_c$ is independent of speed (non-relativistically), which is the principle behind the cyclotron accelerator.
- **Mixing $\omega_c$ and $f$.** The $28\unit{GHz/T}$ figure is $f = \omega_c/2\pi$, not $\omega_c$.
- **Giving the E cross B drift a sign.** It is the same for all species. Drifts due to other forces, such as gravity, do depend on the sign of the charge.
- **Forgetting the self-consistent fields.** The fields here are imposed from outside. In a real plasma the particles' own charges and currents modify them, which is where collective effects such as [Debye screening](debye-length.md) come in.

## Connections

This page builds on [the plasma state](plasma-state.md), which explains why a plasma responds so strongly to fields. The next page, *guiding centre drifts*, keeps the picture of a fast gyration around a slowly moving guiding centre and lets the field vary in space and time. It uses three results from here: the general force drift $\vec F\times\vec B/(qB^2)$, the magnetic moment $\mu = mv_\perp^2/(2B)$, and the fact that $\mu$ stays almost constant when the field changes slowly over one gyration, an example of an [adiabatic invariant](../../mechanics/hamiltonian-mechanics/adiabatic-invariants.md). That invariance is what makes magnetic mirrors, and the Van Allen belts, trap particles.
