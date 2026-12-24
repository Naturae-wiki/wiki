---
id: plasma-physics/waves-and-instabilities/two-stream-instability
title: Two-stream instability
summary: "Instability driven by counter-streaming particle beams that amplifies electrostatic waves."
prerequisites: [plasma-physics/waves-and-instabilities/langmuir-waves]
tags: [plasma-physics, plasma, instability, electron-beam, electrostatic-waves, dispersion-relation]
aliases: [instabilità a due fasci, instabilità a due correnti]
references:
  - title: "Particle-based plasma simulation using a graph neural network"
    author: "Marin Mlinarević, George K. Holt, Adriano Agnello"
    url: "https://arxiv.org/abs/2503.00274"
    license: "CC-BY-4.0"
    note: "Appendix A: cold-beam dispersion relation, instability range, fastest growth (rate and wavenumber), thermal-spread limit for Gaussian beams."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Cars on a crowded road slow down where the road climbs, and there they bunch together. Now imagine a road that climbs *because* cars have bunched on it. Every small bunch raises a hill, the hill slows the cars that follow, the bunch grows, and soon the smooth traffic has broken into clumps. Two streams of electrons passing through each other behave like this. Any tiny ripple of charge slows electrons in some places and speeds them up in others. Slow electrons spend longer where they are, so their density rises. If the ripple is long enough, the extra charge reinforces it.

The result is an electric wave that grows exponentially, feeding on the kinetic energy of the streams: the **two-stream instability**. It is the simplest example of a plasma that is in equilibrium, with forces balanced everywhere, and yet cannot stay as it is.

## The dispersion relation of cold beams

**Assumptions.** Motion along $x$ only, no magnetic field, no collisions, non-relativistic electrons with no thermal spread, and ions fixed as a uniform neutralising background. Beam $s$ has density $n_s$ ($\mathrm{m^{-3}}$) and velocity $V_s$ ($\mathrm{m/s}$). Linearise the continuity and momentum equations of each beam as on the page on [Langmuir waves](langmuir-waves.md), now about a moving state. With disturbances $\propto e^{i(kx-\omega t)}$, the derivative following the beam, $\partial_t+V_s\partial_x$, becomes $-i\Omega_s$ with

$$
\Omega_s=\omega-kV_s ,
$$

the Doppler-shifted frequency that the beam sees. Then

$$
-i\Omega_sn_{1s}+ikn_su_{1s}=0,\qquad-i\Omega_sm_eu_{1s}=-eE_1 ,
$$

with $n_{1s}$, $u_{1s}$ and $E_1$ the small changes of density, velocity and electric field. The second equation gives $u_{1s}=-ieE_1/(m_e\Omega_s)$, and the first $n_{1s}=-ien_skE_1/(m_e\Omega_s^2)$. Insert this in Gauss's law, $ikE_1=-(e/\varepsilon_0)\sum_sn_{1s}$, and divide by $ikE_1$:

$$
1=\sum_s\frac{\omega_s^2}{(\omega-kV_s)^2},\qquad\omega_s^2=\frac{n_se^2}{\varepsilon_0m_e} .
$$

A single beam at rest gives $\omega=\omega_s$, the plasma frequency.

## Two equal beams

Let each beam have half of the total density $n_0$, with velocities $+v_0$ and $-v_0$. With $\omega_p^2=n_0e^2/(\varepsilon_0m_e)$ for the total density,

$$
1=\frac{\omega_p^2}{2}\left[\frac1{(\omega-kv_0)^2}+\frac1{(\omega+kv_0)^2}\right]
=\omega_p^2\,\frac{\omega^2+k^2v_0^2}{(\omega^2-k^2v_0^2)^2} .
$$

This is a quadratic equation in $\omega^2$, with solutions

$$
\omega^2=k^2v_0^2+\frac{\omega_p^2}{2}\pm\frac{\omega_p}{2}\sqrt{\omega_p^2+8k^2v_0^2} .
$$

Both are real. The one with the plus sign is always positive: an ordinary oscillation. The one with the minus sign is negative when

$$
\left(k^2v_0^2+\tfrac12\omega_p^2\right)^2<\tfrac14\omega_p^2\left(\omega_p^2+8k^2v_0^2\right)
\quad\Longleftrightarrow\quad k^2v_0^2<\omega_p^2 .
$$

Then $\omega=\pm i\gamma$, and the root $+i\gamma$ describes a disturbance that grows as $e^{\gamma t}$. All wavelengths longer than $2\pi v_0/\omega_p$ are unstable.

**Fastest growth.** Put $a=k^2v_0^2$ and set the derivative of $\omega^2$ to zero: $1-2\omega_p/\sqrt{\omega_p^2+8a}=0$, so $a=\frac38\omega_p^2$. Inserting this,

$$
kv_0=\sqrt{\tfrac38}\,\omega_p\approx0.61\,\omega_p,\qquad\gamma_\text{max}=\frac{\omega_p}{\sqrt8}\approx0.35\,\omega_p .
$$

The wave grows by a factor $e$ in about half a plasma period, $2\pi/\omega_p$. Among plasma instabilities this is very fast.

## Why long waves grow

The threshold can be understood with a disturbance that does not move, $\omega=0$. In a steady stream the flux $nv$ is the same everywhere, so where electrons are slower they are denser. They are slowest where their potential energy $-e\phi$ is highest, that is, where the potential $\phi$ is lowest. The extra negative charge there lowers $\phi$ still further.

How strong is this feedback? The dispersion relation at $\omega=0$ says that a density ripple creates a field, whose effect on the streams is a ripple $\omega_p^2/(k^2v_0^2)$ times as large. If this factor is greater than one, the ripple more than sustains itself and grows. If it is less than one, it cannot. The factor is large for long waves because electrons then spend more time on each slope. Compare electrons at rest, in Langmuir waves: they fall *away* from the places of low $\phi$ and weaken the disturbance.

![Left: growth rate of the instability of two equal cold beams against wavenumber. The curve is the formula of the text, the circles are growth rates measured in small particle simulations, and the dashed line marks the fastest-growing wave. Right: velocity against position of the electrons in one of these simulations, at the moment of largest field. The two beams, at first two horizontal lines at plus and minus 1, have rolled up into a vortex. Some electrons have been brought to rest, others now move at more than twice their first speed](../../../figures/plasma-physics/waves-and-instabilities/two-stream-growth-and-vortex.svg)

## A weak beam in a plasma

Often one beam is much thinner than the other: a few fast electrons crossing a plasma at rest. Let the plasma have frequency $\omega_p$ and the beam velocity $V$ and density $\epsilon n_0$, with $\epsilon\ll1$:

$$
1=\frac{\omega_p^2}{\omega^2}+\frac{\epsilon\omega_p^2}{(\omega-kV)^2} .
$$

The beam matters only if its denominator is small, near $\omega\approx kV$. The strongest effect is where this meets the plasma oscillation, $kV=\omega_p$. Put $\omega=\omega_p+\delta$ with $|\delta|\ll\omega_p$. Then $1-\omega_p^2/\omega^2\approx2\delta/\omega_p$, and

$$
\delta^3=\frac\epsilon2\,\omega_p^3 .
$$

Of the three cube roots, $\delta=(\epsilon/2)^{1/3}\omega_p\,e^{2\pi i/3}$ has a positive imaginary part. The growth rate is

$$
\gamma=\frac{\sqrt3}{2}\left(\frac\epsilon2\right)^{1/3}\omega_p\approx0.69\,\epsilon^{1/3}\omega_p ,
$$

and the real part of $\delta$ is negative, so the wave travels slightly slower than the beam and can take energy from it. The cube root makes even thin beams dangerous: for $\epsilon=10^{-3}$, $\gamma=0.069\,\omega_p$. (The exact equation gives a maximum of $0.066\,\omega_p$.)

## Worked example: two beams in a discharge-like plasma

Take a total density $n_0=1.0\times10^{16}\unit{m^{-3}}$ and $v_0=1.0\times10^7\unit{m/s}$, a kinetic energy of $284\unit{eV}$ per electron.

- **Plasma frequency:** $\omega_p=5.64\times10^9\unit{s^{-1}}$.
- **Unstable wavelengths:** longer than $2\pi v_0/\omega_p=11\unit{mm}$. The fastest-growing one is $2\pi v_0/(0.612\,\omega_p)=18\unit{mm}$.
- **Growth time:** $1/\gamma_\text{max}=\sqrt8/\omega_p=0.50\unit{ns}$. In this time each beam travels $5\unit{mm}$.
- **From noise to large amplitude.** Growth by a factor of $10^6$ takes $\ln(10^6)\,/\gamma=6.9\unit{ns}$, or $7\unit{cm}$ of travel. Such beams cannot cross a metre of plasma unchanged.

The Coulomb collision frequency of such fast electrons with ions is over a million times lower than $\gamma$. The beams are destroyed by the collective field, not by collisions.

## How the growth ends

The linear theory is valid only while the wave is small. As the field grows, electrons that began in one beam are stopped and turned back by the potential wells: they are **trapped**. The two lines in phase space roll up into a vortex, as in the figure, and the exponential growth stops. In that simulation, with a single wavelength in the box, the field energy peaks at $37\,\%$ of the initial kinetic energy. The root-mean-square field is then $0.61\,m_ev_0\omega_p/e$, which for the example above is $2\times10^5\unit{V/m}$. Afterwards energy sloshes between field and particles, and the final state has a broad spread of velocities instead of two sharp beams.

## Checks

- **Dimensions.** $kv_0$ and $\omega_p$ are both in $\mathrm{s^{-1}}$.
- **No streaming.** For $v_0\to0$ at fixed $k$, the two roots become $\omega^2=\omega_p^2$ and $\omega^2\to-k^2v_0^2\to0$: the ordinary plasma oscillation, and no growth.
- **Short waves.** For $kv_0\gg\omega_p$, $\omega\approx\pm kv_0$: the ripples are simply carried by the beams.
- **Simulation.** For $kv_0/\omega_p=0.45$, $0.61$ and $0.85$ the simulations give $\gamma/\omega_p=0.326$, $0.348$ and $0.281$. The formula gives $0.327$, $0.354$ and $0.282$.

## Common mistakes and limits

- **Looking for an unbalanced force.** The uniform beams are an exact equilibrium. Instability concerns what happens to small departures from it.
- **Using the cold result for warm beams.** Thermal motion smears the bunches. For two equal Maxwellian beams with thermal speed $v_{th}=\sqrt{k_BT/m_e}$ each, linear kinetic theory gives instability only if $v_0>1.31\,v_{th}$. A distribution with a single hump is stable.
- **Confusing it with the gentle "bump on the tail".** If the beam is warm, only electrons moving close to the wave speed take part, and growth is a much weaker, resonant effect: Landau damping with its sign reversed.
- **Forgetting other directions and forces.** With magnetic disturbances and motion in three dimensions, beams have further instabilities. For relativistic beams these may dominate.

## Connections

The dispersion relation extends the cold limit of [Langmuir waves](langmuir-waves.md) to streams in motion. The kinetic counterpart is *Landau damping*, which shows how the slope of the velocity distribution decides between damping and growth. The same algebra with electrons drifting through ions, where $\epsilon$ is replaced by $m_e/m_i$, describes an instability of strong currents. Instabilities of a whole magnetised column, driven by pressure and current rather than by beams, are the subject of *MHD instabilities*.
