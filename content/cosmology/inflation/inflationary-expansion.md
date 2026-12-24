---
id: cosmology/inflation/inflationary-expansion
title: "Inflationary expansion"
summary: "A phase of accelerated, quasi-exponential expansion in the early universe that solves the horizon and flatness problems."
prerequisites: [cosmology/inflation/horizon-and-flatness-problems]
tags: [cosmology, inflation, accelerated-expansion, hubble-radius, e-folds]
aliases: [inflazione cosmica, inflazione cosmologica]
references:
  - title: "Cosmic inflation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cosmic_inflation"
    license: "CC-BY-SA-4.0"
    note: "Definition, reheating, orders of magnitude of energy and duration, Guth 1981 and the monopole motivation, new inflation, Penrose's criticism of initial conditions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The ordinary Big Bang model needs a strange beginning: regions that had never been in contact must start at the same temperature, and space must start flat to dozens of decimal places. The page on the [horizon and flatness problems](horizon-and-flatness-problems.md) traced both to one feature, an expansion that has always been *slowing down*. Inflation removes that feature. It proposes that the universe, before the hot era we have evidence for, went through a short phase in which the expansion *sped up*, and in which cosmic distances grew by a factor of at least about $10^{26}$.

The picture is simple. Take a region small enough to have reached a uniform temperature in the ordinary way, and stretch it until it is larger than everything we can see today. Uniformity is no longer a mystery, because the whole visible universe was once one small patch. Curvature is no longer a mystery either: a small piece of a very large sphere looks flat.

## What counts as inflation

Let $a(t)$ be the scale factor, $H=\dot a/a$ the Hubble parameter in $\mathrm{s^{-1}}$, $\rho$ the mass density in $\mathrm{kg/m^3}$ and $p$ the pressure in $\mathrm{Pa}$. **Inflation** is any period with

$$
\ddot a>0 .
$$

Three equivalent forms of this condition are useful.

**A shrinking comoving Hubble radius.** The distance over which the expansion is important, the Hubble radius $c/H$, has a comoving size $c/(aH)=c/\dot a$. Its rate of change is

$$
\frac{\dd}{\dd t}\left(\frac{c}{aH}\right)=\frac{\dd}{\dd t}\left(\frac{c}{\dot a}\right)=-\frac{c\,\ddot a}{\dot a^2}.
$$

So $\ddot a>0$ means that the comoving Hubble radius decreases. In the radiation and matter eras it grows. This is the reversal that solves both problems.

**A slowly changing Hubble parameter.** Since $\dot a=aH$, $\ddot a=\dot aH+a\dot H=aH^2(1+\dot H/H^2)$. Therefore

$$
\ddot a>0\quad\Longleftrightarrow\quad\epsilon\equiv-\frac{\dot H}{H^2}<1 .
$$

The number $\epsilon$ is the fractional change of $H$ during one expansion time $1/H$.

**A negative pressure.** Take the Friedmann equation without the curvature term, $H^2=8\pi G\rho/3$, and the conservation of energy in an expanding volume, $\dot\rho=-3H(\rho+p/c^2)$. The second is the first law $\dd(\rho c^2a^3)=-p\,\dd(a^3)$. Differentiating the first gives $2H\dot H=\frac{8\pi G}{3}\dot\rho$, so $\dot H=-4\pi G(\rho+p/c^2)$, and

$$
\frac{\ddot a}{a}=\dot H+H^2=-\frac{4\pi G}{3}\left(\rho+\frac{3p}{c^2}\right).
$$

Acceleration requires $p<-\rho c^2/3$. Ordinary matter ($p\approx0$) and radiation ($p=\rho c^2/3$) cannot do it, and always decelerate the expansion.

## Exponential expansion

The extreme case is $p=-\rho c^2$. Then $\dot\rho=0$: the density stays constant although space expands. The energy of an expanding volume grows, and the work done by the negative pressure accounts for the growth. With $\rho$ constant, $H$ is constant, and $\dot a=Ha$ gives

$$
a(t)=a_i\,e^{H(t-t_i)},
$$

with $a_i$ the scale factor at the initial time $t_i$. The growth is measured in **e-folds**,

$$
N=\ln\frac{a_f}{a_i}=\int_{t_i}^{t_f}H\,\dd t ,
$$

where $f$ marks the end. In exact exponential expansion inflation would never stop, so in realistic models $H$ decreases slowly, with $\epsilon\ll1$: the expansion is *quasi*-exponential.

A scalar field can provide such a pressure. If its potential energy density $V$ is much larger than its kinetic energy density, then $\rho c^2\approx V$ and $p\approx-V$. How a field stays in that condition long enough, and how it leaves it, is the subject of *slow-roll inflation*. When inflation ends, the energy of the field is converted into hot particles. This **reheating** starts the ordinary radiation era.

![(a) Comoving Hubble radius against the scale factor, both on logarithmic scales, for 65 e-folds of inflation at constant H followed by radiation, matter and dark-energy eras. The dashed line is the comoving Hubble radius today, roughly the size of the visible universe, which fitted inside the Hubble radius early in inflation. (b) Departure from flatness in the same model, starting from 1: inflation drives it down far enough that the later growth leaves it below the observed limit of 0.01 (dotted).](../../../figures/cosmology/inflation/comoving-hubble-radius.svg)

## How both problems are solved

**Flatness.** The page on the two problems gave $|\Omega-1|=|k|c^2/(aH)^2$, with $\Omega$ the density parameter and $k$ the curvature constant. During inflation at constant $H$,

$$
\frac{|\Omega-1|_f}{|\Omega-1|_i}=\left(\frac{a_i}{a_f}\right)^2=e^{-2N}.
$$

For $N=60$ this factor is $e^{-120}\approx8\times10^{-53}$. The value $\Omega=1$, unstable in a decelerating universe, becomes an attractor.

**Horizon.** Light travels a comoving distance $\int c\,\dd t/a$. During inflation this is

$$
\chi=\int_{t_i}^{t_f}\frac{c\,\dd t}{a_ie^{H(t-t_i)}}=\frac{c}{a_iH}\left(1-e^{-N}\right)\approx\frac{c}{a_iH}.
$$

It is dominated by the *beginning* of inflation, and it is the comoving Hubble radius at that moment. If it is larger than the comoving size of the universe visible today, about $c/(a_0H_0)$ with $a_0=1$, then all we see was in contact before inflation stretched it. Two points on opposite sides of the sky once exchanged signals, although they have been unable to do so since.

## How many e-folds are needed?

The condition is $a_iH\le a_0H_0$. Since $a_i=a_fe^{-N}$,

$$
e^N\ge\frac{a_fH}{a_0H_0}.
$$

To evaluate the right-hand side, assume that reheating is instantaneous, to a temperature $T_R$, and that the universe has since expanded with $a\propto1/T$. This ignores the changes in the number of particle species. In the radiation era $H=H_0\sqrt{\Omega_r}\,(a_0/a)^2$, with $\Omega_r\approx8.5\times10^{-5}$ the present fraction of the critical density in radiation, including neutrinos treated as massless (for $H_0=70\unit{km\,s^{-1}\,Mpc^{-1}}$, as on the page on the *Friedmann equations*). So

$$
\frac{a_fH}{a_0H_0}=\sqrt{\Omega_r}\,\frac{a_0}{a_f}=\sqrt{\Omega_r}\,\frac{T_R}{T_0}.
$$

**Example.** Suppose $k_BT_R=10^{15}\unit{GeV}$, so $T_R=1.16\times10^{28}\unit{K}$. With $T_0=2.725\unit{K}$,

$$
e^N\ge\sqrt{8.5\times10^{-5}}\times\frac{1.16\times10^{28}}{2.725}\approx3.9\times10^{25},
\qquad N\ge59 .
$$

Including the $106.75$ effective species of the Standard Model raises this to $59.6$. Lowering the temperature by a factor of ten lowers $N$ by $\ln10=2.3$: at $10^{13}\unit{GeV}$ about $54$ are enough. This is the origin of the familiar "sixty e-folds". The true distance to the edge of the visible universe is about three times $c/H_0$, which adds roughly one more. The energy at which inflation took place is not known, so neither is the exact number.

**How long does it take?** With those $106.75$ species, the density at $10^{15}\unit{GeV}$ gives $H\approx2.1\times10^{36}\unit{s^{-1}}$. Sixty e-folds last $60/H\approx3\times10^{-35}\unit{s}$. The Hubble radius $c/H\approx1.4\times10^{-28}\unit{m}$ hardly changes in that time, while a region that starts with this size grows to $1.4\times10^{-28}\times e^{60}\approx1.6\times10^{-2}\unit{m}$, a couple of centimetres. The subsequent expansion by $a_0/a_f\approx1.3\times10^{28}$ carries it to about $2\times10^{26}\unit{m}$, larger than today's Hubble radius $c/H_0\approx1.3\times10^{26}\unit{m}$.

## Checks

- **Dimensions.** $G\rho$ is in $\mathrm{(m^3\,kg^{-1}\,s^{-2})(kg\,m^{-3})}=\mathrm{s^{-2}}$, the same as $\ddot a/a$. $N$ is a pure number.
- **Consistency of the two conditions.** Starting from $|\Omega-1|=1$ and demanding less than $0.01$ today needs $e^{2N}\ge100\,(a_fH/a_0H_0)^2$, which is $\ln10=2.3$ e-folds more than the horizon condition. One mechanism, with nearly the same number, solves both.
- **Radiation limit.** With $p=\rho c^2/3$ the acceleration equation gives $\ddot a/a=-8\pi G\rho/3=-H^2$. This agrees with $a\propto t^{1/2}$, for which $\ddot a/a=-1/(4t^2)$ and $H=1/(2t)$.

## Common mistakes

- **"Inflation is expansion faster than light."** Expansion has a rate, not a speed. At all times, in every era, points farther apart than $c/H$ recede faster than $c$. What is special about inflation is the acceleration.
- **"The Hubble radius grows enormously."** The physical Hubble radius stays almost constant. It is the *comoving* one that shrinks, because everything else is stretched past it.
- **"Inflation makes space exactly flat."** It makes $|\Omega-1|$ very small, not zero, and does not change the sign of $k$.
- **"Inflation is the Big Bang."** It precedes the hot, radiation-filled phase. It does not describe a beginning of time, and whether a patch suitable for starting inflation is itself likely is still debated.
- **Confusing it with dark energy.** Both accelerate the expansion, but the present acceleration has an $H$ smaller by more than fifty powers of ten for the energy scale used above.

## Connections

Inflation answers the [horizon and flatness problems](horizon-and-flatness-problems.md), and it also dilutes any relics made before it, such as magnetic monopoles, by $e^{-3N}$. Alan Guth proposed the idea in a paper of 1981, with the monopoles as his first motive; it is supported by its predictions, not proved. The next page, *slow-roll inflation*, builds a model with a scalar field and gives $\epsilon$ in terms of its potential. Figure (a) then becomes the map for *primordial perturbations from inflation*: a fluctuation of fixed comoving size starts inside the Hubble radius, leaves it during inflation, and re-enters much later as a seed of galaxies.
