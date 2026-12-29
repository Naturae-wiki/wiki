---
id: geology/tectonics-and-mountain-building/isostasy
title: Isostasy
summary: How the light crust and lithosphere float on the denser, slowly flowing mantle; the Airy and Pratt models of compensation, flexure of an elastic plate, and post-glacial rebound as a measure of mantle viscosity.
prerequisites: [geophysics/solid-earth/gravimetry]
tags: [geology, geophysics, tectonics, gravity, mantle]
aliases: [isostasia, equilibrio isostatico]
references:
  - title: "The Global Perspective (Astronomy 2e, section 8.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59825/index.cnxml
    license: CC-BY-4.0
    note: Checked crustal densities near 3 g/cm3, mantle density from about 3.5 g/cm3 downwards, continental crust 20 to 70 km thick, and that mantle rock deforms and flows slowly.
  - title: "GRACE -- gravity data for understanding the deep Earth's interior"
    author: "Mandea, Dehant, Cazenave"
    url: https://arxiv.org/abs/2012.10964
    license: CC-BY-4.0
    note: Checked that glacial isostatic adjustment is the viscous response of the mantle to the last deglaciation and that it shows up in measured gravity changes.
  - title: "Isostasy"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Isostasy
    license: CC-BY-SA-4.0
    note: "Checked: Airy root and anti-root, Pratt density, plate equation and its wave number 1/alpha, mantle 3300 and crust 2750 kg/m3, ridges, erosion, Himalaya not in full balance."
  - title: "Lithospheric flexure"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lithospheric_flexure
    license: CC-BY-SA-4.0
    note: "Checked: lithosphere modelled as a thin elastic plate, with an equivalent elastic thickness fitted to the observed bending."
  - title: "Post-glacial rebound"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Post-glacial_rebound
    license: CC-BY-SA-4.0
    note: "Checked: ice up to 3 km thick, exponential viscous uplift over thousands of years, viscosity from old shorelines and GPS, bulge around the ice."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Mountains do not simply sit on top of a rigid Earth. Over long times the mantle beneath the crust behaves like an extremely viscous fluid, and the crust, being lighter, floats in it the way an iceberg floats in water. A high mountain range therefore has a deep root of light crust pushing down into the mantle, and an ocean basin, floored by thin, dense crust, rides low. This state of floating balance is *isostasy*. It explains why the Bouguer gravity anomaly over mountains is strongly negative, why continents stand high and ocean floors low, and why land that was pressed down by ice sheets is still rising today, thousands of years after the ice melted.

## The principle of compensation

The precise statement is about pressure. Choose a depth in the mantle, the *compensation depth*, deep enough that everything below it can flow. If the material above it is in equilibrium, the pressure at that depth must be the same everywhere; otherwise the mantle would flow from high pressure to low until it was. Pressure at depth is the weight per unit area of the column above, so isostasy says that every column, from the surface down to the compensation depth, has the same mass per unit area:

$$
\int_{\text{surface}}^{z_c} \rho(z)\, g\, \dd z = \text{constant}.
$$

A column that stands higher must contain less dense material somewhere in it. There are two classic ways of arranging this, and real regions use a mixture of both.

## Airy and Pratt

In the **Airy** model the crust has one density $\rho_c$ everywhere and floats on mantle of density $\rho_m$, but its thickness varies. Compare a reference column of crust of thickness $H$ with its top at sea level, and a mountain column whose surface stands $h$ higher and whose base extends a distance $r$ deeper. Below the deepest root both columns are mantle. Equating the mass per unit area above that level,

$$
\rho_c (h + H + r) = \rho_c H + \rho_m r \quad\Longrightarrow\quad r = \frac{\rho_c}{\rho_m - \rho_c}\, h.
$$

Because the density contrast is small compared with the crustal density, the root is several times deeper than the mountain is high. The same calculation applied to an ocean, with water of density $\rho_w$ and depth $d$ in place of the missing rock, gives an *anti-root*: the mantle rises beneath oceans by $d(\rho_c - \rho_w)/(\rho_m - \rho_c)$.

In the **Pratt** model all columns reach the same depth $D$ below sea level, but higher columns are made of lighter rock. A column standing $h$ above sea level has density $\rho(h)$ with

$$
\rho(h)\,(D + h) = \rho_0 D \quad\Longrightarrow\quad \rho(h) = \rho_0 \frac{D}{D + h},
$$

where $\rho_0$ is the density of a column whose top is at sea level. Pratt-like compensation fits regions where the upper mantle is hot and expanded, such as beneath mid-ocean ridges, which stand high because the rock under them is warm and less dense rather than because the crust is thick.

![Left, to scale: in the Airy model a mountain 3 km high, made of the same crust as its surroundings, needs a root 16.8 km deep below the normal 35 km crust. Right, vertically compressed: in the Pratt model all columns end at the same compensation depth and the higher columns are made of slightly lighter rock. Densities are in kilograms per cubic metre.](../../../figures/geology/tectonics-and-mountain-building/airy-and-pratt-isostasy.svg)

## Worked example: the root of a mountain range

Take crust of density $\rho_c = 2800\unit{kg/m^3}$ on mantle of density $\rho_m = 3300\unit{kg/m^3}$, typical values for continental crust and the uppermost mantle (the root is sensitive to the choice: crust of $2750\unit{kg/m^3}$ would give $5.0\,h$ instead of $5.6\,h$, and the mean of $2830$ used for [continental crust](continental-crust-and-cratons.md) would give $6.0\,h$), and a normal continental crust $H = 35\unit{km}$ thick. A plateau standing $h = 3\unit{km}$ above its surroundings needs, in the Airy model, a root

$$
r = \frac{2800}{3300 - 2800}\times 3\unit{km} = 5.6\times 3\unit{km} = 16.8\unit{km}.
$$

The crust beneath the plateau is then $3 + 35 + 16.8 = 54.8\unit{km}$ thick, within the 20 to 70 km range observed for continental crust. Check the pressures at the base of the root, $54.8 - 3 = 51.8\unit{km}$ below sea level. Under the plateau: $2800 \times 54.8\times10^3 \times 9.81 = 1.505\times10^{9}\unit{Pa}$. Under the reference column: $(2800\times35 + 3300\times16.8)\times10^3\times9.81 = 1.505\times10^{9}\unit{Pa}$. They agree, as they must.

The Pratt version with a compensation depth of $D = 100\unit{km}$ and $\rho_0 = 2800\unit{kg/m^3}$ needs the plateau column to have density $2800\times100/103 = 2718\unit{kg/m^3}$, only 3 per cent less than the reference. Gravity can tell the two models apart in principle, because they put the missing mass at different depths, but the difference in the surface anomaly is subtle.

Now an ocean basin $d = 5\unit{km}$ deep with water of $1030\unit{kg/m^3}$: the Airy anti-root is $5\times(2800 - 1030)/500 = 17.7\unit{km}$, so the crust under the ocean would be $35 - 5 - 17.7 = 12.3\unit{km}$ thick if it had continental density. Oceanic crust is in fact denser and thinner, which is one reason the real ocean floor sits as low as it does.

## Flexure: when the plate is stiff

Isostasy column by column, called *local* compensation, assumes that each column can move up or down independently. Over geological times the cold lithosphere behaves much like an elastic plate, so a narrow load such as a single volcano is held up partly by the bending strength of the plate and spread over a wider area. For a thin plate of flexural rigidity $\mathcal D = E T_e^3/[12(1-\nu^2)]$, where $E$ is Young's modulus, $\nu$ Poisson's ratio and $T_e$ the effective elastic thickness, the deflection $w$ under a line load obeys

$$
\mathcal D\,\frac{\dd^4 w}{\dd x^4} + (\rho_m - \rho_\text{fill})\, g\, w = q(x).
$$

The two terms balance over the *flexural parameter* $\alpha = [4\mathcal D/((\rho_m - \rho_\text{fill}) g)]^{1/4}$. Loads much wider than $\alpha$ are compensated locally, as in the Airy model; loads much narrower are carried almost entirely by the plate's stiffness. With, for illustration, $E = 70\unit{GPa}$, $\nu = 0.25$, $T_e = 25\unit{km}$ and a mantle-to-water contrast of $2270\unit{kg/m^3}$, $\mathcal D = 9.7\times10^{22}\unit{N\,m}$ and $\alpha \approx 65\unit{km}$. A moat around an ocean island and a bulge farther out are the observable signs of flexure.

## Post-glacial rebound and mantle viscosity

When an ice sheet up to about three kilometres thick builds up, it pushes the land down until the displaced mantle balances its weight; with ice of about $920\unit{kg/m^3}$ the final depression is roughly $920/3300 \approx 0.28$ times the ice thickness. When the ice melts, the land rises again, but only as fast as the mantle can flow back. The rate therefore measures the mantle's viscosity $\eta$.

A depression of horizontal wavelength $\lambda$ involves flow to a depth comparable with $\lambda/2\pi$. The restoring pressure is $\rho_m g w$ for a depression of depth $w$, and the viscous stress resisting it is of order $\eta$ times a strain rate of order $(\dd w/\dd t)\,(2\pi/\lambda)$. Balancing them gives an exponential recovery with a time constant proportional to $\eta/(\rho_m g\lambda)$; solving the Stokes equations for a uniform viscous half-space with no shear on its surface gives a stress of exactly $2\eta\,(2\pi/\lambda)\,\dd w/\dd t$, which fixes the factor:

$$
\tau = \frac{4\pi\eta}{\rho_m g \lambda}.
$$

With an assumed $\eta = 10^{21}\unit{Pa\,s}$ and $\lambda = 3000\unit{km}$, the scale of a continental ice sheet, $\tau = 4\pi\times10^{21}/(3300\times9.81\times3\times10^6) = 1.3\times10^{11}\unit{s}$, about $4000$ years. Geophysicists use the argument in reverse: they date raised shorelines, measure the present uplift by GPS and fit $\eta$. Shorter wavelengths recover more slowly in this simple model, because the flow is confined to a thinner layer.

## Checks, limits and common mistakes

As $\rho_m - \rho_c \to 0$ the Airy root grows without limit: crust with the density of the mantle cannot float. As $\rho_m \gg \rho_c$ the root shrinks to $h\rho_c/\rho_m$, like a cork floating high. Each formula is a ratio of densities times a length, so the units are right.

A common mistake is to think that mountains are held up by the strength of the rock beneath them. In isostasy the support is buoyancy, the pressure of the mantle on a deep root, and the balance is reached by flow over thousands of years. Another is to treat every topographic feature as compensated: young or narrow loads are held by the plate's strength, and isostatic balance is only approached over long times and large distances. Active mountain belts such as the Himalaya are also partly supported by horizontal forces and are not in full balance. Finally, erosion of a mountain does not lower it by the full thickness removed: unloading lets the root rise, so wearing away a kilometre of rock over a wide region lowers the surface by only about $1 - \rho_c/\rho_m \approx 0.15$ of it with the densities used here, and rocks once deep in the root are brought to the surface.

## Connections

Isostasy turns the anomalies of [gravimetry](../../geophysics/solid-earth/gravimetry.md) into a statement about the density structure beneath, built on the layers described in [Earth's internal structure](../../geophysics/solid-earth/earths-internal-structure.md). The flowing mantle that makes compensation possible is the same mantle that convects and moves the plates, discussed in [mantle convection and plate driving forces](mantle-convection-and-plate-driving-forces.md). Later pages use isostasy to explain the thickened crust of [continental collision](continental-collision.md) and [orogeny](orogeny.md), the subsidence of [sedimentary basins](sedimentary-basins.md), and the high standing of [mid-ocean ridges](mid-ocean-ridges-and-seafloor-spreading.md).
