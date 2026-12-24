---
id: biophysics/biophysics/optical-tweezers
title: "Optical tweezers"
summary: "Focused laser beams that trap and manipulate microscopic particles and measure piconewton forces."
prerequisites: [biophysics/biophysics/molecular-motors]
tags: [biophysics, optical-tweezers, optical-trap, single-molecule, brownian-motion, force-spectroscopy]
aliases: [pinzette ottiche, pinzetta ottica, trappola ottica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Multi-frequency passive and active microrheology with optical tweezers"
    author: "R. Kumar, V. Vitali, T. Wiedemann, R. Meissner, P. Minzioni, C. Denz"
    url: "https://doi.org/10.1038/s41598-021-93130-x"
    license: "CC-BY-4.0"
    note: "Lorentzian power spectrum, corner frequency and Stokes drag, stage driving, 1064 nm laser with an objective of NA 1.27, nanometre position detection, heating and photodamage."
  - title: "Enhanced Signal-to-Noise and Fast Calibration of Optical Tweezers Using Single Trapping Events"
    author: "A. B. Stilgoe, D. J. Armstrong, H. Rubinsztein-Dunlop"
    url: "https://doi.org/10.3390/mi12050570"
    license: "CC-BY-4.0"
    note: "Momentum transfer as the origin of the force, linear range, stiffness growing as the cube of the size for small beads, 118 pN/um and 6942 per second for a 2 um bead."
  - title: "Chromatin Fiber Dynamics under Tension and Torsion"
    author: "C. Lavelle, J.-M. Victor, J. Zlatanova"
    url: "https://doi.org/10.3390/ijms11041557"
    license: "CC-BY-3.0"
    note: "History (Ashkin), position clamp and force clamp, tether geometries, nucleosomes opening near 20 pN, chromatin remodellers pulling with up to about 12 pN."
---
A beam of light pushes on what it hits. The push of a strong laser pointer is far too weak to feel, but for a bead a thousandth of a millimetre across, or for a single protein, it is a serious force. **Optical tweezers** use it in a clever way: a laser focused to a tight spot does not push a small transparent bead away but pulls it in and holds it there, in water, without touching it. Near the centre the trap behaves as a tiny spring. Attach a molecule to the bead, watch how far the bead is pulled off centre, and you have a balance that weighs piconewtons, the forces of [molecular motors](molecular-motors.md).

Arthur Ashkin and colleagues reported the first trap of this kind, and in the late 1980s used it to hold viruses and bacteria. From the 1990s it became a standard instrument for single motors and for DNA.

## Why light pulls

Light of power $P$ in a medium of refractive index $n$ carries momentum at the rate $nP/c$, with $c$ the speed of light in vacuum. A bead that changes the direction of the light takes the difference. The force must therefore have the form

$$
F = Q\,\frac{nP}{c},
$$

where $Q$ is a pure number that depends on geometry and cannot exceed $2$, the value for light sent straight back. *Dimensions:* $(\mathrm{J/s})/(\mathrm{m/s}) = \mathrm{N}$. In water ($n = 1.33$), $10\unit{mW}$ give $nP/c = 44\unit{pN}$. Even if only a tenth of this is used, the force is several piconewtons: exactly the scale of interest.

**A bead larger than the wavelength** can be treated with rays. It acts as a small converging lens, because its index is higher than that of water.

- *Sideways.* Let the bead sit to the right of the beam's bright centre. The strongest ray enters its left half and is bent to the right. The light has gained momentum to the right, so the bead is pushed to the *left*, back to the centre. A weaker ray through the right half does the opposite, and loses.
- *Along the beam.* Let the bead sit beyond the focus, where the rays spread. The bead bends them closer to the axis. The light then carries more momentum forwards than before, so the bead is pushed *backwards*, towards the focus.

The second effect competes with reflection and absorption, which push the bead forwards. It wins only if many rays arrive at a steep angle. That is why the laser must be focused by a microscope objective of high numerical aperture, and why the bead settles slightly beyond the focus.

![Three panels. Left, a bead to the right of the bright centre of a beam: the strong ray through its left half is bent to the right, so the bead is pushed to the left, towards the centre. Middle, a bead beyond the focus of a cone of light: the rays leave it closer to the axis, so the bead is pushed back towards the focus. Right, computed power spectra of the thermal motion of a 1 micrometre bead on logarithmic axes: a plateau, then a fall; with a stiffness of 0.02 pN per nm the plateau is higher and the bend comes at 380 hertz, with 0.2 pN per nm it is lower and comes at 3800 hertz, and at high frequency the curves join](../../../figures/biophysics/biophysics/optical-tweezers.svg)

**A bead much smaller than the wavelength** is a dipole induced by the electric field. In a field of amplitude $E_0$ a dipole of polarisability $\alpha$ has the time-averaged energy $U = -\tfrac14\alpha E_0^2$, the additional factor $\tfrac12$ coming from the average of the oscillation. For a sphere of radius $a$ with index ratio $m = n_\text{bead}/n$,

$$
\alpha = 4\pi\varepsilon_0n^2a^3\,\frac{m^2-1}{m^2+2}, \qquad I = \tfrac12n\varepsilon_0cE_0^2
\quad\Longrightarrow\quad
U = -\frac{2\pi n a^3}{c}\,\frac{m^2-1}{m^2+2}\,I .
$$

The energy is lowest where the intensity $I$ is highest: the bead seeks the focus. *Checks:* if $m = 1$ the bead is invisible and there is no force; if $m < 1$, as for an air bubble, the sign changes and the bead is expelled.

*How deep is the well?* Take a polystyrene bead ($n_\text{bead} = 1.57$, $m = 1.18$) of radius $50\unit{nm}$ and $100\unit{mW}$ focused to a Gaussian spot of radius $w = 0.5\unit{\mu m}$. The central intensity is $2P/\pi w^2 = 2.5\times10^{11}\unit{W/m^2}$, and $|U| = 1.0\times10^{-19}\unit{J} = 25\,k_\text{B}T$. Thermal kicks rarely throw the bead out. With half the radius the depth would be eight times smaller, only $3\,k_\text{B}T$, and the bead would soon escape. This is why one pulls on beads and not directly on proteins, whose size is a few nanometres.

## The trap as a spring

Near the centre any smooth well is a parabola, so for a displacement $x$

$$
F = -\kappa x ,
$$

with $\kappa$ the **trap stiffness**, in $\mathrm{pN/nm}$. For a bead of $2\unit{\mu m}$ in one published experiment $\kappa = 0.118\unit{pN/nm}$. For a bead of this size the authors computed that the force is roughly linear up to about $450\unit{nm}$ from the centre. Even there the stiffness varies somewhat, so the spring is an approximation.

The bead moves in water, where friction dominates. Its Stokes drag coefficient is $\gamma = 6\pi\eta a$, with $\eta$ the viscosity. For $a = 0.5\unit{\mu m}$ and $\eta = 0.89\unit{mPa\,s}$, $\gamma = 8.4\times10^{-9}\unit{kg/s}$. Inertia is lost in $m_\text{bead}/\gamma\approx 0.07\unit{\mu s}$, so mass can be dropped and

$$
\gamma\dot x + \kappa x = \xi(t),
$$

where $\xi$ is the random force of the water molecules. Without it a displaced bead returns as $e^{-t/\tau}$, with $\tau = \gamma/\kappa$. For $\kappa = 0.05\unit{pN/nm}$ this is $0.17\unit{ms}$.

## Calibration: weighing with noise

The stiffness must be measured for each bead. The thermal motion, which looks like a nuisance, does it for free.

**Equipartition.** A parabolic well holds on average $\tfrac12k_\text{B}T$ per direction ([equipartition](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md)):

$$
\tfrac12\kappa\langle x^2\rangle = \tfrac12k_\text{B}T \quad\Longrightarrow\quad \kappa = \frac{k_\text{B}T}{\langle x^2\rangle}.
$$

For $\kappa = 0.05\unit{pN/nm}$ at $298\unit{K}$, $x_\text{rms} = \sqrt{4.11/0.05}\unit{nm} = 9.1\unit{nm}$. The method needs neither the size of the bead nor the viscosity, but any extra noise in the detector inflates $\langle x^2\rangle$ and makes the trap look too soft.

**Power spectrum.** The random force is white: its spectral density is the same at all frequencies, $2\gamma k_\text{B}T$ (counting positive and negative $f$). Taking the Fourier transform of the equation of motion, with $\dd/\dd t \to -2\pi if$,

$$
\tilde x(f) = \frac{\tilde\xi(f)}{\kappa - 2\pi if\gamma}
\quad\Longrightarrow\quad
S(f) = \frac{2\gamma k_\text{B}T}{\kappa^2 + (2\pi f\gamma)^2} = \frac{k_\text{B}T}{2\pi^2\gamma\,(f_c^2+f^2)}, \qquad f_c = \frac{\kappa}{2\pi\gamma}.
$$

Below the **corner frequency** $f_c$ the bead feels the trap and the spectrum is flat. Above it the bead has no time to feel the trap and diffuses freely, so $S \propto 1/f^2$ whatever the stiffness. Reading $f_c$ from the bend gives $\kappa = 2\pi\gamma f_c$.

*Check.* The area under the spectrum must be the total variance. Since $\int_{-\infty}^\infty \dd f/(f_c^2+f^2) = \pi/f_c$,

$$
\int_{-\infty}^{\infty}S\,\dd f = \frac{k_\text{B}T}{2\pi\gamma f_c} = \frac{k_\text{B}T}{\kappa},
$$

which is equipartition again.

*Check against an experiment.* The $2\unit{\mu m}$ bead above had $2\pi f_c = 6942\unit{s^{-1}}$ and was assigned $118\unit{pN/\mu m}$. The ratio gives $\gamma = 1.70\times10^{-8}\unit{kg/s}$, and $6\pi\eta a$ for water at $25\unit{^\circ C}$ is $1.68\times10^{-8}$.

## Worked example: watching kinesin

A $1\unit{\mu m}$ bead in a trap with $\kappa = 0.05\unit{pN/nm}$ is attached to a kinesin that walks along a microtubule fixed to the glass. If the link is stiff, every $8.2\unit{nm}$ step adds $0.05\times8.2 = 0.41\unit{pN}$ to the load. The motor pulls the bead out until it stalls, near $7.5\unit{pN}$, that is $150\unit{nm}$ from the centre, about 18 steps away.

Can a step be seen? The bead jitters by $9.1\unit{nm}$, more than a step. But the jitter forgets itself in a time $\tau$, so averaging for a time $t \gg \tau$ reduces it. The zero-frequency value of the spectrum, $S(0) = 2\gamma k_\text{B}T/\kappa^2$, spread over the averaging time gives the variance of the mean:

$$
\delta x = \sqrt{\frac{S(0)}{t}} = \frac{\sqrt{2\gamma k_\text{B}T/t}}{\kappa}, \qquad
\delta F = \kappa\,\delta x = \sqrt{\frac{2\gamma k_\text{B}T}{t}} .
$$

With $t = 10\unit{ms}$, about the time between steps, $\delta x = 1.7\unit{nm}$, and steps stand out clearly. The force noise is $\delta F = 0.08\unit{pN}$. Notice that $\delta F$ *does not contain the stiffness*. A stiffer trap does not measure force better; a smaller bead, with less drag, does. In a real assay the motor and its linker also hold the bead, which reduces its motion further.

## Ways of using the trap

- **Position clamp:** the trap stays put and the force changes as the molecule pulls or is pulled.
- **Force clamp:** a feedback loop moves the trap so that $x$, and so the force, remains constant while the molecule steps or lengthens.
- **Stretching:** a molecule is held between a bead and a surface, a pipette or a second trap. This tests the elasticity of [DNA](biomolecules-and-statistical-mechanics.md). In chromatin fibres, the DNA wound round individual nucleosomes comes off abruptly at about $20\unit{pN}$, while the motors that reposition nucleosomes were found to pull with up to about $12\unit{pN}$.
- **Microrheology:** the response of a bead tells how viscous and how elastic its surroundings are, even inside a cell.

## Common mistakes and limits

- **"The laser pushes the bead into place."** Radiation pressure along the beam opposes trapping. The gradient of intensity makes the trap.
- **"More power is always better."** Stiffness is proportional to power, but so is heating, and light damages proteins and cells. A near-infrared laser, often $1064\unit{nm}$, is a common choice.
- **"The trap measures force directly."** Usually it measures a *position*; the force rests on the calibration and on $\kappa$ being constant. Far from the centre the spring is no longer linear.
- **Drag depends on the surroundings.** Close to a glass surface it exceeds $6\pi\eta a$, and inside a cell the viscosity is unknown, so the simple power-spectrum method fails. One then also shakes the stage by a known amount and compares the two responses.
- **Neither limit covers a typical bead.** With a diameter close to the wavelength, rays and dipoles are both approximations, and stiffness must be computed from the full theory of scattering, or measured.

## Where this leads

This page supplies the experiment behind the step size and stall force used in [Molecular motors](molecular-motors.md). *Fluorescence microscopy* is often combined with it, to see a molecule and pull on it at the same time.
