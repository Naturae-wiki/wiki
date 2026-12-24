---
id: geophysics/solid-earth/earthquake-seismology
title: "Earthquake seismology"
summary: "Earthquake sources, magnitude scales and the use of seismograms to locate and characterize events."
prerequisites: [geophysics/solid-earth/seismic-waves]
tags: [geophysics, solid-earth, seismology, earthquakes, seismic-moment, magnitude, faults]
aliases: [sismologia dei terremoti, terremoti e magnitudo, momento sismico]
references:
  - title: "Moment magnitude scale"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Moment_magnitude_scale"
    license: "CC-BY-SA-4.0"
    note: "Richter 1935, Aki 1966, Hanks and Kanamori 1979, saturation of Ms near 8, moment and Ms/Mw of the 1960 Chile earthquake, energy factor 32 per unit, radiated share of the energy."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The rock on the two sides of a fault is pushed in different directions by slow motions of the Earth, a few centimetres a year. Friction keeps the fault locked, so the rock around it bends, storing elastic energy like a drawn bow. When the stress exceeds the strength of the fault, the two sides slip past each other by up to several metres in a few seconds, and the rock springs back towards an unstrained shape. This picture, **elastic rebound**, was proposed by Harry Fielding Reid after the San Francisco earthquake of 1906. The sudden slip is the **earthquake**; the shaking we feel is the [seismic waves](seismic-waves.md) it sends out.

Seismologists cannot visit the source, but every seismogram carries information about it. Arrival times tell *where* and *when* the fault broke, the direction of the first motion tells *how* it moved, and the amplitude at long periods tells *how big* the slip was. This page takes the three questions in turn.

## Where: locating the source

The point where the slip begins is the **hypocentre** (or focus), at depth $h$; the point on the surface above it is the **epicentre**. In a uniform rock with wave speeds $v_P$ and $v_S$, a station at distance $r$ from the hypocentre records the S wave later than the P wave by $\Delta t = r/v_S - r/v_P$, so

$$
r = k\,\Delta t, \qquad k = \frac{v_Pv_S}{v_P - v_S}.
$$

The advantage of the difference is that the unknown origin time $t_0$ cancels. Each station then places the hypocentre on a sphere. For a station $i$ at the surface point $(x_i, y_i)$ and a hypocentre at $(x, y)$ and depth $h$,

$$
(x-x_i)^2 + (y-y_i)^2 + h^2 = r_i^2 .
$$

Subtracting the equation of station A from those of B and C removes all the squares of the unknowns and leaves two linear equations for $x$ and $y$. For A at the origin,

$$
2x_i\,x + 2y_i\,y = r_A^2 - r_i^2 + x_i^2 + y_i^2 .
$$

**Example.** Take $v_P = 6.0\unit{km/s}$ and $v_P/v_S = \sqrt3$, so $k = 8.196\unit{km/s}$. Stations A $(0,0)$, B $(100,0)$ and C $(60,110)$, with coordinates in km, record $\Delta t = 6.22$, $9.91$ and $9.37\unit{s}$. The distances are $50.98$, $81.22$ and $76.80\unit{km}$, and the equations become

$$
200\,x = 6002, \qquad 120\,x + 220\,y = 12\,401 ,
$$

with solution $x = 30.0\unit{km}$, $y = 40.0\unit{km}$. Then $h = \sqrt{r_A^2 - x^2 - y^2} = 9.9\unit{km}$. The P wave needed $50.98/6.0 = 8.5\unit{s}$ to reach A, which fixes $t_0$.

The depth is the weak point, because it is a small difference between large squares: raising all three times by only $0.05\unit{s}$ changes $h$ by about $2\unit{km}$, while $x$ and $y$ move by a fraction of a kilometre. A station close to the epicentre is what fixes the depth. In practice many stations are used, the speeds vary with depth, and $x$, $y$, $h$ and $t_0$ are adjusted by *least squares* until predicted and observed arrival times agree best.

![Left: map with three stations. Each circle has the radius given by the S-minus-P time; the circles do not meet exactly in one point because the source lies 10 km below the surface. Right: seen from above, a vertical fault whose left side moves up the page and right side down. The first P motion pushes away from the source in two opposite quadrants (solid) and pulls towards it in the other two (dashed); it vanishes along the fault and along the auxiliary plane.](../../../figures/geophysics/solid-earth/epicentre-location-and-first-motions.svg)

## How: first motions and the type of fault

Faults are classified by the direction of slip.

- **Normal fault**: the block above an inclined fault slides down. The crust is being stretched.
- **Reverse** or **thrust fault**: the block above is pushed up. The crust is being shortened.
- **Strike-slip fault**: the blocks slide horizontally past each other.

The first P wave shows which it was. In front of the moving blocks the rock is compressed, and the first motion of the ground is a push away from the source; behind them it is a pull. For a small source in a uniform medium, the amplitude in the plane containing the slip varies as $\sin2\varphi$, with $\varphi$ the angle from the fault. The pattern has four lobes of alternating sign, separated by two perpendicular planes with no P motion: the fault and an **auxiliary plane**. With enough stations around the source, both planes can be drawn, and so the orientation of the fault and the sense of slip can be found: this is the **focal mechanism**.

First motions alone cannot say which of the two planes is the fault, because slip on either gives the same pattern. Aftershocks, which line up along the broken surface, or geological evidence settle the choice.

## How big: the seismic moment

Let a fault of area $A$ slip by an average distance $D$ in rock of shear modulus $\mu$. Think of the slip as concentrated in a thin layer of thickness $w$, sheared by the strain $D/w$. In elastic rock, producing that strain would take a shear stress $\mu D/w$, that is, opposite forces $F = \mu AD/w$ on the two faces of the layer. The forces are a distance $w$ apart and form a couple with moment $Fw$:

$$
M_0 = \mu A D .
$$

The unknown thickness has cancelled. $M_0$ is the **seismic moment**, in $\mathrm{N\,m}$. (An equal and opposite couple at right angles keeps the source from having a net torque; this *double couple* is what gives the four lobes.) The displacement in the far waves is proportional to the rate at which the moment grows, so at periods much longer than the duration of the slip, the wave amplitude measures $M_0$ itself.

Charles Richter's original **local magnitude** (1935) was the logarithm of the largest amplitude on a standard seismograph, corrected for distance. It is quick, but such scales **saturate**: a larger rupture lasts longer and puts its extra strength into long periods, which an instrument tuned to short periods does not see. The surface-wave magnitude, measured at periods near $20\unit{s}$, stops growing around $8$. The **moment magnitude**, introduced by Thomas Hanks and Hiroo Kanamori in 1979, avoids this by starting from $M_0$:

$$
M_w = \tfrac23\left(\log_{10}\frac{M_0}{1\unit{N\,m}} - 9.1\right).
$$

The constants were chosen to agree with the older scales where those work. The earthquake of 1960 in Chile, the largest recorded, had a surface-wave magnitude of $8.5$ but a moment of $1.4$ to $2.8\times10^{23}\unit{N\,m}$, which gives $M_w$ between $9.4$ and $9.6$.

**Example.** A fault $50\unit{km}$ long and $15\unit{km}$ deep slips by $1.5\unit{m}$ in rock with $\mu = 30\unit{GPa}$. Then

$$
M_0 = 3\times10^{10}\unit{Pa}\times7.5\times10^{8}\unit{m^2}\times1.5\unit{m} = 3.4\times10^{19}\unit{N\,m}, \qquad M_w = \tfrac23(19.53 - 9.1) = 6.95 .
$$

If the rupture runs from one end to the other at $2.8\unit{km/s}$, a typical value, it lasts about $18\unit{s}$. The strain released is of order $D$ over the fault's depth, $1.5\unit{m}/15\unit{km} = 10^{-4}$, and the **stress drop** is of order $\mu\times10^{-4} = 3\unit{MPa}$. Stress drops of roughly $1$ to $10\unit{MPa}$ are found for earthquakes of very different sizes: big earthquakes are big because the fault is large, not because the rock was under greater stress.

## Energy and frequency of earthquakes

While the fault slips by $D$, the shear stress on it falls from $\sigma_1$ to $\sigma_2$. The elastic energy given up by the rock is the mean stress times area times slip, $\tfrac12(\sigma_1+\sigma_2)AD$. If the sliding friction stays constant at the final level $\sigma_2$, heat takes $\sigma_2AD$, and what is left for the waves is

$$
E_s = \tfrac12(\sigma_1 - \sigma_2)AD = \frac{\Delta\sigma}{2\mu}\,M_0 ,
$$

with $\Delta\sigma$ the stress drop. For $\Delta\sigma = 3\unit{MPa}$ and $\mu = 30\unit{GPa}$ the factor is $5\times10^{-5}$, so $E_s \approx 1.7\times10^{15}\unit{J}$ in the example. The estimate ignores the energy used to break rock. If the stress drop does not depend on size, $E_s$ is proportional to $M_0 \propto 10^{1.5M_w}$: one unit of magnitude means a factor $10^{1.5}\approx32$ in energy, two units a factor $1000$.

Small earthquakes are far more common than large ones. In a large region over a long time, the number $N$ of events with magnitude at least $M$ follows the empirical **Gutenberg-Richter law**

$$
\log_{10}N = a - bM, \qquad b\approx1 ,
$$

so each step down in magnitude brings about ten times more events. Because the energy per event falls faster, by $32$, the rare great earthquakes release most of the energy.

## Checks

- **Dimensions.** $\mu AD$ is $\mathrm{Pa\,m^3} = \mathrm{N\,m}$. It has the units of energy but is not one: the radiated energy is about twenty thousand times smaller for the stress drop used above.
- **Distance.** For $v_S\to v_P$, $k\to\infty$: without a difference in speed the delay would say nothing about distance.
- **Small events.** $M_w$ can be zero or negative; $M_w = 0$ means $M_0 = 1.3\times10^9\unit{N\,m}$, for example a slip of $0.1\unit{mm}$ on a patch about $20\unit{m}$ wide.

## Common mistakes

- **Confusing magnitude with intensity.** Magnitude describes the source and is one number per earthquake. Intensity describes the shaking and damage at a place, and depends on distance, depth and soil.
- **Calling the epicentre the source.** It is only the surface projection of the point where rupture began. A great earthquake breaks hundreds of kilometres of fault.
- **Reading "one unit more" as "a bit more".** On the scales based on amplitude it means ten times the amplitude of the ground motion, at the period the scale uses and below saturation. In seismic moment, and roughly in energy, it means about $32$ times.
- **Using Gutenberg-Richter to predict.** It gives average rates, never the date of the next event.

## Connections

This page rests on the wave speeds and phases of [seismic waves](seismic-waves.md), whose paths through [Earth's interior](earths-internal-structure.md) must be known to locate distant events. *Plate tectonics* uses its results: maps of epicentres outline the plates, depths trace the slabs sinking into the mantle, and focal mechanisms show which way the plates move. How a crack starts and spreads in rock is a problem of *fracture mechanics*.
