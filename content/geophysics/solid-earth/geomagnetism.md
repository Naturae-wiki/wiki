---
id: geophysics/solid-earth/geomagnetism
title: "Geomagnetism"
summary: "The Earth's magnetic field, its origin in the core, secular variation and reversals."
prerequisites: [geophysics/solid-earth/earths-internal-structure]
tags: [geophysics, solid-earth, geomagnetism, magnetic-field, geodynamo, palaeomagnetism]
aliases: [geomagnetismo, campo magnetico terrestre, magnetismo terrestre]
references:
  - title: "Earth's magnetic field"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Earth%27s_magnetic_field"
    license: "CC-BY-SA-4.0"
    note: "Tilt about 10 degrees, decline 6.3% per century, westward drift 0.2 deg/yr, Laschamp, oldest field 3.45 Gyr."
  - title: "Geomagnetic pole"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Geomagnetic_pole"
    license: "CC-BY-SA-4.0"
    note: "IGRF-13 dipole moment 7.71e22 A m2 and geomagnetic north pole 80.7 N, 72.7 W for 2020."
  - title: "Geomagnetic reversal"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Geomagnetic_reversal"
    license: "CC-BY-SA-4.0"
    note: "183 reversals in 83 Myr, Brunhes-Matuyama 780 kyr ago, durations 1-10 kyr, Cretaceous superchron 120-83 Myr, Vine-Matthews 1963, Glatzmaier-Roberts simulation."
  - title: "Dynamo theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dynamo_theory"
    license: "CC-BY-SA-4.0"
    note: "Three requirements of a dynamo, energy sources, ohmic decay of the dipole in about 20000 years, Larmor 1919, Elsasser."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A compass needle swings to point roughly north almost everywhere on Earth. That simple fact hides a remarkable piece of physics: the planet carries a magnetic field that is generated, right now, by the flow of molten iron $3000\unit{km}$ beneath our feet. The field is not fixed. Its strength and shape drift over decades, its poles wander, and over hundreds of thousands of years it flips completely, so that a compass would point south. **Geomagnetism** is the study of this field: what it looks like, how it is made, and how it changes. The picture to keep in mind is a giant bar magnet tilted a little from the spin axis, but a magnet that is constantly being rebuilt by a turbulent liquid engine in the outer core.

## Describing the field

At any point the field is a vector $\vec B$, measured in tesla; at the surface its strength ranges from about $22$ to $67\unit{\mu T}$. Geophysicists describe its direction with two angles. The **declination** $D$ is the angle between magnetic north (where a horizontal compass points) and true north, counted positive when magnetic north lies to the east. The **inclination** $I$ is the angle the field makes with the horizontal, positive when it points downwards; it is $0°$ on the magnetic equator and $\pm 90°$ at the magnetic poles.

Outside the Earth, where there are almost no electric currents, the field has no curl, so it can be written as $\vec B = -\nabla V$ for a scalar potential $V$. Because $\nabla\cdot\vec B = 0$ as well, $V$ obeys [Laplace's equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md). Its solutions outside a sphere of radius $R$ are sums of [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md) multiplied by $(R/r)^{n+1}$. Carl Friedrich Gauss, who made the first absolute measurement of the field's strength in 1832, was also the first to fit global observations with such an expansion. He showed that almost all of the field comes from inside the Earth, not from outside. The coefficients of this expansion, the *Gauss coefficients*, are what the International Geomagnetic Reference Field publishes every five years.

## The dipole approximation

The first term, $n = 1$, is a magnetic dipole, and it accounts for most of the field at the surface. The Earth's dipole points roughly *south*, from the northern hemisphere towards the southern one, which is why the north end of a compass is attracted northwards. Measure the colatitude $\theta$ from the geomagnetic north pole, so that the dipole moment, of size $m$, points towards $\theta = \pi$. The potential of such a dipole at the centre is

$$
V = -\frac{\mu_0}{4\pi}\,\frac{m\cos\theta}{r^2},
$$

where $\mu_0 = 4\pi\times10^{-7}\unit{T\,m/A}$ is the vacuum permeability and $r$ the distance from the centre. Taking the gradient in spherical coordinates,

$$
B_r = -\frac{\partial V}{\partial r} = -2B_0\left(\frac{R}{r}\right)^3\cos\theta,\qquad
B_\theta = -\frac1r\frac{\partial V}{\partial\theta} = -B_0\left(\frac{R}{r}\right)^3\sin\theta,
\qquad B_0 = \frac{\mu_0}{4\pi}\frac{m}{R^3}.
$$

In the northern hemisphere $B_r < 0$, so the field points into the ground, and $B_\theta < 0$ means it points towards decreasing $\theta$, that is northwards. $B_0$ is the field strength at the surface on the geomagnetic equator. The magnitude is

$$
B = B_0\left(\frac{R}{r}\right)^3\sqrt{1 + 3\cos^2\theta},
$$

so at the surface it doubles from equator to pole. The inclination follows from the ratio of the vertical component (downwards, $-B_r$) to the horizontal one ($|B_\theta|$). Writing $\lambda = 90° - \theta$ for the geomagnetic latitude,

$$
\tan I = \frac{2\cos\theta}{\sin\theta} = 2\tan\lambda.
$$

This is the relation palaeomagnetists use in reverse: measure the inclination frozen into an old rock and you get the latitude at which it formed.

The dipole axis is tilted by about $10°$ from the spin axis. In 2020 its northern end, the geomagnetic north pole, was at about $80.7°\mathrm{N}$, $72.7°\mathrm{W}$, near northwest Greenland. Geomagnetic latitude in the formulas above is measured from this axis, not from the geographic one.

![Left: field lines of a centred dipole in a meridian plane; the dipole moment points south, so outside the Earth the field runs from the southern hemisphere round to the northern one. Right: for the 2020 dipole moment, the inclination (solid, left axis) and the surface field strength (dashed, right axis) against geomagnetic latitude; the markers show the worked example at 45°.](../../../figures/geophysics/solid-earth/dipole-field-inclination.svg)

The figure shows both halves of the picture: the familiar loop-shaped lines on the left, and on the right how steeply a dip needle would point, and how strong the field would be, as one walks from the magnetic equator to the pole.

## Worked example: the dipole at the surface

The dipole moment fitted for 2020 is $m = 7.71\times10^{22}\unit{A\,m^2}$. With $R = 6.371\times10^6\unit{m}$,

$$
B_0 = 10^{-7}\times\frac{7.71\times10^{22}}{(6.371\times10^6)^3} = 2.98\times10^{-5}\unit{T} = 29.8\unit{\mu T}.
$$

At the geomagnetic poles the field is $2B_0 = 59.6\unit{\mu T}$. Nearly four fifths of the Earth's surface has a field between these two values, a good sign that the dipole is the dominant part. The observed range, $22$ to $67\unit{\mu T}$, is wider because of the non-dipole part, which makes the field weakest around the South Atlantic. At geomagnetic latitude $45°$, $\tan I = 2$, so $I = 63.4°$, and $B = B_0\sqrt{1 + 3\times\tfrac12} = 47.1\unit{\mu T}$. Dimensional check: $(\mathrm{T\,m/A})\cdot(\mathrm{A\,m^2})/\mathrm{m^3} = \mathrm{T}$.

## Where the field comes from

Rocks can be permanently magnetised, but only below their Curie temperature, a few hundred degrees Celsius for common magnetic minerals, which is exceeded within a few tens of kilometres of the surface. The deep Earth is far too hot to hold a permanent magnet, so the field must be produced continuously by electric currents. The idea that it is a self-sustaining dynamo was proposed by Joseph Larmor in 1919, and developed for the Earth by Walter Elsasser and others. A dynamo needs three ingredients: an electrically conducting fluid, the liquid iron of the outer core described in *Earth's internal structure*; an energy source that keeps it convecting; and rotation, whose Coriolis force organises the flow into columns roughly aligned with the spin axis. The energy comes from the slow cooling of the core: heat flowing out, latent heat released as the inner core freezes, and light elements left behind at the inner-core boundary, which rise and drive compositional convection.

The mechanism rests on the same electromagnetic induction as a bicycle dynamo, although a bicycle dynamo uses a permanent magnet while the core must make its own field. A conductor moving through a magnetic field carries currents, and those currents make their own field. In a fluid the field and the flow evolve together according to the **induction equation**,

$$
\frac{\partial\vec B}{\partial t} = \nabla\times(\vec u\times\vec B) + \eta\,\nabla^2\vec B,\qquad \eta = \frac{1}{\mu_0\sigma},
$$

where $\vec u$ is the fluid velocity, $\sigma$ the electrical conductivity and $\eta$ the magnetic diffusivity. The first term stretches and twists field lines with the flow; the second makes the field leak away by ohmic dissipation. Without flow the equation reduces to the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) for $\vec B$, and the dipole field of a conducting sphere of radius $a$ dies away with a time constant $\tau = \mu_0\sigma a^2/\pi^2$. The ratio of the two terms is the magnetic Reynolds number $R_m = uL/\eta$; a dynamo is possible only when $R_m$ is well above one.

**Worked example: is the core a dynamo?** Estimates of the free ohmic decay of the dipole give about $20\,000$ years. Setting $\tau = 2\times10^4\unit{yr} = 6.3\times10^{11}\unit{s}$ with the core radius $a = 3.48\times10^6\unit{m}$ gives $\sigma = \pi^2\tau/(\mu_0 a^2) \approx 4\times10^5\unit{S/m}$, a metallic conductivity about twenty-five times below that of solid iron at room temperature. Two conclusions follow. First, the field cannot be a relic left over from the Earth's formation: rocks show a field for at least $3.45$ billion years, more than $10^5$ decay times, so it must be regenerated all the time. Second, the non-dipole part of the field drifts westwards by about $0.2°$ per year. Read as fluid moving at the top of the core, that is a speed $u = a\times(0.2°\text{ in rad})/\text{yr} \approx 12\unit{km/yr} \approx 0.4\unit{mm/s}$. With the outer-core thickness $L \approx 2.26\times10^6\unit{m}$ as length scale, $R_m = \mu_0\sigma u L \approx 450$, comfortably above one. Slow as it is, the flow is fast enough to win against diffusion.

## Secular variation, excursions and reversals

Changes on timescales of years to centuries are called **secular variation**. Over the past two centuries the dipole has weakened by about $6.3\,\%$ per century. The north magnetic pole (where the field is vertical, not the same as the geomagnetic pole of the fitted dipole) moved about $10\unit{km/yr}$ in the early twentieth century and at $50$ to $55\unit{km/yr}$ between about 2000 and 2020, slowing since.

On longer timescales the field reverses. Lava flows and ocean sediments record the field direction as they form, and they show at least $183$ reversals in the last $83$ million years, one every $450\,000$ years on average, at irregular intervals. The most recent full reversal, the Brunhes–Matuyama, happened about $780\,000$ years ago. A reversal takes from about one to ten thousand years, during which the field is weaker and more complicated. Sometimes polarity stays put for very long: the Cretaceous Normal Superchron lasted from about $120$ to $83$ million years ago. Shorter **excursions**, in which the field swings far from its usual direction and comes back, are more frequent; during the Laschamp excursion, about $41\,000$ years ago, the field fell to a few per cent of its normal strength. In 1963 Vine and Matthews used the reversal record to explain the stripes of alternating magnetisation parallel to mid-ocean ridges, strong evidence for seafloor spreading. Numerical dynamo models, starting with Glatzmaier and Roberts in the 1990s, reproduce spontaneous reversals, which shows they need no outside trigger.

## Checks and common mistakes

- **Limits of the dipole formula.** At $\lambda = 0$, $I = 0$ and $B = B_0$; at $\lambda \to 90°$, $I \to 90°$ and $B \to 2B_0$. Far from the Earth $B$ falls as $r^{-3}$, so at $10$ Earth radii it is a thousandth of the surface value, which is roughly where the solar wind stops it.
- **"The north magnetic pole is a north pole of the magnet."** It is the south pole of the Earth's magnet: it attracts the north end of compass needles.
- **Confusing three different poles:** the geographic pole, the geomagnetic pole of the fitted dipole, and the magnetic (dip) pole where $I = 90°$. They are hundreds to thousands of kilometres apart.
- **Thinking the field is a permanently magnetised iron core.** The core is far above the Curie temperature; the field survives only because a dynamo maintains it.
- **Reading the current decline as a reversal in progress.** The present strength is about average for the last several thousand years, and a decline does not reliably predict a reversal.

## Connections

This page builds on *Earth's internal structure*, which supplies the liquid, iron-rich outer core. The potential theory uses [Legendre polynomials](../../differential-equations/special-functions/legendre-polynomials.md) and [Laplace's equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md). The dynamo's flow is shaped by the [Coriolis force](../../mechanics/kinematics/coriolis-force.md) and driven by [convection](../../thermodynamics/temperature-and-heat/convection.md). Further out, the field traps charged particles, whose spiralling is described in *Single-particle motion in fields*, and it shields the surface from part of the flux of cosmic rays. Alongside *Seismic waves* and *Gravimetry*, magnetic measurements are one of the main windows geophysicists have into the deep Earth.
