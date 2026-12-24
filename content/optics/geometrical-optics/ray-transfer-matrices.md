---
id: optics/geometrical-optics/ray-transfer-matrices
title: Ray transfer matrices
summary: Matrix (ABCD) description of paraxial ray propagation through optical elements.
prerequisites: [optics/geometrical-optics/compound-optical-systems]
tags: [optics, geometrical-optics, paraxial-optics, abcd-matrix, matrix-methods, ray-stability]
aliases: [matrici di trasferimento dei raggi, matrici ABCD, ottica matriciale]
references:
  - title: Ray transfer matrix analysis
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ray_transfer_matrix_analysis
    license: CC-BY-SA-4.0
    note: Checked the matrices of surface, thin lens and curved mirror, the determinant as ratio of the indices, the alternative convention with index times angle, and resonators treated as rows of lenses.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Following a ray through an instrument is bookkeeping. Between two elements the ray goes straight, so its height above the axis changes and its direction does not. At a thin lens the direction changes and the height does not. Two numbers, height and slope, are all there is to track, and near the axis each new pair is a *linear* combination of the old one. A linear rule for two numbers is a $2\times2$ matrix.

So every optical element gets a matrix, and an instrument of twenty elements is the product of twenty matrices: again only four numbers. They are traditionally called $A$, $B$, $C$, $D$. Once they are known, the elements inside can be forgotten. The method finds images, focal lengths and principal planes by multiplication alone, and it answers a question that ray drawings handle badly: what happens to a ray that passes through the same elements a thousand times, as light does between the mirrors of a laser?

## The state of a ray

Choose a plane perpendicular to the axis. A ray crossing it has a height $h$ above the axis, in metres, and a slope $u$, the rise per unit length travelled to the right, a pure number. The conventions are those of [compound optical systems](compound-optical-systems.md): light goes from left to right, and a radius $R$ of a surface is positive if its centre lies to the right.

Between an input plane 1 and an output plane 2 the **ray transfer matrix** is defined by

$$
\begin{pmatrix} h_2 \\ u_2 \end{pmatrix} = \begin{pmatrix} A & B \\ C & D \end{pmatrix} \begin{pmatrix} h_1 \\ u_1 \end{pmatrix} .
$$

$A$ and $D$ are pure numbers, $B$ is in metres and $C$ in $\mathrm{m^{-1}}$. The definition assumes that

- the system has rotational symmetry about the axis, and the ray lies in a plane containing it;
- angles are small, so that $\sin\theta \approx \tan\theta \approx \theta$ (the paraxial approximation).

If the ray crosses element 1, then 2, then 3, the first matrix acts first and therefore stands on the *right*:

$$
M = M_3M_2M_1 .
$$

![Top: a ray crosses a gap, where only its height changes, and then a thin lens, where only its slope changes. Bottom: a ray sent through a row of equal lenses (vertical lines), computed by repeated matrix multiplication. With lenses 0.7 focal lengths apart the ray oscillates about the axis for ever; with lenses 4.2 focal lengths apart it crosses the axis in every gap with a growing amplitude, and is lost. The horizontal scale is different in the two rows.](../../../figures/optics/geometrical-optics/ray-transfer-matrices.svg)

## The matrices of the basic elements

**Gap of length $L$.** The slope is unchanged and the height grows by $Lu_1$:

$$
M_\text{gap} = \begin{pmatrix} 1 & L \\ 0 & 1 \end{pmatrix} .
$$

**Refracting surface** of radius $R$, from index $n_1$ to $n_2$. The height is the same on the two sides. The normal at height $h$ points towards the centre, so its slope is $-h/R$. The angles between ray and normal are $u_1 + h/R$ before and $u_2 + h/R$ after. [Snell's law](reflection-and-refraction.md) for small angles is $n_1(u_1 + h/R) = n_2(u_2 + h/R)$. Solving for $u_2$,

$$
u_2 = -\frac{n_2-n_1}{n_2R}\,h + \frac{n_1}{n_2}\,u_1 \quad\Rightarrow\quad M_\text{surf} = \begin{pmatrix} 1 & 0 \\ -\dfrac{n_2-n_1}{n_2R} & \dfrac{n_1}{n_2} \end{pmatrix} .
$$

A flat surface is the case $R \to \infty$.

**Thin lens in air.** Two surfaces with no gap between them. The product is

$$
\begin{pmatrix} 1 & 0 \\ -\dfrac{1-n}{R_2} & n \end{pmatrix}\begin{pmatrix} 1 & 0 \\ -\dfrac{n-1}{nR_1} & \dfrac1n \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ -\dfrac1f & 1 \end{pmatrix}, \qquad \frac1f = (n-1)\left(\frac1{R_1}-\frac1{R_2}\right) ,
$$

and the lensmaker's equation has come out by itself.

**Spherical mirror.** Light turns back, and it is convenient to *unfold* the path: after the reflection we continue to draw the ray towards the right. A concave mirror of radius $R$ (taken as positive) then acts as a thin lens with $f = R/2$; for a convex mirror $R$ and $f$ are negative.

## What the four numbers mean

Write out $h_2 = Ah_1 + Bu_1$ and $u_2 = Ch_1 + Du_1$, and set each element to zero in turn.

- $B = 0$: $h_2$ does not depend on the slope, so all rays from one point reach one point. The planes are **object and image**, and $A$ is the transverse magnification.
- $C = 0$: parallel rays leave parallel. The system is **afocal**, a telescope, and $D$ is its angular magnification.
- $A = 0$: rays with the same direction meet at one point. The output plane is the rear focal plane.
- $D = 0$: rays from one point leave parallel. The input plane is the front focal plane.

**Determinant.** The gap and the thin lens have determinant 1, a surface has $n_1/n_2$. The determinant of a product is the product of the determinants, and intermediate indices cancel, so for any system

$$
AD - BC = \frac{n_\text{in}}{n_\text{out}} ,
$$

which is 1 if both ends are in air. This is a free check of any calculation. It also has physical content: between object and image in air, $AD = 1$, so an image $m$ times larger is formed by cones of rays $m$ times narrower.

**Cardinal points.** Let both ends be in air. A ray with $u_1 = 0$ leaves with height $Ah_1$ and slope $Ch_1$. By definition of the effective focal length that slope is $-h_1/f$, so

$$
f = -\frac1C .
$$

It meets the axis at a distance $-A/C = Af$ after the output plane: this is the back focal distance. The rear principal plane lies $f$ before that point, at $(A-1)f$ from the output plane, positive to the right. For the front one, reverse the light: the roles of $A$ and $D$ are exchanged, and the front principal plane is at $(1-D)f$ to the right of the input plane.

## Worked examples

**A telephoto pair.** Take $f_1 = 100\unit{mm}$, $f_2 = -50\unit{mm}$, $70\unit{mm}$ apart. With lengths in millimetres,

$$
M = \begin{pmatrix} 1 & 0 \\ 0.02 & 1 \end{pmatrix}\begin{pmatrix} 1 & 70 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ -0.01 & 1 \end{pmatrix} = \begin{pmatrix} 0.3 & 70 \\ -0.004 & 2.4 \end{pmatrix} .
$$

The determinant is $0.72 + 0.28 = 1$. We read $f = 250\unit{mm}$ and a back focal distance $0.3\times250 = 75\unit{mm}$, as found in [compound optical systems](compound-optical-systems.md). Now put an object $2000\unit{mm}$ before the first lens and a screen at $x$ behind the second. Two more gaps give

$$
\begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix}M\begin{pmatrix} 1 & 2000 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 0.3-0.004x & 670-5.6x \\ -0.004 & -5.6 \end{pmatrix} .
$$

The image is where $B = 0$: $x = 670/5.6 = 119.6\unit{mm}$. The magnification is $A = 0.3 - 0.4786 = -0.179$, and indeed $AD = (-0.179)(-5.6) = 1$.

**A glass ball** with $n = 1.5$ and radius $5\unit{mm}$: surface, gap of $10\unit{mm}$, surface. The product, in millimetres, is

$$
\begin{pmatrix} 1/3 & 20/3 \\ -2/15 & 1/3 \end{pmatrix} .
$$

So $f = 7.5\unit{mm}$, and parallel light is focused $f/3 = 2.5\unit{mm}$ behind the ball. The rear principal plane is at $(1/3-1)\,f = -5\unit{mm}$: the centre of the ball, as symmetry demands.

## Repeating the same system

Let light cross the same system, with matrix $M$ and determinant 1, over and over. Let $h_n$ be the height after $n$ passages. From $h_{n+1} = Ah_n + Bu_n$ and $u_{n+1} = Ch_n + Du_n$,

$$
h_{n+2} = Ah_{n+1} + B(Ch_n + Du_n) = Ah_{n+1} + BCh_n + D(h_{n+1} - Ah_n) ,
$$

$$
h_{n+2} - (A+D)\,h_{n+1} + h_n = 0 ,
$$

where $AD - BC = 1$ was used. Try $h_n \propto \mu^n$: then $\mu^2 - (A+D)\mu + 1 = 0$. The two roots, which are the [eigenvalues](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) of $M$, have product 1.

- If $|A+D| < 2$ the roots are $e^{\pm i\varphi}$ with $\cos\varphi = (A+D)/2$, and $h_n = h_\text{max}\cos(n\varphi+\delta)$. The ray oscillates and stays near the axis: the system is **stable**.
- If $|A+D| > 2$ the roots are real, and one of them has modulus greater than 1. Almost every ray moves away exponentially: **unstable**.
- If $|A+D| = 2$ the system is on the boundary; in general the height grows in proportion to $n$.

**Row of lenses.** For a lens $f$ and a gap $d$, $A + D = 2 - d/f$. Stability requires $0 < d/f < 4$. In the figure, $d = 0.7f$ gives $\varphi = 49.5^\circ$, a full oscillation every $7.3$ lenses. With $d = 4.2f$, $\mu = -1.56$: the ray changes side at every lens and grows by $56\%$ each time.

**Two mirrors.** Light bouncing between concave mirrors of radii $R_1$, $R_2$ a distance $L$ apart meets, once unfolded, lenses $R_1/2$ and $R_2/2$ alternately. Multiplying the four matrices of a round trip gives

$$
A + D = 2(2g_1g_2-1), \qquad g_i = 1 - \frac L{R_i} ,
$$

so the cavity is stable if $0 < g_1g_2 < 1$. With both radii $1\unit{m}$ and $L = 0.5\unit{m}$, $g_1g_2 = 0.25$: stable. With a flat mirror ($g_1 = 1$) and one of radius $2\unit{m}$, the length must be less than $2\unit{m}$.

## Spherical waves

Rays that spread from one point on the axis at a distance $r$ to the left of a plane have $h = ru$ there: the wavefront has radius of curvature $r = h/u$. Dividing the two rows of the matrix equation,

$$
r_2 = \frac{Ah_1 + Bu_1}{Ch_1 + Du_1} = \frac{Ar_1 + B}{Cr_1 + D} .
$$

The same four numbers transform a wavefront as well as a ray. For a lens, $1/r_2 = 1/r_1 - 1/f$, the imaging equation. The rule survives, with a complex number in place of $r$, for the beams emitted by lasers.

## Common mistakes and limits

- **Writing the matrices in the order of the light.** The first element is on the right. Matrices do not commute: a lens followed by a gap is not a gap followed by a lens.
- **Forgetting the gaps**, or using $t/n$ for a gap in glass. With the true slope $u$, the gap has the real length $t$; the index enters through the surfaces. Some books use the product $nu$ instead of $u$. Then a gap has $t/n$, and every determinant is 1. Do not mix the two.
- **Reading $A$ as the magnification in every case.** It is so only if $B = 0$.
- **Expecting aberrations.** The matrices contain only the first order in $h$ and $u$. They also know nothing of the finite width of lenses, so rays that miss an element must be excluded separately, and nothing of diffraction.
- **Using them for misaligned systems.** A tilted or shifted lens adds a constant to $h$ or $u$, which a $2\times2$ matrix cannot do.

## Connections

The page rewrites the rules of [compound optical systems](compound-optical-systems.md) as products of matrices. *Optical resonators* uses the condition on $g_1g_2$, and *Gaussian beams* applies the transformation of $r$ to a complex radius that also contains the width of the beam. *Optical instruments* are combinations of the lenses and gaps treated here.
