---
id: robotics/perception-and-navigation/stereo-vision-and-lidar
title: "Stereo vision and lidar"
summary: "Depth from the disparity of two images and from the flight time of light, and how the errors grow with distance."
prerequisites: [robotics/perception-and-navigation/pinhole-camera-model]
tags: [robotics, stereo-vision, lidar, depth-measurement]
aliases: ["visione stereoscopica", "stereovisione", "misura del tempo di volo"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Computer stereo vision"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Computer_stereo_vision"
    license: "CC-BY-SA-4.0"
    note: "Checked: disparity as the difference in horizontal coordinates of corresponding points, inversely proportional to depth, and rectification to co-planar images. Lidar is not covered there."
---

Close one eye, then the other, while looking at a finger held in front of your face. The finger jumps against the background, and it jumps more when it is closer. **Stereo vision** turns this jump into a distance. **Lidar** takes another route: it sends out a flash of light and times its return. The first method compares two directions, the second measures a time. Because of this their errors behave in opposite ways: the stereo error grows with the square of the distance, while the timing error is nearly the same near and far, as long as enough light comes back.

## Depth from two images

Take two identical [pinhole cameras](pinhole-camera-model.md) with parallel optical axes and the same image rows. The right camera is displaced from the left one by the **baseline** $b$ (in $\mathrm{m}$) along the $X$ axis. Let $f$ be the focal length in pixels and $(c_u, c_v)$ the common principal point. A point at $(X, Y, Z)$ in the frame of the left camera is at $(X - b, Y, Z)$ in the frame of the right one. Its columns in the two images are

$$
u_L = c_u + f\,\frac XZ, \qquad u_R = c_u + f\,\frac{X - b}{Z} ,
$$

and the row is the same in both, $v = c_v + fY/Z$. The difference of the columns is the **disparity** $d$, in pixels. Subtracting,

$$
d = u_L - u_R = \frac{fb}{Z} \qquad\Longrightarrow\qquad Z = \frac{fb}{d} .
$$

$X$ has cancelled: with parallel axes the disparity depends on the depth alone. It is large for near points and tends to zero at infinity. Once $Z$ is known, the other coordinates follow from the left pixel, $X = (u_L - c_u)Z/f$ and $Y = (v - c_v)Z/f$.

**Finding the pairs.** The formula is easy; deciding which pixel on the right shows the same point as a given pixel on the left is the hard part. The geometry helps. A pixel on the left fixes a line in space, and the image of that line on the right is again a line, the **epipolar line**. For parallel cameras it is the same row, so the search runs along one row only. Real cameras are never perfectly parallel. Their images are first **rectified**, that is, warped by computation into those that parallel cameras would have taken, using the calibration. A matching program then compares small windows of pixels and chooses the shift that fits best.

## How the stereo error grows

Suppose the match is wrong by a small $\delta d$. Differentiate $Z = fb/d$ and replace $d$ by $fb/Z$:

$$
\delta Z \approx \left|\frac{\dd Z}{\dd d}\right|\delta d = \frac{fb}{d^2}\,\delta d = \frac{Z^2}{fb}\,\delta d .
$$

The same factor multiplies the standard deviation, so $\sigma_Z = Z^2\sigma_d/(fb)$. Doubling the distance makes the depth error four times larger. A longer baseline or a longer focal length reduces it, at a price. With a longer baseline the two views differ more, so matching is harder and very near objects are missed by one camera. A longer focal length narrows the field of view.

The left panel of the figure shows the reason without calculus. Each pixel is a thin wedge of space, and a match says that the point is in the overlap of two wedges. Far away the wedges cross at a small angle and the overlap is long and thin.

![Left: two cameras seen from above, with very coarse pixels (f = 10 pixels, b = 0.5 m). A match confines the point to the overlap of two pixel wedges, here for disparities of 4 and 2 pixels. The farther cell is much longer and extends to 5 m, beyond the drawing. Right: standard deviation of the distance on logarithmic scales, for f = 1000 pixels and a disparity error of 0.25 pixels with two baselines, and for a lidar with a timing error of 0.1 ns.](../../../figures/robotics/perception-and-navigation/stereo-cells-and-depth-error.svg)

## Depth from the flight time of light

A lidar emits a laser pulse and starts a clock. The light reaches a surface at range $r$ and part of it is scattered back to a detector next to the laser. The path is $2r$, so with $c$ the speed of light in air

$$
\Delta t = \frac{2r}{c}, \qquad r = \frac{c\,\Delta t}{2} .
$$

In air $c = 2.997\times10^8\unit{m/s}$, and $1\unit{ns}$ of flight time corresponds to $0.15\unit{m}$ of range. An error $\sigma_t$ in the time gives

$$
\sigma_r = \frac c2\,\sigma_t ,
$$

which does not contain $r$. What does change with range is the amount of light. A matt surface wider than the beam scatters the light in all directions, and the detector catches a fraction proportional to its area divided by $r^2$. The echo therefore weakens as $1/r^2$. At long range it sinks into the noise: first the timing gets worse, then points go missing. Dark surfaces, and shiny ones that reflect the beam elsewhere, reach this limit sooner.

Some instruments modulate a continuous beam at a frequency $f_\text{m}$ and measure the phase delay $\varphi = 2\pi f_\text{m}\Delta t$. Then $r = c\varphi/(4\pi f_\text{m})$. A phase is known only up to whole turns, so ranges that differ by $c/(2f_\text{m})$ look alike: $15\unit{m}$ for $f_\text{m} = 10\unit{MHz}$.

One pulse gives the range in one direction. Scanning the beam gives a **point cloud**. If the angles between beams are $\Delta\alpha$, neighbouring points are $r\,\Delta\alpha$ apart. Thus the *spacing* of lidar points grows with distance even when the range error does not.

## Worked example

A robot carries a stereo pair with $f = 1000$ pixels, $b = 0.12\unit{m}$ and a matching error $\sigma_d = 0.25$ pixels, and a lidar with $\sigma_t = 0.10\unit{ns}$ and beams $0.2^\circ$ apart. For the stereo pair $fb = 120$ pixel metres. At $Z = 5\unit{m}$

$$
d = \frac{120}{5} = 24\ \text{pixels}, \qquad \sigma_Z = \frac{5^2\cdot0.25}{120} = 0.052\unit{m} .
$$

The lidar error is $\sigma_r = \tfrac12\cdot2.997\times10^8\cdot10^{-10} = 0.015\unit{m}$ at every range with a good echo.

| distance | disparity | stereo $\sigma_Z$ | flight time | lidar $\sigma_r$ |
|---|---|---|---|---|
| $2\unit{m}$ | $60$ px | $8.3\unit{mm}$ | $13.3\unit{ns}$ | $15\unit{mm}$ |
| $5\unit{m}$ | $24$ px | $52\unit{mm}$ | $33.4\unit{ns}$ | $15\unit{mm}$ |
| $10\unit{m}$ | $12$ px | $0.21\unit{m}$ | $66.7\unit{ns}$ | $15\unit{mm}$ |
| $20\unit{m}$ | $6$ px | $0.83\unit{m}$ | $133\unit{ns}$ | $15\unit{mm}$ |

The two errors are equal where $Z^2\sigma_d/(fb) = \sigma_r$, that is at $Z = \sqrt{0.015\cdot120/0.25} = 2.7\unit{m}$. Closer than that, this stereo pair is the more precise of the two; beyond it, the lidar is.

Across the line of sight the ranking changes. At $20\unit{m}$ neighbouring lidar points are $20\cdot0.00349 = 0.070\unit{m}$ apart, while one camera pixel covers $20/1000 = 0.020\unit{m}$. A thin post can fall between two beams and still be clear in the image. This is one reason why robots often carry both.

**A systematic error.** If the right camera has turned by only $0.01^\circ$ about its vertical axis since calibration, points near the axis shift by $1000\cdot1.75\times10^{-4} = 0.17$ pixels. At $10\unit{m}$ the depth is then wrong by about $0.145\unit{m}$, always in the same direction. Averaging many images does not remove it.

## Checks, mistakes and limits

- **Dimensions.** In $Z = fb/d$ pixels cancel and a length is left. In $Z^2\sigma_d/(fb)$ the unit is $\mathrm{m^2}/\mathrm{m} = \mathrm{m}$.
- **Limiting cases.** For $b \to 0$ the disparity vanishes and $\sigma_Z \to \infty$: one camera gives no depth. For $Z \to \infty$, $d \to 0$.
- **Mixing units.** With $b$ in metres, $f$ must be in pixels, not millimetres, if $d$ is in pixels.
- **Using the error formula too far.** It is a linear approximation, valid for $\sigma_d \ll d$. At $20\unit{m}$ an error of a whole pixel gives $24.0\unit{m}$ or $17.1\unit{m}$, not a symmetric interval.
- **Forgetting the factor $2$.** The light travels out *and* back.
- **Wrong matches.** $\sigma_d$ describes small errors. On a blank wall or a repeated pattern the match can be wrong by many pixels, and a point hidden from one camera has no correct match at all. Such errors must be detected and discarded, not averaged.
- **Glass and mixed echoes.** A lidar beam may pass through a window or hit an edge, giving no point or a point between two surfaces.

Stereo needs light and texture in the scene; lidar brings its own light but measures no colour. The propagation of errors used here is the general one of [error propagation](../../experimental-methods/measurement-and-uncertainty/error-propagation.md). Measured distances to known objects correct a robot's position in the [particle filter](particle-filter.md), and with unknown objects they are the raw material of [simultaneous localisation and mapping](simultaneous-localisation-and-mapping.md).
