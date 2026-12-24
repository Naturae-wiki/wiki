---
id: plasma-physics/fusion-and-space-plasmas/inertial-confinement-fusion
title: Inertial confinement fusion
summary: "Compression of fuel capsules by lasers or other drivers to reach fusion conditions briefly."
prerequisites: [plasma-physics/fusion-and-space-plasmas/fusion-energy-conditions]
tags: [plasma-physics, nuclear-fusion, inertial-confinement, laser-fusion, ignition, implosion]
aliases: [fusione a confinamento inerziale, fusione laser]
references:
  - title: "National Ignition Facility"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/National_Ignition_Facility"
    license: "CC-BY-SA-4.0"
    note: "192 beams at 351 nm, hohlraum, implosion speed 350 km/s, 300 MJ of electricity a shot, yields of 1.3, 3.15, 3.88, 5.2 and 8.6 MJ from 2021 to 2025."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A fusion plasma pushes outwards with enormous pressure. One answer is to hold it with magnetic fields. The other is not to hold it at all. Any body, however hot, needs some time to fly apart, because its own mass has to be set in motion. If the fuel is dense enough, a good part of it can burn in that time. The confinement is supplied by **inertia**, and lasts less than a billionth of a second.

The price is density. A small sphere of deuterium and tritium has to be squeezed to more than a thousand times its liquid density, and part of it heated above fifty million kelvin. The method is an implosion: a powerful pulse, usually of laser light or of X-rays, heats the surface of a capsule a couple of millimetres across. The surface evaporates violently outwards, and the reaction drives the rest inwards, as the exhaust drives a rocket.

## How long does inertia hold?

Take a uniform sphere of fuel of radius $R$, mass density $\rho$ and temperature $T$, at rest and surrounded by vacuum. The interior does not know that there is a vacuum outside until a signal arrives, and the signal, a rarefaction wave, moves inwards from the surface at the speed of sound $c_s$. For ions and electrons at the same temperature, treated as isothermal,

$$
c_s=\sqrt{\frac{2k_BT}{\bar m}},
$$

where $\bar m=2.51\unit{u}=4.18\times10^{-27}\unit{kg}$ is the mean mass of a deuteron and a triton. The factor 2 counts the pressure of the electrons.

At time $t$ the undisturbed part has radius $R-c_st$, and contains the fraction $(1-c_st/R)^3$ of the mass. Assume that fuel burns at full rate until the wave reaches it, and not at all afterwards. The confinement time averaged over the mass is then

$$
\tau=\int_0^{R/c_s}\left(1-\frac{c_st}{R}\right)^3\dd t=\frac{R}{4c_s}.
$$

## The burned fraction and the product $\rho R$

Let $n$ be the initial number density of ions, half deuterons and half tritons, and let $f(t)$ be the fraction that has reacted. Each species has density $\tfrac n2(1-f)$, and each reaction removes one nucleus of each. With $\langle\sigma v\rangle$ the reactivity defined in the [conditions for fusion](fusion-energy-conditions.md),

$$
\frac n2\,\frac{\dd f}{\dd t}=\frac{n^2}{4}(1-f)^2\langle\sigma v\rangle .
$$

Separate the variables and integrate from $f=0$ at constant temperature for the time $\tau$:

$$
\int_0^f\frac{\dd f'}{(1-f')^2}=\frac{f}{1-f}=\frac{n\tau}{2}\langle\sigma v\rangle .
$$

Now insert $n=\rho/\bar m$ and $\tau=R/(4c_s)$:

$$
\frac f{1-f}=\frac{\rho R\,\langle\sigma v\rangle}{8\bar mc_s}
\qquad\Longrightarrow\qquad
f=\frac{\rho R}{\rho R+H_B},\qquad H_B=\frac{8\bar mc_s}{\langle\sigma v\rangle} .
$$

The Lawson product $n\tau$ has turned into the **areal density** $\rho R$, in $\mathrm{kg/m^2}$; the field uses $1\unit{g/cm^2}=10\unit{kg/m^2}$. The parameter $H_B$ depends only on temperature. At $30\unit{keV}$, where $c_s=1.52\times10^6\unit{m/s}$ and $\langle\sigma v\rangle=6.7\times10^{-22}\unit{m^3/s}$, it is $76\unit{kg/m^2}$, or $7.6\unit{g/cm^2}$. It is almost the same at $50\unit{keV}$. To burn about 30% of the fuel requires $\rho R\approx3\unit{g/cm^2}$.

![Left: stages of an implosion, not to scale. Energy heats the outer layer; the layer evaporates outwards and drives the shell of fuel inwards; the shell stops around a small hot spot; burning spreads from the hot spot while the fuel begins to fly apart. Right: burned fraction against density times radius on a logarithmic scale, from the formula in the text, for fuel burning at 30 keV (solid) and 10 keV (dashed). The dot marks 3 g/cm², where 28 per cent burns](../../../figures/plasma-physics/fusion-and-space-plasmas/implosion-and-burn-fraction.svg)

## Why compress

The mass of a sphere with a given areal density is

$$
M=\frac{4\pi}{3}\rho R^3=\frac{4\pi}{3}\,\frac{(\rho R)^3}{\rho^2}.
$$

At fixed $\rho R$, the mass falls as the inverse square of the density. Compare two spheres with $\rho R=3\unit{g/cm^2}$. Complete fusion of D–T releases $3.4\times10^{14}\unit{J/kg}$.

- **Liquid density**, $225\unit{kg/m^3}$: $R=13\unit{cm}$ and $M=2.2\unit{kg}$. Burning 28% would release $2\times10^{14}\unit{J}$, far beyond anything a laboratory could contain, and no laboratory driver could heat it.
- **Compressed to $3\times10^5\unit{kg/m^3}$**, $1300$ times denser: $R=0.1\unit{mm}$ and $M=1.3\unit{mg}$. The energy released is $1.2\times10^8\unit{J}$, which a chamber can withstand.

Compression also costs surprisingly little, provided that the fuel stays cold. The minimum is set by quantum mechanics: electrons cannot share the same states, and even at zero temperature they have an average kinetic energy $\tfrac35E_F$, with $E_F$ the [Fermi energy](../../condensed-matter-physics/electrons-in-solids/free-fermi-gas.md). At $3\times10^5\unit{kg/m^3}$, $n_e=7.2\times10^{31}\unit{m^{-3}}$ and $E_F=0.63\unit{keV}$. For $1.3\unit{mg}$ the total is $18\unit{kJ}$.

## Why a hot spot

Heating is the expensive part. Bringing the same $1.3\unit{mg}$ to $10\unit{keV}$ takes $3k_BT$ per ion–electron pair, or $1.4\unit{MJ}$: eighty times the energy of the cold compression. The yield is then only about eighty times the energy delivered to the fuel. Since only a small fraction of the driver's energy ends up in the fuel (typically a few per cent at most), little gain would be left.

The solution is to heat a small part and let the fusion reactions heat the rest. At the end of the implosion the fuel forms a **hot spot**, of low density and high temperature, surrounded by a dense, cold shell. Pressure is roughly equal in the two. The alpha particles of $3.5\unit{MeV}$ must stop in the hot spot, which at these temperatures requires about

$$
(\rho R)_\text{hs}\gtrsim0.3\unit{g/cm^2},\qquad k_BT\gtrsim5\unit{keV}.
$$

The temperature follows from the power balance: alpha heating exceeds bremsstrahlung only above about $4.3\unit{keV}$, and some margin is needed for conduction and expansion. If the balance is positive, the hot spot heats itself, the alphas and the conducted heat bring the inner face of the shell to burning temperature, and a burn wave runs outwards. This is **ignition** in the inertial sense.

**What pressure is needed?** With $\rho_\text{hs}=10^5\unit{kg/m^3}$ the radius is $30\unit{\mu m}$, and

$$
p=\frac{2\rho_\text{hs}k_BT}{\bar m}=3.8\times10^{16}\unit{Pa},
$$

nearly four hundred billion atmospheres, more than the pressure at the centre of the Sun. The hot spot holds just $11\unit{\mu g}$ of fuel and $6.5\unit{kJ}$ of heat.

## The implosion as a rocket

No static device gives such pressures. They are obtained by accumulating kinetic energy over a long path and releasing it at the centre. If the outer layer leaves with exhaust speed $v_\text{ex}$ relative to the shell, the [rocket equation](../../mechanics/newtonian-dynamics/rocket-equation.md) gives the final speed

$$
v_\text{imp}=v_\text{ex}\ln\frac{m_0}{m_1},
$$

with $m_0$ and $m_1$ the initial and final mass of the shell. To reach $350\unit{km/s}$ after evaporating 80% of the mass, $v_\text{ex}=350/\ln5=217\unit{km/s}$. A shell at that speed carries $\tfrac12v^2=6.1\times10^{10}\unit{J/kg}$. For $0.2\unit{mg}$ of fuel, that is $12\unit{kJ}$. It covers a millimetre in about $3\unit{ns}$.

**Two ways to drive it.** In *direct drive* the laser beams strike the capsule. In *indirect drive* they heat the inner wall of a small metal cavity, the **hohlraum**, whose X-rays bathe the capsule. X-rays give a more uniform push, but much of the energy goes into the cavity walls and out through its openings.

**What goes wrong.**

- *Instability.* The light, hot, evaporated gas pushes on the dense shell, and later the light hot spot slows the shell down. In both cases a light fluid supports a heavy one, the arrangement of the **Rayleigh–Taylor instability**: ripples grow, and can mix cold material into the hot spot.
- *Asymmetry.* The shell converges by a factor of about thirty in radius. A push stronger on one side by a few per cent gives a flattened hot spot.
- *Preheating.* Fuel heated too early resists compression. The pulse is therefore shaped as a sequence of increasing shocks.

## Worked example: the shots at the National Ignition Facility

The National Ignition Facility (NIF), in California, sends 192 beams of ultraviolet light ($351\unit{nm}$) into a hohlraum. The **target gain** $G$ is the fusion energy divided by the laser energy that reaches the target.

| Date | Laser (MJ) | Fusion (MJ) | $G$ |
|---|---|---|---|
| 8 August 2021 | 1.9 | 1.3 | 0.7 |
| 5 December 2022 | 2.05 | 3.15 | 1.5 |
| 30 July 2023 | 2.05 | 3.88 | 1.9 |
| February 2024 | 2.2 | 5.2 | 2.4 |
| 7 April 2025 | 2.08 | 8.6 | 4.1 |

The shot of April 2025 was the highest yield and gain in the laboratory's review of that year.

**How much burned?** Each reaction releases $17.6\unit{MeV}=2.82\times10^{-12}\unit{J}$ and consumes $2\bar m=8.35\times10^{-27}\unit{kg}$. The shot of December 2022 thus had $3.15\times10^6/2.82\times10^{-12}=1.1\times10^{18}$ reactions, which burned $9.3\unit{\mu g}$. The $8.6\unit{MJ}$ shot burned $25\unit{\mu g}$. If the capsule held about $0.2\unit{mg}$ of fuel, these are 5% and 13%.

**And the electricity?** The lasers draw at least about $300\unit{MJ}$ from the grid for each shot. Even $8.6\unit{MJ}$ is less than 3% of that. NIF was built to study burning plasmas, not to produce power.

**What would a power plant need?** Let $\eta_D$ be the efficiency of the driver (light out over electricity in) and $\eta_T$ that of the conversion of heat to electricity. One unit of driver energy costs $1/\eta_D$ and returns $G\eta_T$. The plant breaks even when $G\eta_D\eta_T=1$. With $\eta_D=10\,\%$ and $\eta_T=40\,\%$ this means $G=25$. If at most a quarter of the electricity may go back to the driver, $G=100$. It would also need several shots each second, whereas each NIF target today is prepared and fired individually.

## Checks

- **Dimensions.** $\bar mc_s/\langle\sigma v\rangle$ is $\mathrm{kg\,(m/s)/(m^3/s)=kg/m^2}$.
- **Small and large targets.** For $\rho R\ll H_B$, $f\approx\rho R/H_B$, proportional to the size. For $\rho R\gg H_B$, $f\to1$ and cannot exceed it.
- **Link with Lawson.** For $\rho R=3\unit{g/cm^2}$ at $30\unit{keV}$, compressed as above, $\tau=16\unit{ps}$ and $n\tau=1.2\times10^{21}\unit{s\,m^{-3}}$. This is about eight times the minimum for ignition with steady confinement. The margin is there because the aim is to burn much of the fuel in one go, not merely to stay hot.

## Common mistakes and limits

- **"The lasers hold the fuel together."** They finish before the burn. After that only inertia acts.
- **Comparing gains with different denominators.** Target gain uses laser energy, the $Q$ of a tokamak uses heating power absorbed by the plasma, and neither uses electricity.
- **Thinking that the whole capsule must reach burning temperature by compression.** Only the hot spot does.
- **Using $f$ as a prediction.** The formula assumes a uniform sphere, constant temperature and equal temperatures for ions and electrons. Real burn starts from the hot spot, heats the fuel as it goes, and is affected by mix and asymmetry.

## Connections

The page recasts the [conditions for fusion](fusion-energy-conditions.md) for a plasma that nobody holds: $n\tau_E$ becomes $\rho R$. *Magnetic confinement and tokamaks* takes the opposite route, with a density nearly a trillion times lower and confinement times of seconds.
