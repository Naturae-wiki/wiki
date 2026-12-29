---
id: oceanography/observing-and-climate/ocean-circulation-models
title: "Ocean circulation models"
summary: "Numerical models of the ocean: grids, vertical coordinates, eddy parameterisation and coupling to the atmosphere."
prerequisites: [oceanography/circulation/thermohaline-circulation, geophysics/climate-and-energy/climate-models]
tags: [ocean-models, numerical-methods, eddy-parameterisation, vertical-coordinates, spin-up]
aliases: [modelli di circolazione oceanica, modelli numerici dell'oceano]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Ocean general circulation model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_general_circulation_model"
    license: "CC-BY-SA-4.0"
    note: "Rigid lid of early models, B and C grids, z, sigma and isopycnal coordinates with their defects, subgrid closures, spin-up of thousands of years, eddies and resolution relative to the atmosphere."
---

An ocean model is a machine for asking "what if". What if the westerlies became stronger, or a strait closed, or the surface near Greenland received more fresh water? The real ocean allows no such trials, and it has been observed too sparsely to answer from data alone. The model solves the laws of motion, of heat and of salt on a grid that covers the basins.

The equations are the ones used for the atmosphere. The ocean, however, is harder in one respect: its weather is small. A storm in the air is a thousand kilometres wide, while an ocean eddy is ten times smaller. Most of the choices in an ocean model come from this fact, and from the slowness of the deep sea.

## The equations that are solved

Let $u$, $v$, $w$ be the velocity components towards east, north and up, $p$ the pressure, $f$ the Coriolis parameter, $\Theta$ the temperature (potential or conservative) and $S$ the salinity. Three approximations turn the full equations of fluid motion into the **primitive equations**:

- *Boussinesq*: density differences of a few per cent matter only where they multiply $g$; elsewhere $\rho$ is replaced by a constant $\rho_0$. Mass conservation becomes conservation of volume.
- *Hydrostatic*: the flow is much wider than it is deep, so vertical accelerations are negligible.
- *Averaging*: everything smaller than a cell is represented by its mean effect, written here as $F$ and $D$.

They read

$$
\frac{\dd u}{\dd t}-fv = -\frac1{\rho_0}\frac{\partial p}{\partial x}+F_x,\qquad
\frac{\dd v}{\dd t}+fu = -\frac1{\rho_0}\frac{\partial p}{\partial y}+F_y,
$$

$$
\frac{\partial p}{\partial z} = -\rho g,\qquad
\frac{\partial u}{\partial x}+\frac{\partial v}{\partial y}+\frac{\partial w}{\partial z}=0,
$$

$$
\frac{\dd\Theta}{\dd t} = D_\Theta,\qquad \frac{\dd S}{\dd t}=D_S,\qquad \rho=\rho(S,\Theta,p),
$$

where $\dd/\dd t$ follows the water. The unknowns stepped forward in time are $u$, $v$, $\Theta$, $S$ and the height of the surface. The vertical velocity follows from the volume equation and the pressure from the weight of the water above. Because $\dd w/\dd t$ has been dropped, a hydrostatic model cannot simulate the narrow sinking plumes of [deep convection](../circulation/deep-water-formation.md). It must imitate them, for instance by mixing the column wherever it becomes unstable.

At the surface the model receives wind stress, heat and fresh water. At the bottom it feels friction and the shape of the sea floor.

## Time steps: fast waves and slow currents

In an explicit scheme no signal may cross more than one cell per step, as shown in [climate models](../../geophysics/climate-and-energy/climate-models.md). The fastest signal in the ocean is the long surface wave, of speed $\sqrt{gH}$. For a depth $H=4000\unit{m}$ this is $198\unit{m/s}$, and cells of $10\unit{km}$ would allow steps of only $10^4/198 = 50\unit{s}$. The next fastest signals, [internal waves](../waves-and-tides/internal-waves-in-the-ocean.md), move at about $3\unit{m/s}$ and would allow almost an hour.

Early models removed the fast wave by putting a *rigid lid* on the ocean, which also removed the tides. A common remedy today is to split the problem. The depth-averaged flow, a two-dimensional problem, is advanced with many short steps, and the three-dimensional fields with one long step.

**Cost.** The ocean covers $3.6\times10^{14}\unit{m^2}$. With cells of $10\unit{km}$ and $75$ levels it contains $2.7\times10^8$ cells, including those that would fall below the sea floor. Halving the horizontal spacing multiplies the number of columns by four and the number of steps by two, eight times the work.

## Resolution and the size of eddies

[Mesoscale eddies](../circulation/mesoscale-eddies.md) arise from the instability of sloping density layers. Their natural scale is the **internal Rossby radius** $L_\text{R}=c_1/|f|$, the distance travelled by the internal wave of speed $c_1$ in the time $1/|f|$. For two layers of thickness $h_1$ and $h_2$,

$$
c_1 = \sqrt{g'\,\frac{h_1h_2}{h_1+h_2}},\qquad g' = g\,\frac{\Delta\rho}{\rho_0}.
$$

**Worked example.** With $\Delta\rho=2\unit{kg/m^3}$, $h_1=500\unit{m}$ and $h_2=3500\unit{m}$, $g'=0.019\unit{m/s^2}$ and $c_1=2.9\unit{m/s}$. The radius is $114\unit{km}$ at latitude $10^\circ$, $40\unit{km}$ at $30^\circ$ and $23\unit{km}$ at $60^\circ$. Real values near the poles are smaller still, because cold water is weakly stratified. At the equator itself $f=0$ and the formula fails; another length replaces it there.

At least two cells per radius are needed before eddies can appear, and more to represent them well. The limiting latitude follows from $2\Delta = c_1/(2\Omega\sin\lambda)$, with $\Delta$ the cell size. A grid of $1^\circ$, whose cells measure $111\unit{km}$ from north to south, meets the condition only within $5^\circ$ of the equator. A grid of $1/4^\circ$, with $28\unit{km}$, meets it up to $21^\circ$. For $1/12^\circ$, with $9.3\unit{km}$, there is no crossing: the radius at the pole is $20\unit{km}$, just above the $18.5\unit{km}$ required. With the weaker stratification of the real polar seas even this grid falls short there. **Check:** at $45^\circ$ the radius is $28\unit{km}$, so cells of at most $14\unit{km}$ are needed, which lies between the last two grids. Models at $1/4^\circ$ are therefore called *eddy-permitting*, and the finer ones *eddy-rich*.

![Internal Rossby radius of the two-layer example against latitude (solid), compared with twice the north-south cell size of three grids (dashed). Eddies can appear only where the solid line lies above the dashed one](../../../figures/oceanography/observing-and-climate/rossby-radius-and-grids.svg)

## What unresolved eddies do

If the grid is coarse, the effect of eddies must be put in by hand. This is a **parameterisation**. Eddies take energy from sloping layers and flatten them. Consider one layer of thickness $h$ and split each quantity into a mean and an eddy part, $h=\bar h+h'$, $u=\bar u+u'$. Conservation of volume in one dimension, averaged over many eddies, is

$$
\frac{\partial\bar h}{\partial t}+\frac{\partial}{\partial x}\left(\bar h\,\bar u+\overline{h'u'}\right)=0 .
$$

The last term is unknown to the model. The simplest closure assumes that eddies carry thickness from thick to thin regions, $\overline{h'u'}=-\kappa\,\partial\bar h/\partial x$, with a coefficient $\kappa$ in $\mathrm{m^2/s}$. If the mean flow is zero,

$$
\frac{\partial\bar h}{\partial t} = \kappa\,\frac{\partial^2\bar h}{\partial x^2}.
$$

A wave of thickness with wavelength $2l$ decays as $e^{-t/\tau}$, with $\tau=l^2/(\pi^2\kappa)$. For $l=100\unit{km}$ and an illustrative $\kappa=1000\unit{m^2/s}$, $\tau=12$ days: a front that nothing renews collapses quickly. This idea, extended to continuous stratification, is known as the Gent-McWilliams scheme. It has one essential virtue: it moves water without mixing its properties across density surfaces. Tracers are mixed separately, *along* those surfaces.

The value of $\kappa$ is not known from first principles. It affects the [Antarctic Circumpolar Current](../circulation/antarctic-circumpolar-current.md) and the depth of the thermocline, so it is a real source of uncertainty. Vertical [mixing](../circulation/ocean-mixing.md) by waves and turbulence needs a second set of parameterisations.

## Three vertical coordinates

- **Depth ($z$).** Levels are fixed, and thinner near the surface. Simple and accurate in the pressure force, but the sea floor becomes a staircase, and dense water flowing down a slope is mixed too much at each step.
- **Terrain-following ($\sigma$).** Levels are compressed to fit the local depth. The bottom layer is well represented, which suits coastal models. The weakness is the pressure force.
- **Density (isopycnal).** Levels follow surfaces of potential density. False mixing across them is avoided, but resolution is lost where the water is well mixed.

**The pressure-force error.** Along a sloping level the pressure changes mostly because the depth changes. At fixed depth,

$$
\left(\frac{\partial p}{\partial x}\right)_z = \left(\frac{\partial p}{\partial x}\right)_\sigma+\rho g\left(\frac{\partial z}{\partial x}\right)_\sigma .
$$

For a slope of $0.01$ each term on the right is about $100\unit{Pa/m}$. The difference that drives a current of $0.1\unit{m/s}$ at $45^\circ$ is $\rho fv = 0.011\unit{Pa/m}$, ten thousand times less. Subtracting a reference density first reduces the problem, without removing it.

On the horizontal grid, velocities and temperatures are usually kept at different points, since a pressure *difference* belongs between two cells, not at their centres. In the C grid each velocity component sits on the face it crosses; in the B grid both components share the corners of the cell.

## Spin-up and coupling

The deep ocean, filled by the [thermohaline circulation](../circulation/thermohaline-circulation.md), adjusts slowly. If heat must diffuse through $H=4000\unit{m}$ with a turbulent diffusivity $K=10^{-4}\unit{m^2/s}$, an illustrative round value, the time is $H^2/K = 1.6\times10^{11}\unit{s}$, about $5000$ years. This agrees in order of magnitude with experience: global models may need thousands of simulated years to become steady. Shorter runs drift, and the drift must be estimated from a control run and separated from the signal.

A model driven by prescribed winds and air temperatures cannot answer questions in which the air responds. In a **coupled** model the atmosphere passes wind stress, heat and fresh water to the ocean, and receives the surface temperature and the extent of [sea ice](../coasts-and-sea-ice/sea-ice-dynamics-and-extent.md). Small errors on either side can then amplify each other. [El Niño](../circulation/el-nino-and-la-nina.md) arises from the coupled system. An ocean model alone can reproduce past events if the observed winds are imposed, but it cannot generate them by itself.

## Testing and common mistakes

Models are compared with [altimetry](satellite-altimetry.md) for eddies and currents, with [Argo profiles](argo-and-autonomous-platforms.md) for temperature and salinity, and with moored arrays for transports. When observations are also used to correct the model as it runs, the result is an analysis, not an independent prediction.

- **"A finer grid makes a model right."** It removes one error. Errors in mixing, in the surface fluxes and in the bathymetry remain.
- **Reading a single run as a forecast.** Eddies are chaotic. Two runs with slightly different initial states have different eddies and similar statistics.
