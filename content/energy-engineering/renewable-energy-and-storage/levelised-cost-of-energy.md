---
id: energy-engineering/renewable-energy-and-storage/levelised-cost-of-energy
title: "Levelised cost of energy"
summary: "Comparing power plants by discounted cost per unit of energy, and what this single number leaves out."
prerequisites: [energy-engineering/renewable-energy-and-storage/energy-storage]
tags: [levelised-cost, discount-rate, capacity-factor, energy-economics, power-plants]
aliases: ["costo livellato dell'energia", "LCOE", "costo attualizzato dell'energia elettrica"]
references:
  - title: "Levelized cost of electricity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Levelized_cost_of_electricity"
    license: "CC-BY-SA-4.0"
    note: "Constant price giving zero net present value, real terms, low rates favour capital-heavy plants, limits: time of production, system costs, variable output, pollution, need for a cost of storage."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A solar plant costs almost everything on the first day and then runs with no fuel. A gas plant is cheaper to build for each unit of energy it will make, but must buy fuel as long as it runs. Which one makes cheaper electricity? The bills arrive at different times, so they cannot simply be added.

The **levelised cost of energy** (LCOE) answers one precise question: at which constant price would the plant, selling all its energy, exactly pay back its costs, including the return expected by those who lent the money? It spreads a lifetime of uneven bills into one steady price per unit of energy. It is useful, and it is often asked to say more than it can.

## Discounting

Money today is worth more than the same amount later, because it can be invested meanwhile. If money grows at the rate $r$ per year, an amount $X$ received after $t$ years has the **present value**

$$
\mathrm{PV} = \frac{X}{(1+r)^t} .
$$

The number $r$ is the **discount rate**, here a pure number per year. For a company it reflects the interest on loans and the return demanded by shareholders, so a risky project has a higher $r$. If prices are written without inflation, as on this page, $r$ must be the *real* rate, also without inflation.

## Definition and derivation

Let the plant operate for $n$ years. In year $t$ it has the cost $C_t$ (investment, maintenance, fuel) and delivers the energy $E_t$. The investment $I$ is paid at $t = 0$. Sell every unit at the same real price $p$. The present value of income minus costs is

$$
\mathrm{NPV} = \sum_{t=1}^{n}\frac{p\,E_t}{(1+r)^t} - \sum_{t=0}^{n}\frac{C_t}{(1+r)^t} .
$$

The LCOE is the price that makes this zero. As $p$ is constant it comes out of the sum:

$$
\mathrm{LCOE} = \frac{\displaystyle\sum_{t=0}^{n} C_t\,(1+r)^{-t}}{\displaystyle\sum_{t=1}^{n} E_t\,(1+r)^{-t}} .
$$

The energy in the denominator appears to be discounted. Kilowatt-hours do not lose value by themselves; what is discounted is the *income* that they bring, and the price has been taken out of the sum. The unit is money per energy, usually $\mathrm{EUR/MW\,h}$. Dividing by $10$ gives cents per kilowatt-hour.

### Equal years

Often energy, maintenance and fuel are taken equal in every year. Then we need the sum of a [geometric series](../../calculus/series/infinite-series.md) with ratio $q = 1/(1+r)$:

$$
\sum_{t=1}^{n} q^t = \frac{q\,(1 - q^n)}{1 - q} = \frac{1 - (1+r)^{-n}}{r} ,
$$

because $q/(1-q) = 1/r$. Its inverse is the **capital recovery factor**

$$
\kappa = \frac{r}{1 - (1+r)^{-n}} ,
$$

the fraction of the investment that must be repaid each year, interest included. Divide numerator and denominator of the LCOE by the sum: the investment becomes a yearly payment $\kappa I$.

Refer the costs to one kilowatt of rated power: $I$ in $\mathrm{EUR/kW}$ and the yearly fixed cost $F$ in $\mathrm{EUR/kW}$ per year. The **capacity factor** $c_f$ is the energy produced in a year divided by what the plant would make at rated power all the time. One kilowatt gives $8760\,c_f$ kilowatt-hours a year, that is $8.76\,c_f\unit{MW\,h}$. A plant of efficiency $\eta$ burning fuel at the price $p_f$ per unit of heat spends $p_f/\eta$ for each unit of electricity. In total

$$
\mathrm{LCOE} = \frac{\kappa I + F}{8.76\,c_f} + \frac{p_f}{\eta} .
$$

The first term falls with use, the second does not. This is the whole difference between plants dominated by capital and plants dominated by fuel.

## Worked example: two plants

The data are invented round numbers for practice, not market prices. Both plants last $n = 25$ years and $r = 0.07$, so $\kappa = 0.07/(1 - 1.07^{-25}) = 0.0858$ per year.

| | solar | gas |
|---|---|---|
| investment $I$ (EUR/kW) | $800$ | $900$ |
| fixed cost $F$ (EUR/kW per year) | $15$ | $25$ |
| capacity factor $c_f$ | $0.16$ | $0.55$ |
| fuel $p_f$ (EUR/MWh of heat) | none | $30$ |
| efficiency $\eta$ | | $0.55$ |

1. **Solar.** The yearly cost is $0.0858\cdot800 + 15 = 68.6 + 15 = 83.6$ EUR per kilowatt. The energy is $8.76\cdot0.16 = 1.40\unit{MW\,h}$. Hence $\mathrm{LCOE} = 83.6/1.40 = 59.7$ EUR/MWh.
2. **Gas.** The fixed part is $(77.2 + 25)/4.82 = 21.2$ and the fuel $30/0.55 = 54.5$, in total $75.8$ EUR/MWh.
3. **Same gas plant used little.** With $c_f = 0.10$ the fixed part becomes $116.7$ and the LCOE $171$ EUR/MWh.

At these values the solar plant is cheaper per unit. The figure shows how far this depends on $r$. From $3\%$ to $10\%$ the solar cost rises from $43$ to $74$ EUR/MWh, that of gas from $70$ to $80$. Near $12\%$ they are equal. Expensive money hurts the plants that pay early.

![Top: levelised cost of the two plants of the example against the discount rate. The solar plant, which is nearly all investment, is much more sensitive, and the curves cross near 12%. Bottom: cost of the gas plant against its capacity factor at 7%. The fixed costs are spread over less energy when the plant runs little; the dotted line is the fuel cost alone.](../../../figures/energy-engineering/renewable-energy-and-storage/lcoe-sensitivity.svg)

## Checks

- **No discounting.** For small $r$, $(1+r)^{-n} \approx 1 - nr$ and $\kappa \to 1/n$. The formula becomes total cost over total energy. For the solar plant it gives $(800/25 + 15)/1.40 = 33.5$ EUR/MWh.
- **Very long life.** For $n \to \infty$, $\kappa \to r$: only the interest is paid.
- **Dimensions.** $\kappa I$ and $F$ are money per kilowatt and year, and $8.76\,c_f$ is energy per kilowatt and year. The quotient is money per energy.

## What the number leaves out

**When the energy comes.** The LCOE treats all kilowatt-hours alike, but their price changes by the hour. Suppose a day has three periods of eight hours, with prices of $80$, $40$ and $90$ EUR/MWh, and a solar plant that produces $10\%$, $80\%$ and $10\%$ of its energy in them. The average price is $70$, but the plant earns

$$
0.1\cdot80 + 0.8\cdot40 + 0.1\cdot90 = 49\ \text{EUR/MWh} .
$$

With a cost of $59.7$ it loses money, although its LCOE is below the average price. The ratio $49/70 = 0.70$ is its *value factor*. It tends to fall as more plants of the same type produce at the same hours.

**Whether it comes when needed.** The gas plant with $c_f = 0.10$ looks terribly expensive. Yet it may run only in the hours when little else is available. Its product is partly *readiness*, which is not measured in kilowatt-hours.

**The rest of the system.** New lines, reserves and storage are usually not included. Neither are damages that nobody pays for, such as pollution, unless a price is added to the costs.

**Storage can be levelised too.** Take a battery that costs $250$ EUR per kilowatt-hour of capacity and $5$ EUR a year to maintain, lasts $15$ years ($\kappa = 0.110$ at $7\%$) and delivers $0.95\unit{kW\,h}$ per cycle. The yearly cost is $32.4$ EUR. With $330$ cycles a year each delivered megawatt-hour carries $104$ EUR of fixed cost. If energy is bought at $40$ EUR/MWh with a round-trip efficiency of $0.86$, add $40/0.86 = 46.5$, for a total of $150$ EUR/MWh. With only $50$ cycles a year it would be about $730$. A store that is seldom used must be very cheap, as argued in [energy storage](energy-storage.md).

## Common mistakes

- **Comparing LCOEs with different assumptions.** The rate, the lifetime and the capacity factor must be stated; without them the number means little.
- **Mixing real and nominal values.** A rate that includes inflation goes with prices that include it.
- **Dividing discounted costs by undiscounted energy.** For the solar plant this gives $27.8$ instead of $59.7$ EUR/MWh.
- **Using the rated power as average power.** The capacity factor is often the most important datum for a plant without fuel. How it follows from wind statistics is explained in [wind turbines](wind-turbines.md), and the yearly yield of solar panels in [photovoltaic systems](photovoltaic-systems.md).
- **Reading the LCOE as a market price.** It is a break-even price for one plant under stated assumptions.

The method applies to any product with an early investment and a long life. For [hydrogen](hydrogen-energy.md) the same formula, with kilograms in place of megawatt-hours, shows why an electrolyser that runs only on rare surpluses makes expensive gas even if its electricity is free.
