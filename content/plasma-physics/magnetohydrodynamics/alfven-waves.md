---
id: plasma-physics/magnetohydrodynamics/alfven-waves
title: Alfven waves
summary: "Transverse waves propagating along magnetic field lines, with magnetic tension as the restoring force."
prerequisites: [plasma-physics/magnetohydrodynamics/mhd-equations]
tags: [plasma-physics, plasma, magnetohydrodynamics, waves, magnetic-tension, alfven-speed]
aliases: [onde di Alfvén, velocità di Alfvén, onde magnetosoniche]
references:
  - title: "Alfvén wave"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Alfv%C3%A9n_wave"
    license: "CC-BY-SA-4.0"
    note: "Field-line tension and ion inertia, transverse incompressible wave, low frequency, limit near the speed of light, coronal heating."
  - title: "A Short Introduction to Plasma Physics"
    author: "K. Wiesemann"
    url: "https://arxiv.org/abs/1404.0509"
    license: "CC-BY-3.0"
    note: "Section 4.3, eq. 117: phase velocity of low-frequency waves along the field, string analogy."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Pluck a guitar string and a kink runs along it. The tension tries to straighten the string, and its mass makes it overshoot. A magnetic field line in a conducting fluid has both ingredients. The field supplies a tension, and the fluid, which in ideal MHD must move together with the field, supplies the mass. Displace the fluid sideways at one place and the disturbance travels along the field line as a transverse wave. Hannes Alfvén predicted it in 1942; it is now called an **Alfvén wave**.

It has no counterpart in ordinary hydrodynamics. A fluid without a field cannot resist a slow sideways displacement: sound is always a compression. An Alfvén wave needs no compression at all, and its speed does not depend on the temperature, only on the field and the density.

## The result

In a uniform fluid of density $\rho_0$ ($\mathrm{kg/m^3}$) with a uniform field $\vec B_0$ (T), small transverse disturbances travel along the field at the **Alfvén speed**

$$
v_A=\frac{B_0}{\sqrt{\mu_0\rho_0}},
$$

with $\mu_0$ the magnetic constant. For a plane wave of wave vector $\vec k$, at an angle $\theta$ to $\vec B_0$, the angular frequency is

$$
\omega=k_\parallel v_A=kv_A\cos\theta .
$$

The formula can be guessed from the string, whose wave speed is the square root of tension over mass per unit length. The MHD tension of a tube of field of cross-section $a$ is $aB_0^2/\mu_0$, and its mass per unit length is $a\rho_0$. The ratio is $v_A^2$.

## Derivation

**Assumptions.** Ideal MHD (no resistivity, no viscosity), a uniform background at rest, adiabatic changes, and small disturbances, so products of disturbances are dropped. Write

$$
\vec B=\vec B_0+\vec b,\qquad p=p_0+p_1,\qquad\rho=\rho_0+\rho_1,
$$

with flow velocity $\vec u$ also small. Take $\vec B_0=B_0\uK$ and use the split of $\vec J\times\vec B$ into tension and magnetic pressure from the page on the [MHD equations](mhd-equations.md). To first order,

$$
\rho_0\frac{\partial\vec u}{\partial t}=\frac{B_0}{\mu_0}\frac{\partial\vec b}{\partial z}-\nabla\left(p_1+\frac{B_0b_z}{\mu_0}\right),\qquad
\frac{\partial\vec b}{\partial t}=B_0\frac{\partial\vec u}{\partial z}-B_0\uK\,(\nabla\cdot\vec u),
$$

and the adiabatic law with conservation of mass gives $\partial_tp_1=-\rho_0c_s^2\,\nabla\cdot\vec u$, where $c_s=\sqrt{\gamma p_0/\rho_0}$ is the speed of sound.

Let every disturbance vary as $e^{i(\vec k\cdot\vec r-\omega t)}$, and choose the axes so that $\vec k=(k_x,0,k_z)$. Then $\partial_t\to-i\omega$ and $\nabla\to i\vec k$.

**Motion across both $\vec k$ and $\vec B_0$.** The $y$ components contain neither pressure nor compression:

$$
-\omega\rho_0u_y=\frac{B_0k_z}{\mu_0}b_y,\qquad-\omega b_y=B_0k_zu_y .
$$

Substituting $b_y=-B_0k_zu_y/\omega$ from the second into the first,

$$
\omega^2=\frac{B_0^2}{\mu_0\rho_0}k_z^2=k_\parallel^2v_A^2 .
$$

This is the Alfvén wave. The second equation also gives the relation between its two parts. For $\omega=+k_zv_A$,

$$
\frac{\vec b}{B_0}=-\frac{\vec u}{v_A} :
$$

velocity and field oscillate together, in opposite directions for a wave travelling along $\vec B_0$ and in the same direction for one travelling against it. The kinetic and magnetic energy densities, $\frac12\rho_0u^2$ and $b^2/2\mu_0$, are then equal at each point.

**Motion in the plane of $\vec k$ and $\vec B_0$.** Write $D=\vec k\cdot\vec u$. The induction and pressure equations give $b_x=-B_0k_zu_x/\omega$, $b_z=B_0k_xu_x/\omega$ and $p_1=\rho_0c_s^2D/\omega$. Inserted into the momentum equation,

$$
\omega^2u_x=v_A^2k^2u_x+c_s^2k_xD,\qquad\omega^2u_z=c_s^2k_zD .
$$

Multiply the first by $k_x$, the second by $k_z$ and add, using $k_xu_x=D-k_zu_z=D\,(1-c_s^2k_z^2/\omega^2)$. Dividing by $D$ and multiplying by $\omega^2$,

$$
\omega^4-\omega^2k^2(c_s^2+v_A^2)+k^2k_\parallel^2c_s^2v_A^2=0 .
$$

Its two roots are the **fast** and **slow magnetosonic waves**. In the fast wave, gas pressure and magnetic pressure act together; in the slow wave, they oppose each other. These waves compress the fluid. Many authors keep the name *Alfvén wave*, or *shear Alfvén wave*, for the first solution only, as we do here.

![Left: snapshot of an Alfvén wave travelling to the right along a field line. The tension force (dashed arrows) is largest at the crests and pulls them back; the velocity (solid arrows) is largest where the line crosses its rest position. Right: phase speed of the three MHD waves for a sound speed of 0.6 times the Alfvén speed. The distance from the centre to a curve is the speed of a plane wave whose wave vector points in that direction. The Alfvén wave (solid) and the slow wave (dotted) cannot propagate across the field; the fast wave (dashed) can](../../../figures/plasma-physics/magnetohydrodynamics/alfven-wave-and-phase-speeds.svg)

## Energy goes along the field

The group velocity is the gradient of $\omega$ with respect to $\vec k$. Since $\omega=k_zv_A$ contains only $k_z$,

$$
\vec v_g=v_A\,\uK .
$$

Whatever the direction of $\vec k$, the energy runs along $\vec B_0$ at exactly $v_A$ (or against it, for the solution $\omega=-k_zv_A$). The crests move at $v_A\cos\theta$, which is slower. A disturbance made on one bundle of field lines therefore stays on that bundle, in contrast with sound, which spreads out in all directions. The energy flux is energy density times speed,

$$
F=\rho_0\langle u^2\rangle v_A ,
$$

where $\langle u^2\rangle$ is the mean square velocity and the two equal halves of the energy have been added.

## Damping by resistivity

With a magnetic diffusivity $\eta_m=\eta/\mu_0$, the induction equation gains the term $\eta_m\nabla^2\vec b\to-\eta_mk^2\vec b$. In the $y$ equations this replaces $\omega b_y$ with $(\omega+i\eta_mk^2)b_y$, so

$$
\omega\left(\omega+i\eta_mk^2\right)=k_\parallel^2v_A^2 .
$$

For weak damping, $\eta_mk^2\ll k_\parallel v_A$, the solution is $\omega\approx k_\parallel v_A-\frac i2\eta_mk^2$. The amplitude decays as $e^{-\eta_mk^2t/2}$. For $\vec k$ along the field the exact roots become purely imaginary when $k>2v_A/\eta_m$: short disturbances do not oscillate, they only diffuse.

## Worked examples

**A coronal loop.** With $B_0=0.01\unit{T}$ and $n=10^{15}\unit{m^{-3}}$ of hydrogen, $\rho_0=1.67\times10^{-12}\unit{kg/m^3}$ and

$$
v_A=\frac{0.01}{\sqrt{4\pi\times10^{-7}\times1.67\times10^{-12}}}\unit{m/s}=6.9\times10^6\unit{m/s} .
$$

At $T=10^6\unit{K}$ the sound speed is $1.7\times10^5\unit{m/s}$, forty times less. Suppose the plasma swings with a root-mean-square velocity of $20\unit{km/s}$. Then $b/B_0=u/v_A=0.003$: a disturbance too small to notice in the shape of the loop. Yet it carries $F=1.67\times10^{-12}\times(2\times10^4)^2\times6.9\times10^6\unit{W/m^2}=4.6\times10^3\unit{W/m^2}$. For this reason Alfvén waves are among the candidates for heating the corona. The hard question is how the energy is dissipated, since $\eta_m$ is so small.

**Liquid sodium.** Take $\rho_0=927\unit{kg/m^3}$, $\eta=9.6\times10^{-8}\unit{\Omega\,m}$ and $B_0=0.5\unit{T}$. Now $v_A=14.6\unit{m/s}$ and $\eta_m=0.076\unit{m^2/s}$. A wave of $0.2\unit{m}$ along the field has a frequency of $73\unit{Hz}$, and in one period its amplitude falls by the factor $e^{-0.51}=0.60$. The wave exists, but dies within a few swings. Below a wavelength of $\pi\eta_m/v_A=16\unit{mm}$ it does not oscillate at all. Laboratory experiments in liquid metals therefore need strong fields and large vessels.

## Checks

- **Dimensions.** $B^2/\mu_0$ is a pressure, $\mathrm{N/m^2}$. Divided by $\mathrm{kg/m^3}$ it gives $\mathrm{m^2/s^2}$.
- **Across the field.** For $\theta=90^\circ$, $k_\parallel=0$. The Alfvén and slow waves have $\omega=0$, since no field line is bent, and the fast wave has $\omega=k\sqrt{c_s^2+v_A^2}$.
- **Along the field.** For $\theta=0$ the quartic factorises into $\omega^2=k^2v_A^2$ and $\omega^2=k^2c_s^2$: a transverse wave and ordinary sound.
- **No field.** With $v_A=0$ only sound remains.
- **Numerical check.** For $c_s=0.6\,v_A$ and $\theta=1\unit{rad}$, the eigenvalues of the seven linear equations are $0$, $\pm0.287$, $\pm0.540$ and $\pm1.130$ in units of $kv_A$, as the formulas predict.

## Common mistakes and limits

- **Using the electron density times the electron mass for $\rho_0$.** The inertia is that of the ions.
- **Letting $v_A$ grow without limit.** As $\rho_0\to0$ the formula exceeds the speed of light $c$. The displacement current, which MHD neglects, then matters, and for waves along the field in a cold plasma at rest the speed becomes $v_A/\sqrt{1+v_A^2/c^2}$.
- **Expecting a density signal.** To first order a shear Alfvén wave changes neither density nor pressure, so it does not appear as brightening. It shows in Doppler shifts and in the sideways motion of structures.
- **Applying it at high frequency.** The theory needs $\omega$ well below the ion cyclotron frequency, and wavelengths much longer than the ion skin depth and the ion Larmor radius.
- **Confusing the speed of the wave with that of the plasma.** In the loop the wave runs at nearly $7000\unit{km/s}$ while the plasma moves at $20\unit{km/s}$.

## Connections

The wave combines the tension found in the [MHD equations](mhd-equations.md) with the fact that field and fluid move together, the subject of *frozen-in magnetic flux*. The Alfvén speed is the natural unit of speed in MHD. When $\beta$ is small it sets how fast a plasma can respond, and so the scale of the growth rate of *MHD instabilities* and the outflow speed in *magnetic reconnection*. The *solar wind* carries Alfvén waves outwards from the Sun and is itself divided into two regions by the surface where its speed equals $v_A$.
