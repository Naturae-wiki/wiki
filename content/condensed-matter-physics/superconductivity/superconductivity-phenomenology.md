---
id: condensed-matter-physics/superconductivity/superconductivity-phenomenology
title: "Phenomenology of superconductivity"
summary: "Zero resistance, the Meissner effect, critical field and temperature, and the thermodynamics of the superconducting state."
prerequisites: []
tags: [condensed-matter-physics, superconductivity, meissner-effect, critical-field, critical-temperature, phase-transitions]
aliases: [fenomenologia della superconduttività, effetto Meissner, campo critico]
references:
  - title: "Superconductivity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Superconductivity"
    license: "CC-BY-SA-4.0"
    note: "Kamerlingh Onnes 1911 (mercury, 4.2 K), Meissner-Ochsenfeld 1933, type I and II, second-order transition in zero field, latent heat in a field, persistent-current gravimeter."
  - title: "Meissner effect"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Meissner_effect"
    license: "CC-BY-SA-4.0"
    note: "Tin and lead samples, flux expulsion on cooling, difference from a perfect conductor, field confined to a thin surface layer."
  - title: "List of superconductors"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/List_of_superconductors"
    license: "CC-BY-SA-4.0"
    note: "Critical temperatures and critical fields of Al, Sn, Pb, Hg, Nb and of Nb3Sn, MgB2, YBCO."
  - title: "BCS theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/BCS_theory"
    license: "CC-BY-SA-4.0"
    note: "Isotope effect (1950), BCS theory 1957 and the 1972 Nobel Prize."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Cool a piece of lead below about $7\unit{K}$ and two things happen at once. Its electrical resistance disappears: a current set going in a lead ring keeps flowing with no battery, for as long as anyone has cared to watch. And a weak magnetic field that was threading the metal is pushed out of it. Neither property creeps in gradually like the slow fall of resistance in an ordinary metal; both switch on at a sharp temperature, as when water freezes. A **superconductor** is therefore not simply a very good conductor. It is a distinct thermodynamic phase of the electrons, with its own free energy, entropy and heat capacity, and much can be learned about it before asking what the electrons are actually doing. This page collects those observed facts and the thermodynamics that ties them together.

## Zero resistance

Heike Kamerlingh Onnes found in 1911 that the resistance of solid mercury dropped to an immeasurably small value at about $4.2\unit{K}$. Tin and lead were added in 1913, and many elements, alloys and compounds since. The temperature at which the change happens is the **critical temperature** $T_c$. A few values are: aluminium $1.20\unit{K}$, tin $3.72\unit{K}$, lead $7.19\unit{K}$, niobium $9.26\unit{K}$, the compound Nb₃Sn $18.3\unit{K}$, MgB₂ $39\unit{K}$, and the copper oxide YBa₂Cu₃O₇ about $95\unit{K}$.

The sharpest test of "zero" is a **persistent current**. A current is induced in a closed superconducting loop and its magnetic field is monitored. Any resistance $R$ would make it decay as $e^{-Rt/L}$, where $L$ is the inductance of the loop, so the absence of decay over a time $t$ bounds $R$ from above. A superconducting gravimeter in Belgium kept its currents running for more than 28 years, from 1995 to 2024, and dedicated experiments put the decay time above $10^5$ years. For practical purposes the resistance of the bulk material is zero.

## The Meissner effect

Zero resistance alone would make the metal a **perfect conductor**. Faraday's law, $\nabla\times\vec E=-\partial\vec B/\partial t$, then says that with $\vec E=0$ inside, the field $\vec B$ inside can never change. Cooling such a conductor in a field would trap the field; switching the field off afterwards would leave induced currents holding it in place. Its final state would depend on its history.

Walther Meissner and Robert Ochsenfeld showed in 1933, with tin and lead, that a superconductor does not behave this way. When a sample is cooled through $T_c$ in a weak field, the field is **expelled**: $\vec B=0$ in the bulk, whatever the order of cooling and applying the field. Currents flowing in a thin surface layer produce a field that exactly cancels the applied one inside. The field leaks only into this surface layer, which is far thinner than any ordinary sample. Because the final state is independent of the path, the superconducting state is a genuine equilibrium state, and ordinary thermodynamics applies to it.

In magnetic language, a long sample in a field parallel to its axis behaves as a **perfect diamagnet**: its magnetisation is $\vec M=-\vec H$, so that $\vec B=\mu_0(\vec H+\vec M)=0$. The restriction to a long sample avoids the demagnetising effects that bend the field around other shapes.

## The critical field

A strong enough magnetic field destroys superconductivity. For many pure metals (**type-I superconductors**) there is a single **critical field** $B_c(T)$: below it the sample is superconducting and expels the field, above it the sample is normal and the field passes through. Measured curves are close to the empirical parabola

$$
B_c(T)=B_c(0)\left[1-\left(\frac{T}{T_c}\right)^2\right],
$$

where $B_c=\mu_0H_c$ is quoted in tesla. Typical values of $B_c(0)$ are small: about $10\unit{mT}$ for aluminium, $30\unit{mT}$ for tin and $80\unit{mT}$ for lead. The curve $B_c(T)$ is a phase boundary in the $(T,B)$ plane, just like a coexistence curve on a [phase diagram](../../thermodynamics/thermodynamic-phase-transitions/phase-diagrams.md).

![Left: critical field against temperature for lead, tin and aluminium in the parabolic approximation; each metal is superconducting below its curve and normal above it. Right: for the same law, the entropy difference between the normal and superconducting states and the specific-heat difference against reduced temperature, in units of K = 2Bc(0)²/(μ0 Tc). The entropy difference vanishes at zero temperature and at Tc, while the specific heat jumps by 2K at Tc.](../../../figures/condensed-matter-physics/superconductivity/critical-field-thermodynamics.svg)

Other materials (**type-II superconductors**, including niobium and nearly all practical compounds) have two critical fields. Between them the field enters as a lattice of thin flux tubes while the rest of the sample stays superconducting. Their upper critical fields can reach tens of tesla, which is why superconducting magnets use them. This page treats the simpler type-I case.

## Thermodynamics of the transition

Because the Meissner state is an equilibrium state, the critical field measures a free-energy difference. Use the [Gibbs free energy](../../thermodynamics/thermodynamic-potentials/gibbs-free-energy.md) per unit volume $g(T,B_a)$, whose natural variables are the temperature and the applied field $B_a=\mu_0H$. For a magnetic material its differential is

$$
\dd g=-s\,\dd T-M\,\dd B_a,
$$

where $s$ is the entropy per unit volume.

**Step 1: the superconductor in a field.** In the superconducting state $M=-H=-B_a/\mu_0$. Integrating at fixed $T$ from $0$ to $B_a$,

$$
g_s(T,B_a)=g_s(T,0)+\int_0^{B_a}\frac{B'}{\mu_0}\,\dd B'=g_s(T,0)+\frac{B_a^2}{2\mu_0}.
$$

Expelling the field costs energy, and the cost grows as the square of the field.

**Step 2: the normal state.** A normal metal is only very weakly magnetic, so to a good approximation $g_n(T,B_a)=g_n(T)$, independent of the field.

**Step 3: coexistence.** The two phases coexist where their Gibbs energies are equal, which is the definition of $B_c$. Hence

$$
g_n(T)-g_s(T,0)=\frac{B_c(T)^2}{2\mu_0}.
$$

The left side is the **condensation energy**: how much lower in free energy the superconducting state lies, in zero field. It is measured by a magnetisation curve alone.

**Step 4: entropy.** Since $s=-\partial g/\partial T$, differentiating step 3 gives

$$
s_n-s_s=-\frac{B_c}{\mu_0}\frac{\dd B_c}{\dd T}.
$$

$B_c$ falls with temperature, so $\dd B_c/\dd T<0$ and $s_n>s_s$: the superconducting state is the more ordered one. Crossing the phase boundary at fixed $T<T_c$ by raising the field therefore absorbs a [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md) $\ell=T(s_n-s_s)$ per unit volume, and the transition in a field is first order. This is the magnetic analogue of the [Clausius-Clapeyron equation](../../thermodynamics/thermodynamic-phase-transitions/clausius-clapeyron-equation.md).

**Step 5: zero field.** At $T=T_c$ we have $B_c=0$, so $s_n=s_s$ and there is no latent heat. Differentiating once more with $c=T\,\partial s/\partial T$ gives

$$
c_s-c_n=\frac{T}{\mu_0}\left[\left(\frac{\dd B_c}{\dd T}\right)^2+B_c\frac{\dd^2B_c}{\dd T^2}\right]
\quad\Rightarrow\quad
(c_s-c_n)\big|_{T_c}=\frac{T_c}{\mu_0}\left(\frac{\dd B_c}{\dd T}\right)^2_{T_c}.
$$

The specific heat jumps upward on cooling through $T_c$, while the entropy is continuous. In the [Ehrenfest classification](../../thermodynamics/thermodynamic-phase-transitions/ehrenfest-classification.md) the zero-field transition is second order. This relation between the jump and the slope of the critical field is known as the Rutgers formula, and measurements on type-I metals confirm it.

## Worked example: lead

Take lead with $T_c=7.19\unit{K}$ and $B_c(0)=0.080\unit{T}$, and assume the parabolic law.

- **Condensation energy at $T=0$.** $B_c(0)^2/(2\mu_0)=0.0064/(2\times1.257\times10^{-6})=2.5\times10^{3}\unit{J/m^3}$. With a density of $11.34\times10^3\unit{kg/m^3}$ and a molar mass of $0.2072\unit{kg/mol}$, one mole occupies $1.83\times10^{-5}\unit{m^3}$, so the condensation energy is only $0.047\unit{J/mol}$.
- **Compare with the thermal scale.** $N_Ak_BT_c=6.02\times10^{23}\times1.381\times10^{-23}\times7.19=60\unit{J/mol}$. The superconducting state gains less than a thousandth of $k_BT_c$ per atom. Superconductivity is a subtle reorganisation of a small fraction of the electrons, not a change of the whole crystal.
- **Specific-heat jump.** The parabola has slope $\dd B_c/\dd T=-2B_c(0)/T_c$ at $T_c$, so the jump is $4B_c(0)^2/(\mu_0T_c)=4\times0.0064/(1.257\times10^{-6}\times7.19)=2.8\times10^{3}\unit{J/(m^3\,K)}$.
- **Latent heat at $T=3.6\unit{K}$ ($t=T/T_c=0.5$).** Here $B_c=0.060\unit{T}$, and $s_n-s_s=\frac{2B_c(0)^2}{\mu_0T_c}\,t(1-t^2)=531\unit{J/(m^3\,K)}$. The latent heat is $\ell=T(s_n-s_s)=1.9\times10^{3}\unit{J/m^3}$, absorbed when a field above $60\unit{mT}$ drives the sample normal.

The parabolic law is only approximate for lead, so these numbers are estimates at the ten-per-cent level. The right panel of the figure shows the same shapes for any metal that follows the parabola.

## Checks

- **Dimensions.** $B^2/\mu_0$ has units $\mathrm{T^2\,m/H}=\mathrm{J/m^3}$, an energy density, as a free energy per volume must. Dividing by a temperature gives $\mathrm{J/(m^3\,K)}$, the units of $s$ and $c$ per volume.
- **Third law.** As $T\to0$ both entropies must vanish, so $s_n-s_s\to0$, which requires $\dd B_c/\dd T\to0$. The parabola has zero slope at $T=0$, as the [third law](../../thermodynamics/thermodynamic-potentials/third-law.md) demands.
- **Sign of the specific-heat difference.** With the parabola, $(c_s-c_n)\propto 3t^3-t$, which is negative below $t=1/\sqrt3\approx0.58$ and positive above. The integral of $(c_s-c_n)/T$ from $0$ to $T_c$ is zero, consistent with both entropies being equal at $T_c$ and at $0$.

## Common mistakes

- **"A superconductor is a perfect conductor."** A perfect conductor would trap a field it was cooled in. Flux expulsion is an extra, independent fact, and it is what makes the state thermodynamic.
- **"Zero resistance means infinite current."** Above a critical current density the self-field of the current exceeds $B_c$ at the surface and superconductivity is lost.
- **Forgetting the geometry.** $M=-H$ holds for a long sample along the field. In a sphere or a plate the field is concentrated at the edges, and parts of the sample go normal below $B_c$.
- **Expecting a latent heat at $T_c$ in zero field.** There is none; the transition is continuous there and first order only in a field.
- **Treating the field as zero right up to the surface.** It decays over a thin layer; that thickness is the subject of London theory.

## Connections

This page needs only basic thermodynamics, in particular the *Gibbs free energy* and the classification of phase transitions. The next page, *London theory*, turns the Meissner effect into an equation for the field inside the surface layer and defines the penetration depth. *Ginzburg-Landau theory* describes the state near $T_c$ with an order parameter whose fourth power is proportional to the condensation energy found here. *BCS theory* explains why the state exists at all: phonons, whose role is revealed by the isotope effect discovered in 1950, bind electrons into pairs, and an energy gap opens. That gap is what makes the electronic specific heat fall exponentially at low temperature, and it sets the size of the condensation energy and specific-heat jump computed above.
