---
id: robotics/perception-and-navigation/pinhole-camera-model
title: "Camera model and calibration"
summary: "The projection of points onto an image, intrinsic and extrinsic parameters, lens distortion and calibration."
prerequisites: [robotics/robot-mechanics/rigid-transformations, optics/geometrical-optics/mirrors-and-lenses]
tags: [robotics, computer-vision, camera-calibration, projection]
aliases: ["modello della fotocamera stenopeica", "modello pinhole", "calibrazione della telecamera"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Pinhole camera model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pinhole_camera_model"
    license: "CC-BY-SA-4.0"
    note: "Checked: image coordinates scale with focal length over depth, virtual image plane in front of the aperture, linear map in homogeneous coordinates, lens distortion ignored."
---

A camera does not measure positions. It measures *directions*. Each pixel collects the light that arrives along one line in space, and the pixel cannot tell how far away along that line the light started. A small nearby object and a large distant one can fill the same pixels. To use a camera as a measuring instrument, a robot must know which line belongs to which pixel. The **pinhole model** gives that correspondence with a few numbers, and **calibration** is the procedure that finds those numbers for a real camera.

## Projection through one point

Imagine a closed box with a tiny hole. Light from a point $P$ passes through the hole, the **centre of projection** $C$, and strikes the back wall. The image is upside down. It is simpler to imagine the image plane in *front* of $C$ at the same distance: the picture has the same size and is upright. The line through $C$ perpendicular to the image plane is the **optical axis**.

Attach a frame to the camera, with origin $C$, $X$ to the right, $Y$ down and $Z$ forward along the optical axis. Let $P$ have coordinates $(X, Y, Z)$ in metres, with $Z > 0$. $Z$ is called the **depth**. The line from $C$ to $P$ crosses the plane $Z = 1\unit{m}$ at a point found from similar triangles: at depth $Z$ the line is displaced by $X$, so at unit depth it is displaced by $X/Z$. The **normalised coordinates** are therefore

$$
x = \frac XZ, \qquad y = \frac YZ .
$$

They are pure numbers, the tangents of the horizontal and vertical angles to the axis.

A real camera has a lens in place of the hole. The ray through the centre of a [thin lens](../../optics/geometrical-optics/mirrors-and-lenses.md) is not deviated, so the same geometry holds, with the sensor at the image distance. For objects much farther than the focal length $f$, that distance is close to $f$: with $f = 4.0\unit{mm}$ and an object at $5\unit{m}$ it is $4.003\unit{mm}$.

## Intrinsic and extrinsic parameters

**From directions to pixels.** On the sensor the point lies at distances $fx$ and $fy$ from the axis. If the pixels have width $p_u$ and height $p_v$, the column $u$ and the row $v$ are

$$
u = f_u\,x + c_u, \qquad v = f_v\,y + c_v, \qquad f_u = \frac{f}{p_u}, \quad f_v = \frac{f}{p_v} .
$$

Here $f_u$ and $f_v$ are the focal length *measured in pixels*, and $(c_u, c_v)$ is the **principal point**, the pixel where the optical axis meets the sensor. Rows are counted downwards, which is why $Y$ points down. In matrix form

$$
Z\begin{pmatrix} u \\ v \\ 1 \end{pmatrix} = K\begin{pmatrix} X \\ Y \\ Z \end{pmatrix}, \qquad
K = \begin{pmatrix} f_u & 0 & c_u \\ 0 & f_v & c_v \\ 0 & 0 & 1 \end{pmatrix}.
$$

The numbers in $K$ are the **intrinsic parameters**. They belong to the camera and lens, and stay the same when the camera moves, provided zoom and focus are fixed. Some texts add a fifth number, a skew, for sensors whose rows and columns are not perpendicular.

**From the world to the camera.** The point is usually known in a world frame $W$. A [rigid transformation](../robot-mechanics/rigid-transformations.md) brings it into the camera frame: $p_C = R\,p_W + t$. The rotation $R$ and the translation $t$ are the **extrinsic parameters**, three numbers each. If the camera centre is at $c_W$ in the world, it must map to zero, so $t = -R\,c_W$. The vector $t$ is *not* the position of the camera.

Together,

$$
Z\begin{pmatrix} u \\ v \\ 1 \end{pmatrix} = K\,(R \;|\; t)\begin{pmatrix} p_W \\ 1 \end{pmatrix}.
$$

The $3\times4$ matrix $K(R\,|\,t)$ is the **camera matrix**. The product is linear; the nonlinearity is hidden in the last step, the division by the third component $Z$.

## Lens distortion

A real lens bends rays at the edge of the field slightly too much or too little, so straight lines appear curved. This is one of the [aberrations](../../optics/geometrical-optics/optical-aberrations.md). For a lens with rotational symmetry the displacement is radial, and the factor that stretches or shrinks $r = \sqrt{x^2 + y^2}$ can contain only even powers of $r$ if the distortion is smooth. A common model is

$$
x_\text{d} = x\,(1 + k_1r^2 + k_2r^4), \qquad y_\text{d} = y\,(1 + k_1r^2 + k_2r^4) ,
$$

applied to the normalised coordinates, before $K$. The coefficients are dimensionless. A negative $k_1$ pulls points towards the centre (**barrel** distortion), a positive one pushes them outwards (**pincushion**). Two further coefficients are often added for lenses slightly tilted relative to the sensor.

![Left: side view of the example, to scale. The point P is 1.2 m below the optical axis at a depth of 5 m, so its ray crosses the plane at 1 m depth 0.24 m below the axis. Right: a regular grid in the image, ideal (dotted) and with barrel distortion of coefficient $k_1 = -0.2$ (solid). The cross is the principal point, and P is drawn at its ideal pixel. The displacement grows towards the corners.](../../../figures/robotics/perception-and-navigation/pinhole-projection-and-distortion.svg)

## Worked example

A camera has $f = 4.0\unit{mm}$, square pixels of $4.0\unit{\mu m}$ and an image of $1280\times960$ pixels, with the principal point at $(640, 480)$. So $f_u = f_v = 1000$ pixels. It is mounted $1.5\unit{m}$ above the floor and looks horizontally along the $x$ axis of a world frame with $y$ to the left and $z$ up. The camera's right is $-y$, its down is $-z$ and its forward is $x$, hence

$$
R = \begin{pmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{pmatrix}, \qquad t = -R\begin{pmatrix} 0 \\ 0 \\ 1.5 \end{pmatrix} = \begin{pmatrix} 0 \\ 1.5 \\ 0 \end{pmatrix}\unit{m} .
$$

**Projection.** A point at $p_W = (5.0, -1.0, 0.3)^T\unit{m}$ becomes $p_C = (1.0,\ -0.3 + 1.5,\ 5.0)^T = (1.0, 1.2, 5.0)^T\unit{m}$. Then $x = 0.20$, $y = 0.24$ and

$$
u = 1000\cdot0.20 + 640 = 840, \qquad v = 1000\cdot0.24 + 480 = 720 .
$$

**Distortion.** With $k_1 = -0.2$ and $k_2 = 0$, $r^2 = 0.0976$ and the factor is $0.9805$. The point appears at $(836.1, 715.3)$, a shift of $6.1$ pixels. In the corner of the image, where $r = 0.80$, the same formula gives a shift of $102$ pixels.

**Going back.** From the undistorted pixel $(840, 720)$ we recover $x = 0.20$ and $y = 0.24$, but not $Z$: every point $Z\,(0.20, 0.24, 1)$ fits. One more fact is needed. If we *assumed* that the object lies on the floor, $Y = 1.5\unit{m}$, we would get $Z = 1.5/0.24 = 6.25\unit{m}$. The true depth is $5.0\unit{m}$, because the point is really $0.3\unit{m}$ above the floor.

## Calibration

Calibration compares pixels with points of known position. The camera matrix has $12$ entries, but multiplying them all by one factor changes nothing after the division, so $11$ are independent. That equals five intrinsic parameters (with skew) plus six extrinsic ones. Each known point gives two equations, one for $u$ and one for $v$, so at least six points are needed, and they must not all lie in one plane.

A flat board with a printed pattern is easier to make. Put the world frame on the board, so that $Z_W = 0$ for all its points. The third column of $R$ then drops out, and

$$
Z\begin{pmatrix} u \\ v \\ 1 \end{pmatrix} = H\begin{pmatrix} X_W \\ Y_W \\ 1 \end{pmatrix}, \qquad H = K\,(r_1\;\; r_2\;\; t) .
$$

The image of the board fixes the $3\times3$ matrix $H$ up to a factor, that is $8$ numbers. Six of them go into the pose of that view. The remaining two constrain $K$, because $r_1$ and $r_2$ must be perpendicular and of equal length. Five unknowns in $K$ therefore need at least three views with different orientations.

These linear estimates are only the start. The final values of $K$, the distortion and all the poses minimise the **reprojection error**, the sum over all points of the squared distance in pixels between the measured point and the predicted one. This is a nonlinear [least-squares fit](../../experimental-methods/statistics-for-physics/least-squares-fitting.md), solved by iteration.

**Why the board must be tilted.** A square of side $30\unit{mm}$, seen face-on at $0.60\unit{m}$, covers $1000\cdot0.030/0.60 = 50$ pixels. A camera with $f_u = 500$ at $0.30\unit{m}$ would show the same $50$ pixels. Face-on views fix only the ratio $f_u/Z$. Tilting the board makes the near side larger than the far side, and this separates the two.

## Checks, mistakes and limits

- **Dimensions.** $X/Z$ is a pure number and $f/p_u$ is a number of pixels, so $u$ is in pixels.
- **Limiting case.** A point on the axis, $X = Y = 0$, lands on the principal point at any depth. As $Z \to \infty$ with $X$ and $Y$ fixed, every point tends there too.
- **Points behind the camera.** The formula returns a pixel for $Z < 0$ as well. A program must test the sign of $Z$.
- **Depth is not distance.** For $P$ the depth is $5.0\unit{m}$, while its distance from $C$ is $5.24\unit{m}$.
- **A small error does not prove a good calibration.** If all the pictures show the board in the middle of the image, the distortion at the edges is an extrapolation.
- **Resizing or cropping.** Halving the resolution halves $f_u$, $f_v$ and, to within half a pixel, $c_u$ and $c_v$. Cropping shifts the principal point.

The model ignores blur from defocus and motion. The division by $Z$ also fails for lenses that see $180^\circ$ or more, which need a different relation between angle and radius. A second camera at a known distance supplies the missing depth: that is [stereo vision](stereo-vision-and-lidar.md). A single moving camera can recover the shape of its surroundings, but not their absolute size, a difficulty met again in [simultaneous localisation and mapping](simultaneous-localisation-and-mapping.md).
