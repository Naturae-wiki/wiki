---
id: condensed-matter-physics/electrons-in-solids/de-haas-van-alphen-effect
title: De Haas-van Alphen effect
summary: Oscillations of magnetization with inverse magnetic field due to Landau level quantization, probing Fermi surface geometry.
prerequisites:
  - condensed-matter-physics/electrons-in-solids/fermi-surfaces
  - condensed-matter-physics/electrons-in-solids/hall-effect
tags: [condensed-matter, quantum-oscillations, fermi-surface, landau-levels, magnetization]
aliases: [effetto de Haas-van Alphen]
references:
  - title: De Haas–Van Alphen effect
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/De_Haas%E2%80%93Van_Alphen_effect
    license: CC-BY-SA-4.0
    note: Checked the 1930 discovery in bismuth, Landau's prediction, the 1952 Onsager and 1954 Lifshitz-Kosevich work, and that the period is inversely proportional to the extremal area.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Fermi surface of a metal lies in the space of wave vectors, where no microscope can look. Yet its cross-sections can be measured, often very precisely, with a magnet and a cold, pure crystal. As the field changes, the magnetization of the crystal oscillates. The oscillations are regular when plotted against $1/B$, and their frequency is an area of the Fermi surface multiplied by constants of nature. Wander de Haas and Pieter van Alphen saw them in bismuth in 1930. Lev Landau predicted the effect in the same year, but thought it could not be observed.

## The idea in words

In a magnetic field an electron runs along a closed curve in $\vec k$-space, as shown on the page on [semiclassical dynamics](semiclassical-electron-dynamics.md). Quantum mechanics allows only certain orbits, those enclosing particular areas. For motion along the field nothing changes. The allowed states therefore lie on a set of concentric tubes parallel to $\vec B$, the **Landau tubes**.

The electrons occupy the parts of the tubes inside the [Fermi surface](fermi-surfaces.md). When the field grows, the tubes widen. One after another, each reaches the widest section of the Fermi surface and leaves it. Just before it leaves, a long piece of the tube lies very close to the surface. Just after, that piece is empty and its electrons have moved elsewhere. Each passage gives a small jerk in the energy, and in the magnetization, its derivative. The passages repeat at equal steps of $1/B$.

![Left: section of a Fermi sphere, dashed circle, with the Landau tubes, vertical lines, at a field where six tubes lie inside; the occupied parts are solid. Right: oscillating magnetization against inverse field for F = 500 T and a mass of 0.2 electron masses, at 2 K, solid, and 12 K, dashed. The period is 1/F at both temperatures and only the amplitude and shape change](../../../figures/condensed-matter-physics/electrons-in-solids/landau-tubes-and-oscillations.svg)

## Precise statement

Let $A(E,k_z)$ be the area, in $\mathrm{m^{-2}}$, enclosed by the orbit of energy $E$ in the plane perpendicular to $\vec B$ at height $k_z$. The allowed areas are

$$
A_n=\frac{2\pi eB}\hbar\,(n+\gamma),\qquad n=0,1,2,\dots
$$

where $\gamma$ is a constant, $\frac12$ for free electrons. The oscillating part of the magnetization is periodic in $1/B$ with **frequency** $F$, in tesla, given by the **Onsager relation**

$$
F=\frac\hbar{2\pi e}A_\text{ext},\qquad \Delta\!\left(\frac1B\right)=\frac1F=\frac{2\pi e}{\hbar A_\text{ext}} .
$$

$A_\text{ext}$ is an *extremal* cross-section of the Fermi surface: a maximum or minimum of $A(E_F,k_z)$ as $k_z$ varies. If there are several, each contributes its own frequency. Numerically, $1\unit{nm^{-2}}$ corresponds to $104.8\unit T$.

## Derivation

**Quantized areas.** For large $n$, neighbouring quantum levels of a periodic motion are separated by $h$ divided by the classical period. The period of the orbit is $T_c=(\hbar^2/eB)\,\partial A/\partial E$. So

$$
E_{n+1}-E_n=\frac h{T_c}=\frac{2\pi eB}{\hbar\,\partial A/\partial E} .
$$

Multiplying by $\partial A/\partial E$, the left side is the difference of area between two successive orbits:

$$
A_{n+1}-A_n=\frac{2\pi eB}\hbar .
$$

The areas form an equally spaced ladder, whatever the shape of the band. The argument leaves the starting point $\gamma$ undetermined. In a metal $n$ is typically in the hundreds or thousands, so the use of large $n$ is justified.

**Period.** At fixed $k_z$, a level crosses the Fermi energy when $A_n=A(E_F,k_z)$, that is, when $1/B=(2\pi e/\hbar A)(n+\gamma)$. Successive crossings are equally spaced in $1/B$.

**Why extremal areas.** Slices of the Fermi surface at different $k_z$ have different $A$ and oscillate with different frequencies. Their phases $2\pi F(k_z)/B$ vary quickly from slice to slice and the contributions cancel, except where $A$ is stationary with respect to $k_z$. For a sphere $A=\pi(k_F^2-k_z^2)$, so $F(k_z)=F-\hbar k_z^2/2e$. The phase has changed by $\pi$ at $k_z=\sqrt{eB/\hbar}$. This is the half-width of the slab that matters. At $10\unit T$ it is $0.12\unit{nm^{-1}}$, about $1\%$ of the $k_F$ of copper.

**Magnetization of one slice.** Take electrons of mass $m$ moving in two dimensions, one spin direction, at fixed Fermi energy $E_F$ and $T=0$. Their levels are $\hbar\omega_c(n+\frac12)$ with $\omega_c=eB/m$, and each holds $D=eB/h$ electrons per unit area. Put $x=E_F/\hbar\omega_c=F/B$. If $N$ levels are filled, $N$ is the integer nearest to $x$. The energy that is minimized at fixed $E_F$ is

$$
\Omega_\text g=D\sum_{n<N}\left[\hbar\omega_c(n+\tfrac12)-E_F\right]=D\hbar\omega_c\left(\tfrac12N^2-Nx\right)=\tfrac12D\hbar\omega_c\left[(N-x)^2-x^2\right] .
$$

The term with $x^2$ is $-mE_F^2/4\pi\hbar^2$, independent of $B$. The rest is $\Omega_\text g=(e^2B^2/4\pi m)\,\delta^2$ with $\delta=x-N$ between $-\frac12$ and $\frac12$. The magnetization per unit area $M=-\partial\Omega_\text g/\partial B$, using $\partial\delta/\partial B=-F/B^2$ between jumps, is

$$
M=\frac{e^2}{2\pi m}\left(F\delta-B\delta^2\right)\approx\frac{eE_F}h\,\delta .
$$

This is a sawtooth in $1/B$, of period $1/F$. Adding the slices of a sphere rounds it to the shape in the figure and shifts its phase by an eighth of a period.

## Temperature and collisions

At temperature $T$ the edge of the occupied region is spread over a few $k_\text BT$, and electrons at different energies oscillate with different phases. The phase $2\pi F(E)/B$ changes with energy at the rate $2\pi/\hbar\omega_c$. Averaging a sinusoid over the thermal spread multiplies its amplitude by

$$
R_T=\frac X{\sinh X},\qquad X=\frac{2\pi^2k_\text BT}{\hbar\omega_c}=14.7\,\frac{m_c}{m_e}\,\frac{T}{B}
$$

with $T$ in kelvin and $B$ in tesla in the last form. Here $\omega_c=eB/m_c$, with $m_c$ the cyclotron mass of the orbit. Collisions, with mean time $\tau$, blur the levels and give another factor, $R_D=e^{-\pi/\omega_c\tau}$. The thermal factor belongs to the theory of Ilya Lifshitz and Arnold Kosevich (1954); the collision factor is due to Robert Dingle (1952).

So one experiment gives three things: the frequency gives an area, the dependence of the amplitude on temperature gives a mass, and its dependence on field gives a collision time.

## Worked examples

**A small pocket.** In the figure $F=500\unit T$. The area is $A_\text{ext}=2\pi eF/\hbar=4.77\unit{nm^{-2}}$. If the pocket is a sphere, $k_F=1.23\unit{nm^{-1}}$, and it holds $k_F^3/3\pi^2=6.3\times10^{25}$ electrons per cubic metre. Near $10\unit T$ the spacing in field is $B^2/F=0.2\unit T$. With $m_c=0.2\,m_e$, $R_T$ is $0.94$ at $2\unit K$ and $0.21$ at $12\unit K$. The ratio of the two amplitudes, $0.22$, would tell an experimenter the mass.

**Copper.** With the field along a body diagonal, copper shows a high frequency of about $5.8\times10^4\unit T$ from the belly of its Fermi surface, close to the $6.1\times10^4\unit T$ of a free-electron sphere. A second one, about $2.2\times10^3\unit T$, comes from the necks. At $10\unit T$ the belly orbit has $n\approx5800$. One oscillation takes only $B^2/F=1.7\unit{mT}$, so the magnet must be uniform over the sample to much better than two parts in ten thousand.

**How cold, how pure.** For $m_c=m_e$ at $10\unit T$, $R_T$ is $0.71$ at $1\unit K$ and $0.026$ at $4.2\unit K$. At room temperature it is zero for all purposes. The collision time of copper at room temperature, $2.5\times10^{-14}\unit s$, gives $\omega_c\tau=0.044$ and $R_D\sim10^{-31}$. To have $R_D=1/e$ we need $\tau=1.8\times10^{-12}\unit s$, about seventy times longer. Cold, pure crystals reach this.

## Checks

**Dimensions.** $\hbar A/e$ is $\mathrm{J\,s\,m^{-2}/C}=\mathrm{V\,s/m^2}=\mathrm T$.

**Free electrons.** For $E_\perp=\hbar^2k_\perp^2/2m_e$ the area is $2\pi m_eE_\perp/\hbar^2$. Setting it equal to $(2\pi eB/\hbar)(n+\frac12)$ gives $E_\perp=\hbar\omega_c(n+\frac12)$, the exact *Landau levels*.

**Weak field.** The average of $\delta^2$ over a period is $\frac1{12}$. The non-oscillating part of $\Omega_\text g$ is then $e^2B^2/48\pi m$, which grows with $B$: a weak diamagnetism remains when the oscillations are washed out.

## Common mistakes and limits

- **Looking for a period in $B$.** Peaks crowd together as $B$ decreases. They are evenly spaced only against $1/B$.
- **Reading $F$ as a volume or a density.** It is an area perpendicular to the field. The surface is reconstructed by rotating the crystal and repeating the measurement.
- **Expecting to see where in $\vec k$-space the orbit lies, or whether it holds electrons or holes.** The frequency alone does not say. The Hall effect or a band calculation is needed.
- **Forgetting spin.** The two spin directions have ladders shifted in energy. Their sum multiplies the amplitude by a factor that can even vanish for some orbits.
- **Applying it to open orbits.** They never close, so they enclose no area, their energies are not quantized in this way, and they give no such oscillations.

The theory assumes that the field does not make electrons jump between neighbouring orbits across small gaps. In strong fields this *magnetic breakdown* occurs and adds new frequencies.

## Connections

The effect turns the geometry of [Fermi surfaces](fermi-surfaces.md) into measured numbers. The condition $\omega_c\tau\gg1$ is the one met in the strong-field [Hall effect](hall-effect.md). The same oscillations in the resistance are called the *Shubnikov-de Haas effect*. In a two-dimensional layer the same levels, together with disorder, produce the *integer quantum Hall effect*. The masses measured this way include the effects of interactions, which makes them a test of *Fermi liquid theory*.
