---
id: zoology/comparative-physiology/animal-locomotion
title: "Animal locomotion"
summary: "Swimming, flying, running and crawling: forces, gaits and the cost of transport against body size."
prerequisites: [zoology/comparative-physiology/allometry-and-metabolic-scaling]
tags: [zoology, comparative-physiology, locomotion, biomechanics, cost-of-transport]
aliases: [locomozione animale, costo del trasporto]
references:
  - title: "Biology 2e, Types of Skeletal Systems"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66635/index.cnxml"
    license: "CC-BY-4.0"
    note: "Peristalsis on a hydrostatic skeleton, anchoring to the ground, lateral undulation in fishes, limbs under the body in later tetrapods."
  - title: "Scale effects between body size and limb design in quadrupedal mammals"
    author: "B. M. Kilbourne, L. C. Hoffman"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3832634/"
    license: "CC-BY-4.0"
    note: "Abstract: larger mammals have a lower mass-specific cost of transport; limb length scales as mass to the 0.40 in 44 species."
  - title: "Conversion efficiency of flight power is low, but increases with flight speed in the migratory bat Pipistrellus nathusii"
    author: "S. E. Currie, L. C. Johansson, C. Aumont, C. C. Voigt, A. Hedenström"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC10154928/"
    license: "CC-BY-4.0"
    note: "Abstract: efficiency 7.0 to 10.4 per cent, rising with speed; efficiency rises with body mass across 16 bird and 8 bat species."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
To move forward, an animal pushes something backward: water, air or the ground. The push costs energy, and the bill depends on what else the medium demands. Water holds the body up but resists its motion. Air resists little but gives almost no support, so a flier must make its own. The ground supports a runner, but only through legs that must produce force at every step. This page describes the forces in each case and then compares them with one quantity, the **cost of transport**.

## The cost of transport

If an animal of mass $M$ moving at steady speed $v$ uses metabolic power $P$, it covers a distance $d$ in a time $d/v$ and spends $Pd/v$. Dividing by mass and distance gives the mass-specific cost of transport

$$
C = \frac{P}{M v} ,
$$

in $\mathrm{J/(kg\,m)}$. The dimensions are those of an acceleration, so $C/g$ is a pure number: energy spent per unit of weight and distance. We use the *total* power, including what the animal would spend at rest. Some studies subtract the resting rate and obtain a lower *net* cost, so values can be compared only if the definition is the same.

## Swimming: drag against the cost of time

Many swimmers have nearly the density of water, or adjust it, so they spend little on support. The main force to overcome at steady speed is **drag**,

$$
D = \tfrac12\,\rho\,A\,c_D\,v^2 ,
$$

with $\rho$ the density of water, $A$ a reference area (here the body surface) and $c_D$ the drag coefficient, which a streamlined shape makes small. Thrust comes from throwing water backward, with waves of the body, a tail, fins, flippers or a jet.

The mechanical power is $Dv \propto v^3$. If a fraction $\eta$ of the metabolic power spent on swimming becomes useful power, the total is $P = B + k v^3$, where $B$ is the resting rate and $k = \rho A c_D/(2\eta)$. Then

$$
C = \frac1M\left(\frac{B}{v} + k v^2\right).
$$

Going slowly is expensive because the resting rate is paid for longer; going fast is expensive because of drag. Setting the derivative to zero, $-B/v^2 + 2kv = 0$, gives the cheapest speed

$$
v^* = \left(\frac{B}{2k}\right)^{1/3},
\qquad C^* = \frac{3B}{2Mv^*} .
$$

At $v^*$ the drag term $kv^3$ equals $B/2$: the swimmer uses one and a half times its resting power.

## Flying: paying for support

A flier in level flight must push air downward to balance its weight. Suppose it acts on a stream of cross-section $S$, about the area of a circle whose diameter is the wing span. Each second it deflects a mass $\rho S v$ of air and gives it a downward speed $w$. Force is momentum per second, so $Mg = \rho S v w$. The kinetic energy given per second is

$$
\tfrac12 (\rho S v)\,w^2 = \frac{(Mg)^2}{2\rho S v} .
$$

This **induced power** *falls* with speed, because a fast flier meets more air each second and can push it more gently. Drag power rises as $v^3$. Dividing both by the efficiency, $P = \beta/v + kv^3$: a U-shaped curve. (We leave out the resting rate, which is small beside the power of flight: about a tenth for the bird below.) Slow flight and hovering are therefore demanding. (At zero speed the formula fails, since a hovering animal draws its own air through the wings.)

Two speeds matter. Power is least where $-\beta/v^2 + 3kv^2 = 0$, that is $v_\text{mp} = (\beta/3k)^{1/4}$: best for staying in the air. The cost of transport, proportional to $\beta/v^2 + kv^2$, is least at $v_\text{mr} = (\beta/k)^{1/4}$: best for covering distance. The second is faster by $3^{1/4} \approx 1.32$.

## Walking and running: gaits

A **gait** is a pattern of limb movement. In a walk, the body vaults over a fairly stiff leg like an upside-down pendulum, so height and speed exchange energy. In a run or a trot, the leg acts more like a spring: it shortens, tendons store some energy, and part of it returns at push-off.

The vault has a limit. The body moves on an arc of radius $L$, the leg length, which needs a centripetal force $Mv^2/L$. Only gravity can supply it, so $Mv^2/L \le Mg$, or

$$
\mathrm{Fr} = \frac{v^2}{gL} \le 1 .
$$

$\mathrm{Fr}$ is the **Froude number**. Many animals change to a bouncing gait earlier, at around $\mathrm{Fr} \approx 0.5$. For a leg of $0.9\unit{m}$ that means $\sqrt{0.5 \times 9.81 \times 0.9} = 2.1\unit{m/s}$; for one of $0.03\unit{m}$, only $0.38\unit{m/s}$. A small animal must run at speeds at which a large one strolls.

Why is running dear for the small? On average the legs must support the weight $Mg$. Suppose the cost rate is proportional to that force and to how quickly the muscles must develop it, which is one over the contact time $t_c$. During contact the body advances about one leg length, so $t_c \approx L/v$. With a constant $c$,

$$
P \approx \frac{c\,Mg}{t_c} = \frac{c\,Mg\,v}{L}
\quad\Rightarrow\quad
C = \frac{P}{Mv} \approx \frac{c\,g}{L} .
$$

Speed cancels, and for bodies of the same shape $L \propto M^{1/3}$, so $C \propto M^{-1/3}$. In a sample of $44$ mammal species limb length grew as $M^{0.40}$, which would make the decline slightly steeper.

## Crawling

An earthworm has no rigid skeleton. Its muscles squeeze a fluid-filled cavity: circular muscles make segments long and thin, longitudinal ones make them short and thick. Waves of these changes, **peristalsis**, travel along the body while the thick segments grip the soil. Many snakes instead bend sideways and push against irregularities of the ground. A crawler needs no force to stay up, but it drags part of its body. If all of it slid with friction coefficient $\mu$, the cost would be $\mu M g d$ divided by efficiency, so $C = \mu g/\eta$. With $\mu = 0.3$ and $\eta = 0.2$ this is $15\unit{J/(kg\,m)}$, whatever the size.

## Worked example: a swimmer and a bird

The inputs are plausible round numbers, not measurements.

**Swimmer**, endothermic, $M = 4\unit{kg}$. Kleiber's law gives $B = 3.4 \times 4^{0.75} = 9.6\unit{W}$. Take $A = 0.1\,M^{2/3} = 0.25\unit{m^2}$, $c_D = 0.004$, $\rho = 1000\unit{kg/m^3}$ and $\eta = 0.2$. Then $k = 2.52\unit{W\,s^3/m^3}$, and

$$
v^* = \left(\frac{9.6}{2 \times 2.52}\right)^{1/3} = 1.24\unit{m/s},
\qquad
C^* = \frac{1.5 \times 9.6}{4 \times 1.24} = 2.9\unit{J/(kg\,m)} .
$$

**Bird**, $M = 0.3\unit{kg}$, span $0.6\unit{m}$, so $S = 0.283\unit{m^2}$; air density $1.2\unit{kg/m^3}$, $A c_D = 0.003\unit{m^2}$, $\eta = 0.2$. The formulas give $\beta = 63.8\unit{W\,m/s}$ and $k = 0.0090\unit{W\,s^3/m^3}$, hence $v_\text{mr} = 9.2\unit{m/s}$, $P = 13.9\unit{W}$ and $C = 5.1\unit{J/(kg\,m)}$. Its power is higher than the resting rate of the swimmer, which is thirteen times heavier; its cost per metre is modest because it is fast.

![Left: cost of transport against speed for the two animals of the worked example. Both curves are U-shaped; the dots mark the cheapest speeds, 1.2 metres per second for the swimmer (solid) and 9.2 for the bird (dashed). Right: lowest cost against body mass on logarithmic axes. Running (dotted) falls with slope minus 1/3, swimming of an endotherm (solid) with slope minus 0.28, and the flight model with constant efficiency (dashed) stays flat. The height of each line depends on assumed coefficients.](../../../figures/zoology/comparative-physiology/cost-of-transport-speed-and-mass.svg)

## Cost against body size

For the swimmer, $B \propto M^{3/4}$ and $k \propto A \propto M^{2/3}$. So $v^* \propto M^{(3/4 - 2/3)/3} = M^{0.03}$, nearly independent of size, and $C^* \propto B/(Mv^*) \propto M^{-0.28}$.

For fliers of the same shape, $\beta \propto M^2/S \propto M^{4/3}$ and $k \propto M^{2/3}$. The least cost is $2\sqrt{\beta k}/M \propto M^{1}/M$: no change with size, while $v_\text{mr} \propto M^{1/6}$. That holds only if efficiency is constant. An analysis of $16$ bird and $8$ bat species found that efficiency increases with mass, which makes the cost fall with size after all. In one small bat it was only $7$ to $10\%$, about half the value used above.

For the running line we take $C = 10\,M^{-1/3}$ in $\mathrm{J/(kg\,m)}$, a round coefficient of the right order. A $20\unit{g}$ mouse then pays $37$ and a $500\unit{kg}$ horse $1.3$ per kilogram and metre.

**Check.** The falling trend is what is observed: larger mammals have a lower mass-specific cost of transport than smaller ones. Between about $0.6$ and $7\unit{kg}$ the model lines also follow the usual ranking at equal mass, in which running costs most, flying less and swimming least. Outside that range the lines cross, at places that depend on the assumed coefficients, so the drawing does not test the ranking. The ranking is a tendency for specialists in each mode. A mammal that paddles at the surface, making waves, swims at a high cost.

**Limiting case.** If the resting rate falls tenfold, as in a fish compared with an endotherm, $v^*$ falls by $10^{1/3} = 2.2$ and $C^*$ by $10^{2/3} = 4.6$. A low resting rate makes slow, cheap travel possible.

## Common mistakes and limits

- **"Flying is the most expensive way to travel."** It needs high power, but per metre it is often cheaper than running.
- **"Large animals move cheaply."** Per kilogram, yes. The total per metre, $MC \propto M^{2/3}$, still rises with mass.
- **"The cheapest speed is the slowest."** Resting costs accumulate with time.
- **"Water supports, so swimming is free."** Drag in water is about $800$ times that in air at equal size, speed and drag coefficient.
- The models assume steady, level motion and constant efficiency. Turning, climbing, waves, wind and elastic storage all change the bill. Drag of very small swimmers, for which viscosity dominates, is proportional to $v$, not to $v^2$.

## Connections

The exponents rest on the power laws and on Kleiber's law from [allometry and metabolic scaling](allometry-and-metabolic-scaling.md). *Ectothermy and endothermy* explains the differences in resting rate that shift the cheapest speed. *Animal migration* uses the cost of transport to ask how far an animal can travel on its reserves, and *optimal foraging* counts travel among the costs of a meal.
