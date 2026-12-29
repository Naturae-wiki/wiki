---
id: oceanography/waves-and-tides/internal-waves-in-the-ocean
title: "Internal waves in the ocean"
summary: "Waves on density surfaces, the buoyancy frequency, internal tides and solitons, and their role in mixing."
prerequisites: [oceanography/waves-and-tides/linear-wave-theory-and-dispersion, fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification]
tags: [oceanography, internal-waves, internal-tides, solitons, stratification, ocean-mixing]
aliases: [onde interne, maree interne, solitoni interni]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Internal wave"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Internal_wave"
    license: "CC-BY-SA-4.0"
    note: "Interfacial waves and reduced gravity, frequency range between the Coriolis and buoyancy frequencies, solitary waves, dead water, satellite visibility, internal bores."
  - title: "Internal tide"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Internal_tide"
    license: "CC-BY-SA-4.0"
    note: "Generation at ridges and slopes, wavelengths 150 and 75 km and flux 10 kW/m near Hawaii, 15% lost locally, surface signal of a few cm, about 2 TW for deep mixing, open questions."
---

The surface of the sea can be flat while, a hundred metres down, the boundary between warm and cold water heaves up and down by the height of a house. A ship passes over it without noticing. These are internal waves: waves that live inside the water, on its layers of different density. The restoring force is gravity, as for surface waves, but a parcel of cold water lifted into slightly warmer water weighs only a few thousandths more than its surroundings. The force is feeble, so the waves are slow, long in period and large in amplitude.

They matter for more than curiosity. They carry energy from the tides and the wind into the deep ocean, and when they break they mix it.

## Waves on a density step

Take the simplest ocean: a layer of density $\rho_1$ and thickness $h_1$ above one of density $\rho_2>\rho_1$ and thickness $h_2$. Let the interface rise by $\zeta(x,t)$, and let $u_1$, $u_2$ be the horizontal velocities. Assume waves much longer than the total depth (so the pressure is hydrostatic and each $u$ is uniform within its layer), small amplitude, no rotation and no friction. The surface moves so little that it may be treated as a rigid lid, which exerts a pressure $p_\text{s}(x,t)$.

If the interface rises, the upper layer thins and the lower one thickens. Conservation of volume gives

$$
h_1\frac{\partial u_1}{\partial x} = \frac{\partial\zeta}{\partial t},\qquad h_2\frac{\partial u_2}{\partial x} = -\frac{\partial\zeta}{\partial t}.
$$

The upper layer feels the gradient of $p_\text{s}$. The lower layer feels in addition the weight of the denser water in the raised interface, $(\rho_2-\rho_1)g\zeta$. Since the densities differ by a few parts in a thousand, a single value $\rho_0$ can be used for the inertia:

$$
\rho_0\frac{\partial u_1}{\partial t} = -\frac{\partial p_\text{s}}{\partial x},\qquad \rho_0\frac{\partial u_2}{\partial t} = -\frac{\partial p_\text{s}}{\partial x}-(\rho_2-\rho_1)g\frac{\partial\zeta}{\partial x}.
$$

Subtracting the momentum equations removes $p_\text{s}$, and subtracting the volume equations gives the other relation needed:

$$
\frac{\partial(u_2-u_1)}{\partial t} = -g'\frac{\partial\zeta}{\partial x},\qquad \frac{\partial(u_2-u_1)}{\partial x} = -\left(\frac1{h_1}+\frac1{h_2}\right)\frac{\partial\zeta}{\partial t},\qquad g' = \frac{\rho_2-\rho_1}{\rho_0}\,g .
$$

Differentiating the first in $x$ and the second in $t$, and equating, yields a wave equation with speed

$$
c = \sqrt{g'\,\frac{h_1h_2}{h_1+h_2}} .
$$

Compare the speed $\sqrt{gh}$ of long surface waves in the page on [linear wave theory](linear-wave-theory-and-dispersion.md). Gravity is replaced by the **reduced gravity** $g'$, and the depth by a combination controlled by the thinner layer. The currents are opposite in the two layers.

For a wave moving towards positive $x$, the first volume equation gives $u_1 = -c\zeta/h_1$, and writing $p_\text{s}=\rho_0g\eta$ the momentum equation gives $\eta = cu_1/g$. So the surface moves by

$$
\eta = -\frac{g'}{g}\,\frac{h_2}{h_1+h_2}\,\zeta ,
$$

in the opposite sense and hundreds of times less. The rigid lid was a good approximation.

## Continuous stratification and rotation

In the real ocean the density changes gradually, and its strength is measured by the buoyancy frequency $N$ (in $\mathrm{rad/s}$) derived in the page on [stratification](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification.md). Waves can then travel vertically as well. For periods of hours the Coriolis parameter $f$ also enters.

Consider long, nearly horizontal motions with uniform $N$ and $f$, independent of $y$. Let $P$ be the pressure perturbation divided by $\rho_0$ and $b$ the buoyancy acceleration. The equations are

$$
\frac{\partial u}{\partial t}-fv = -\frac{\partial P}{\partial x},\quad \frac{\partial v}{\partial t}+fu = 0,\quad b = \frac{\partial P}{\partial z},\quad \frac{\partial b}{\partial t} = -N^2w,\quad \frac{\partial u}{\partial x}+\frac{\partial w}{\partial z} = 0 .
$$

Insert a plane wave proportional to $e^{i(kx+mz-\omega t)}$. The second equation gives $v=-ifu/\omega$, and the first becomes $(\omega^2-f^2)u = \omega kP$. The third and fourth give $P = -N^2w/(\omega m)$, and the last $w=-ku/m$. Combining them,

$$
\omega^2 = f^2+N^2\frac{k^2}{m^2}\qquad(k\ll m).
$$

Without the assumption $k\ll m$ the result is $\omega^2=(N^2k^2+f^2m^2)/(k^2+m^2)$. It follows that, where $N>f$, free internal waves exist for frequencies **between $f$ and $N$**: from the inertial period (many hours) down to the buoyancy period (minutes). The frequency fixes the slope $k/m$ of the wave, not its size.

An ocean of depth $H$ closed by a flat bottom and a nearly rigid surface admits standing patterns in the vertical, $w\propto\sin(n\pi z/H)$. These **modes** have $m=n\pi/H$ with $n=1,2,\dots$, and so $\omega^2=f^2+c_n^2k^2$ with $c_n = NH/(n\pi)$. In mode 1 upper and lower water move in opposite directions, as in the two-layer model.

![Left: a solitary internal wave of depression in two layers, drawn to scale from the worked example except for the stretched vertical axis; red arrows show the currents. Right: frequency against wavenumber for the first three modes with uniform $N=2.64\times10^{-3}$ rad/s and depth 3700 m. The dots mark the tidal frequency: 150, 75 and 50 km of wavelength](../../../figures/oceanography/waves-and-tides/internal-solitary-wave-and-tidal-modes.svg)

## Internal tides

When the [ocean tide](ocean-tides.md) pushes stratified water back and forth over a ridge or a continental slope, density surfaces are lifted and lowered at the tidal frequency. The slope acts as a wavemaker, and an internal wave of tidal period, an **internal tide**, radiates away. Strong sources include the Hawaiian Ridge and the ridges of the Luzon Strait. The other large source of internal waves is the wind, which mostly excites frequencies near $f$.

**Example: reading a wavelength.** Near Hawaii the longest internal tides measured have a wavelength of about $150\unit{km}$. With the period $12.42\unit{h}$ of the main lunar tide, $\omega=1.405\times10^{-4}\unit{rad/s}$, the crests move at $3.35\unit{m/s}$. At $21^\circ$ of latitude $f=5.23\times10^{-5}\unit{rad/s}$, and

$$
c_1 = \frac\omega k\sqrt{1-\frac{f^2}{\omega^2}} = 3.35\times0.928\unit{m/s} = 3.11\unit{m/s}.
$$

For a depth of $3700\unit{m}$ this needs $N=\pi c_1/H = 2.6\times10^{-3}\unit{rad/s}$, a buoyancy period of $40$ minutes: a sensible average between a strongly layered upper ocean and a weakly layered abyss. As a check, mode 2 has half the speed $c_n$ and hence a wavelength of $75\unit{km}$, which is the second wavelength actually observed. The surface tide at the same depth would travel at $190\unit{m/s}$.

Internal tides move the surface by a few centimetres, enough for satellite altimeters to see them. Along the Hawaiian Ridge the energy flux reaches about $10\unit{kW}$ per metre of ridge. By one estimate some $15\%$ of the energy is lost within $50\unit{km}$ of the source and the rest travels into the open ocean.

## Solitary waves

An internal tide that runs onto a shelf steepens, and often breaks up into a train of short pulses. Two effects balance in each pulse: large displacements travel at a different speed from small ones, which steepens the wave, and dispersion spreads it. For weak nonlinearity, long waves and a small density difference the balance is described by the *Korteweg-de Vries equation*, quoted here without derivation:

$$
\frac{\partial\zeta}{\partial t}+c\frac{\partial\zeta}{\partial x}+\alpha\zeta\frac{\partial\zeta}{\partial x}+\beta\frac{\partial^3\zeta}{\partial x^3}=0,\qquad \alpha=\frac{3c}{2}\,\frac{h_1-h_2}{h_1h_2},\qquad \beta=\frac{c\,h_1h_2}{6}.
$$

The coefficient $\beta$ can be checked with small waves of any length on the interface, for which $\omega^2=g'k/(\coth kh_1+\coth kh_2)$. Expanding for small $k$ gives $\omega\approx ck\,(1-k^2h_1h_2/6)$, which is $ck-\beta k^3$. The sign of $\alpha$ changes when the interface is at mid-depth.

Substitution confirms the solution $\zeta=a\,\mathrm{sech}^2[(x-Vt)/L]$, with $V=c+\alpha a/3$ and $L^2=12\beta/(\alpha a)$. Since $L^2$ must be positive, $a$ has the sign of $\alpha$. Where the upper layer is the thinner one, the pulses are **depressions** of the interface.

**Example.** On a shelf let $h_1=30\unit{m}$, $h_2=120\unit{m}$, $\rho_2-\rho_1=2\unit{kg/m^3}$ and $\rho_0=1026\unit{kg/m^3}$. Then $g'=0.0191\unit{m/s^2}$ and $c=0.68\unit{m/s}$, against $38\unit{m/s}$ for a long surface wave. A pulse with $a=-10\unit{m}$ has $V=0.76\unit{m/s}$ and $L=139\unit{m}$; most of it passes a mooring in about $12$ minutes ($4L/V$). The current in the upper layer is roughly $c|a|/h_1=0.23\unit{m/s}$, while the surface bulges by $1.6\unit{cm}$. With $|a|/h_1=1/3$ the theory is at the edge of its validity, so these are estimates.

The surface currents converge and diverge along the pulse. They gather or stretch the small wind ripples, leaving bands of rough and smooth water that satellites photograph, for example near the Strait of Gibraltar.

## Breaking and mixing

Internal waves break when their shear overturns the layers (a [Kelvin-Helmholtz instability](../../fluid-dynamics/instabilities-and-turbulence/kelvin-helmholtz-instability.md)) or when they steepen on slopes. Part of the energy then lifts dense water and mixes it with lighter water above. Without such mixing the deep ocean would slowly fill with cold water beneath a thin warm layer.

The power estimated to be needed for mixing the interior is about $2\unit{TW}$. Spread over the $3.6\times10^{14}\unit{m^2}$ of ocean and a depth of $3700\unit{m}$, that is only $\varepsilon\approx1.5\times10^{-9}\unit{W/kg}$. If a fraction of about $0.2$ goes into raising the water (a common assumption), the equivalent vertical diffusivity is $\kappa=0.2\,\varepsilon/N^2\approx4\times10^{-5}\unit{m^2/s}$. At that rate a vertical distance of $100\unit{m}$ is mixed in a time of order $(100\unit{m})^2/\kappa\approx8$ years. In reality mixing is very uneven, stronger over rough topography. Where the waves that travel far finally break is still not settled. The consequences are treated in [ocean mixing](../circulation/ocean-mixing.md).

## Common mistakes

- **Looking for them at the surface.** The displacement there is hundreds of times smaller, and of opposite sign.
- **Applying $\sqrt{gh}$ with the full $g$.** It overestimates the speed by a factor of tens.
- **Thinking that energy moves with the crests.** In a continuously stratified fluid the group velocity is at right angles to the phase velocity.
- **Assuming tidal internal waves are free everywhere.** They need $\omega>f$, which for the main lunar tide fails poleward of about $74.5^\circ$.
