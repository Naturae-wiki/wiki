---
id: electromagnetism/electrostatics-in-vacuum/electric-dipole
title: Electric dipole
summary: Two opposite charges a small distance apart, characterized by a dipole moment, with its far field and energy in external fields.
prerequisites: [electromagnetism/electrostatics-in-vacuum/electric-potential]
tags: [electromagnetism, electrostatics, dipole, dipole-moment, torque, polar-molecules]
aliases: [dipolo elettrico, momento di dipolo elettrico]
references:
  - title: Electric dipole moment
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Electric_dipole_moment
    license: CC-BY-SA-4.0
    note: Checked the direction of the moment, the torque and energy in a field, the dependence on the origin for charged systems, and the value 1.85 D for water vapour.
  - title: Debye
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Debye
    license: CC-BY-SA-4.0
    note: Checked the value of the debye in coulomb metres.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A water molecule has no net charge, yet salt dissolves in water because water molecules pull on ions. The reason is that the molecule's positive and negative charges, although equal, are not centred on the same point. Seen from afar the two almost cancel, but not quite, and what survives is the field of an **electric dipole**: the simplest object that is neutral and still has an electric field.

Dipoles matter for two reasons. They are what a neutral object looks like from a distance, unless its moment happens to vanish, as it does by symmetry in an isolated atom or in $\mathrm{CO_2}$. And they respond to an external field in a characteristic way: they turn to line up with it, and once aligned they are pulled towards where it is stronger.

## The dipole moment

Take a charge $+q$ and a charge $-q$, and let $\vec d$ be the vector *from the negative to the positive* charge. The **dipole moment** is

$$
\vec p = q\,\vec d
$$

measured in coulomb metres ($\mathrm{C\,m}$). Molecules are better served by the **debye**, $1\unit{D} = 3.336\times10^{-30}\unit{C\,m}$. In the ideal, or point-like, dipole we let $d \to 0$ and $q \to \infty$ with $p = qd$ fixed; it stands for any dipole seen from distances much larger than $d$.

For several charges $q_i$ at $\vec r_i$, or a charge density $\rho$, the definition extends to

$$
\vec p = \sum_iq_i\,\vec r_i\qquad\text{or}\qquad\vec p = \int\rho(\vec r)\,\vec r\,\dd V
$$

For two opposite charges this gives $q\vec r_+ - q\vec r_- = q\vec d$, as it should. Moving the origin by $\vec a$ changes every $\vec r_i$ into $\vec r_i - \vec a$ and $\vec p$ into $\vec p - Q\vec a$, where $Q$ is the total charge. The moment of a *neutral* system is therefore the same for every origin; that of a charged system is not.

## Potential far from a dipole

Put the origin midway between the charges and the $z$ axis along $\vec p$. A point at distance $r$, in a direction making an angle $\theta$ with the axis, is at distances $r_+$ and $r_-$ from the two charges. By superposition of the [potentials](electric-potential.md),

$$
\phi = \frac{q}{4\pi\varepsilon_0}\left(\frac{1}{r_+} - \frac{1}{r_-}\right)
$$

which is exact. The law of cosines gives

$$
r_\pm^2 = r^2 \mp rd\cos\theta + \frac{d^2}{4}
$$

For $r \gg d$ drop the term in $d^2/r^2$ and use $(1 + u)^{-1/2} \approx 1 - u/2$, valid for small $u$:

$$
\frac{1}{r_\pm} \approx \frac{1}{r}\left(1 \mp \frac{d\cos\theta}{r}\right)^{-1/2} \approx \frac{1}{r}\left(1 \pm \frac{d\cos\theta}{2r}\right)
$$

In the difference the leading terms $1/r$ cancel, because the total charge is zero, and the next ones add up:

$$
\phi(r, \theta) = \frac{1}{4\pi\varepsilon_0}\,\frac{p\cos\theta}{r^2} = \frac{1}{4\pi\varepsilon_0}\,\frac{\vec p\cdot\vers r}{r^2}
$$

The potential falls as $1/r^2$, one power faster than that of a single charge. It is positive on the side of the positive charge, negative on the other, and zero on the whole plane $\theta = 90^\circ$, equally far from both.

## Field of a dipole

Take minus the gradient in [polar components](../../geometry/vector-and-tensor-calculus/curvilinear-coordinates.md):

$$
E_r = -\frac{\partial\phi}{\partial r} = \frac{1}{4\pi\varepsilon_0}\,\frac{2p\cos\theta}{r^3},\qquad E_\theta = -\frac1r\,\frac{\partial\phi}{\partial\theta} = \frac{1}{4\pi\varepsilon_0}\,\frac{p\sin\theta}{r^3}
$$

Since $\vec p = p\cos\theta\,\vers r - p\sin\theta\,\vers\theta$, the two components combine into a form without coordinates:

$$
\vec E = \frac{1}{4\pi\varepsilon_0}\,\frac{3(\vec p\cdot\vers r)\,\vers r - \vec p}{r^3}
$$

On the axis the field is parallel to $\vec p$, with size $2p/(4\pi\varepsilon_0r^3)$, on *both* sides. On the equatorial plane it is antiparallel to $\vec p$ and half as large at the same distance. Along a field line $\dd r/(r\,\dd\theta) = E_r/E_\theta = 2\cos\theta/\sin\theta$, whose solution is $r = L\sin^2\theta$, with $L$ the distance at which the line crosses the equator: these are the loops in the figure.

![Left: field lines of an ideal dipole pointing up; they leave along the moment and return on the other side, and on the equatorial plane the field points opposite to the moment. Top right: a dipole at an angle to a uniform field feels two opposite forces, which turn it but do not move it. Bottom right: its energy in units of pE, lowest when it is aligned with the field](../../../figures/electromagnetism/electrostatics-in-vacuum/dipole-field-and-energy.svg)

## A dipole in an external field

**Torque.** In a uniform field $\vec E$ the forces $+q\vec E$ and $-q\vec E$ add up to zero, but they act at different points. Their torque about the midpoint is

$$
\vec\tau = \frac{\vec d}{2}\times(q\vec E) + \left(-\frac{\vec d}{2}\right)\times(-q\vec E) = \vec p\times\vec E
$$

of size $pE\sin\theta$, with $\theta$ now the angle between $\vec p$ and $\vec E$. It turns $\vec p$ towards $\vec E$.

**Energy.** Let $\phi$ be the potential of the external field, and place the charges at $\vec r_0 \pm \vec d/2$. The [energy](electric-potential.md) of the pair is $q\,\phi(\vec r_0 + \vec d/2) - q\,\phi(\vec r_0 - \vec d/2)$. For a small dipole the difference is $\vec d\cdot\nabla\phi$, so $U = q\,\vec d\cdot\nabla\phi$ and

$$
U = -\vec p\cdot\vec E = -pE\cos\theta
$$

It is lowest, $-pE$, when the dipole is aligned with the field and highest, $+pE$, when it points the opposite way. The energy that binds $+q$ to $-q$ is not included.

**Force.** If the field varies in space, the forces on the two charges no longer cancel. For a dipole of fixed moment,

$$
\vec F = -\nabla U = \nabla(\vec p\cdot\vec E)
$$

For $\vec p$ aligned with a field along $x$ this is $F_x = p\,\dd E/\dd x$: an aligned dipole is drawn towards stronger field. That is why a charged comb attracts neutral scraps of paper, once its field has given them a dipole moment.

## Worked examples

**A laboratory dipole.** Charges of $\pm10\unit{nC}$ sit $1.0\unit{cm}$ apart, so $p = 1.0\times10^{-10}\unit{C\,m}$. At $r = 20\unit{cm}$ on the axis,

$$
\phi = 8.988\times10^9\times\frac{1.0\times10^{-10}}{0.20^2}\unit{V} = 22.5\unit{V},\qquad E = 8.988\times10^9\times\frac{2\times1.0\times10^{-10}}{0.20^3}\unit{V/m} = 225\unit{V/m}
$$

The exact two-charge formula gives $\phi = 22.48\unit{V}$ against $22.47\unit{V}$ from the dipole formula: with $r = 20\,d$ the potential is good to better than one part in a thousand. One of the charges alone would give $2.2\times10^3\unit{V/m}$, ten times the field of the pair. In a uniform field of $1.0\times10^5\unit{V/m}$ at $30^\circ$ to $\vec p$ the torque is $pE\sin30^\circ = 5.0\times10^{-6}\unit{N\,m}$.

**Water in a strong field.** An isolated water molecule has $p = 1.85\unit{D} = 6.17\times10^{-30}\unit{C\,m}$. In a field of $1.0\times10^6\unit{V/m}$, a third of what makes air break down, turning it from aligned to opposed costs $2pE = 1.2\times10^{-23}\unit{J}$. The thermal energy at room temperature is $k_BT = 4.1\times10^{-21}\unit{J}$, over three hundred times more. Collisions keep the directions almost random, and the field produces only a slight average alignment.

**Water next to an ion.** The field of one elementary charge at $0.30\unit{nm}$ is far stronger. With the dipole aligned, $U = -ep/(4\pi\varepsilon_0r^2) = -9.9\times10^{-20}\unit{J} = -0.62\unit{eV}$, about 24 times $k_BT$: now the field wins. At such a short distance the ideal dipole is only a rough model, but the size of the energy explains why ions in water carry a shell of oriented molecules.

## Checks

- **Dimensions.** $p/(\varepsilon_0r^2)$ has units $\mathrm{C\,m}/[\mathrm{C^2/(N\,m^2)}\cdot\mathrm{m^2}] = \mathrm{N\,m/C} = \mathrm{V}$; $pE$ has units $\mathrm{C\,m}\cdot\mathrm{N/C} = \mathrm{J}$.
- **No flux.** At fixed $r$ the outward field $E_r \propto \cos\theta$ is as positive on one hemisphere as it is negative on the other, so the flux through a sphere is zero, as it must be for zero total charge.
- **Torque from energy.** $-\dd U/\dd\theta = -pE\sin\theta$: the torque acts to reduce $\theta$, with the size found directly.

## Common mistakes and limits

- **Drawing $\vec p$ the wrong way.** In physics it runs from $-$ to $+$, opposite to the field between the two charges. Chemists often draw the opposite arrow.
- **Expecting a net force in a uniform field.** There is only a torque; a net force needs a field that varies.
- **Using the far field up close.** Between the charges the ideal formula fails even in sign: there the true field points from $+$ to $-$, against $\vec p$.
- **Taking zero potential for zero field.** On the equatorial plane $\phi = 0$ while $\vec E \neq 0$.
- **Treating all moments as fixed.** Water has a **permanent** moment. A nonpolar atom gets an **induced** one, which grows with the field, and its energy is then not simply $-\vec p\cdot\vec E$ but half of it.

## Connections

The dipole is the second term of the *multipole expansion*, which describes any localized charge from afar. Filling a material with small dipoles gives its *polarization*, the basis of *dielectrics*. A current loop produces a far field of the same shape, the *magnetic dipole*, with a torque and an energy of the same form, and a dipole that oscillates in time emits *electromagnetic radiation*.
