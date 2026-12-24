---
id: electromagnetism/magnetostatics/magnetic-dipole
title: Magnetic dipole
summary: A small current loop characterized by its magnetic moment, with its far field.
prerequisites:
- electromagnetism/magnetostatics/magnetic-vector-potential
tags: [electromagnetism, magnetostatics, magnetic-moment, dipole, current-loop, far-field]
aliases: [dipolo magnetico, momento magnetico, momento di dipolo magnetico]
references:
- title: Magnetic moment
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Magnetic_moment
  license: CC-BY-SA-4.0
  note: Checked the unit, the moment of a loop as current times area, the ratio to angular momentum as half the charge-to-mass ratio, the spin factor near 2 and the measured moment of the electron.
- title: Magnetic dipole
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Magnetic_dipole
  license: CC-BY-SA-4.0
  note: Checked that the ideal dipole is the limit of a shrinking loop at fixed current times area, and that inside a loop the field is parallel to the moment while between two poles it is opposite.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A bar magnet, a coil with a current, an electron and the Earth have something in common. Go far enough away and their magnetic fields have the same shape, the one that iron filings reveal around a magnet. All the details of the source, its shape, its size, how the current is distributed, have faded out. One vector is left, which says how strong the source is and which way it points: the **magnetic moment**.

The simplest source with this field is a small loop of current. There is no simpler one: single magnetic charges, which would give a field falling as $1/r^2$, have never been found. This makes the loop, or *magnetic dipole*, the elementary building block of magnetism, as the point charge is of electrostatics.

## The magnetic moment

For a flat loop of area $S$ carrying a current $I$, the magnetic moment is

$$
\vec m = IS\,\vers n
$$

where $\vers n$ is the normal given by the right-hand rule: curl the fingers along the current and the thumb points along $\vec m$. The unit is $\mathrm{A\,m^2}$, equivalent to $\mathrm{J/T}$. A flat coil of $N$ turns has $m = NIS$.

For a loop of any shape, not necessarily flat, the area is replaced by the **vector area**

$$
\vec S = \tfrac12\oint\vec r\,'\times\dd\vec\ell,\qquad \vec m = I\vec S
$$

To see why this is an area, note that $\tfrac12\vec r\,'\times\dd\vec\ell$ is the area of the thin triangle with a corner at the origin and the element $\dd\vec\ell$ as its opposite side, in the direction of its normal. For a flat loop the triangles add up to $S\,\vers n$. For a current spread through a volume, $I\,\dd\vec\ell$ becomes $\vec J\,\dd V'$ and

$$
\vec m = \tfrac12\int\vec r\,'\times\vec J(\vec r\,')\,\dd V'
$$

The value does not depend on the origin. Shifting it by $\vec b$ changes $\vec S$ by $-\tfrac12\vec b\times\oint\dd\vec\ell = 0$, since the sum of the steps round a closed path is zero.

## Vector potential far from a loop

Put the origin near the loop and look from a point $\vec r$ at a distance much larger than the size of the loop. The [vector potential](magnetic-vector-potential.md) is

$$
\vec A(\vec r) = \frac{\mu_0I}{4\pi}\oint\frac{\dd\vec r\,'}{|\vec r - \vec r\,'|}
$$

with $\vec r\,'$ running along the wire, so $\dd\vec\ell = \dd\vec r\,'$.

**Step 1: expand the distance.** Since $|\vec r - \vec r\,'|^2 = r^2 - 2\vec r\cdot\vec r\,' + r'^2$, for $r' \ll r$ we drop $r'^2/r^2$ and use $(1 + u)^{-1/2} \approx 1 - u/2$:

$$
\frac{1}{|\vec r - \vec r\,'|} \approx \frac1r\left(1 - \frac{2\,\vers r\cdot\vec r\,'}{r}\right)^{-1/2} \approx \frac1r + \frac{\vers r\cdot\vec r\,'}{r^2}
$$

**Step 2: the first term vanishes.** It gives $\frac1r\oint\dd\vec r\,' = 0$. A closed current has no $1/r$ term in $\vec A$, and so no $1/r^2$ term in its field, the kind a single magnetic charge would give.

**Step 3: the second term.** We need $\vec K = \oint(\vers r\cdot\vec r\,')\,\dd\vec r\,'$, where $\vers r$ is constant. Two facts are enough. First, the product $(\vers r\cdot\vec r\,')\,\vec r\,'$ returns to its starting value after one turn, so the integral of its differential is zero:

$$
\oint(\vers r\cdot\dd\vec r\,')\,\vec r\,' + \oint(\vers r\cdot\vec r\,')\,\dd\vec r\,' = 0\quad\Rightarrow\quad \oint(\vers r\cdot\dd\vec r\,')\,\vec r\,' = -\vec K
$$

Second, the double [cross product](../../geometry/vector-algebra/cross-product.md) expands as $\vers r\times(\vec r\,'\times\dd\vec r\,') = \vec r\,'(\vers r\cdot\dd\vec r\,') - \dd\vec r\,'(\vers r\cdot\vec r\,')$. Integrating it round the loop, the left side is $\vers r\times2\vec S$ and the right side is $-\vec K - \vec K$. Hence

$$
\vec K = -\vers r\times\vec S = \vec S\times\vers r
$$

**Step 4: result.** Multiplying by $\mu_0I/4\pi r^2$,

$$
\vec A(\vec r) = \frac{\mu_0}{4\pi}\,\frac{\vec m\times\vers r}{r^2}
$$

The shape of the loop enters only through $\vec m$. The potential circles the direction of $\vec m$, as the current does.

## The dipole field

Take the [curl](../../geometry/vector-and-tensor-calculus/curl.md). With $\vec g = \vers r/r^2 = \vec r/r^3$ and $\vec m$ constant, the product rule leaves two terms:

$$
\nabla\times(\vec m\times\vec g) = \vec m\,(\nabla\cdot\vec g) - (\vec m\cdot\nabla)\vec g
$$

The field $\vec g$ is that of a point charge, so $\nabla\cdot\vec g = 0$ away from the origin. For the other term, $(\vec m\cdot\nabla)\vec r = \vec m$ and $(\vec m\cdot\nabla)r^{-3} = -3(\vec m\cdot\vec r)/r^5$, so

$$
(\vec m\cdot\nabla)\frac{\vec r}{r^3} = \frac{\vec m}{r^3} - \frac{3(\vec m\cdot\vec r)\,\vec r}{r^5}
$$

and therefore

$$
\vec B(\vec r) = \frac{\mu_0}{4\pi}\,\frac{3(\vec m\cdot\vers r)\,\vers r - \vec m}{r^3}
$$

With $\theta$ the angle between $\vec m$ and $\vec r$, the components along $\vers r$ and along the direction of increasing $\theta$ are

$$
B_r = \frac{\mu_0}{4\pi}\,\frac{2m\cos\theta}{r^3},\qquad B_\theta = \frac{\mu_0}{4\pi}\,\frac{m\sin\theta}{r^3}
$$

On the axis the field is parallel to $\vec m$, on both sides. In the equatorial plane it is opposite to $\vec m$ and half as strong at the same distance. The field of an *electric dipole* has exactly this form, with $\vec p/\varepsilon_0$ in place of $\mu_0\vec m$.

The **ideal dipole** is the limit in which the loop shrinks to a point while $IS$ stays fixed. Its field has the form above everywhere except at the point itself.

![Left: field lines of a circular loop, seen in a plane through its axis (solid), and of the ideal dipole with the same moment (dashed), matched so that each pair encloses the same flux; the dot and the cross mark the current out of and into the page. Far away the lines merge, near the loop they differ. Right: exact field divided by the dipole field, on the axis and in the plane of the loop; both tend to 1](../../../figures/electromagnetism/magnetostatics/loop-and-ideal-dipole.svg)

## Worked example: how far is far?

A flat coil of $100$ turns and radius $a = 5.0\unit{cm}$ carries $2.0\unit A$. Its moment is $m = 100\times2.0\times\pi(0.050)^2 = 1.57\unit{A\,m^2}$. On the axis at $r = 20\unit{cm}$ the dipole formula gives

$$
B = \frac{\mu_0}{4\pi}\,\frac{2m}{r^3} = 10^{-7}\times\frac{2\times1.57}{0.20^3}\unit T = 39\unit{\mu T}
$$

The exact field on the axis, found from the [Biot-Savart law](biot-savart-law.md), is $\mu_0NIa^2/2(a^2 + r^2)^{3/2} = 36\unit{\mu T}$. Dividing the exact formula by the dipole one,

$$
\frac{B_\text{exact}}{B_\text{dipole}} = \left(1 + \frac{a^2}{r^2}\right)^{-3/2} \approx 1 - \frac{3a^2}{2r^2}
$$

At $r = 4a$ the dipole formula is $9.5\%$ too large, at $r = 10a$ only $1.5\%$. In the plane of the coil at $20\unit{cm}$ it gives $20\unit{\mu T}$, while summing the Biot-Savart integral numerically gives $21\unit{\mu T}$. The error shrinks as the *square* of $a/r$, for a circular loop whose centre is taken as the origin.

## Worked example: the Earth

To a first approximation the Earth's field is that of a dipole at its centre. Near the magnetic equator, at $r = 6.37\times10^6\unit m$, the field is horizontal and measures about $3.0\times10^{-5}\unit T$. The dipole formula turns this into a moment:

$$
m = \frac{4\pi}{\mu_0}\,Br^3 = 10^7\times3.0\times10^{-5}\times(6.37\times10^6)^3\unit{A\,m^2} \approx 8\times10^{22}\unit{A\,m^2}
$$

At the magnetic poles the field should be twice as strong, about $60\unit{\mu T}$.

The direction can be predicted as well. At magnetic latitude $\lambda = 90^\circ - \theta$, the vertical and horizontal parts are proportional to $2\cos\theta = 2\sin\lambda$ and $\sin\theta = \cos\lambda$, so the dip angle $\delta$ of the field below the horizontal satisfies

$$
\tan\delta = 2\tan\lambda
$$

At $\lambda = 45^\circ$ north this gives $\delta = 63^\circ$: the north end of a needle free to turn in all directions points mostly into the ground. The Earth's moment points roughly to the *south*, which is why the field enters the ground in the northern hemisphere.

## Moment and angular momentum

A charge $q$ of mass $M$ going round a circle of radius $R$ at speed $v$ passes a given point $v/2\pi R$ times a second. It is, on average, a current $I = qv/2\pi R$, with moment

$$
m = I\pi R^2 = \tfrac12qvR = \frac{q}{2M}\,L
$$

where $L = MvR$ is its angular momentum. As vectors, $\vec m = (q/2M)\vec L$: for an electron, with $q = -e$, the two are opposite. In the simple Bohr picture of hydrogen the electron has $L = \hbar$, and

$$
\mu_B = \frac{e\hbar}{2m_e} = 9.27\times10^{-24}\unit{J/T}
$$

the **Bohr magneton**, the natural unit of atomic magnetism. An electron also has a moment due to its spin, very close to $1\mu_B$ although the spin angular momentum is only $\hbar/2$. The ratio is about twice that of an orbiting charge, a fact explained by relativistic quantum mechanics.

## Checks

- **Dimensions.** $\mu_0m/r^3$ is $(\mathrm{T\,m/A})(\mathrm{A\,m^2})/\mathrm{m^3} = \mathrm T$.
- **No magnetic charge.** At fixed $r$, $B_r \propto \cos\theta$, whose average over a sphere is zero. The flux out of any sphere centred on the dipole vanishes.
- **Agreement with the loop.** For $\theta = 0$ and $m = I\pi a^2$, $B = \mu_0Ia^2/2r^3$, the limit of the exact formula for $r \gg a$.

## Common mistakes and limits

- **Using the dipole field close by.** It grows without limit as $r \to 0$, while in the middle of a real loop the field is finite, $\mu_0I/2a$.
- **Picturing two poles inside.** Outside, a pair of opposite magnetic poles would give the same field as the loop. Inside the two differ: between the poles the field would oppose $\vec m$, through the loop it is parallel to it.
- **Expecting $1/r^2$.** The dipole field falls as $1/r^3$. Doubling the distance divides it by eight.
- **Assuming every closed current has a moment.** In a figure of eight the two halves have opposite areas and may cancel. The field then falls faster still.

## Connections

The page takes the first surviving term of the [vector potential](magnetic-vector-potential.md) far from its sources; the systematic version is the *multipole expansion*. In an external field the moment feels a torque $\vec m\times\vec B$, studied in *torque on current loops*. The moment per unit volume of a material is its *magnetization*, and an oscillating moment emits *radiation*.
