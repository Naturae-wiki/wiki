---
id: continuum-mechanics/stress-and-constitutive-laws/beam-bending
title: "Beam bending"
summary: "Deflection of slender beams under load according to Euler-Bernoulli theory."
prerequisites: [continuum-mechanics/stress-and-constitutive-laws/elastic-moduli]
tags: [continuum-mechanics, elasticity, beams, bending-moment, structures]
aliases: [flessione delle travi, trave di Eulero-Bernoulli, linea elastica]
references:
  - title: "Euler–Bernoulli beam theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Euler%E2%80%93Bernoulli_beam_theory"
    license: "CC-BY-SA-4.0"
    note: "Assumptions, end conditions, cantilever with end load (deflection curve, 1/3 factor) and with uniform load (1/8 factor), neglect of shear in thick beams."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Hold a plastic ruler over the edge of a table and press its free end. Flat, it bends easily; turned on its edge, it hardly moves. Nothing about the material has changed, only the way it is arranged around the middle of the section. That is the central lesson of beam theory: resistance to bending depends on the material through Young's modulus, and even more strongly on the shape of the section.

The mechanism is simple. When a bar bends downwards at the ends, the fibres near its upper surface become longer and those near the lower surface shorter. Between them there is a layer that keeps its length, the **neutral axis**. The stretched fibres pull, the shortened ones push, and together they form a couple that opposes the bending. Material far from the neutral axis is stretched more and acts with a longer lever arm, so it counts twice over.

## Setting and assumptions

Let $x$ run along a straight beam, let $y$ be the distance from the neutral axis, positive **downwards**, and let $w(x)$ be the downward deflection of the axis. The load $q(x)$, in $\mathrm{N/m}$, also acts downwards. **Euler-Bernoulli theory** assumes that

1. the beam is slender: its length is much greater than its depth;
2. plane sections stay plane and perpendicular to the bent axis;
3. slopes are small, $|w'|\ll1$, with $w'=\dd w/\dd x$;
4. the material is isotropic and linearly elastic, and the sides are free, so that $\sigma=Y\varepsilon$ along the fibres, with $Y$ Young's modulus;
5. the load acts in a plane of symmetry of the section, and there is no net axial force.

## From curvature to bending moment

If the axis has slope $w'$, the perpendicular section is tilted by the same angle, and its point at distance $y$ below the axis moves along the beam by $u_x=-y\,w'$. The strain of the fibre and its stress are

$$
\varepsilon=\frac{\partial u_x}{\partial x}=-y\,w'',\qquad \sigma=-Y\,y\,w'' .
$$

For small slopes $w''$ is the curvature, $|w''|=1/R$ with $R$ the radius of the bent axis: the strain at distance $y$ is simply $y/R$.

**Where the neutral axis is.** The total axial force on the section must vanish: $\int\sigma\,\dd A=-Yw''\int y\,\dd A=0$. So $\int y\,\dd A=0$, which says that the neutral axis passes through the centroid of the section.

**The moment.** The couple exerted by these stresses, called the **bending moment** and counted as positive when it stretches the lower fibres, is

$$
M=\int\sigma\,y\,\dd A=-Y\,I\,w'',\qquad I=\int y^2\,\dd A .
$$

$I$, in $\mathrm{m^4}$, is the **second moment of area**. It is a purely geometrical quantity, similar in form to a [moment of inertia](../../mechanics/rigid-body/moment-of-inertia.md) but without mass. The product $YI$, in $\mathrm{N\,m^2}$, is the **bending stiffness**. For a rectangle of width $b$ and depth $h$, and for a circle of diameter $d$,

$$
I=\int_{-h/2}^{h/2}y^2\,b\,\dd y=\frac{bh^3}{12},\qquad I=\frac{\pi d^4}{64} .
$$

Eliminating $w''$ between $\sigma$ and $M$ gives the stress in terms of the moment:

$$
\sigma=\frac{M\,y}{I} .
$$

It is zero on the axis and greatest at the surface.

## Equilibrium and the beam equation

Cut the beam at $x$. Besides $M$, the part on the right acts on the part on the left with a transverse **shear force** $V(x)$, positive downwards. Consider the slice between $x$ and $x+\dd x$. The vertical forces on it are $V(x+\dd x)$ on the right, $-V(x)$ on the left and the load $q\,\dd x$. Their sum is zero, and so is the sum of the torques about the left face, $M(x+\dd x)-M(x)-V(x+\dd x)\,\dd x-q\,\dd x\,(\dd x/2)$. Dividing by $\dd x$ and letting it go to zero,

$$
\frac{\dd V}{\dd x}=-q,\qquad \frac{\dd M}{\dd x}=V .
$$

Hence $M''=-q$. With $M=-YIw''$ and constant $YI$,

$$
Y\,I\,\frac{\dd^4w}{\dd x^4}=q(x) .
$$

This is the **Euler-Bernoulli beam equation**. It is of fourth order and needs four conditions, two at each end: a *clamped* end has $w=0$ and $w'=0$; a *simply supported* end has $w=0$ and $M=0$, hence $w''=0$; a *free* end has $M=0$ and $V=0$, hence $w''=w'''=0$.

## Two solved cases

**Cantilever with a force $F$ at the free end.** The beam is clamped at $x=0$ and ends at $x=L$. The force on the end has arm $L-x$ about the section at $x$ and stretches the upper fibres, so $M=-F(L-x)$ and $YIw''=F(L-x)$. Integrating twice with $w(0)=w'(0)=0$,

$$
w'=\frac{F}{YI}\left(Lx-\frac{x^2}2\right),\qquad w=\frac{F\,x^2(3L-x)}{6\,YI},\qquad w(L)=\frac{FL^3}{3\,YI} .
$$

**Beam on two supports with uniform load $q$.** Integrating $YIw''''=q$ twice, with $w''=0$ at $x=0$ and $x=L$, gives $YIw''=\tfrac12q(x^2-Lx)$. Two more integrations, with $w=0$ at both ends, give

$$
w=\frac{q\,x\,(L^3-2Lx^2+x^3)}{24\,YI},\qquad w\!\left(\tfrac L2\right)=\frac{5\,qL^4}{384\,YI},\qquad M_\text{max}=\frac{qL^2}8 .
$$

Other cases follow in the same way. For the same total load $W$, the greatest deflection is a number times $WL^3/(YI)$:

| Beam and load | Factor |
|---|---|
| cantilever, force at the end | $1/3=0.333$ |
| cantilever, uniform load | $1/8=0.125$ |
| two supports, force at the centre | $1/48=0.0208$ |
| two supports, uniform load | $5/384=0.0130$ |
| both ends clamped, uniform load | $1/384=0.0026$ |

![Left: a short piece of a bent beam. The upper fibres are stretched and pull, the lower ones are shortened and push; the stress grows in proportion to the distance from the neutral axis (dashed), and the arrows show it on the right-hand section. Right: computed shapes for the same total load. Above, a cantilever; below, a beam on two supports, drawn on a scale eight times larger](../../../figures/continuum-mechanics/stress-and-constitutive-laws/bending-stress-and-deflections.svg)

## Worked examples

**A steel ruler.** It is $25\unit{mm}$ wide and $1.0\unit{mm}$ thick, with $Y=200\unit{GPa}$, and sticks out $30\unit{cm}$ from a table. The end is pressed with $0.20\unit{N}$, about the weight of $20\unit{g}$. Then

$$
I=\frac{0.025\cdot(0.0010)^3}{12}=2.08\times10^{-12}\unit{m^4},\qquad YI=0.417\unit{N\,m^2},\qquad
w(L)=\frac{0.20\cdot0.30^3}{3\cdot0.417}=4.3\unit{mm}.
$$

At the clamp $|M|=FL=0.060\unit{N\,m}$, and the surface stress is $|M|(h/2)/I=14\unit{MPa}$. The strain there is only $7\times10^{-5}$, although the end has moved by several times the thickness: bending turns tiny strains into visible displacements. Turned on its edge, the ruler has $b$ and $h$ exchanged. $I$ grows by $(25/1.0)^2=625$, and the same force moves the end by $7\unit{\mu m}$.

**A bookshelf.** A board $90\unit{cm}$ long, $25\unit{cm}$ deep and $18\unit{mm}$ thick rests on two supports. Assume $Y=3.0\unit{GPa}$, a round value for chipboard, and a load of $250\unit{N/m}$, books and board together. Then $I=1.215\times10^{-7}\unit{m^4}$, $YI=365\unit{N\,m^2}$, and the sag at the centre is $5\cdot250\cdot0.90^4/(384\cdot365)=5.9\unit{mm}$. The greatest stress is $1.9\unit{MPa}$. A third support in the middle, or a board half as long, helps far more than a better board: with the same load per metre the sag of a simply supported span varies as $L^4$, and halving the span divides it by 16.

## Checks

- **Dimensions.** $FL^3/(YI)$ is $\mathrm{N\,m^3/(N\,m^2)}=\mathrm m$.
- **Total force.** For the cantilever $V=M'=F$ all along the beam: each section passes the load on to the clamp. For the supported beam $V(0)=\tfrac12qL$, half the load on each support.
- **Pure bending.** If $M$ is constant, $w''$ is constant and the beam bends into an arc of a circle, a parabola in the small-slope approximation.

## Common mistakes and limits

- **Mixing up $b$ and $h$.** The dimension that is cubed is the one parallel to the load.
- **Adding stiffness where it does nothing.** Material near the neutral axis carries little stress. That is the reason for I-beams and tubes.
- **Applying the theory to stubby beams.** It neglects the deflection due to shear. For a rectangular cantilever with an end force, that adds a fraction of about $0.3\,(Y/G)(h/L)^2$, with $G$ the shear modulus. For steel ($Y/G=2.6$) this is $0.8\%$ at $L=10h$ but $20\%$ at $L=2h$.
- **Applying it to large slopes.** When $w'$ is not small, $w''$ is no longer the curvature, and the horizontal shortening of the lever arm matters. A fishing rod under load needs the nonlinear theory.
- **Trusting it at the ends.** Close to a clamp or to a concentrated force, within a distance of about $h$, the stress differs from $My/I$.

## Connections

The page uses only one of the [elastic moduli](elastic-moduli.md), because the fibres are pulled and pressed with free sides. If the beam becomes a wide sheet, the sides are no longer free and bending happens in two directions: that is *plate bending*, in which the stiffness acquires a factor containing Poisson's ratio. Adding the inertia of the beam to $q$ gives its bending vibrations, such as those of a tuning fork.
