---
id: astrophysics/radiative-processes/inverse-compton-scattering
title: Inverse Compton scattering
summary: Upscattering of low-energy photons to high energies by relativistic electrons.
prerequisites: [astrophysics/radiative-processes/astrophysical-synchrotron-emission]
tags: [astrophysics, radiation, inverse-compton, relativistic-electrons, cosmic-microwave-background, gamma-rays]
aliases: [effetto Compton inverso, diffusione Compton inversa, scattering Compton inverso]
references:
  - title: "Sunyaev–Zeldovich effect"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Sunyaev%E2%80%93Zeldovich_effect
    license: CC-BY-SA-4.0
    note: Checked that the effect is inverse Compton scattering of background photons by hot cluster electrons and that its size does not depend on redshift.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Throw a tennis ball gently at an oncoming express train and it comes back at about twice the speed of the train. The ball has taken energy from the train. Light does the same when it meets a fast electron. In the *Compton effect* seen in the laboratory, an X-ray photon hits an electron almost at rest and loses energy to it. In space the roles are often reversed: the photon is feeble, a microwave or a ray of starlight, and the electron moves at nearly the speed of light. The photon then leaves with far more energy than it had, gained at the electron's expense. This is **inverse Compton scattering**. It turns the cold cosmic background into X-rays and starlight into gamma rays, and it is a tax that every relativistic electron pays wherever there is light, that is, everywhere.

## Two changes of frame

Take an electron of mass $m_e$, speed $\beta c$ and Lorentz factor $\gamma = (1-\beta^2)^{-1/2}$, and a photon of energy $\varepsilon$ in the laboratory. Let $\theta$ be the angle between the two directions of motion, so that $\theta = \pi$ is a head-on meeting. The calculation has three steps, because scattering is simple only where the electron is at rest.

1. **Into the electron's frame.** The relativistic Doppler effect gives the photon the energy $\varepsilon' = \gamma\varepsilon(1-\beta\cos\theta)$.
2. **Scattering.** If $\varepsilon'\ll m_ec^2 = 511\unit{keV}$, the recoil of the electron is negligible. The photon changes direction but keeps its energy, $\varepsilon_1' = \varepsilon'$. This is the **Thomson regime**, with total cross-section $\sigma_T = 6.65\times10^{-29}\unit{m^2}$.
3. **Back to the laboratory.** If the photon now travels at an angle $\theta_1'$ to the electron's velocity, measured in the electron's frame, its laboratory energy is $\varepsilon_1 = \gamma\varepsilon_1'(1+\beta\cos\theta_1')$.

Together,

$$
\varepsilon_1 = \gamma^2\varepsilon\,(1-\beta\cos\theta)(1+\beta\cos\theta_1').
$$

Each change of frame contributes a factor $\gamma$. The greatest gain comes from a head-on photon ($\cos\theta = -1$) thrown straight back along the electron's motion ($\cos\theta_1' = 1$): $\varepsilon_1 = \gamma^2(1+\beta)^2\varepsilon\approx4\gamma^2\varepsilon$ for $\gamma\gg1$. In the laboratory almost all scattered photons leave within an angle of about $1/\gamma$ of the electron's direction, by the same beaming as in [synchrotron emission](astrophysical-synchrotron-emission.md).

![Left: a head-on collision in three steps. The photon gains a factor of about two gamma on entering the electron's frame, keeps its energy when it scatters, and gains the same factor again on return. Right: computed distribution of scattered energies when photons of a single energy arrive from all directions. Most photons are found at low energies (solid), but most of the energy is carried by those above the mean (dashed). The dotted line marks the mean energy, a third of the maximum](../../../figures/astrophysics/radiative-processes/inverse-compton-two-boosts.svg)

## Power given to the light

How much energy does the electron lose per second? Suppose that the photons arrive equally from all directions, with energy density $U_\text{ph}$ (in $\mathrm{J/m^3}$), and stay in the Thomson regime.

**Energy density in the electron's frame.** Consider first the photons of a single direction and energy, with number density $n$. Their density and flux form a four-vector parallel to the energy and momentum of one photon, so $n$ is multiplied by the same factor as $\varepsilon$: $n' = n\gamma(1-\beta\cos\theta)$. Hence their energy density is multiplied by $\gamma^2(1-\beta\cos\theta)^2$. Average over directions, using $\langle\cos\theta\rangle = 0$ and $\langle\cos^2\theta\rangle = \tfrac13$:

$$
U_\text{ph}' = \gamma^2\left(1+\tfrac13\beta^2\right)U_\text{ph}.
$$

**Scattered power.** In its own frame the electron scatters the power $\sigma_TcU_\text{ph}'$. Thomson scattering sends as much light forwards as backwards, so the scattered light carries no net momentum in that frame. Its energy then transforms as time does, and the power is the same in the laboratory:

$$
P_\text{out} = \sigma_Tc\,\gamma^2\left(1+\tfrac13\beta^2\right)U_\text{ph}.
$$

**Net power.** The photons that were scattered had energy already. In the laboratory the electron meets photons moving at an angle $\theta$ at the rate $\sigma_Tcn(1-\beta\cos\theta)$, on average $\sigma_Tcn$, so the light loses $\sigma_TcU_\text{ph}$ per unit time. Subtract this and use $\gamma^2-1 = \gamma^2\beta^2$:

$$
P = \sigma_TcU_\text{ph}\left[\gamma^2+\tfrac13\gamma^2\beta^2-1\right] = \tfrac43\,\sigma_Tc\,\gamma^2\beta^2\,U_\text{ph}.
$$

This is the synchrotron formula with $U_\text{ph}$ in place of the magnetic energy density $U_B = B^2/2\mu_0$. An electron in both a magnetic field $B$ and a bath of light therefore loses energy in the ratio

$$
\frac{P_\text{IC}}{P_\text{sync}} = \frac{U_\text{ph}}{U_B},
$$

whatever its energy, as long as the Thomson regime holds and directions are random.

**Mean energy of a photon.** The electron scatters $\sigma_TcU_\text{ph}/\varepsilon$ photons per second. Dividing $P_\text{out}$ by this rate gives the mean, $\langle\varepsilon_1\rangle = \gamma^2\left(1+\tfrac13\beta^2\right)\varepsilon\approx\tfrac43\gamma^2\varepsilon$, one third of the maximum.

**Checks.** Dimensions: $\mathrm{m^2\cdot m\,s^{-1}\cdot J\,m^{-3}} = \mathrm W$. For $\beta\to0$ the net power vanishes, as it must: an electron at rest in isotropic light gains and loses nothing in this approximation.

## Example 1: X-rays from the oldest light

The cosmic microwave background fills all space. Its temperature, $T_0 = 2.725\unit K$, gives an energy density $aT_0^4 = 4.17\times10^{-14}\unit{J/m^3}$ (with $a = 7.566\times10^{-16}\unit{J\,m^{-3}\,K^{-4}}$) and a mean photon energy $2.70\,k_BT_0 = 6.34\times10^{-4}\unit{eV}$.

**Which electrons make X-rays of $1\unit{keV}$?** From $\tfrac43\gamma^2\times6.34\times10^{-4}\unit{eV} = 1000\unit{eV}$ we get $\gamma = 1090$, or $0.56\unit{GeV}$. In a field of $0.5\unit{nT}$ the same electrons emit synchrotron light near $\tfrac32\gamma^2eB/2\pi m_e = 25\unit{MHz}$. So the lobes of a radio galaxy, which shine in radio waves, should also glow in X-rays.

**What is it good for?** The synchrotron emissivity depends on the number of electrons *and* on the field; the X-rays depend only on the number, because the background is known precisely. The ratio of the two brightnesses gives $U_B$, and so $B$. This removes the ambiguity met on the synchrotron page. (If other sources contribute to the X-rays, one obtains only a lower limit for $B$.)

**How long do electrons live?** With $\gamma\gg1$ the time $\gamma m_ec^2/P$ is

$$
t_\text{cool} = \frac{3m_ec}{4\sigma_T\gamma\,U_\text{ph}} = \frac{2.3\times10^{12}\ \text{years}}{\gamma}
$$

on the microwave background alone: $2$ billion years for $\gamma = 1090$, but only $2$ million for $\gamma = 10^6$. No electron can escape this loss. The background equals a magnetic field of $\sqrt{2\mu_0U_\text{ph}} = 0.32\unit{nT}$. At redshift $z$ the temperature was higher by $1+z$ and the energy density by $(1+z)^4$, so the equivalent field was $0.32\,(1+z)^2\unit{nT}$, already $2.9\unit{nT}$ at $z = 2$. Large radio sources in the early universe should therefore lose most of their energy to X-rays rather than to radio waves.

## Many electrons: the same slope again

Let the electrons follow $N(\gamma)\,\dd\gamma = K\gamma^{-p}\,\dd\gamma$ per unit volume. Suppose each turns photons of energy $\varepsilon$ into photons of about $\tfrac43\gamma^2\varepsilon$. As for synchrotron light, the emitted frequency goes as $\gamma^2$ and the power as $\gamma^2$. So

$$
\varepsilon_\nu\propto P\,N(\gamma)\,\frac{\dd\gamma}{\dd\nu}\propto\gamma^2\cdot\gamma^{-p}\cdot\gamma^{-1}\propto\nu^{-(p-1)/2},
$$

exactly the synchrotron slope. One population of electrons thus produces two power laws with the same index in very different bands.

In a compact source the light to be scattered may be the electrons' own synchrotron radiation. This is **synchrotron self-Compton** emission. The spectrum then has two broad humps, the second higher in frequency by a factor of about $\gamma^2$. The jets of some *active galactic nuclei* show this pattern from radio waves to gamma rays.

## Example 2: hot gas in a galaxy cluster

Electrons need not be relativistic. In a gas at temperature $T_e$ with $k_BT_e\ll m_ec^2$, we have $\gamma\approx1$ and $\langle\beta^2\rangle = 3k_BT_e/m_ec^2$. Dividing $P$ by the photon energy scattered per second, $\sigma_TcU_\text{ph}$, gives the mean fractional gain per scattering:

$$
\frac{\langle\Delta\varepsilon\rangle}{\varepsilon} = \frac43\langle\beta^2\rangle = \frac{4k_BT_e}{m_ec^2}.
$$

(Recoil, neglected here, subtracts $\varepsilon/m_ec^2$; it is unimportant for photons much colder than the electrons.)

A photon of the microwave background that crosses a cluster of galaxies scatters with a small probability $\tau = \sigma_Tn_eL$, where $n_e$ is the electron density and $L$ the path. The effect is measured by $y = \tau\,k_BT_e/m_ec^2$. Photons are moved from low to higher frequencies, so the background looks *fainter* at low frequency in the direction of the cluster, by $\Delta T/T_0 = -2y$, and brighter above about $217\unit{GHz}$ (both quoted from the full theory). This is the thermal **Sunyaev–Zeldovich effect**.

For a uniform cluster with $k_BT_e = 8\unit{keV}$, $n_e = 3\times10^3\unit{m^{-3}}$ and $L = 1\unit{Mpc}$: $\tau = 6.2\times10^{-3}$, $y = 9.6\times10^{-5}$ and $\Delta T = -0.53\unit{mK}$. The ratio $\Delta T/T_0$ does not depend on the distance of the cluster, which makes the effect a good way to find distant clusters.

## The limit: when recoil matters

The gain $\gamma^2$ cannot continue for ever, since a photon cannot receive more energy than the electron has. When $\gamma\varepsilon$ approaches $m_ec^2$, recoil takes part of the energy in step 2. For the head-on case Compton's formula gives $\varepsilon_1' = \varepsilon'/(1+2\varepsilon'/m_ec^2)$ with $\varepsilon'\approx2\gamma\varepsilon$, so

$$
\varepsilon_{1,\text{max}} = \frac{4\gamma^2\varepsilon}{1+4\gamma\varepsilon/m_ec^2}.
$$

For $4\gamma\varepsilon\ll m_ec^2$ we recover $4\gamma^2\varepsilon$; in the opposite limit $\varepsilon_{1,\text{max}}\to\gamma m_ec^2$. The electron gives away nearly everything in one blow. In this **Klein–Nishina regime** the cross-section also falls well below $\sigma_T$, so the energy loss is much smaller than the formula for $P$ predicts.

Take starlight of $1\unit{eV}$. For $\gamma = 10^5$ ($51\unit{GeV}$), $4\gamma\varepsilon/m_ec^2 = 0.78$: the correction already matters. For $\gamma = 10^7$ it is $78$, and the photon can take $5.0\unit{TeV}$ of the electron's $5.1\unit{TeV}$. For the microwave background with $\gamma = 10^6$ it is only $0.005$, so there Thomson's approximation is still excellent.

## Common mistakes

- **"The photon gains because the electron is hot."** Heat is not required; what counts is the electron's energy compared with the photon's.
- **Taking $4\gamma^2\varepsilon$ as typical.** It is the maximum. The mean is $\tfrac43\gamma^2\varepsilon$, and the most numerous photons have less.
- **Using $P\propto\gamma^2$ at any energy.** Check $4\gamma\varepsilon/m_ec^2$ first.
- **Assuming isotropic light.** Beside a bright star or in a jet the light comes from one side, and the factor $\tfrac43$ is replaced by one that depends on the angle. An electron running directly away from the source gives the light very little.
- **Forgetting the protons.** They scatter light too, but $\sigma_T\propto m^{-2}$ makes them negligible at equal $\gamma$.

## Connections

This process is the twin of [synchrotron emission](astrophysical-synchrotron-emission.md), and its photons enter the equation of [radiative transfer](radiative-transfer.md) as a scattering term that changes frequency. Hot gas above an *accretion* disk produces X-rays by repeated inverse Compton scatterings. *Active galactic nuclei* of the blazar type show the two-humped spectrum, and the losses computed here limit how far *cosmic-ray* electrons can travel.
