---
id: solar-physics/solar-interior/p-modes-and-helioseismic-inversion
title: p-modes and helioseismic inversion
summary: How solar p-modes are labelled by order, degree and azimuthal order, how deep each one reaches, and how their frequencies are turned into profiles of sound speed and rotation.
prerequisites: [solar-physics/solar-interior/helioseismology]
tags: [solar-physics, solar-interior, oscillations, inverse-problems]
aliases: [modi p, inversione eliosismica]
references:
  - title: Solar structure and evolution
    author: Jørgen Christensen-Dalsgaard
    url: https://doi.org/10.1007/s41116-020-00028-3
    license: CC-BY-4.0
    note: Read in its arXiv version. Checked the turning point, Duvall's law, spacings, the linear relation with kernels, the surface term, splitting, and results on rotation.
  - title: "HMI Ring Diagram Analysis: Effects of tracking, noise and resolution"
    author: Sarbani Basu, Richard S. Bogart
    url: https://arxiv.org/abs/2206.00689
    license: CC-BY-4.0
    note: Checked the aims of the two inversion methods, regularised least squares and optimally localised averages.
  - title: Dynamics of Large-Scale Solar Flows
    author: Hideyuki Hotta, Yuto Bekki, Laurent Gizon, Quentin Noraz, Mark Rast
    url: https://doi.org/10.1007/s11214-023-01021-6
    license: CC-BY-4.0
    note: Checked the four regions of the rotation profile and their boundaries. It calls the equator 30 percent faster; the surface law in the first reference gives a pole 30 percent slower.
  - title: Dynamics of the Tachocline
    author: Antoine Strugarek, Bernadett Belucz, Allan Sacha Brun, Mausumi Dikpati, Gustavo Guerrero
    url: https://doi.org/10.1007/s11214-023-01027-0
    license: CC-BY-4.0
    note: Checked the interior rotation rate of about 430 nHz.
  - title: Helioseismology
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Helioseismology
    license: CC-BY-SA-4.0
    note: Checked the meaning of the three labels, the dispersion law of f-modes and the first inversions with Duvall's law.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A bell has one shape and many notes. Knowing the shape, one can calculate the notes. Helioseismology asks the reverse question: given the notes, what is the shape? It can be answered for the Sun because every note comes from a different region. Some sound waves graze the surface, others plunge to the core, and the difference between two that reach *almost* the same depth belongs to the thin layer that only one of them visits. This page names the notes, finds how deep each one reaches, and shows how the comparison is done.

## Three numbers for every mode

A mode on a sphere is described by three integers. Its displacement varies over the surface as a [spherical harmonic](../../differential-equations/special-functions/spherical-harmonics.md) $Y_\ell^m(\theta,\phi)$, multiplied by a function of the radius.

- The **degree** $\ell = 0, 1, 2,\dots$ is the number of nodal circles on the surface. It fixes the horizontal wave number, $k_\text h = \sqrt{\ell(\ell+1)}/r$, and so a wavelength of about $2\pi R/\ell$ at the surface. For $\ell = 0$ the whole Sun swells and shrinks.
- The **azimuthal order** $m$, from $-\ell$ to $\ell$, says how many of those circles pass through the poles, and its sign gives the direction in which the pattern runs around the axis.
- The **radial order** $n$ counts the nodes between centre and surface.

In a perfectly spherical star without rotation no direction is special, so the $2\ell+1$ modes with the same $n$ and $\ell$ share one frequency $\nu_{n\ell}$. Plotted against $\ell$, the frequencies fall on curves called **ridges**, one for each $n$. The observed modes have degrees from 0 to more than 1000.

## How deep a mode goes

At radius $r$ a sound wave has total wave number $\omega/c$, with $\omega = 2\pi\nu$. By Pythagoras, what is left for the radial direction is

$$
k_r^2 = \frac{\omega^2}{c^2}-\frac{L^2}{r^2},\qquad L = \sqrt{\ell(\ell+1)} .
$$

Going inwards $c$ grows and $r$ shrinks, so $k_r$ falls to zero at a **turning point** $r_\text t$, where the wave moves horizontally:

$$
\frac{c(r_\text t)}{r_\text t} = \frac{\omega}{L}.
$$

Below it the mode dies away. For radial modes $L = 0$, there is no turning point and the wave passes through the centre. The depth depends only on the ratio $\omega/L$. High degree means shallow, and for a given degree a higher frequency goes deeper.

**An example by hand.** The convection zone is nearly adiabatic, $P\propto\rho^{5/3}$. Then $\dd(P/\rho) = (1-1/\gamma)\,\dd P/\rho$, and hydrostatic balance, $\dd P = -\rho g\,\dd r$, makes $c^2 = \gamma P/\rho$ rise by $(\gamma-1)g$ per metre of depth. With $g = GM/r^2$ (little mass lies in the convection zone) and $c\approx0$ at the surface,

$$
c^2 = (\gamma-1)\,GM\left(\frac1r-\frac1R\right).
$$

Put $\gamma = 5/3$ and $x = r_\text t/R$. The turning condition becomes $x^2 = A\,(1/x-1)$ with $A = \tfrac23GML^2/(R^3\omega^2)$. For $\ell = 100$ and $\nu = 3\unit{mHz}$, using $GM = 1.327\times10^{20}\unit{m^3/s^2}$ and $R = 6.957\times10^8\unit m$, we get $A = 7.47$, and trying values gives $x = 0.902$: both sides are $0.81$. The mode reaches a depth of $68\,000\unit{km}$. At the base of the convection zone, $x = 0.713$, the formula gives $c = 226\unit{km/s}$. Modes of 3 mHz with $\ell$ below about 41 go deeper than that.

## Duvall's law

The wave must also fit between its turning points. The phase gathered between $r_\text t$ and the surface is a whole number of half waves, plus a fixed amount $\alpha\pi$ that hides the details of the two reflections:

$$
\int_{r_\text t}^{R}k_r\,\dd r = (n+\alpha)\pi
\quad\Rightarrow\quad
\frac{(n+\alpha)\pi}{\omega} = \int_{r_\text t}^R\sqrt{1-\frac{L^2c^2}{\omega^2r^2}}\;\frac{\dd r}{c}\equiv F\!\left(\frac{\omega}{L}\right).
$$

The right side depends on $\omega/L$ alone. The frequencies of all ridges and degrees, plotted as $(n+\alpha)\pi/\omega$ against $\omega/L$, must therefore fall close to a single curve. T. L. Duvall found this from observations in 1982, and the formula carries his name.

Two limits test it. For $L\to0$ the root tends to 1 and $\nu = (n+\alpha)\,\Delta\nu$ with $\Delta\nu = 1/(2\int_0^R\dd r/c)$, the equal spacing of the modes of lowest degree. (A more careful treatment replaces $n$ by $n+\ell/2$.) For high degree the wave stays in a thin layer, where $c^2 = (\gamma-1)gz$ at depth $z$. The integral is then elementary and gives

$$
\omega^2 = 2(\gamma-1)(n+\alpha)\,g\,\frac LR .
$$

So each ridge rises as $\sqrt\ell$. Exact solutions for such a layer have $\alpha = 3/4$. With $n = 1$ and $\ell = 100$ this predicts $1.53\unit{mHz}$. The full calculation shown in the figure has $1.56$. The real Sun has a more complicated surface, and its $\alpha$ is fitted to the data.

![Left: ridges of p-modes computed for a simplified solar model, with the f-mode below them. The dashed line joins modes that turn at the base of the convection zone; to its left they go deeper. Right: speed of sound in the same model as a line, and the values recovered from the frequencies on the left alone, by inverting the Duvall law, as circles.](../../../figures/solar-physics/solar-interior/p-mode-ridges-and-inversion.svg)

Reading the law backwards is the first kind of **inversion**. The unknown $c(r)$ stands under an integral whose lower limit moves with $\omega/L$. This is an *Abel integral equation*, which can be solved exactly for $r$ as a function of $c/r$. The circles in the figure were obtained in this way from computed frequencies. They return the model's sound speed within 1.5 percent outside $0.35R$, and within 3 percent down to $0.26R$. The kink at the base of the convection zone is what fixes its depth in the Sun.

## Weighting the depths

Greater precision comes from *differences* between the Sun and a good solar model. Let the sound speed change by a small $\delta c(r)$ and the frequency by $\delta\omega$, for fixed $n$ and $\ell$. The integral $\int k_r\,\dd r$ must keep its value if $\alpha$ is unchanged. The limit $r_\text t$ moves, but $k_r = 0$ there, so this contributes nothing. Since $k_r\,\delta k_r = (\omega^2/c^2)(\delta\omega/\omega-\delta c/c)$,

$$
\int_{r_\text t}^R\left(\frac{\delta\omega}{\omega}-\frac{\delta c}{c}\right)\dd t = 0,
\qquad \dd t = \frac{\dd r}{c\,\sqrt{1-L^2c^2/\omega^2r^2}} .
$$

The square root is the cosine of the angle between the ray and the vertical, so $\dd t$ is just the time the wave takes to climb through $\dd r$. The result is simple: **the relative shift of a frequency is the average of $\delta c/c$, weighted by the time the wave spends at each depth.** The weight per unit radius is called the *kernel* of the mode. The full theory, without the ray picture, gives the same structure with a second kernel for the density.

**Two modes, two layers.** Take 3 mHz modes with $\ell = 60$ and $\ell = 20$. The first turns at $0.81R$, inside the convection zone. The second reaches $0.48R$, and in the simplified model of the figure it spends a fraction $0.347$ of its time below $0.713R$. Suppose (invented numbers) that the Sun's frequencies exceed the model's by $0.0010$ and $0.0018$ in relative terms, and that $\delta c/c$ has one value $a$ in the convection zone and another, $b$, below. Then

$$
a = 0.0010,\qquad 0.653\,a+0.347\,b = 0.0018\;\Rightarrow\; b = \frac{0.0018-0.00065}{0.347} = 0.0033 .
$$

Sound below the convection zone is faster than in the model by 0.33 percent, although neither frequency moved that much. If each shift has an error $\sigma$, that of $b$ is $\sigma\sqrt{1+0.653^2}/0.347 = 3.4\,\sigma$. Subtraction magnifies noise, and with thinner layers it gets rapidly worse.

## Real inversions

That amplification is the central difficulty: infinitely many profiles fit a finite, noisy list of frequencies, and most of them oscillate wildly. Two methods are common. *Regularised least squares* looks for a profile that fits the data but penalises roughness. *Optimally localised averages* combines the kernels of many modes with coefficients chosen to make a narrow peak at one radius. The same combination of the measured shifts is then the average of $\delta c/c$ over that peak. Both balance resolution against error, and agreement between them is a sign that a feature is real.

Another nuisance is the surface, where convection makes models least reliable. Its effect depends mainly on frequency and, once the different inertia of the modes is allowed for, hardly on degree, so it can be fitted and removed.

## Rotation splits the modes

A pattern $\cos(m\phi-\omega t)$ in rotating gas is carried along at the angular velocity $\Omega$. Substituting $\phi\to\phi-\Omega t$ shows that a fixed observer sees $\omega+m\Omega$. (The Coriolis force corrects this only slightly for p-modes of high order.) The common frequency splits into $2\ell+1$ lines. If the rotation varies, each line measures an average of $\Omega$ over the region of its own mode,

$$
\delta\omega_{n\ell m} = m\int_0^R\!\!\int_0^\pi K_{n\ell m}(r,\theta)\,\Omega(r,\theta)\,r\,\dd r\,\dd\theta .
$$

For $\ell = 20$ and $\Omega/2\pi = 440\unit{nHz}$ the outermost lines, $m = \pm20$, lie $2\times20\times0.44 = 17.6\unit{\mu Hz}$ apart, about ten times the width of a line. Degree and frequency select the depth, and $m$ selects the latitude: modes with $|m| = \ell$ hug the equator, while those with small $|m|$ extend to the poles. Inverting many splittings gives the map of $\Omega(r,\theta)$, with the equator faster than the poles throughout the convection zone (at the surface the polar rate is some 30 percent below the equatorial one) and nearly uniform rotation, close to $430\unit{nHz}$, below. The thin [layer between them](differential-rotation-and-the-tachocline.md) was discovered in this way.

## Limits and misconceptions

- **"A mode measures the conditions at its turning point."** It measures an average over everything above it. The turning point is special because the wave lingers there, and because other modes stop short of it.
- **"Inversion gives the temperature."** Frequencies depend on mechanical properties: sound speed, density, rotation. In $c^2\propto T/\mu$ the temperature cannot be separated from the composition without further assumptions.
- **The core is hard.** Only a few low-degree modes reach it, and they rush through it. Its rotation remains very uncertain.
- **North and south look alike.** Kernels of global modes are symmetric about the equator, so splittings give the mean of the two hemispheres.

## Connections

The page extends [helioseismology](helioseismology.md) from the existence of modes to their use. Its results test the [standard solar model](standard-solar-model.md) and set the terms of the *solar abundance problem*. Flows that differ between hemispheres, or from one active region to the next, escape global modes. They are the subject of *local helioseismology*.
