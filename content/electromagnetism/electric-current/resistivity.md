---
id: electromagnetism/electric-current/resistivity
title: Resistivity
summary: The material property relating field to current density, its temperature dependence, and resistance of wires.
prerequisites:
- electromagnetism/electric-current/ohms-law
tags: [electromagnetism, electric-current, resistivity, resistance, conductors, temperature-coefficient]
aliases: [resistività elettrica, resistenza specifica, seconda legge di Ohm]
references:
- title: Electrical resistivity and conductivity
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Electrical_resistivity_and_conductivity
  license: CC-BY-SA-4.0
  note: Checked resistivities and temperature coefficients at 20 °C, the linear approximation, residual resistivity, Matthiessen's rule, and the behaviour of semiconductors and superconductors.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A long thin copper wire resists a current more than a short thick one, yet both are made of the same stuff. Resistivity separates the two influences. It is what is left of the resistance once the length and thickness of the sample have been taken out: a number that belongs to the material, in the way that density belongs to a material and mass to an object. Knowing it, you can predict the resistance of a conductor of any shape before building it.

The picture to keep in mind is a small cube inside the conductor. An electric field pushes charge through the cube, and the resistivity says how strong a field is needed for each unit of current density. Good conductors need almost none; insulators need an enormous one. From silver to glass the resistivity grows by about nineteen powers of ten or more, one of the widest ranges of any material property.

## Definition and units

[Ohm's law](ohms-law.md) in local form says that in many materials the [current density](current-density.md) $\vec J$ is proportional to the field, $\vec J = \sigma\vec E$, where $\sigma$ is the conductivity. The **resistivity** $\rho$ is the inverse of the conductivity, so

$$
\vec E = \rho\,\vec J,\qquad \rho = \frac{1}{\sigma}
$$

Here $\vec E$ is the electric field in $\mathrm{V/m}$ and $\vec J$ the current density in $\mathrm{A/m^2}$. The unit of $\rho$ is therefore

$$
\frac{\mathrm{V/m}}{\mathrm{A/m^2}} = \frac{\mathrm V}{\mathrm A}\,\mathrm m = \Omega\,\mathrm m
$$

the ohm metre, and $\sigma$ is measured in $\mathrm{\Omega^{-1}\,m^{-1}}$, also written $\mathrm{S/m}$ (siemens per metre).

Two symbols are overloaded. In electrostatics $\rho$ is the volume charge density and $\sigma$ the surface charge density. On this page they always mean resistivity and conductivity; the units tell the two uses apart.

The equation above assumes an **isotropic** material, one that conducts equally well in all directions, so that $\vec E$ and $\vec J$ are parallel. In some crystals, graphite for example, conduction is easier in some directions than in others, and $\rho$ has to be replaced by a tensor.

## From resistivity to the resistance of a wire

Take a straight wire of length $\ell$ and constant cross-section $A$, made of a uniform material, with a steady current $I$ entering at one end and leaving at the other. The current is spread evenly over the section and runs along the wire. The derivation has four steps.

1. The current is the flux of $\vec J$ through the section, so $I = JA$, and $J = I/A$. In a steady state the same $I$ crosses every section, and $A$ is constant, so $J$ is the same all along the wire.
2. The field in the wire is $E = \rho J = \rho I/A$, directed along the wire and also uniform.
3. The potential difference between the ends is the line integral of the field, $\Delta V = \int_0^\ell E\,\dd x = E\ell = \rho\ell I/A$.
4. The resistance is defined as $R = \Delta V/I$, so

$$
R = \rho\,\frac{\ell}{A}
$$

Doubling the length doubles the resistance, as putting two equal wires in series does; doubling the area halves it, as putting two in parallel does. Dimensional check: $\Omega\,\mathrm m\times\mathrm m/\mathrm{m^2} = \Omega$.

If the section varies slowly along the wire, or the material changes, the same reasoning applies to each slice of thickness $\dd x$. The slices carry the same current one after the other, so their resistances add:

$$
R = \int_0^\ell \frac{\rho(x)}{A(x)}\,\dd x
$$

The same method works when the current spreads out. For the leakage through the insulation of a coaxial cable, current flows radially between cylinders of radii $a$ and $b$ and length $L$. The area at radius $r$ is $2\pi rL$, so

$$
R = \int_a^b\frac{\rho}{2\pi rL}\,\dd r = \frac{\rho}{2\pi L}\ln\frac ba
$$

A longer cable now has a *smaller* leakage resistance, because the length adds area for the current rather than distance to travel.

## How resistivity depends on temperature

![Left: resistivity against temperature computed for a model metal, scaled to the room-temperature value of copper. The pure sample (solid) falls almost to zero on cooling, the impure one (long dashes) levels off at a residual value, and the linear formula (dots), tangent at 293 K (black dot), works only over a limited range. Right: resistivities of common materials at 20 °C on a logarithmic scale; the bar for glass shows its range](../../../figures/electromagnetism/electric-current/resistivity-temperature-and-materials.svg)

In a **metal**, the number of mobile electrons hardly changes with temperature. What changes is how often they are scattered, because hotter atoms vibrate more. The resistivity therefore rises with temperature, and near room temperature the rise is close to a straight line. Expanding around a reference temperature $T_0$ and keeping the first-order term gives

$$
\rho(T) \approx \rho_0\left[1 + \alpha\,(T - T_0)\right],\qquad \alpha = \frac{1}{\rho_0}\left.\frac{\dd\rho}{\dd T}\right|_{T_0}
$$

where $\rho_0 = \rho(T_0)$ and $\alpha$, the **temperature coefficient**, is in $\mathrm{K^{-1}}$. A value of $\alpha$ always refers to the temperature $T_0$ at which it is quoted.

| Material (at $20\,^\circ\mathrm C$) | $\rho$ ($10^{-8}\ \Omega\,\mathrm m$) | $\alpha$ ($10^{-3}\ \mathrm{K^{-1}}$) |
|---|---|---|
| silver | 1.59 | 3.80 |
| copper | 1.68 | 4.04 |
| aluminium | 2.82 | 3.90 |
| tungsten | 5.60 | 4.50 |
| iron | 9.70 | 5.00 |
| constantan (alloy) | 49.0 | 0.008 |
| nichrome (alloy) | 110 | 0.40 |

Most pure metals have $\alpha$ close to $4\times10^{-3}\unit{K^{-1}}$. There is a reason: if $\rho$ were exactly proportional to the absolute temperature, then $\alpha$ would be $1/T_0 = 1/(293\unit K) = 3.4\times10^{-3}\unit{K^{-1}}$, whatever the metal.

On cooling, the line bends and the resistivity levels off at a constant, the **residual resistivity**, caused by impurities and crystal defects, which scatter electrons at any temperature. To a good approximation the contributions simply add, $\rho(T) = \rho_\text{res} + \rho_\text{vib}(T)$, which is **Matthiessen's rule**. It explains why alloys, full of disorder, have a large $\rho$ and a small $\alpha$: the constant term dominates. In a **superconductor** something different happens: below a critical temperature the resistivity drops abruptly to zero.

In a pure **semiconductor** such as silicon the trend is reversed. Heating frees more carriers, roughly exponentially, and this outweighs the extra scattering, so the resistivity falls and $\alpha$ is negative.

## Worked examples

**A house cable.** A copper cable of cross-section $1.5\unit{mm^2}$ feeds an appliance $10\unit m$ away, so the current travels $\ell = 20\unit m$ out and back. At $20\,^\circ\mathrm C$

$$
R = \frac{1.68\times10^{-8}\unit{\Omega\,m}\times 20\unit m}{1.5\times10^{-6}\unit{m^2}} = 0.224\unit{\Omega}
$$

With a current of $10\unit A$ the cable drops $2.24\unit V$, about one per cent of $230\unit V$. If it warms to $70\,^\circ\mathrm C$, the factor $1 + 4.04\times10^{-3}\times50 = 1.202$ raises the resistance to $0.269\unit\Omega$.

**A heating element.** To get $26.5\unit\Omega$ from nichrome wire of diameter $0.40\unit{mm}$, whose section is $A = 1.257\times10^{-7}\unit{m^2}$, you need $\ell = RA/\rho = 3.0\unit m$, easily wound into a coil. Copper wire of the same diameter would have to be $198\unit m$ long, and its resistance would change ten times more, in proportion, for each degree of heating.

**A winding as its own thermometer.** The copper winding of a motor has $2.00\unit\Omega$ at $20\,^\circ\mathrm C$ and $2.40\unit\Omega$ while running. Ignoring the tiny thermal expansion, $R/R_0 = 1 + \alpha\,\Delta T$, so

$$
\Delta T = \frac{1.20 - 1}{4.04\times10^{-3}\unit{K^{-1}}} = 49.5\unit K
$$

and the average temperature of the winding is about $70\,^\circ\mathrm C$, measured without opening the motor. Resistance [thermometers](../../thermodynamics/temperature-and-heat/thermometry.md) work in the same way.

## Common mistakes and limits

- **Confusing resistivity with resistance.** Cutting a wire in half halves $R$ and leaves $\rho$ untouched.
- **Using the diameter for the area.** $A$ goes as the square of the diameter: a wire twice as thick has a quarter of the resistance.
- **Mixing area units.** $1\unit{mm^2} = 10^{-6}\unit{m^2}$, not $10^{-3}\unit{m^2}$.
- **Stretching the linear formula too far.** Followed down to about $46\unit K$, the line for copper would give zero resistivity, and below that a negative one. It is a tangent, not a law.
- **Using $R = \rho\ell/A$ when the current is not uniform.** Near contacts, in short thick blocks, or in wires carrying high-frequency current (which crowds towards the surface), $J$ varies across the section and the field has to be worked out first.
- **Expecting every device to have a resistivity.** The definition is useful when $\rho$ does not depend on $E$. For a diode it says little.

## Connections

This page turns the local form of [Ohm's law](ohms-law.md) into numbers for real objects. The method of adding slices is the same as for [thermal conduction](../../thermodynamics/temperature-and-heat/thermal-conduction.md), with potential in place of temperature and current in place of heat flow. *Joule heating* uses $\rho J^2$ as the heat released per unit volume. The *Drude model* asks where $\rho$ comes from and relates it to the time between collisions of the electrons, and *Kirchhoff's laws* take the resistances computed here as given and combine them into circuits.
