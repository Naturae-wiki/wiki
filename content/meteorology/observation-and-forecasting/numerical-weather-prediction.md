---
id: meteorology/observation-and-forecasting/numerical-weather-prediction
title: "Numerical weather prediction"
summary: "Grids and spectral methods, time stepping, parameterisation of unresolved processes, and the operational forecast cycle."
prerequisites: [meteorology/observation-and-forecasting/primitive-equations, numerical-analysis/differential-equations/finite-difference-methods]
tags: [meteorology, weather-forecasting, numerical-model, cfl-condition, parameterisation]
aliases: ["previsione numerica del tempo", "modelli meteorologici"]
references:
  - title: "Numerical weather prediction"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Numerical_weather_prediction
    license: CC-BY-SA-4.0
    note: "Checked: grid and spectral methods, time-step sizes, grid-box and cumulus sizes, parameterised processes, regional boundaries, model output statistics."
  - title: "History of numerical weather prediction"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/History_of_numerical_weather_prediction
    license: CC-BY-SA-4.0
    note: "Checked: Bjerknes 1904, Richardson 1922 and his 145 hPa, ENIAC 1950, the British grid of 1952, Stockholm 1954, Hinkelmann 1959, machine-learning models."
  - title: "Courant–Friedrichs–Lewy condition"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Courant%E2%80%93Friedrichs%E2%80%93Lewy_condition
    license: CC-BY-SA-4.0
    note: "Checked: domain of dependence, the Courant number and its limit of 1 for typical explicit schemes, the 1928 paper."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The air obeys known laws: Newton's second law, conservation of mass and energy, the gas law. If we knew the state of the whole atmosphere now, we could compute how fast each quantity is changing, move everything forward by a few minutes, and repeat. **Numerical weather prediction** (NWP) does exactly this, thousands of times in a row, until it reaches next week. The difficulties lie in the details. A computer can store only a finite number of values, it must not take steps that are too long, and much of the weather, such as single clouds, falls between the stored values.

## From equations to numbers

The laws are the [primitive equations](primitive-equations.md). They give the time derivatives of wind, temperature, humidity and surface pressure in terms of the present fields and their space derivatives. They are nonlinear and, apart from a few idealised cases, have no solution in formulas. There are two main ways of making them finite.

**Grid methods** store the fields at points a distance $h$ apart and replace derivatives by differences, as in [finite difference methods](../../numerical-analysis/differential-equations/finite-difference-methods.md). Nearly all regional models and some global ones do this in all directions.

**Spectral methods**, used by other global models in the horizontal, write each field as a sum of smooth waves on the sphere and store the amplitudes. The derivative of a wave is known exactly, so no difference error is made for the waves kept. If the shortest one fits $N$ times around the equator, its wavelength is $2\pi a/N$, with $a = 6371\unit{km}$ the Earth's radius: $40\unit{km}$ for $N = 1000$. Local processes such as rain are still computed on a grid. The vertical is treated with differences between layers.

A grid of spacing $h$ does not represent features of size $h$ well. The centred difference of a wave $e^{ikx}$ is $ik\,e^{ikx}\,\sin(kh)/(kh)$, so in $\partial_t q = -u\,\partial_x q$ the wave travels too slowly by the factor $\sin(kh)/(kh)$. A wave four cells long moves at $64\%$ of the true speed, one ten cells long at $94\%$. A model with $10\unit{km}$ spacing is trustworthy for features of several tens of kilometres, not of ten.

## Time stepping and the CFL condition

Take the simplest case, a quantity $q$ carried by a constant wind $u > 0$. The **upwind scheme** uses the neighbour from which the wind comes:

$$
q_i^{n+1} = q_i^n - C\,(q_i^n - q_{i-1}^n), \qquad C = \frac{u\,\Delta t}{h} .
$$

Here $i$ numbers the points, $n$ the time steps, and $C$ is the **Courant number**, the number of cells crossed in one step. In reality $q_i^{n+1}$ equals the value that was a distance $u\,\Delta t$ upstream. If $C > 1$ that place lies beyond point $i-1$, and the scheme does not know what is there.

The algebra agrees. Inserting a wave $q_i^n = \xi^ne^{ikhi}$, where $i$ in $ik$ is the imaginary unit, gives $\xi = 1 - C + Ce^{-ikh}$ and

$$
|\xi|^2 = 1 - 2C(1 - C)(1 - \cos kh) .
$$

For $0 \le C \le 1$ no wave grows. For $C > 1$ all do except the constant, and the wave two cells long is multiplied by $1 - 2C$ at each step. This is a case of the condition found by Courant, Friedrichs and Lewy in 1928: in one step, information must not travel further than the scheme can see. For a typical explicit scheme it reads $C \le 1$.

![Left: the points that determine the value at the top right in the upwind scheme (filled) form a triangle; the true path of the air (solid) lies inside it for C = 0.6 and outside (dashed) for C = 1.3. Right: a bump carried ten cells; C = 0.5 flattens it, C = 1 is exact, and C = 1.25 creates growing oscillations, including negative values](../../../figures/meteorology/observation-and-forecasting/cfl-condition-advection.svg)

What counts is the *fastest* signal. With $h = 10\unit{km}$ and a jet stream of $100\unit{m/s}$, the wind allows $\Delta t \le 100\unit{s}$. But the primitive equations also contain gravity waves with speeds up to about $\sqrt{gH} = 313\unit{m/s}$ for an atmosphere of effective depth $H = 10\unit{km}$. They would impose $32\unit{s}$, although they carry little of the weather. Many models therefore treat the terms responsible for them *implicitly*, which is stable for longer steps, and follow the air backwards to wherever it came from, which removes the limit set by the wind. Steps are then chosen for accuracy, and range from a minute or a few in regional models to tens of minutes in coarse global ones.

## Processes smaller than the grid

A fair-weather cumulus is less than $1\unit{km}$ across. In a $10\unit{km}$ box it is invisible, yet many such clouds together carry heat and water upwards and shade the ground. **Parameterisation** means estimating the average effect of unresolved processes from the variables that the model does have. It is needed for convection, cloud droplets and ice, radiation, turbulence near the ground, exchange with soil, plants and sea, and the drag of mountains.

A simple example shows the logic. Suppose that the water content, vapour plus any cloud, varies within a box, spread evenly between $70\%$ and $110\%$ of the saturation value. The box average is $90\%$, so a model looking only at averages sees no cloud. But the part above $100\%$ is $(110 - 100)/(110 - 70) = 0.25$ of the box: a quarter of the sky is cloudy. The width of the distribution is an assumption, tuned against observations.

As $h$ falls to a few kilometres, large convective clouds begin to be resolved, and the convection scheme can be reduced or switched off. Droplet growth still has to be parameterised.

## What a forecast costs

The Earth's surface is $5.1\times10^{14}\unit{m^2}$. Cells of $10\unit{km}$ make $5.1\times10^6$ columns, and with 100 layers $5.1\times10^8$ boxes. A ten-day forecast in steps of $100\unit{s}$ takes $8640$ steps. If one box needs $10^4$ operations per step, a round guess, the total is $4.4\times10^{16}$ operations. To finish within an hour the machine must sustain $1.2\times10^{13}$ operations per second.

Halving $h$ multiplies the columns by four and, through the CFL condition, the steps by two: eight times the work, or sixteen if the layers are doubled as well. This is why finer grids arrive slowly, and why **regional models** cover only part of the globe and take the values at their edges from a global model, together with its errors.

## The forecast cycle

1. **Observe.** Stations, [radiosondes](radiosondes-and-upper-air-observations.md), aircraft, ships and satellites report.
2. **Analyse.** [Data assimilation](data-assimilation.md) blends these scattered data with a short forecast from the previous run, giving a complete and balanced initial state.
3. **Integrate.** The model runs forward, often as an [ensemble](ensemble-forecasting.md) of slightly different runs.
4. **Post-process.** Statistical relations between past model output and local observations, called model output statistics, correct biases and details below the grid scale.
5. **Verify.** [Verification](forecast-verification.md) compares the result with what happened, and the cycle starts again a few hours later.

## How it began

Vilhelm Bjerknes set out the programme in 1904: determine the state, then integrate the equations. Lewis Fry Richardson tried it by hand and published the result in 1922. His six-hour forecast for two points in central Europe took at least six weeks and gave a pressure change of $145\unit{hPa}$, about a hundred times too large. The equations were not to blame. The initial wind and pressure were slightly out of balance, which excites large, fast gravity waves; smoothing such oscillations out of the initial data gave Karl-Heinz Hinkelmann the first reasonable primitive-equation forecast in 1959.

By then a simpler route had succeeded. In 1950 a team led by Jule Charney used the ENIAC computer to integrate a single-layer vorticity equation, which does not contain the fast waves. Carl-Gustaf Rossby's group in Stockholm began routine forecasts in 1954. The first British experiments, in 1952, used a $12\times8$ grid with $h = 260\unit{km}$ and $\Delta t = 1\unit{h}$. For a wind of $50\unit{m/s}$ this gives $C = 0.69$, which is safe. For a wave at $313\unit{m/s}$ an explicit scheme would have had $C = 4.3$: such steps depend on equations without fast waves.

## Common mistakes

- **"A smaller time step always helps."** Beyond stability it costs time and gains little; the upwind scheme even smears more at small $C$.
- **"The value at a grid point is the weather at my house."** It stands for an average over a box.
- **"Better computers will end forecast errors."** Errors in the initial state and in the parameterisations remain, and [chaos](predictability-and-chaos.md) amplifies them.
- **"Forecasts must solve equations."** Machine-learning models trained on decades of analyses now give comparable forecasts for some ranges and scores. They still start from an analysis.

## Connections

The page applies [numerical solution of PDEs](../../computational-physics/computational-methods/numerical-solution-of-pdes.md) to the dynamics described in [atmospheric dynamics](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md). Run for decades with changing conditions at the boundaries, the same kind of model becomes a climate model.
