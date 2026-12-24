---
id: electromagnetism/electrostatics-in-vacuum/conductors-in-electrostatics
title: Conductors in electrostatics
summary: "Equilibrium properties of conductors: zero internal field, equipotential bodies, surface charge and screening."
prerequisites: [electromagnetism/electrostatics-in-vacuum/gauss-law, electromagnetism/electrostatics-in-vacuum/electric-potential]
tags: [electromagnetism, electrostatics, conductors, surface-charge, screening, electrostatic-induction]
aliases: [conduttori in equilibrio elettrostatico, induzione elettrostatica, schermo elettrostatico]
references:
  - title: Electrostatic induction
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Electrostatic_induction
    license: CC-BY-SA-4.0
    note: Checked the mechanism of induction, the zero internal field, charge only on the surface, the constant potential and charging by induction.
  - title: Faraday cage
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Faraday_cage
    license: CC-BY-SA-4.0
    note: Checked Faraday's 1836 room, a charge inside a shield with and without grounding, and the lack of screening of static magnetic fields.
  - title: Electrostatics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Electrostatics
    license: CC-BY-SA-4.0
    note: Checked that the average field on a charged conductor's surface is half the outside value and that the resulting pressure is independent of the sign of the charge.
  - title: Dielectric strength
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Dielectric_strength
    license: CC-BY-SA-4.0
    note: Checked the breakdown field of air, 3 MV/m, used in the examples.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In 1836 Michael Faraday built a room coated with metal foil, let high-voltage discharges strike the outside, and found with an electroscope that there was no charge on the inside walls. The explanation needs only one property of metals. Some of their electrons are free to move through the whole body, so if there is any electric field inside, they move, and they go on moving until the charge they have piled up on the surface cancels that field.

Everything on this page is a consequence of that sentence. Keep in mind a crowd that cannot stand being pushed: it rearranges itself until nobody feels a push any more. In a metal this takes a tiny fraction of a second, and what remains is **electrostatic equilibrium**.

## The equilibrium properties

A **conductor** is a body containing charges that can move freely through it but cannot easily leave. In equilibrium, with all charges at rest:

1. The electric field is zero at every point in the material: $\vec E = 0$.
2. The conductor is an **equipotential**: $\phi$ has the same value throughout it and on its surface.
3. There is no net charge in the interior. Any excess charge lies on the surface, with density $\sigma$ in $\mathrm{C/m^2}$.
4. Just outside the surface the field is perpendicular to it, with

$$
\vec E = \frac{\sigma}{\varepsilon_0}\,\vers n
$$

where $\vers n$ is the outward unit normal and $\varepsilon_0 = 8.854\times10^{-12}\unit{C^2/(N\,m^2)}$.

Here $\vec E$ is the total field, from the conductor's own charges and from all others, averaged over many atoms.

## Derivation

**Field.** If $\vec E$ were not zero somewhere inside, the free charges there would feel a force $q\vec E$ and move, contradicting equilibrium.

**Potential.** For two points $A$ and $B$ of the conductor choose a path inside it. Then $\phi(A) - \phi(B) = \int_A^B\vec E\cdot\dd\vec\ell = 0$, by the definition of the [potential](electric-potential.md).

**Charge.** Take any closed surface lying wholly in the material. The field is zero at every point of it, so its flux is zero, and [Gauss's law](gauss-law.md) says that the enclosed charge is zero. The surface can be shrunk around any interior point, so the net density $\rho$ vanishes everywhere inside. Only the boundary is left.

**Direction of the surface field.** The surface is an equipotential, and field lines cross equipotentials at right angles. In terms of forces, a component along the surface would drive charges along it.

**Size of the surface field.** Take a flat cylindrical box across the surface, with ends of small area $A$ parallel to it, one just outside and one just inside, and negligible height. The inner end is in zero field, the side gives no flux, and the outer end gives $EA$. The charge inside the box is $\sigma A$, so

$$
EA = \frac{\sigma A}{\varepsilon_0}\quad\Rightarrow\quad E = \frac{\sigma}{\varepsilon_0}
$$

This is twice the field $\sigma/2\varepsilon_0$ of an isolated charged sheet. The patch of surface by itself does give $\sigma/2\varepsilon_0$ on each side, pointing away from it. All the other charges must supply an equal field $\sigma/2\varepsilon_0$, pointing outwards: inside, the two cancel; outside, they add.

**Outward pressure.** A patch exerts no net force on itself, so its charge $\sigma\,\dd A$ feels only the field $\sigma/2\varepsilon_0$ of the rest. The force per unit area is

$$
P = \frac{\sigma^2}{2\varepsilon_0} = \frac{\varepsilon_0E^2}{2}
$$

always outwards, whatever the sign of $\sigma$.

## Cavities and screening

**Empty cavity.** Suppose a conductor has a hole with no charge in it. If there were a field in the hole, some field line would run through it. With no charge there to begin or end on, the line would have to start at one point of the wall and end at another, and $\int\vec E\cdot\dd\vec\ell$ along it would be positive, since $\vec E$ is parallel to the line all the way. But that integral is the potential difference between two points of the same conductor, which is zero. So there is no field in the hole and, by $E = \sigma/\varepsilon_0$, no charge on its wall. Outside charges may move as they like: the space within is **screened**. This is the principle of the *Faraday cage*.

**Charge in the cavity.** If the hole contains a charge $q$, take a closed surface in the metal around it. The flux is zero, so the enclosed charge is zero, and the wall must carry a total of $-q$. If the conductor is neutral, $+q$ appears on its outer surface. The outside world therefore knows that $q$ is there, but not where in the cavity it sits: between the two surfaces the field is zero, so nothing carries that information outwards. Connecting the conductor to earth removes the outer charge, and then the screening works in both directions.

![Left: a neutral conducting sphere in a uniform field. The lines bend to meet the surface at right angles, negative charge gathers where they end and positive where they start again, and there is no field inside. Right: a charge placed off centre in a spherical cavity. The field in the cavity is lopsided, but the field outside the neutral shell is the same as for a charge at the centre of the sphere](../../../figures/electromagnetism/electrostatics-in-vacuum/conductor-sphere-and-cavity.svg)

## Worked examples

**A sphere in a uniform field.** A neutral conducting sphere of radius $R$ is put in a field $\vec E_0$ along $z$. Outside, try

$$
\phi(r, \theta) = -E_0\,r\cos\theta\left(1 - \frac{R^3}{r^3}\right)
$$

Far away this is $-E_0z$, the uniform field. At $r = R$ it is zero for every $\theta$, so the sphere is an equipotential. Both $r\cos\theta$ and $\cos\theta/r^2$ satisfy [Laplace's equation](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md), as there is no charge outside, and by the [uniqueness theorems](../boundary-value-problems/uniqueness-theorems.md) this *is* the solution. The surface charge follows from the radial field at $r = R$:

$$
\sigma = \varepsilon_0E_r = -\varepsilon_0\left.\frac{\partial\phi}{\partial r}\right|_{r=R} = 3\varepsilon_0E_0\cos\theta
$$

It is positive on the side the field points to, negative on the other, and adds up to zero. At the two poles the field is $3E_0$, three times the original. With $E_0 = 1.0\times10^5\unit{V/m}$ the density there is $\sigma = 2.7\times10^{-6}\unit{C/m^2}$.

**How much charge can a sphere hold?** Air breaks down at about $3\unit{MV/m}$. A sphere of radius $R = 15\unit{cm}$ with charge $Q$ has $E = Q/(4\pi\varepsilon_0R^2)$ and $\phi = Q/(4\pi\varepsilon_0R) = ER$. At breakdown

$$
\phi = (3\times10^6\unit{V/m})(0.15\unit{m}) = 4.5\times10^5\unit{V},\qquad Q = 4\pi\varepsilon_0R^2E = 7.5\times10^{-6}\unit{C}
$$

The surface density is $\varepsilon_0E = 2.7\times10^{-5}\unit{C/m^2}$, or $1.7\times10^{14}$ elementary charges per square metre. A metal surface has of the order of $10^{19}$ atoms per square metre, so even here only about one atom in $10^5$ is involved. The pressure is $\tfrac12\varepsilon_0E^2 = 40\unit{Pa}$, tiny compared with that of the atmosphere.

**Why points are dangerous.** Two spheres of radii $R_1 = 10\unit{cm}$ and $R_2 = 1.0\unit{cm}$, far apart, are joined by a thin wire and raised to $50\unit{kV}$. They share one potential, so $Q_1/R_1 = Q_2/R_2$: the large sphere takes ten times the charge ($556\unit{nC}$ against $55.6\unit{nC}$). The surface field, however, is $E = \phi/R$: $5.0\times10^5\unit{V/m}$ on the large sphere and $5.0\times10^6\unit{V/m}$ on the small one, beyond the breakdown of air. The more sharply curved part has less charge but a stronger field, and it is there that sparks begin.

## Checks

- **Dimensions.** $\sigma^2/\varepsilon_0$ has units $(\mathrm{C^2/m^4})/[\mathrm{C^2/(N\,m^2)}] = \mathrm{N/m^2} = \mathrm{Pa}$.
- **Sphere.** For a charged sphere $\sigma = Q/(4\pi R^2)$, and $\sigma/\varepsilon_0$ is exactly Coulomb's field at $r = R$.
- **No sphere.** As $R \to 0$ the potential of the first example returns to $-E_0r\cos\theta$: a vanishing conductor leaves the field alone.

## Common mistakes and limits

- **Taking "equipotential" for "at zero potential".** A conductor can be at any potential; only the differences within it vanish. A connection to earth fixes the value at that of the earth.
- **Assuming a uniform surface charge.** It is uniform on an isolated sphere, thanks to the symmetry. In general $\sigma$ varies, even in sign, while $\phi$ does not.
- **Using $\sigma/\varepsilon_0$ with only the local charge in mind.** The formula contains the effect of all charges, near and far.
- **Thinking that a neutral conductor feels nothing near a charge.** Charge separates in it, and the nearer, opposite charge is pulled more strongly than the farther one is pushed. It is attracted.
- **Extending this to currents.** A wire carrying current is not in equilibrium: there is a field inside it, which drives the charges.
- **Expecting screening of everything.** The argument is for static electric fields. Static magnetic fields pass through a copper or aluminium box, and a mesh stops rapidly varying fields only if its holes are much smaller than the wavelength.
- **Looking at atomic scale.** The surface charge occupies a thin layer, not a mathematical surface, and the field between the nuclei is anything but zero. The statements hold for averages over many atoms.

## Connections

The page joins [Gauss's law](gauss-law.md) with the [electric potential](electric-potential.md). Because a conductor has a single potential, proportional to its charge when it is isolated, one can define its *capacitance*. Finding the field around conductors of given shape is a boundary-value problem, solved for instance with [Green's functions](../boundary-value-problems/greens-functions-in-electrostatics.md). When the charges are kept moving, the subject becomes *current density* and *Ohm's law*.
