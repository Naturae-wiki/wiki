---
id: optics/geometrical-optics/compound-optical-systems
title: Thick lenses and compound optical systems
summary: Cardinal points, principal planes and combined focal lengths of multi-element systems.
prerequisites: [optics/geometrical-optics/mirrors-and-lenses]
tags: [optics, geometrical-optics, lenses, principal-planes, cardinal-points, focal-length]
aliases: [lenti spesse e sistemi ottici composti, sistemi ottici centrati, piani principali]
references:
  - title: Cardinal point (optics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cardinal_point_(optics)
    license: CC-BY-SA-4.0
    note: Checked the definitions of the focal, principal and nodal points, their coincidence when the medium is the same on both sides, and the history (Gauss 1841, Listing 1845).
  - title: Lens
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lensmaker's_equation
    license: CC-BY-SA-4.0
    note: Checked the sign convention for the radii, focal length measured from the principal planes, back focal distance, and two lenses becoming afocal at a separation equal to the sum of the focal lengths.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A camera objective may contain ten lenses. To find where it forms an image one could follow the light through all twenty surfaces, one after the other. Doing this for every new position of the object would be tedious, and it is also unnecessary. However many elements there are, as long as they share one axis and the rays stay close to it, the whole system behaves like a *single* thin lens, with one small change. A thin lens is one plane, where a ray bends. A compound system has two planes. A ray arrives at the first, jumps to the second at the same height above the axis, and leaves from there, bent as a thin lens would bend it.

These are the **principal planes**, and finding them is the subject of this page. They are the reason why a camera can carry a "$250\unit{mm}$ lens" only $145\unit{mm}$ long, and why it is not obvious from which point of a thick piece of glass a focal length should be measured. Carl Friedrich Gauss developed this description in 1841.

## The cardinal points

Consider any sequence of spherical surfaces centred on one axis, with air on both sides, and paraxial rays. Light travels from left to right. Distances are in metres.

- **Focal points.** Rays that arrive parallel to the axis leave through the rear focal point $F'$. Rays that arrive through the front focal point $F$ leave parallel to the axis.
- **Principal planes.** Take a ray that arrives parallel to the axis at height $h$. Extend the incoming ray forward and the outgoing ray backward. They meet in the **rear principal plane**, which crosses the axis at the rear principal point $H'$. The same construction with a ray through $F$ gives the **front principal plane**, through $H$.
- **Effective focal length.** $f$ is the distance from $H'$ to $F'$, and also from $F$ to $H$. It is positive if $F'$ lies to the right of $H'$.
- **Nodal points.** A ray that arrives aimed at the front nodal point leaves as if from the rear one, with an unchanged direction. With the same medium on both sides they coincide with $H$ and $H'$. Johann Listing added them in 1845, in a study of the eye.

Focal, principal and nodal points, two of each, are the six **cardinal points**. If the object distance $s$ is measured from $H$ and the image distance $s'$ from $H'$, with the signs used for [thin lenses](mirrors-and-lenses.md), then

$$
\frac1s + \frac1{s'} = \frac1f, \qquad M = -\frac{s'}{s} .
$$

![Top: a pair of lenses with focal lengths 100 mm and −50 mm, 70 mm apart (heights exaggerated). The outgoing ray, extended backward (dashed), meets the incoming one in the rear principal plane H′, far in front of the first lens, so the focal length of 250 mm is longer than the 145 mm from the first lens to the focus. Bottom: a thick biconvex lens. The ray arriving parallel to the axis (solid) leaves through F′ as if bent once at H′, and the ray arriving through F (dashed) leaves parallel to the axis as if bent once at H.](../../../figures/optics/geometrical-optics/principal-planes-of-compound-systems.svg)

## Why two planes are enough

The argument uses one property of paraxial optics: each surface sends all the rays through one point to one image point, so the whole system does too.

**The principal planes are images of each other.** Let $P$ be the point at height $h$ in the front principal plane. Two incoming rays aimed at $P$ are easy to follow. The first is parallel to the axis at height $h$. By the definition of $H'$, it leaves as if from the point $P'$ at height $h$ in the rear principal plane. The second comes through $F$. By the definition of $H$, it leaves parallel to the axis at height $h$, so it too passes through $P'$. Two rays through $P$ leave through $P'$, and therefore all of them do. The planes are conjugate, with magnification $+1$. This is the "jump at the same height" for a ray of any inclination.

**The imaging equation.** An object of height $y$ stands at distance $s$ from $H$, so at $s - f$ from $F$. The ray from its tip through $F$ falls by $y$ over the distance $s - f$, then continues to $H$ over the distance $f$ and reaches it at the height

$$
y' = -\frac{f}{s-f}\,y .
$$

It leaves parallel to the axis, so $y'$ is also the height of the image. The ray from the tip parallel to the axis leaves $H'$ at height $y$ and crosses the axis at $F'$, a distance $f$ later. At the image, $s' - f$ beyond $F'$, its height is $y' = -y\,(s'-f)/f$. Equating the two expressions,

$$
(s-f)(s'-f) = f^2 \quad\Rightarrow\quad ss' = f(s+s') ,
$$

and dividing by $ss'f$ gives the equation above. Then $s'/s = f/(s-f)$ and $M = y'/y = -s'/s$.

**Nodal points.** The ray from the tip to $H$ has slope $-y/s$. It leaves from $H'$ and goes to the tip of the image, with slope $y'/s' = -y/s$. The direction is unchanged.

## Two thin lenses a distance apart

Let the lenses have focal lengths $f_1$, $f_2$ and separation $d$. A thin lens changes the slope $u$ of a ray that meets it at height $h$ to $u - h/f$: this is what makes a parallel ray, $u=0$, fall by $h$ over a distance $f$.

Send in a ray with $u=0$ at height $h$. After the first lens its slope is $-h/f_1$, and at the second lens its height is

$$
h_2 = h - \frac{h}{f_1}\,d = h\left(1 - \frac d{f_1}\right).
$$

After the second lens the slope is

$$
u_2 = -\frac{h}{f_1} - \frac{h}{f_2}\left(1 - \frac d{f_1}\right) .
$$

By definition $u_2 = -h/f$: the outgoing ray falls by $h$ between $H'$ and $F'$. Therefore

$$
\frac1f = \frac1{f_1} + \frac1{f_2} - \frac{d}{f_1f_2} .
$$

The focal point is where the height $h_2$ has fallen to zero, at a distance $h_2/(-u_2)$ from the second lens. This **back focal distance** is

$$
b = f\left(1 - \frac d{f_1}\right) .
$$

It is not equal to $f$. The rear principal plane lies a distance $f$ before the focal point, so it is $f - b = fd/f_1$ to the *left* of the second lens. Running the light backwards exchanges the roles of the lenses, so $H$ is $fd/f_2$ to the *right* of the first lens. Negative values mean the opposite side.

For more than two elements, combine the first two, then combine the result with the third, measuring the new $d$ from the $H'$ of the first group to the $H$ of the next.

## The thick lens

A lens of index $n$ and thickness $t$ is also a pair, now of refracting surfaces. The equation of a single surface, $n_1/s + n_2/s' = (n_2-n_1)/R$, multiplied by $h$, says that a surface changes the product of index and slope by $-h$ times its power. The powers are

$$
P_1 = \frac{n-1}{R_1}, \qquad P_2 = \frac{1-n}{R_2} .
$$

A parallel ray at height $h$ has slope $-P_1h/n$ inside the glass, and reaches the second surface at height $h_2 = h\,(1 - P_1t/n)$. Outside, its slope is $-P_1h - P_2h_2$. Setting this equal to $-h/f$,

$$
\frac1f = P_1 + P_2 - P_1P_2\frac tn = (n-1)\left[\frac1{R_1} - \frac1{R_2} + \frac{(n-1)\,t}{nR_1R_2}\right] .
$$

This is the two-lens formula with $d$ replaced by the reduced thickness $t/n$. In the same way, $H$ is $fP_2t/n$ to the right of the first vertex, and $H'$ is $fP_1t/n$ to the left of the second.

## Worked examples

**A thick biconvex lens.** Let $n = 1.50$, $R_1 = 50\unit{mm}$, $R_2 = -50\unit{mm}$, $t = 20\unit{mm}$. Each surface has $P = 0.010\unit{mm^{-1}}$, and $1/f = 0.020 - 10^{-4}\times20/1.5 = 0.01867\unit{mm^{-1}}$, so $f = 53.6\unit{mm}$. Without the thickness it would be $50\unit{mm}$. The principal planes are $53.6\times0.010\times13.3 = 7.1\unit{mm}$ inside each face, $5.7\unit{mm}$ apart. The focus is $46.4\unit{mm}$ from the glass.

Now place an object $150\unit{mm}$ in front of the first face. From $H$ it is at $s = 157.1\unit{mm}$, so $s' = 1/(1/53.57 - 1/157.14) = 81.3\unit{mm}$ from $H'$, which is $74.1\unit{mm}$ from the second face, with $M = -0.52$. As a check, go surface by surface. The first gives $1.5/s_1' = 0.010 - 1/150$, so $s_1' = 450\unit{mm}$. For the second the object distance is $20 - 450 = -430\unit{mm}$, and $1/s' = 0.010 + 1.5/430$ gives $74.1\unit{mm}$ again.

**A telephoto lens.** Take $f_1 = 100\unit{mm}$, $f_2 = -50\unit{mm}$, $d = 70\unit{mm}$. Then

$$
\frac1f = \frac1{100} - \frac1{50} + \frac{70}{5000} = 0.004\unit{mm^{-1}}, \qquad f = 250\unit{mm} .
$$

The back focal distance is $250\times0.30 = 75\unit{mm}$, so the system is $145\unit{mm}$ long from the first lens to the sensor. The plane $H'$ is $175\unit{mm}$ to the left of the second lens, out in the open air. The size of the image is that of a $250\unit{mm}$ lens, in a tube little more than half as long.

**An afocal pair.** If $d = f_1 + f_2$, then $1/f = 0$. Parallel rays leave parallel, and there is no focal point and no principal plane. This is a telescope set for a distant object. A ray at height $h$ leaves at $h_2 = -hf_2/f_1$, so the width of a beam is multiplied by $|f_2/f_1|$.

## Checks and limiting cases

- **Dimensions.** $d/(f_1f_2)$ and $P_1P_2t/n$ are inverse lengths.
- **Contact.** For $d \to 0$ the powers add and both planes coincide with the lenses. For $t \to 0$ the lensmaker's equation returns.
- **A glass ball.** With $R_1 = R$, $R_2 = -R$, $t = 2R$ the formula gives $f = nR/[2(n-1)]$, and both planes pass through the centre, at a depth $R$. This is what symmetry requires: a ray aimed at the centre is not deviated.
- **Equal radii.** If $R_1 = R_2 = R$, a thin lens has no power. A thick one has $1/f = (n-1)^2t/(nR^2)$, which is positive: a bent sheet of glass of this shape converges weakly.

## Common mistakes and limits

- **Measuring from the glass.** The distances $s$, $s'$ and $f$ start at the principal planes. The distance from the last surface to the focus is $b$, not $f$.
- **Taking the planes for real surfaces.** Nothing happens to the light at $H'$. Only the straight parts of the ray *outside* the system, extended, meet there. The planes can lie outside the glass or in the opposite order, $H'$ to the left of $H$.
- **Adding powers of separated lenses.** The term $-d/(f_1f_2)$ matters. For the telephoto pair, omitting it gives $f = -100\unit{mm}$, a diverging system.
- **Using the formulas with other media.** If the image space is not air, as in the eye, the front and rear focal lengths differ and the nodal points separate from the principal points.
- **Leaving the paraxial region.** Far from the axis the principal "planes" become curved surfaces, and images are no longer sharp.

## Connections

The page extends [mirrors and lenses](mirrors-and-lenses.md) from one thin element to any number. The rules used here, height and slope after a gap and after a lens, are linear, and *ray transfer matrices* writes them as products of $2\times2$ matrices. *Optical instruments* applies the two-lens formula to microscopes, telescopes and objectives. Choosing separate elements with the same total $f$ is also the main tool against *optical aberrations*.
