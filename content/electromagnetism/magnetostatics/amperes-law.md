---
id: electromagnetism/magnetostatics/amperes-law
title: Ampere's law
summary: The circulation of the magnetic field around a closed loop equals the enclosed current times the vacuum permeability.
prerequisites: [electromagnetism/magnetostatics/biot-savart-law]
tags: [electromagnetism, magnetostatics, circulation, solenoid, steady-currents]
aliases: [legge di Ampère, teorema della circuitazione di Ampère, teorema di Ampère]
references:
  - title: Magnetostatics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Magnetostatics
    license: CC-BY-SA-4.0
    note: Checked the differential and integral forms of Ampere's law and of the zero divergence of B, and the restriction to steady or slowly varying currents.
  - title: Solenoid
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Solenoid
    license: CC-BY-SA-4.0
    note: Checked that a long solenoid has a uniform axial field inside, independent of its cross-section, and practically none outside, by applying Ampere's law to rectangular loops.
  - title: Displacement current
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Displacement_current
    license: CC-BY-SA-4.0
    note: Checked why the law fails for a charging capacitor and conflicts with the continuity equation, and that the added term cures both.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Walk round a long straight wire that carries a current, on a circle centred on the wire and in the right sense, and the magnetic field points along your path at every step. Walk round a circle that leaves the wire outside, and the field helps you on one stretch and hinders you on another, so that the total is zero. Ampere's law turns this into a precise statement: add up the component of the magnetic field along any closed path, and the result depends on one thing only, the current that passes through the loop.

The law contains the same physics as the [Biot-Savart law](biot-savart-law.md) for steady currents, but it is organised differently. Biot-Savart builds the field piece by piece from the sources. Ampere's law constrains the field as a whole, and when the arrangement is symmetric enough, that constraint gives the answer in one line.

## Statement

Let $C$ be a closed path and $S$ any surface with $C$ as its edge. In vacuum, with steady currents,

$$
\oint_C\vec B\cdot\dd\vec\ell=\mu_0I_\text{enc},\qquad I_\text{enc}=\int_S\vec J\cdot\vers n\,\dd A .
$$

Here $\vec B$ is the magnetic field (in $\mathrm{T}$), $\vec J$ the [current density](../electric-current/current-density.md) (in $\mathrm{A/m^2}$), $\mu_0\approx4\pi\times10^{-7}\unit{T\,m/A}$ the vacuum permeability, and $I_\text{enc}$ the net current through $S$. Curl the fingers of the right hand along the sense of travel on $C$: the thumb gives the direction of $\vers n$, in which current counts as positive. A wire that crosses $S$ several times, like the turns of a coil, counts once for each crossing.

The surface can be chosen freely because steady currents satisfy $\nabla\cdot\vec J=0$: whatever flows through one surface with edge $C$ flows through every other.

The local form is

$$
\nabla\times\vec B=\mu_0\vec J .
$$

The two are equivalent by [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md), $\oint_C\vec B\cdot\dd\vec\ell=\int_S(\nabla\times\vec B)\cdot\vers n\,\dd A$, applied to every possible loop.

## Derivation from the Biot-Savart law

Let the currents occupy a finite region; an infinite wire or solenoid is the limit of a very long one. Write $\vec R=\vec r-\vec r\,'$ and start from

$$
\vec B(\vec r)=\frac{\mu_0}{4\pi}\int\frac{\vec J(\vec r\,')\times\vec R}{R^3}\,\dd V' .
$$

**Step 1: write $\vec B$ as a curl.** Since $\nabla(1/R)=-\vec R/R^3$,

$$
\frac{\vec J\times\vec R}{R^3}=-\vec J\times\nabla\frac1R=\nabla\frac1R\times\vec J=\nabla\times\frac{\vec J(\vec r\,')}{R} .
$$

The last step uses $\nabla\times(f\vec J)=\nabla f\times\vec J+f\,\nabla\times\vec J$, in which $\nabla\times\vec J(\vec r\,')=0$ because $\nabla$ acts on $\vec r$, not on $\vec r\,'$. So $\vec B=\nabla\times\vec A$ with

$$
\vec A(\vec r)=\frac{\mu_0}{4\pi}\int\frac{\vec J(\vec r\,')}{R}\,\dd V' .
$$

**Step 2: take the curl.** The identity $\nabla\times(\nabla\times\vec A)=\nabla(\nabla\cdot\vec A)-\nabla^2\vec A$ gives

$$
\nabla\times\vec B=\nabla(\nabla\cdot\vec A)-\nabla^2\vec A .
$$

**Step 3: the divergence of $\vec A$ vanishes.** Let $\nabla'$ act on $\vec r\,'$. Then $\nabla(1/R)=-\nabla'(1/R)$, and

$$
\nabla\cdot\frac{\vec J(\vec r\,')}{R}=-\vec J\cdot\nabla'\frac1R=-\nabla'\cdot\frac{\vec J}{R}+\frac{\nabla'\cdot\vec J}{R} .
$$

For steady currents the last term is zero. The integral of the other is, by the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md), a flux of $\vec J/R$ through a surface that encloses all the currents, where $\vec J=0$. So $\nabla\cdot\vec A=0$.

**Step 4: the Laplacian.** The function $1/R$ is the potential of a point source, $\nabla^2(1/R)=-4\pi\,\delta^3(\vec r-\vec r\,')$ (see [Green's functions in electrostatics](../boundary-value-problems/greens-functions-in-electrostatics.md)). Hence

$$
-\nabla^2\vec A=\frac{\mu_0}{4\pi}\int\vec J(\vec r\,')\,4\pi\,\delta^3(\vec r-\vec r\,')\,\dd V'=\mu_0\vec J(\vec r) ,
$$

and therefore $\nabla\times\vec B=\mu_0\vec J$. Step 3 shows exactly where steadiness is needed.

## Worked example: a wire of finite thickness

A long straight wire of radius $a$ carries a current $I$ spread uniformly over its section. By symmetry the field circles the axis and its size depends only on the distance $r$. On a circle of radius $r$, $\oint\vec B\cdot\dd\vec\ell=2\pi rB$.

Outside, $r>a$, the whole current is enclosed:

$$
B=\frac{\mu_0I}{2\pi r} .
$$

Inside, $r<a$, only the fraction $r^2/a^2$ is:

$$
2\pi rB=\mu_0I\frac{r^2}{a^2}\quad\Rightarrow\quad B=\frac{\mu_0Ir}{2\pi a^2} .
$$

For $I=10\unit{A}$ and $a=1.0\unit{mm}$ the field is $1.0\unit{mT}$ halfway out from the axis, reaches its maximum of $2.0\unit{mT}$ at the surface, and falls to $40\unit{\mu T}$ at $5.0\unit{cm}$, the same value that the Biot-Savart integral gives for a thin wire.

![Left: a long solenoid cut along its axis, with the dashed path used in Ampere's law; only its lower side, inside the solenoid and along the field, contributes to the circulation. Right: field of a thick straight wire divided by its value at the surface, growing in proportion to r inside the wire (shaded) and falling as 1/r outside.](../../../figures/electromagnetism/magnetostatics/solenoid-loop-and-thick-wire.svg)

## Worked example: solenoid and toroid

**Long solenoid.** Wind a wire closely round a long cylinder, with $n$ turns per metre and current $I$, and treat it as infinitely long.

*Direction.* The field can't depend on the position along the axis. Suppose it had a radial part. Turning the solenoid end over end reverses the current, and so must reverse $\vec B$; but an outward radial field stays outward when turned over. So the radial part is zero. A circle round the axis, inside the solenoid, encloses no current, so there is no part running round the axis either. (Outside, the slight pitch of the winding leaves a small one, neglected here.) The field is axial.

*Size.* A rectangle with two sides of length $\ell$ parallel to the axis, lying entirely outside, encloses no current. The axial field is therefore the same at any distance outside, and since it vanishes far away, it is zero everywhere outside. Now let the rectangle straddle the winding, as on the left of the figure. Only the inner side contributes $B\ell$, and $n\ell$ turns pass through:

$$
B\ell=\mu_0n\ell I\quad\Rightarrow\quad B=\mu_0nI .
$$

The distance of the inner side from the axis does not appear, so the field inside is uniform. With $n=2000\unit{m^{-1}}$ and $I=3.0\unit{A}$, $B=7.5\unit{mT}$. The radius of the solenoid plays no part.

**Toroid.** Bend the solenoid into a ring with $N$ turns in all. A circle of radius $r$ inside the winding is crossed by the current $NI$, so $B=\mu_0NI/(2\pi r)$. For $N=500$, $I=2.0\unit{A}$, $r=10\unit{cm}$ this is $2.0\unit{mT}$.

## Checks and limiting cases

**Dimensions.** $\oint\vec B\cdot\dd\vec\ell$ is in $\mathrm{T\,m}$, and $\mu_0I$ in $\mathrm{(T\,m/A)\cdot A=T\,m}$.

**Continuity.** At $r=a$ both formulas for the thick wire give $\mu_0I/(2\pi a)$. On the axis $B=0$, as symmetry demands.

**Local form.** Inside the wire, $\vec B$ circles the axis with $B=\tfrac12\mu_0Jr$, where $J=I/(\pi a^2)$. The curl along the axis is $\frac1r\frac{\dd}{\dd r}(rB)=\mu_0J$, as required. Outside, $rB$ is constant and the curl is zero, although the field circles the wire.

**Large toroid.** When $r$ is large compared with the width of the winding, $N/(2\pi r)$ is the number of turns per metre and the solenoid result returns.

## Common mistakes and limits

- **"If $I_\text{enc}=0$, then $\vec B=0$."** Only the circulation is zero. Currents outside the loop do produce a field on it; their contributions cancel over the whole path.
- **Using the law without symmetry.** It is always true for steady currents but gives $B$ only if $B$ can be taken out of the integral. For a finite loop of wire, or a short solenoid, use Biot-Savart.
- **Applying it to a piece of wire.** A finite segment is not a steady current by itself. The law then has no definite right-hand side, because different surfaces are crossed by different currents.
- **Forgetting the sign of the current.** Equal and opposite currents through the loop cancel. This, together with its symmetry, is why a coaxial cable has no field outside.

The law fails when charge accumulates. The divergence of a curl is always zero, so $\nabla\times\vec B=\mu_0\vec J$ forces $\nabla\cdot\vec J=0$, while the continuity equation demands $\nabla\cdot\vec J=-\partial\rho/\partial t$. While a capacitor charges, a surface cut by the wire is crossed by the current, but a surface with the same edge passing between the plates is not. The repair is an extra term with $\partial\vec E/\partial t$.

## Connections

The law rests on the [Biot-Savart law](biot-savart-law.md) and plays for magnetic fields the part that Gauss's law plays for electric ones. The auxiliary field $\vec A$ of the derivation becomes the *magnetic vector potential*. In magnetic materials, bound currents join $\vec J$, and the law is rewritten for *the auxiliary field H*. The *displacement current* completes it for fields that vary in time, and the result is one of *Maxwell's equations*.
