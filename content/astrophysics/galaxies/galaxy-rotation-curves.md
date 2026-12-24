---
id: astrophysics/galaxies/galaxy-rotation-curves
title: Galaxy rotation curves
summary: The profile of orbital speed versus radius in galaxies, whose flatness points to unseen matter.
prerequisites: [astrophysics/galaxies/galactic-dynamics]
tags: [astrophysics, galaxies, rotation-curve, dark-matter, 21-cm-line, tully-fisher]
aliases: [curve di rotazione delle galassie, curva di rotazione galattica]
references:
  - title: "Galaxy rotation curve"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Galaxy_rotation_curve
    license: CC-BY-SA-4.0
    note: Checked Rubin and Ford's 1970 paper on Andromeda, Bosma's 1978 thesis on neutral hydrogen, Milgrom's 1983 proposal, the Tully-Fisher relation and the cusp-core problem.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In the solar system the outer planets are slow. Neptune is 30 times farther from the Sun than the Earth and moves $\sqrt{30} = 5.5$ times more slowly, because practically all the mass sits in the middle. The light of a spiral galaxy is also concentrated towards its centre, so its outskirts, too, should turn slowly. They do not. Far beyond the visible edge, gas still circles as fast as it does well inside. The graph of orbital speed against distance from the centre is the galaxy's **rotation curve**, and its flatness was one of the discoveries that convinced astronomers that most of the matter in galaxies does not shine.

## How the curve is measured

The Doppler shift gives only the velocity along the line of sight. Let the disk be seen at **inclination** $i$ ($0$ for face-on, $90^\circ$ for edge-on), and let its gas move on circles with speed $V(R)$. Mark each point of the disk by its distance $R$ from the centre and the angle $\varphi$ measured in the plane of the disk from the *major axis*, the longest diameter of the ellipse seen on the sky. The velocity vector is perpendicular to the radius. Its component along the major axis is across our line of sight. The other component, in the plane and perpendicular to the major axis, is $V\cos\varphi$, and the tilt projects it with a factor $\sin i$. Adding the velocity $V_\text{sys}$ of the whole galaxy,

$$
v_\text{los} = V_\text{sys}+V(R)\,\sin i\,\cos\varphi .
$$

On the major axis ($\varphi = 0$ and $180^\circ$) one side approaches and the other recedes by the full $V\sin i$. On the minor axis ($\varphi = 90^\circ$) rotation gives no shift. For a thin round disk the inclination follows from the shape of the image: the ratio of the short to the long diameter is $\cos i$.

Ionized hydrogen (the H$\alpha$ line) serves in the bright inner parts. Farther out the tool is the $21\unit{cm}$ radio line of atomic hydrogen, since cold gas often extends well beyond the starlight.

**Example.** A disk has an axis ratio of $0.5$, so $i = 60^\circ$. At the far end of its major axis the 21-centimetre line ($1420.4\unit{MHz}$) is shifted by $0.62\unit{MHz}$ relative to the centre. Then $V\sin i = c\times0.62/1420.4 = 130\unit{km/s}$ and $V = 130/\sin60^\circ = 150\unit{km/s}$.

## From speed to mass

On a circular orbit gravity supplies the centripetal acceleration: $V^2/R = \dd\Phi/\dd R$, where $\Phi$ is the potential in the plane, as in [galactic dynamics](galactic-dynamics.md). Potentials of different components add, so their speeds add in squares:

$$
V^2 = V_\text{stars}^2+V_\text{gas}^2+V_\text{halo}^2 .
$$

Each $V_j$ is the speed that component would produce alone.

**Spherical mass.** The [shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md) gives

$$
V^2 = \frac{GM(<R)}{R},
$$

with $M(<R)$ the mass inside $R$. Three cases are worth remembering. A central point mass gives $V\propto R^{-1/2}$. A uniform sphere, with $M\propto R^3$, gives $V\propto R$. A flat curve needs $M(<R)\propto R$, and since $\dd M/\dd R = 4\pi R^2\rho$, a density

$$
\rho(R) = \frac{V^2}{4\pi GR^2} .
$$

**A disk.** The surface brightness of most spirals falls exponentially. If the mass follows the light, the surface density is $\Sigma = \Sigma_0e^{-R/R_\text{d}}$, with total mass $M_\text{d} = 2\pi\Sigma_0R_\text{d}^2$. A disk is not a sphere, and matter outside $R$ also pulls. The result, found by Kenneth Freeman in 1970, is quoted here:

$$
V_\text{disk}^2 = \frac{2GM_\text{d}}{R_\text{d}}\,y^2\left[I_0(y)K_0(y)-I_1(y)K_1(y)\right],\qquad y = \frac{R}{2R_\text{d}},
$$

where $I_n$ and $K_n$ are modified [Bessel functions](../../differential-equations/special-functions/bessel-functions.md). The curve rises, peaks at $R = 2.15\,R_\text{d}$ with $V = 0.62\sqrt{GM_\text{d}/R_\text{d}}$, and then falls, approaching the Keplerian $\sqrt{GM_\text{d}/R}$ from above. No exponential disk gives a curve that stays flat over many scale lengths.

## The halo

Suppose the missing mass forms a round halo. The law $\rho\propto R^{-2}$ cannot hold to the centre, so one common choice levels it off within a core radius $a$:

$$
\rho(r) = \frac{\rho_0}{1+(r/a)^2} .
$$

The mass inside $R$ is

$$
M(<R) = 4\pi\rho_0\int_0^R\frac{r^2\,\dd r}{1+r^2/a^2} = 4\pi\rho_0a^2\int_0^R\left(1-\frac{1}{1+r^2/a^2}\right)\dd r = 4\pi\rho_0a^2\left(R-a\arctan\frac Ra\right),
$$

and therefore

$$
V_\text{halo}^2 = V_\infty^2\left(1-\frac aR\arctan\frac Ra\right),\qquad V_\infty^2 = 4\pi G\rho_0a^2 .
$$

**Limits.** For $R\gg a$, $V_\text{halo}\to V_\infty$: flat. For $R\ll a$, $\arctan x\approx x-x^3/3$ gives $V_\text{halo} = V_\infty R/(\sqrt3\,a)$, a uniform sphere. **Dimensions.** $G\rho_0a^2$: $\mathrm{m^3\,kg^{-1}\,s^{-2}\cdot kg\,m^{-3}\cdot m^2} = \mathrm{(m/s)^2}$.

![Left: map of the velocity along the line of sight for a model galaxy tilted by 60 degrees. Curves join points of equal velocity: solid for receding, dashed for approaching gas; on the vertical line the velocity is zero. Where the rotation curve is flat the lines run almost straight outwards. Right: rotation curve of the same model. The visible disk alone (dashed) would give a falling curve; a dark halo (dotted) keeps the total (solid) nearly flat](../../../figures/astrophysics/galaxies/rotation-curve-disk-and-halo.svg)

## Worked example: a galaxy taken apart

The figure shows a model with rounded values, typical of a medium-sized spiral: $M_\text{d} = 3.5\times10^{10}\,M_\odot$, $R_\text{d} = 2.7\unit{kpc}$, $a = 5\unit{kpc}$ and $V_\infty = 160\unit{km/s}$. We use $G = 4.30\times10^{-6}\unit{kpc\,(km/s)^2}/M_\odot$.

1. **At the disk's peak**, $R = 2.15\,R_\text{d} = 5.8\unit{kpc}$: $V_\text{disk} = 0.622\sqrt{4.30\times10^{-6}\times3.5\times10^{10}/2.7} = 147\unit{km/s}$. The halo gives $82\unit{km/s}$. Together $\sqrt{147^2+82^2} = 168\unit{km/s}$. The disk supplies $76$ percent of $V^2$.
2. **At $30\unit{kpc}$**: $V_\text{disk} = 72\unit{km/s}$, $V_\text{halo} = 140\unit{km/s}$, total $158\unit{km/s}$. The speed has changed by only 6 percent.
3. **Masses inside $30\unit{kpc}$**: practically the whole disk, $3.5\times10^{10}\,M_\odot$, and a halo of $V_\text{halo}^2R/G = 1.4\times10^{11}\,M_\odot$. There is almost four times as much dark mass as visible, and the ratio still grows outwards.
4. **How thin is the dark matter?** $\rho_0 = V_\infty^2/(4\pi Ga^2) = 0.019\,M_\odot\unit{pc^{-3}} = 1.3\times10^{-21}\unit{kg/m^3}$: less than one hydrogen atom per $\mathrm{cm^3}$. It matters only because there is so much space.

Without the halo the speed at $30\unit{kpc}$ would be less than half of the total. In a real galaxy no plausible error of measurement is that large.

## How certain is the unseen matter?

In 1970 Vera Rubin and Kent Ford published a precise curve of the Andromeda galaxy from ionized gas. During the 1970s they and their colleagues, and radio astronomers including Albert Bosma, found that flat curves are the rule in large spirals. The radio data were decisive, since they reach beyond the starlight, where no reasonable amount of stars can be hidden.

**What is firm** is that $V^2/R$ in the outskirts exceeds what stars and gas produce with Newtonian gravity.

**What is less firm** is how the mass divides in the inner parts. The mass of the stars is estimated from their light times a *mass-to-light ratio* that is uncertain by perhaps a factor of two. A heavier disk with a lighter halo often fits as well as the opposite. This is the **disk–halo degeneracy**. The shape of the halo in the centre is debated, too. Computer simulations of cold dark matter alone predict a density rising as about $1/r$, while many small galaxies seem to have a core of nearly constant density. The effect of supernovae on the gas may be part of the answer.

**A different reading** blames the law of gravity. Mordehai Milgrom proposed in 1983 that far below an acceleration $a_0\approx1.2\times10^{-10}\unit{m/s^2}$ the true acceleration becomes $\sqrt{a_0g_N}$, with $g_N$ the Newtonian value. Far from a mass $M$ this gives $V^2/R = \sqrt{a_0GM}/R$, so $V^4 = GMa_0$: a flat curve without a halo. For our disk $V = 154\unit{km/s}$. This rule describes many rotation curves well. It runs into difficulty with clusters of galaxies and with the cosmic microwave background, for which dark matter gives a coherent account. The arguments are collected in *evidence for dark matter*.

**The Tully–Fisher relation.** In 1977 Brent Tully and Richard Fisher found that the luminosity of spirals rises steeply with rotation speed, roughly as $L\propto V^4$. If $V^2\sim GM/R$, then $V^4\sim G^2M\,(M/R^2)$. So $L\propto V^4$ follows *if* galaxies share the same mean surface density and the same ratio of total mass to light. Why they should come so close to this is a real question. In practice the relation yields distances: the line width gives $L$, and the apparent brightness then gives the distance.

## Common mistakes and limits

- **"The disk rotates like a solid wheel."** A flat curve means equal speed, not equal angular velocity. The inner parts complete more turns.
- **Using $V^2R/G$ for the disk alone.** Our example at $5.8\unit{kpc}$ would give $3.8\times10^{10}\,M_\odot$, whereas the model contains $2.2\times10^{10}$ of disk and $0.9\times10^{10}$ of halo inside. A disk pulls harder in its plane than a sphere of the same mass.
- **"Flat for ever."** The curve must fall eventually, or the mass would be infinite. The gas usually ends before we see this.
- **"All curves are flat."** Dwarf galaxies often have curves still rising at the last point, and some massive, compact ones decline gently.
- **Errors of inclination.** Since $V = v/\sin i$, a disk taken for $30^\circ$ that is really $25^\circ$ is given a speed 15 percent too low. Nearly face-on galaxies are poor targets.
- **Limits.** The method assumes circular motion in a thin, flat disk. Bars, warps, streaming along spiral arms and, in small galaxies, gas pressure all require corrections.

## Connections

The page applies $V^2/R = \dd\Phi/\dd R$ from [galactic dynamics](galactic-dynamics.md) and extends the enclosed mass computed for the [Milky Way](milky-way.md). *Evidence for dark matter* sets rotation curves beside gravitational lensing, galaxy clusters and the microwave background, and *dark matter candidates* asks what the halo might be made of.
