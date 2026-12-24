---
id: electromagnetism/fields-in-matter/boundary-conditions-at-interfaces
title: Boundary conditions at interfaces
summary: Continuity relations for the electric and magnetic fields across the surface between two media.
prerequisites:
- electromagnetism/fields-in-matter/dielectrics
- electromagnetism/fields-in-matter/h-field
tags: [electromagnetism, fields-in-matter, boundary-conditions, interfaces, surface-charge, surface-current]
aliases: [condizioni al contorno per i campi elettromagnetici, condizioni di raccordo, condizioni di raccordo dei campi]
references:
- title: Interface conditions for electromagnetic fields
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Interface_conditions_for_electromagnetic_fields
  license: CC-BY-SA-4.0
  note: Checked the four conditions in words, the loop argument for E, the normal from medium 1 to medium 2, and that only free charge and free current enter the jumps of D and H.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At the surface of a glass block the properties of matter change within a few atomic layers. For fields that vary over millimetres or even over a wavelength of light, that is a sudden jump. Derivatives across the surface make no sense there, so the differential form of Maxwell's equations cannot be used at the surface itself. The integral form still can, and it tells us exactly how the field on one side is tied to the field on the other.

The result is a short list of rules. Some components pass through the surface unchanged. The others jump, by an amount set by the charge or the current on the surface. These rules do the job of glue: solve the equations in each medium separately, then join the solutions. Reflection of light, refraction, waves in metal pipes and the design of magnets all rest on them.

## The four conditions

Let the unit vector $\vers n$ be normal to the surface and point **from medium 1 to medium 2**. The indices n and t mark the components along $\vers n$ and tangential to the surface, and all fields are taken at two points facing each other, just on either side. Then

$$
D_{2n} - D_{1n} = \sigma_\text{f},\qquad \vers n\times(\vec E_2 - \vec E_1) = 0
$$

$$
B_{2n} - B_{1n} = 0,\qquad \vers n\times(\vec H_2 - \vec H_1) = \vec K_\text{f}
$$

Here $\sigma_\text{f}$ is the **free** surface charge density, in $\mathrm{C/m^2}$, and $\vec K_\text{f}$ the **free** surface current density, in $\mathrm{A/m}$: the current crossing a unit length drawn on the surface perpendicular to the flow. In words:

- the tangential part of $\vec E$ and the normal part of $\vec B$ are always continuous;
- the normal part of $\vec D$ jumps by the free surface charge, the tangential part of $\vec H$ by the free surface current.

The conditions assume a surface at rest and fields that stay finite near it. They hold for any material, linear or not, and for fields that change in time.

## Derivation: a flat box and a thin loop

**Normal components.** Put a flat box across the surface, with two faces of small area $A$ parallel to it, one in each medium, and height $h$. [Gauss's law for D](electric-displacement.md) says that the flux out of the box is the free charge inside. The outward normal is $+\vers n$ on the face in medium 2 and $-\vers n$ on the face in medium 1, so

$$
D_{2n}A - D_{1n}A + (\text{flux through the sides}) = \sigma_\text{f}A + \rho_\text{f}Ah
$$

Now let $h \to 0$ with $A$ fixed. The area of the sides vanishes, and so does the charge spread through the volume with finite density $\rho_\text{f}$. Only the charge on the surface itself remains. Dividing by $A$ gives the first condition. The flux of $\vec B$ out of any closed surface is zero, so the same box gives $B_{2n} = B_{1n}$.

**Tangential components.** Choose a unit vector $\vers t$ along the surface. Draw a narrow rectangle with two sides of small length $\ell$ parallel to $\vers t$, one in each medium, joined by two sides of length $h$ along $\vers n$. Faraday's law for this loop reads

$$
E_{2t}\,\ell - E_{1t}\,\ell + (\text{short sides}) = -\frac{\dd}{\dd t}(\text{flux of }\vec B\text{ through the loop})
$$

up to a common sign, fixed by the sense of travel. As $h \to 0$ the short sides contribute nothing. The area $\ell h$ also vanishes, and with it the flux of $\vec B$ and its rate of change, as long as the field is finite. So $E_{2t} = E_{1t}$ for every direction $\vers t$, even in a rapidly changing field.

For $\vec H$ the law is $\oint\vec H\cdot\dd\vec\ell = I_\text{f} + \frac{\dd}{\dd t}(\text{flux of }\vec D)$, where the last term is the *displacement current* in matter. That term vanishes with the area. A free current flowing *on* the surface does not: the loop encloses $K_\text{f}\ell$, where $K_\text{f}$ is the component perpendicular to the rectangle. The jump of $\vec H$ is therefore perpendicular to the current, which is what the cross product in the fourth condition says.

![Left: the flat box that gives the conditions on normal components, and the narrow loop that gives those on tangential ones. Middle: an electric field crossing from air into glass of relative permittivity 4.7, drawn to scale; the tangential part (dashed) is the same on both sides, the normal part (dotted) shrinks, and the line bends away from the normal. Right: a magnetic field leaving a material of relative permeability 5; the normal part is the same, the tangential part shrinks, and the line comes out closer to the normal](../../../figures/electromagnetism/fields-in-matter/interface-box-loop-and-bending.svg)

## The same rules in terms of all charges and currents

The vacuum forms of Gauss's and Ampere's laws count free and bound sources together. The same box and loop then give

$$
\varepsilon_0(E_{2n} - E_{1n}) = \sigma_\text{f} + \sigma_\text{b},\qquad \vers n\times(\vec B_2 - \vec B_1) = \mu_0(\vec K_\text{f} + \vec K_\text{b})
$$

with $\sigma_\text{b}$ and $\vec K_\text{b}$ the bound surface charge and current. These say *why* the normal $\vec E$ and the tangential $\vec B$ jump even without free sources: the bound ones are still there. The forms with $\vec D$ and $\vec H$ are more useful because bound sources are rarely known in advance.

**Potential.** In electrostatics the potential $\phi$ is continuous across the surface, since the work needed to cross a layer of vanishing thickness in a finite field is zero. Its slope along $\vers n$ jumps when $\varepsilon$ does.

## Two linear materials without free sources

Let $\vec D = \varepsilon\vec E$ and $\vec B = \mu\vec H$ on each side, with $\sigma_\text{f} = 0$ and $\vec K_\text{f} = 0$, the usual case for two insulators. Then

$$
\varepsilon_1E_{1n} = \varepsilon_2E_{2n},\quad E_{1t} = E_{2t},\qquad B_{1n} = B_{2n},\quad \frac{B_{1t}}{\mu_1} = \frac{B_{2t}}{\mu_2}
$$

If $\theta$ is the angle between a field line and the normal, $\tan\theta = E_t/E_n$ in the electric case and $B_t/B_n$ in the magnetic one. Dividing the equations,

$$
\frac{\tan\theta_1}{\tan\theta_2} = \frac{\varepsilon_1}{\varepsilon_2}\ \ (\text{lines of }\vec E),\qquad \frac{\tan\theta_1}{\tan\theta_2} = \frac{\mu_1}{\mu_2}\ \ (\text{lines of }\vec B)
$$

This bending of static field lines is not Snell's law, which concerns the direction of travel of a wave and contains sines.

## At the surface of a perfect conductor

Metals reflect radio waves and microwaves so well that they are often idealized as **perfect conductors**. Inside, $\vec E = 0$, and by Faraday's law $\vec B$ cannot change in time, so the oscillating part of $\vec B$ is zero too. Let $\vers n$ point out of the metal. The conditions for the oscillating fields just outside become

$$
E_t = 0,\qquad B_n = 0,\qquad \sigma_\text{f} = D_n,\qquad \vec K_\text{f} = \vers n\times\vec H
$$

The first two restrict the field. The last two then tell how much charge and current the surface must carry. In a real metal the current fills a layer about one *skin depth* thick, and the conditions are good when that depth is much smaller than all other lengths in the problem.

## Worked examples

**An electric field entering glass.** In air, close to a Pyrex surface ($\varepsilon_r = 4.7$) with no free charge, a static field of $1000\unit{V/m}$ makes $45^\circ$ with the normal. Both components are $707\unit{V/m}$. In the glass $E_t = 707\unit{V/m}$ still, and $E_n = 707/4.7 = 150\unit{V/m}$. The field there is $723\unit{V/m}$ at $78^\circ$ from the normal. With $\vers n$ from air to glass, the bound charge on the surface is $\varepsilon_0(150 - 707)\unit{V/m} = -4.9\unit{nC/m^2}$: negative, as expected where field lines enter.

**A magnetic field leaving iron.** Inside iron, treated as linear with $\mu_r = 1000$, a field of $1.0\unit T$ runs almost along the surface, at $80^\circ$ from the normal. Then $B_n = 0.174\unit T$ and $B_t = 0.985\unit T$. In the air outside, $B_n$ is the same, but $B_t = 0.985\unit T/1000 = 0.98\unit{mT}$. The angle is $\arctan(\tan80^\circ/1000) = 0.32^\circ$. Lines of $\vec B$ leave soft iron almost at right angles unless they run almost exactly along it, and this is why iron can guide magnetic flux.

**Free charge at a leaky interface.** Two layers, each $1.0\unit{mm}$ thick, fill a capacitor held at $100\unit V$. Layer 1 has $\varepsilon_r = 2$ and conductivity $4\times10^{-12}\unit{S/m}$; layer 2 has $\varepsilon_r = 4$ and $1\times10^{-12}\unit{S/m}$. Just after the voltage is applied no free charge has reached the interface, $D$ is continuous, and $E_1 = 66.7$, $E_2 = 33.3\unit{kV/m}$. In the final steady state the *current density* must be the same in both layers, so $E_1/E_2 = 1/4$, and $E_1 = 20$, $E_2 = 80\unit{kV/m}$. The first condition now gives

$$
\sigma_\text{f} = \varepsilon_0(4\times80 - 2\times20)\unit{kV/m} = 2.5\unit{\mu C/m^2}
$$

So $\sigma_\text{f} = 0$ is an assumption about good insulators or rapidly changing fields, not a law.

**Current in a mirror.** A plane wave of amplitude $E_0 = 1.0\unit{V/m}$ in vacuum meets a perfect conductor head on. To keep $E_t = 0$ the reflected wave has amplitude $-E_0$ at the surface. Reversing both the direction of travel and $\vec E$ leaves $\vec B$ unchanged, so the two magnetic fields add up: $H = 2E_0/\mu_0c = 5.3\unit{mA/m}$. The surface carries an oscillating current of amplitude $5.3\unit{mA}$ per metre of width.

## Checks

- **Dimensions.** $D$ and $\sigma_\text{f}$ are both in $\mathrm{C/m^2}$; $H$ and $K_\text{f}$ both in $\mathrm{A/m}$.
- **Same medium on both sides.** With $\varepsilon_1 = \varepsilon_2$, $\mu_1 = \mu_2$ and no surface sources, every component is continuous, and an imagined surface has no effect.
- **Metal in electrostatics.** With $\vec E_1 = 0$, $E_t = 0$ and $E_n = \sigma_\text{f}/\varepsilon_0$ in vacuum, the known field at the surface of a *conductor*.

**Are all four needed?** For fields oscillating as $e^{-i\omega t}$ with $\omega \ne 0$ and no surface sources, two are enough. Let the surface be $z = 0$. The $z$ component of Faraday's law is $\partial E_y/\partial x - \partial E_x/\partial y = i\omega B_z$. It contains only tangential components and derivatives *along* the surface. If $E_x$ and $E_y$ agree on the two sides at every point of the surface, so do these derivatives, and hence $B_z$. In the same way continuity of tangential $\vec H$ implies that of $D_z$. In wave problems it is enough to impose the two tangential conditions; the others serve as a check.

## Common mistakes and limits

- **Making the wrong component jump.** The normal $\vec E$ and the tangential $\vec B$ change at a boundary even when it carries no free charge or current.
- **Putting bound charge into $\sigma_\text{f}$.** It is already contained in $\vec D$.
- **Adding a surface current to an ordinary conductor.** With finite conductivity and a finite field, the current is spread over a volume, and $\vec K_\text{f} = 0$. A true surface current belongs to the perfect conductor or to a thin layer idealized as a surface.
- **Comparing fields at distant points.** The conditions link the two sides at the *same* point of the surface.
- **Going down to atomic distances.** The averaged fields and the sharp surface lose their meaning there.

## Connections

The page completes the description of matter by [dielectrics](dielectrics.md) and by the [field H](h-field.md), whose surface rules it extends to time-varying fields. Applied to a light wave at a glass surface, the tangential conditions give the *Fresnel equations*. The conditions at a perfect conductor select the modes of *waveguides* and of *resonant cavities*.
