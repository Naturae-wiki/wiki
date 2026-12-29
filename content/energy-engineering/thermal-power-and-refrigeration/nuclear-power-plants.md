---
id: energy-engineering/thermal-power-and-refrigeration/nuclear-power-plants
title: Nuclear power plants
summary: "From fission heat to electricity: pressurised and boiling water reactors, control, decay heat and safety systems."
prerequisites: [nuclear-physics/nuclear-reactions/nuclear-reactors, energy-engineering/thermal-power-and-refrigeration/rankine-cycle]
tags: [nuclear-power, reactor, decay-heat, safety]
aliases: [centrali nucleari, centrale elettronucleare, calore di decadimento]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Pressurized water reactor"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Pressurized_water_reactor
    license: CC-BY-SA-4.0
    note: "Compared: 15.5 MPa and 345 °C in the pressuriser, steam generators, boric acid, rods falling by gravity, load following, flow control in BWRs. Decay heat is not covered."
---

A nuclear power plant is a steam power plant with an unusual boiler. Fission heats metal-clad rods of fuel, water carries the heat away, and from there the plant is a [Rankine cycle](rankine-cycle.md) with turbine, condenser and pumps. Two differences shape the whole design. The water must keep the fuel cool at every moment, which limits its temperature and so the efficiency. And the fuel goes on giving off heat after the chain reaction has been stopped, so a plant that is switched off still needs cooling. The physics of the chain reaction is on the page on [nuclear reactors](../../nuclear-physics/nuclear-reactions/nuclear-reactors.md); this page is about the plant around it.

## Two ways to make the steam

Most power reactors are cooled and moderated by ordinary water. They come in two main types.

In a **pressurised water reactor** (PWR) the water in the core is kept at such a high pressure, about $15.5\unit{MPa}$, that it does not boil in bulk. It passes through thousands of tubes in *steam generators*, where it boils a second, separate stream of water at lower pressure. A *pressuriser*, a vessel holding water and steam in equilibrium, sets the pressure with electric heaters and a cold spray. The steam that reaches the turbine has not been through the core.

In a **boiling water reactor** (BWR) the water boils in the core itself, at about $7\unit{MPa}$ and $286\unit{^\circ C}$. The steam is separated from the liquid, dried, and sent straight to the turbine. There is no steam generator and the vessel carries less pressure. In exchange, the vessel is larger, and the steam carries short-lived radioactivity, so the turbine must be shielded in operation.

![Top: simplified layouts of the pressurised water reactor (PWR) and the boiling water reactor (BWR), with pumps omitted. Dashed lines are the primary circuit of the PWR, which exchanges heat but no water with the steam circuit. Bottom: decay heat after shutdown for a reactor that has run for a year at 3000 MW of heat, from the Way-Wigner formula, on logarithmic scales.](../../../figures/energy-engineering/thermal-power-and-refrigeration/reactor-layouts-and-decay-heat.svg)

## From heat to electricity

Consider a PWR with a **thermal power** of $\dot Q = 3000\unit{MW}$. Water enters the core at $292\unit{^\circ C}$ and leaves at $325\unit{^\circ C}$, at $15.5\unit{MPa}$. These are typical round values. At that pressure water boils at $344.8\unit{^\circ C}$, so about $20\unit{K}$ of margin remains at the mean outlet temperature.

**Primary flow.** [Steam tables](steam-properties.md) give specific enthalpies of $1294.7$ and $1484.3\unit{kJ/kg}$. In steady flow

$$
\dot m = \frac{\dot Q}{\Delta h} = \frac{3.0\times10^6\unit{kW}}{189.6\unit{kJ/kg}} = 1.58\times10^4\unit{kg/s} .
$$

Nearly sixteen tonnes of water pass through the core each second. The density falls from $742$ to $666\unit{kg/m^3}$ on the way, which matters for control.

**Steam cycle.** The steam generators can supply only steam cooler than the primary water. Take dry saturated steam at $6.5\unit{MPa}$, that is $280.9\unit{^\circ C}$, with $h_3 = 2778.8\unit{kJ/kg}$ and $s_3 = 5.8515\unit{kJ/(kg\,K)}$. Let the condenser be at $5\unit{kPa}$ ($32.9\unit{^\circ C}$), where $h_f = 137.8$, $h_{fg} = 2423.0\unit{kJ/kg}$, $s_f = 0.4763$ and $s_{fg} = 7.9177\unit{kJ/(kg\,K)}$. For a reversible adiabatic expansion the exhaust quality is

$$
x_4 = \frac{5.8515 - 0.4763}{7.9177} = 0.679, \qquad h_4 = 137.8 + 0.6789 \times 2423.0 = 1782.7\unit{kJ/kg} .
$$

The turbine work is $996.1\unit{kJ/kg}$, the pump takes $6.5\unit{kJ/kg}$, and the boiler heat is $2778.8 - 144.3 = 2634.5\unit{kJ/kg}$. So

$$
\eta = \frac{996.1 - 6.5}{2634.5} = 0.376 .
$$

With isentropic efficiencies of $0.87$ for the turbine and $0.80$ for the pump it falls to $0.326$. The Carnot limit between $280.9$ and $32.9\unit{^\circ C}$ is $0.448$.

Two remarks follow. The steam starts saturated, so it becomes very wet as it expands. Nuclear turbines therefore stop part of the way to separate the water and reheat the steam. This, with feedwater heating, brings large water-cooled plants to about $0.33$ or somewhat more. And a lower efficiency means more waste heat. At $\eta = 0.33$ the $3000\unit{MW}$ become about $990\unit{MW}$ of electricity and $2010\unit{MW}$ rejected, or $2.0\unit{J}$ for every joule of electricity. At $\eta = 0.40$ the figure would be $1.5$. River, sea or cooling tower must be sized for this.

## Controlling the power

The reactivity, the relative distance of the chain reaction from exact balance, must be zero in steady operation. Several means act on it, at different speeds.

- **Control rods** absorb neutrons. In a PWR they hang above the core and fall in by gravity when the holding current is cut. In most BWRs they are driven up from below, because the steam equipment is above the core. A fast full insertion is called a *scram* or reactor trip.
- **Boric acid** dissolved in the primary water of a PWR also absorbs neutrons. Its concentration is lowered slowly over months as the fuel is used up.
- **Recirculation flow** in a BWR. Pumping faster sweeps steam bubbles out of the core. There is then more liquid to slow the neutrons, and the power rises.
- **Temperature feedback** acts by itself. Hotter fuel captures more neutrons without fission, and warmer or boiling water moderates less.

Feedback lets the PWR follow the turbine. If the turbine takes more steam, the primary water returns colder and denser, the reactivity rises a little, and the power climbs until it matches the demand. Then the reactivity is zero again, at a slightly lower water temperature.

## Decay heat

Stopping the chain reaction does not stop the [radioactive decay](../../nuclear-physics/decays/radioactive-decay-law.md) of the fission products. The approximate formula of Way and Wigner gives the heat $P$ at a time $t$ after shutdown, following a time $t_0$ at constant power $P_0$, with times in seconds:

$$
\frac{P}{P_0} = 0.062\left[t^{-0.2} - (t + t_0)^{-0.2}\right] .
$$

Integrating from shutdown to $t$ gives the energy released,

$$
E = \frac{0.062}{0.8}\,P_0\left[t^{0.8} - (t + t_0)^{0.8} + t_0^{0.8}\right],
$$

which is zero at $t = 0$, as it must be. After a year at $3000\unit{MW}$:

| Time after shutdown | $P/P_0$ | $P$ (MW) | Energy so far (GJ) |
|---|---|---|---|
| 10 s | 3.7 % | 111 | 1.4 |
| 1 hour | 1.0 % | 30 | 142 |
| 1 day | 0.44 % | 13 | 1560 |
| 30 days | 0.13 % | 3.9 | 16 300 |

**What it means in water.** To warm water from $20\unit{^\circ C}$ and boil it away at atmospheric pressure takes $2592\unit{kJ/kg}$. After one hour the decay heat evaporates $30\,300/2592 = 11.7\unit{kg/s}$. Over the first day the total is about $600$ tonnes, the volume of a cube of water with sides of $8.4\unit{m}$. That is not a large amount to supply, provided that something supplies it.

**What it means without water.** Suppose that $90$ tonnes of uranium dioxide, with specific heat about $300\unit{J/(kg\,K)}$, kept all the heat. One hour after shutdown the temperature would rise by $30.3\times10^6/(9.0\times10^4 \times 300) = 1.1\unit{K/s}$, or $67\unit{K}$ per minute. At that rate the fuel gains $900\unit{K}$ in about $13$ minutes. In overheated fuel the zirconium cladding also reacts with steam. That reaction gives off more heat, and hydrogen.

## Safety systems

Safety rests on three functions: stop the chain reaction, remove the heat, and contain the radioactive material. They are protected by design principles that also apply outside nuclear engineering.

- **Successive barriers.** The ceramic fuel pellet, the sealed metal cladding, the pressure boundary of the coolant, and the containment building each hold back the fission products.
- **Redundancy, separation, diversity.** Several independent pumps and power supplies do the same job, placed apart so that one fire or flood does not reach them all, and of different kinds so that one design fault does not disable them all.
- **Fail-safe action.** Loss of power releases the rods of a PWR.
- **Emergency core cooling** injects water if a pipe breaks. Tanks under gas pressure act with no pump, and pumps with diesel generators take over.
- **Passive cooling** in newer designs uses gravity, evaporation and natural convection, so that heat removal continues for a long time without external power.

Extracting heat after shutdown is the hardest of the three functions, because it must go on for days and needs a path all the way to the environment.

## Common mistakes and limits

- **"A power plant can explode like a nuclear weapon."** The low enrichment and the arrangement of power reactor fuel do not allow it. The real hazards are overheating, steam and hydrogen explosions, and release of radioactivity.
- **"The white cloud from the cooling tower is radioactive smoke."** It is condensed water vapour from the cooling circuit. Many coal plants have the same towers, and plants by the sea often have none.
- **Mixing thermal and electrical megawatts.** They differ by a factor of about three.
- **"Shut down" taken to mean "cold".** The table shows otherwise.
- **Trusting the simple formula too far.** The Way-Wigner fit is a rough estimate, and becomes poor for very long times. Safety analysis uses detailed standards that follow the individual nuclides.

The condenser and steam generators are [heat exchangers](../engineering-heat-transfer/heat-exchangers.md) on a very large scale. The higher temperatures reached by burning gas allow the much better efficiencies of [combined cycles](gas-turbines-and-combined-cycles.md).
