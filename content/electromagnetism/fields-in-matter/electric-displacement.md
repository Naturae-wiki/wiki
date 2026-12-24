---
id: electromagnetism/fields-in-matter/electric-displacement
title: Electric displacement field
summary: The field D, defined to have free charge as its only source in Gauss's law.
prerequisites:
- electromagnetism/fields-in-matter/polarization
tags: [electromagnetism, fields-in-matter, electric-displacement, free-charge, gauss-law, boundary-conditions]
aliases: [vettore spostamento elettrico, induzione elettrica, vettore induzione elettrica]
references:
- title: Electric displacement field
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Electric_displacement_field
  license: CC-BY-SA-4.0
  note: Checked that free charge is the only source of the divergence of D, that D also depends on P through its curl, the jump of the normal component, the electret and the capacitor example.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Put a slab of glass between the plates of a charged capacitor. The charge on the plates is under your control: you put it there with a battery. The charge that appears on the faces of the glass is not. It depends on how strongly the glass is polarized, which depends on the field, which depends in turn on all the charges, those of the glass included. To find the field you seem to need the answer in advance.

The electric displacement is a way out of this circle. It is a second vector field, $\vec D$, built from the electric field and the polarization in such a way that the charges of the material drop out of [Gauss's law](../electrostatics-in-vacuum/gauss-law.md). Only the charges we control remain as sources. When the arrangement is symmetric enough, $\vec D$ can be written down at once, without knowing anything about the material.

A word of warning goes with the idea. $\vec D$ is a tool for organising the calculation, not a second kind of electric field. The electric force on a charge $q$ is still $q\vec E$.

## Free and bound charge

The charge in matter is divided into two parts. **Bound charge** is what appears when a material [polarizes](polarization.md): with polarization $\vec P$, its density is $\rho_\text{b} = -\nabla\cdot\vec P$ inside and $\sigma_\text{b} = \vec P\cdot\vers n$ on the surface. **Free charge**, with density $\rho_\text{f}$ (in $\mathrm{C/m^3}$) or $\sigma_\text{f}$ (in $\mathrm{C/m^2}$), is all the rest: electrons on a metal plate, ions in a solution, charge sprayed onto an insulator. "Free" does not mean that it can move. It means that it isn't part of the response of the material.

## Definition and Gauss's law

The [divergence](../../geometry/vector-and-tensor-calculus/divergence.md) of $\vec E$ is fixed by the total charge:

$$
\varepsilon_0\nabla\cdot\vec E = \rho_\text{f} + \rho_\text{b} = \rho_\text{f} - \nabla\cdot\vec P
$$

Bring the two divergences to the same side. Since $\varepsilon_0$ is a constant,

$$
\nabla\cdot(\varepsilon_0\vec E + \vec P) = \rho_\text{f}
$$

The combination in brackets deserves a name. The **electric displacement** is

$$
\vec D = \varepsilon_0\vec E + \vec P
$$

and it satisfies

$$
\nabla\cdot\vec D = \rho_\text{f}
$$

Integrate over a volume $V$ with closed surface $S$ and use the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md):

$$
\oint_S\vec D\cdot\vers n\,\dd A = Q_\text{f}
$$

The flux of $\vec D$ out of a closed surface equals the free charge inside. The unit of $\vec D$ is $\mathrm{C/m^2}$, like that of $\vec P$; and $\varepsilon_0\vec E$, in $\mathrm{(C/(V\,m))(V/m)}$, has the same unit. In vacuum $\vec P = 0$ and $\vec D = \varepsilon_0\vec E$, so nothing new is added there.

No assumption has been made about the material. The relation holds whether $\vec P$ is proportional to $\vec E$ or not, and also when it is permanent.

## What D does not tell you

It is tempting to conclude that $\vec D$ is the field that the free charges would produce alone, times $\varepsilon_0$. In general that is false. A vector field is determined by its divergence *and* its [curl](../../geometry/vector-and-tensor-calculus/curl.md), together with its behaviour far away. In electrostatics $\nabla\times\vec E = 0$, hence

$$
\nabla\times\vec D = \nabla\times\vec P
$$

which need not vanish. In particular, at the side surface of a polarized body $\vec P$ drops abruptly to zero, and there its curl is concentrated. There is no potential for $\vec D$ in general, and no Coulomb's law for it.

So $\vec D$ can be found from the free charge alone only if something else fixes its direction. Spherical, cylindrical or plane symmetry of the whole arrangement, *material included*, does that. Then the flux through a well-chosen surface gives the magnitude, as in vacuum.

## Conditions at a surface

Let $\vers n$ point from medium 1 to medium 2 across a surface with free charge density $\sigma_\text{f}$.

**Normal component.** Take a flat box straddling the surface, with faces of area $A$ and a height that shrinks to zero. The sides contribute no flux in the limit, so $(\vec D_2\cdot\vers n - \vec D_1\cdot\vers n)A = \sigma_\text{f}A$ and

$$
D_{2n} - D_{1n} = \sigma_\text{f}
$$

Where there is no free charge, the normal component of $\vec D$ is continuous, even though that of $\vec E$ jumps because of the bound charge.

**Tangential component.** Take a narrow rectangle with two sides of length $\ell$ parallel to the surface, one on each side. Since $\oint\vec E\cdot\dd\vec\ell = 0$ and the short sides can be made as short as we like, $E_{1t}\ell - E_{2t}\ell = 0$:

$$
E_{2t} = E_{1t}
$$

It is the tangential part of $\vec E$, not of $\vec D$, that is continuous. These two rules are the usual starting point for problems with several materials.

![Left: a slab between charged plates, drawn once for each field; each line stands for one fifth of the charge density on the plates. D runs from plate to plate, three lines of the electric field end on the bound charge of the slab, and P exists only inside it. Right: a uniformly polarized sphere with no free charge. Outside, E and D have the same shape; inside they point in opposite directions, and the lines of D close on themselves](../../../figures/electromagnetism/fields-in-matter/displacement-slab-and-electret.svg)

## Worked example: a slab in a capacitor

Two large plates $1.0\unit{mm}$ apart carry free charge densities $\pm1.0\times10^{-5}\unit{C/m^2}$ and are disconnected from any battery. In vacuum the field is $E_0 = \sigma_\text{f}/\varepsilon_0 = 1.13\times10^6\unit{V/m}$ and the voltage $1130\unit V$. An insulating slab is then slid in, filling the gap, and the voltage drops to $452\unit V$. What has happened inside?

**Step 1: D.** By symmetry $\vec D$ is perpendicular to the plates. A flat box with one face inside the metal, where all fields vanish, and the other in the gap contains only the free charge of the plate. So $D = \sigma_\text{f} = 1.0\times10^{-5}\unit{C/m^2}$, with or without the slab.

**Step 2: E.** From the voltage, $E = 452\unit V/10^{-3}\unit m = 4.52\times10^5\unit{V/m}$ and $\varepsilon_0E = 4.0\times10^{-6}\unit{C/m^2}$.

**Step 3: P.** By definition $P = D - \varepsilon_0E = 6.0\times10^{-6}\unit{C/m^2}$, pointing the same way as the field.

The faces of the slab therefore carry $\mp6.0\times10^{-6}\unit{C/m^2}$ of bound charge, negative next to the positive plate. They cancel $60\%$ of the charge on the plates as far as $\vec E$ is concerned, which is the case drawn on the left of the figure. If the slab filled only part of the thickness, $\vec D$ would be the same in the slab and in the empty part, while $E$ would be $1.13\times10^6\unit{V/m}$ in the empty part and $4.52\times10^5\unit{V/m}$ in the slab.

## Worked example: a charged ball with a shell

A metal ball of radius $a = 1.0\unit{cm}$ carries $q = 1.0\unit{nC}$ and is covered with a layer of any insulator with the same properties in all directions, out to a radius $b$. Everything has spherical symmetry, so a sphere of radius $r > a$ gives

$$
4\pi r^2D = q\quad\Rightarrow\quad D = \frac{q}{4\pi r^2}
$$

inside the layer and outside it alike. At $r = 2.0\unit{cm}$, $D = 1.99\times10^{-7}\unit{C/m^2}$. If that point is outside the layer, $P = 0$ and $E = D/\varepsilon_0 = 2.25\times10^4\unit{V/m}$: the layer has no effect there, because its total bound charge is zero. If it is inside, $E$ is smaller, and to know by how much we need the law that links $\vec P$ to $\vec E$ in that material.

## Worked example: D without free charge

A sphere with uniform permanent polarization $\vec P$, an *electret*, contains no free charge. Is $\vec D$ zero? No. The page on [polarization](polarization.md) found $\vec E = -\vec P/3\varepsilon_0$ inside, so

$$
\vec D = \varepsilon_0\left(-\frac{\vec P}{3\varepsilon_0}\right) + \vec P = \tfrac23\vec P
$$

With $P = 1.0\times10^{-5}\unit{C/m^2}$, $D = 6.7\times10^{-6}\unit{C/m^2}$. Without free charge the lines of $\vec D$ have no beginning and no end, and here they close on themselves: they go along $\vec P$ inside and return outside. The spherical *shape* does not help Gauss's law here, since the direction of $\vec P$ breaks the symmetry.

**Check at the surface.** The outside field is that of a dipole $\tfrac43\pi R^3\vec P$, whose radial component at $r = R$ is $E_r = 2P\cos\theta/3\varepsilon_0$, with $\theta$ measured from $\vec P$. So $D_r = \tfrac23P\cos\theta$, equal to the value inside: the normal component is continuous, as it must be with $\sigma_\text{f} = 0$. The tangential component of $\vec D$ is not. On the equator it is $+\tfrac23P$ inside and $-\tfrac13P$ outside.

## Common mistakes and limits

- **Taking $\vec D$ as the cause of the force.** The force on a charge at rest is $q\vec E$.
- **Saying "no free charge, so $\vec D = 0$".** The electret is the counterexample. Zero divergence is not zero field.
- **Forgetting symmetry.** A block of glass near a point charge breaks the spherical symmetry, and $\vec D$ is then not $q\vers r/4\pi r^2$.
- **Leaving out the $4\pi$ of other systems.** In Gaussian units the definition is $\vec D = \vec E + 4\pi\vec P$, and formulas can't be copied from one system to the other.
- **Counting bound charge twice.** Use either $\vec E$ with all the charge or $\vec D$ with the free charge, never $\vec D$ with both.

Like $\vec P$, the field $\vec D$ is an average over regions containing many molecules, and it has no meaning on the scale of a single one.

## Connections

The page rewrites the Gauss's law of [polarization](polarization.md) in terms of free charge. To go further one needs a relation between $\vec P$ and $\vec E$. *Dielectrics* takes the simplest, a proportionality, and obtains $\vec D = \varepsilon\vec E$. The field $\vec D$ enters *Maxwell's equations in matter*, where its rate of change acts as a current, and *the auxiliary field H* plays the corresponding part for magnetism.
