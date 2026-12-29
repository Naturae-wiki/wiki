---
id: solar-physics/solar-magnetism/prominences-and-filaments
title: Prominences and filaments
summary: "Cool dense plasma suspended in the corona by magnetic fields, seen as prominences at the limb and filaments on the disc."
prerequisites: [solar-physics/solar-atmosphere/solar-corona, solar-physics/solar-magnetism/active-regions-and-faculae]
tags: [solar-physics, corona, magnetohydrodynamics, prominences]
aliases: [protuberanze solari, filamenti solari]
references:
  - title: "Solar prominences: theory and models"
    author: Sarah E. Gibson
    url: https://doi.org/10.1007/s41116-018-0016-2
    license: CC-BY-4.0
    note: Checked field strengths, plasma beta, pressure, flows, cavities, inversion lines, chirality, normal and inverse fields and the Kippenhahn-Schlüter and Kuperus-Raadu models.
  - title: "Modeling multiphase plasma in the corona: prominences and rain"
    author: Rony Keppens, Yuhao Zhou and Chun Xia
    url: https://arxiv.org/abs/2510.25336
    license: CC-BY-4.0
    note: Checked temperature, density, lifetime, classes of filaments, thermal instability, evaporation and condensation, injection and levitation.
  - title: "Astronomy 2e, The Sun: A Garden-Variety Star, Solar Activity above the Photosphere"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59879/index.cnxml
    license: CC-BY-4.0
    note: Checked the appearance at eclipses and the heights and speeds of eruptive prominences.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At a total eclipse, small pink flames stand out against the pearly white corona. They are clouds of gas at about ten thousand kelvin, hanging in surroundings a hundred times hotter and a hundred times thinner. Such a cloud is a **prominence**. When solar rotation carries it in front of the disc, the same cloud shows up in the light of hydrogen as a long dark thread, called a **filament**. Two names, one object: only the background differs.

The cloud raises two questions. It is far denser than its surroundings, so why does it not fall? And it is far colder, so why does it not heat up and vanish into the corona? The answer to both is the magnetic field, which carries the weight and keeps the heat out.

## Bright at the limb, dark on the disc

A prominence shines in the red hydrogen line H$\alpha$ mainly by scattering light that reaches it from the Sun below. A cloud not far above the surface sees the bright Sun in roughly half of its sky and darkness in the other half. The mean intensity it receives, and so its source function $S$, is therefore about half the intensity $I_0$ of the disc at the same wavelength: $S\approx I_0/2$.

For a uniform cloud of optical depth $\tau$ the equation of [radiative transfer](../../astrophysics/radiative-processes/radiative-transfer.md) gives

$$
I = I_\text{bg}\,e^{-\tau}+S\left(1-e^{-\tau}\right),
$$

where $I_\text{bg}$ is the intensity behind the cloud. On the disc $I_\text{bg}=I_0$, and $I$ lies between $I_0$ and $I_0/2$: the cloud is darker than its background. Beyond the limb $I_\text{bg}\approx0$, and $I$ rises from zero towards $I_0/2$: the cloud is brighter than its background. With $\tau=1$ the values are $0.68\,I_0$ and $0.32\,I_0$. As $\tau\to0$ the cloud disappears in both views, as it should.

So a filament is not black. It is a glowing cloud in front of something brighter.

![Left: the same kind of cloud seen above the limb, with dark sky behind it, and in front of the disc. Right: brightness of the cloud divided by that of the disc, for a source function of one half. The dashed curve for the filament falls below its background value of 1, the solid curve for the prominence rises above its background value of 0, and both tend to one half.](../../../figures/solar-physics/solar-magnetism/prominence-or-filament.svg)

## Where they form

Filaments lie above **polarity inversion lines**, the lines on the surface that separate regions of opposite vertical magnetic field. They are sorted by their neighbourhood. *Active-region* filaments run through the strong fields described in [active regions](active-regions-and-faculae.md). *Quiescent* filaments lie in weak fields, usually at higher latitudes, and may last for months. *Intermediate* ones fall between the two. Some quiescent filaments form a *polar crown* that can encircle the pole.

The body of the filament, its *spine*, is a thin vertical sheet, from which side branches called *barbs* reach down. The magnetic field in the sheet is mostly horizontal and runs at a small angle to the inversion line, so the field is strongly sheared. The chromospheric fibrils on the two sides are combed along the line as well. This pattern, the *filament channel*, can exist without a filament, but no filament is found without a channel.

Typical measured fields are $0.5$ to $1\unit{mT}$ (5 to 10 gauss), with patches several times stronger, and values of tens of millitesla have been reported in active-region filaments. At the limb, large quiescent prominences often sit at the bottom of a dark ellipse, the *coronal cavity*, where the coronal density is lower than in the surrounding streamer.

## Why the plasma does not fall

Pressure alone cannot hold a prominence up. An isothermal gas in hydrostatic equilibrium thins out by a factor $e$ over the scale height $H=k_\text BT/(\bar m g)$, where $\bar m$ is the mean mass per particle and $g=274\unit{m/s^2}$. At $T=10^4\unit K$, with $\bar m$ equal to the proton mass, $H=0.30\unit{Mm}$, whereas prominences rise tens of megametres above the surface. Something else must bear the weight, and in a plasma where the magnetic pressure is typically about fifty times the gas pressure the candidate is obvious.

Rudolf Kippenhahn and Arnulf Schlüter showed in 1957 how it works. Let $x$ run across the sheet and $z$ upwards. Assume a uniform temperature, a uniform horizontal field $B_x$, and a vertical field $B_z(x)$ and pressure $p(x)$ that depend only on $x$. The current is $J_y=-\mu_0^{-1}\,\dd B_z/\dd x$. The two components of $-\nabla p+\rho\vec g+\vec J\times\vec B=0$ are then

$$
\frac{\dd}{\dd x}\left(p+\frac{B_z^2}{2\mu_0}\right)=0,
\qquad
\rho g=\frac{B_x}{\mu_0}\frac{\dd B_z}{\dd x}.
$$

The second equation says that the weight is carried by magnetic tension: the field lines are bent into a dip, like a rope with a load in the middle. Far from the sheet $p\to0$ and $B_z\to\pm B_\infty$, so the first gives $p=(B_\infty^2-B_z^2)/2\mu_0$. The gas law is $p=\rho gH$. Eliminating $p$ and $\rho$,

$$
\frac{\dd B_z}{\dd x}=\frac{B_\infty^2-B_z^2}{2HB_x}
\quad\Rightarrow\quad
B_z=B_\infty\tanh\frac xw,\qquad p=\frac{B_\infty^2}{2\mu_0}\,\frac1{\cosh^2(x/w)},\qquad w=\frac{2HB_x}{B_\infty}.
$$

Integrating the second force equation across the sheet gives the mass $m$ per unit area of the sheet that the field can hold:

$$
mg=\frac{2B_xB_\infty}{\mu_0}.
$$

If there is no mass, $B_\infty=0$ and the lines are straight. The weight makes its own dip.

![Left: field lines of the Kippenhahn-Schlüter sheet for the worked example, sagging where the dense plasma (shaded) rests on them; tension balances the weight. Right: the pressure (solid) peaks where the vertical field (dashed) changes sign.](../../../figures/solar-physics/solar-magnetism/prominence-dipped-field.svg)

## A worked example

Take $T=10^4\unit K$, a central pressure $p_0=0.01\unit{Pa}$ and $B_x=1\unit{mT}$, the typical observed values.

- **Density.** $\rho_0=p_0/(gH)=1.2\times10^{-10}\unit{kg/m^3}$, or $7\times10^{16}$ protons per cubic metre.
- **Sagging field.** $B_\infty=\sqrt{2\mu_0p_0}=0.16\unit{mT}$. The lines leave the sheet at an angle of only $\arctan(0.16)=9^\circ$: a gentle dip is enough.
- **Thickness.** $w=2(0.30\unit{Mm})(1/0.159)=3.8\unit{Mm}$, so the pressure falls to half within $3.3\unit{Mm}$ of the centre.
- **Mass.** $m=2B_xB_\infty/(\mu_0g)=9.2\times10^{-4}\unit{kg/m^2}$. A sheet $100\unit{Mm}$ long and $30\unit{Mm}$ high (chosen for illustration) would hold $2.8\times10^{12}\unit{kg}$.

**Check.** The same mass follows from the density: $\int\rho\,\dd x=2w\rho_0=9.2\times10^{-4}\unit{kg/m^2}$. The ratio of gas to magnetic pressure is $\beta=p_0/(B_x^2/2\mu_0)=0.025$, close to the early estimate of about $0.02$ from measured values. In massive prominences with fields of only a few tenths of a millitesla it may approach unity. Real prominences are bundles of fine threads, not smooth slabs, so the total mass is an upper estimate for these dimensions.

## Arcades and flux ropes

The solution describes the sheet, not the field around it. Two larger structures can provide the dips. In a *sheared arcade*, loops crossing the inversion line are stretched along it until the overlying field presses their middle down. In a *flux rope*, field lines wind around an axis, and the plasma rests at the bottom of the helix. Kuperus and Raadu analysed a detached current of this second kind in 1974.

A simple arcade would point from the positive to the negative side. Most prominences are found to have the opposite, *inverse*, direction. This is what the lower half of a flux rope shows, but three-dimensional sheared arcades can produce it too, so the measurement alone does not decide between them.

## Where the cool gas comes from

Consider coronal gas at constant pressure. If a parcel cools slightly, its density rises as $n\propto1/T$, and its radiative losses per unit volume, $n^2\Lambda(T)\propto\Lambda(T)/T^2$, usually increase. Here $\Lambda$ is the radiative loss function. Cooling breeds faster cooling: this is **thermal instability**. Conduction along the field opposes it, so long field lines are favoured. Across the field conduction is strongly suppressed, which is why a cold cloud can survive beside hot gas.

The nearby corona can hardly supply the mass unaided, since each cubic metre of prominence needs about a hundred cubic metres of corona. In the *evaporation-condensation* model, heating near the feet of a long loop drives chromospheric gas upwards. The loop becomes too dense for the heating at its top to balance the radiation, and condensation starts there. Cool gas may also be injected directly or lifted by a rising flux rope, and the mechanisms may act together.

## Motion, misconceptions and eruption

A quiescent prominence is not at rest. Its threads carry flows of a few to a few tens of kilometres per second, often in opposite directions side by side, and plumes and falling fingers point to a magnetic Rayleigh-Taylor instability. "Quiescent" refers to the long life of the whole. Nor are prominences tongues of fire thrown up from the surface: most of the time the gas hangs, drains and is replaced. A third misconception is that they are hot because they are bright. They are among the coolest things in the corona.

Many end by erupting. The supporting field loses its equilibrium, rises and takes the cloud with it. Some eruptive prominences have reached more than a million kilometres above the photosphere. The next pages follow that story: [solar flares](../solar-activity-and-heliosphere/solar-flares.md) explain how the energy of the sheared field is released by reconnection, and *coronal mass ejections* often carry the erupted filament as their bright core. The hot surroundings assumed here are the subject of the [solar corona](../solar-atmosphere/solar-corona.md).
