---
id: electromagnetism/induction/faradays-law
title: Faraday-Neumann-Lenz law
summary: A changing magnetic flux induces an electromotive force whose sign opposes the change.
prerequisites: [electromagnetism/magnetostatics/lorentz-force]
tags: [electromagnetism, electromagnetic-induction, magnetic-flux, electromotive-force, lenz-law]
aliases: [legge di Faraday-Neumann-Lenz, legge di Faraday, legge dell'induzione elettromagnetica]
references:
  - title: Faraday's law of induction
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Faraday's_law_of_induction
    license: CC-BY-SA-4.0
    note: Checked the flux rule, the factor N, motional and transformer emf, the Maxwell-Faraday equation, Faraday's disc as an exception, and the dates 1831, 1834 and 1845.
  - title: Lorentz force
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lorentz_force
    license: CC-BY-SA-4.0
    note: Checked that motional emf comes from the magnetic force, that a fixed loop feels an induced non-conservative electric field, and that the split depends on the frame.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Push a magnet into a coil and a current flows, although no battery is connected. Hold the magnet still and the current stops. Pull it out and the current runs the other way. It makes no difference whether the magnet moves or the coil. What counts is that the amount of magnetic field threading the coil is changing, and how fast. This is electromagnetic induction, and generators, transformers and induction cookers all run on it.

The law has two parts. The size of the effect is the rate of change of the magnetic flux. Its sense is such that the induced current resists the change that causes it.

## Flux, electromotive force and the law

Let $C$ be a closed loop and $S$ any surface that has $C$ as its edge, with unit normal $\vers n$. The **magnetic flux** through the loop is

$$
\Phi=\int_S\vec B\cdot\vers n\,\dd A,
$$

in webers, $1\unit{Wb}=1\unit{T\,m^2}$. The choice of $S$ does not matter. The magnetic field has zero divergence, $\nabla\cdot\vec B=0$ (there are no magnetic charges), so as much flux enters any closed surface as leaves it, and two surfaces with the same edge carry equal flux.

The **electromotive force** (emf) round the loop is the work done per unit charge on a charge carried once round it. If $\vec f$ is the force per unit charge,

$$
\mathcal E=\oint_C\vec f\cdot\dd\vec\ell .
$$

Despite the name it is not a force: its unit is the volt. In a closed circuit of resistance $R$ it drives a current $I=\mathcal E/R$.

The **Faraday-Neumann-Lenz law** states

$$
\mathcal E=-\frac{\dd\Phi}{\dd t} .
$$

The signs are linked by the right-hand rule: with the thumb along $\vers n$, the fingers give the positive sense round $C$. For a coil of $N$ turns, each threaded by the same flux $\Phi$, the emfs add and $\mathcal E=-N\,\dd\Phi/\dd t$.

**Lenz's rule** puts the minus sign into words: the induced current creates a magnetic field that opposes the *change* of flux. If the opposite were true, the current from a small increase in flux would add to that increase, causing more current without limit, with energy from nowhere.

## A loop that moves: the magnetic force at work

When the wire moves through a field constant in time, the law follows from the [Lorentz force](../magnetostatics/lorentz-force.md). Let each piece $\dd\vec\ell$ of the loop have velocity $\vec u$. The charges in it share this velocity, and may also flow along the wire. The flow along $\dd\vec\ell$ contributes nothing to the force along the wire, since $(\dd\vec\ell\times\vec B)\cdot\dd\vec\ell=0$. The force per unit charge that matters is $\vec u\times\vec B$, and

$$
\mathcal E=\oint_C(\vec u\times\vec B)\cdot\dd\vec\ell .
$$

Now find how the flux changes. In a time $\dd t$ the loop sweeps out a ribbon. The piece $\dd\vec\ell$ covers a small parallelogram with sides $\dd\vec\ell$ and $\vec u\,\dd t$, of vector area $\dd\vec\ell\times\vec u\,\dd t$. Consider the closed surface made of the surface at time $t+\dd t$, the ribbon, and the surface at time $t$. With all normals outward, the old surface counts with a minus sign, and the ribbon has the vector area just written. (Check with a horizontal loop, traversed anticlockwise and rising: $\dd\vec\ell\times\vec u$ points away from the axis.) The total flux out is zero:

$$
\Phi(t+\dd t)-\Phi(t)+\oint_C\vec B\cdot(\dd\vec\ell\times\vec u)\,\dd t=0 .
$$

A mixed product is unchanged by cyclic permutation, so $\vec B\cdot(\dd\vec\ell\times\vec u)=(\vec u\times\vec B)\cdot\dd\vec\ell$. Dividing by $\dd t$,

$$
\frac{\dd\Phi}{\dd t}=-\oint_C(\vec u\times\vec B)\cdot\dd\vec\ell=-\mathcal E .
$$

This holds for a loop of any shape that moves or deforms in any way. The emf of this kind is called **motional**.

## A loop at rest: the induced electric field

Now keep the loop still and change $\vec B$. The charges in the wire are at rest, so no magnetic force acts on them, yet experiment shows an emf, again equal to $-\dd\Phi/\dd t$. Only an electric field can push a charge at rest. Hence a changing magnetic field is accompanied by an electric field:

$$
\oint_C\vec E\cdot\dd\vec\ell=-\int_S\frac{\partial\vec B}{\partial t}\cdot\vers n\,\dd A .
$$

This is a new law of nature, not a consequence of the Lorentz force. It does agree with the principle of relativity: a coil moving towards a magnet must show the same current as a magnet moving towards the coil, and what one observer calls magnetic force, the other must call electric.

[Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md) turns the left side into $\int_S(\nabla\times\vec E)\cdot\vers n\,\dd A$. Since the loop is arbitrary, the integrands agree at every point:

$$
\nabla\times\vec E=-\frac{\partial\vec B}{\partial t} .
$$

This is the Maxwell-Faraday equation. It holds in empty space, with or without a wire. The induced field is not conservative: its circulation is not zero, so it isn't the gradient of any potential.

If the loop moves *and* the field changes, the force per unit charge is $\vec E+\vec u\times\vec B$, the two contributions add, and their sum is again $-\dd\Phi/\dd t$.

## Worked example: a loop pulled through a field

A square loop of side $h=10\unit{cm}$ and resistance $R=0.050\unit{\Omega}$ is pulled at $v=2.0\unit{m/s}$ through a region $30\unit{cm}$ wide where $B=0.50\unit{T}$ points into the page. Take $\vers n$ into the page, so that clockwise is the positive sense.

**Entering.** With a length $x$ of the loop inside, $\Phi=Bhx$ and

$$
\mathcal E=-Bhv=-0.50\times0.10\times2.0\unit{V}=-0.10\unit{V} .
$$

The current is $2.0\unit{A}$, anticlockwise. Inside the loop its field points out of the page and opposes the growing flux.

**Fully inside.** The flux stays at $Bh^2=5.0\unit{mWb}$. No emf, no current, although the loop is moving.

**Leaving.** The flux falls, $\mathcal E=+0.10\unit{V}$, and the current runs clockwise, propping up the vanishing flux.

![Top: a square loop moving to the right through a region with field into the page, drawn entering, inside and leaving, with the sense of the induced current. Below: the flux through the loop and the emf against the position of its leading edge, on the same horizontal scale. The emf is minus the slope of the flux and vanishes while the flux is constant.](../../../figures/electromagnetism/induction/loop-through-field-region.svg)

**Energy.** While entering, the leading side feels a force $F=IhB=2.0\times0.10\times0.50\unit{N}=0.10\unit{N}$ against the motion. Whoever pulls supplies $Fv=0.20\unit{W}$. The heat produced is $I^2R=4.0\times0.050\unit{W}=0.20\unit{W}$, exactly the same. Lenz's rule is energy conservation at work.

## Worked example: fixed and rotating coils

**A field switched off.** A coil of $200$ turns and area $10\unit{cm^2}$ faces a field that falls steadily from $0.30\unit{T}$ to zero in $20\unit{ms}$. The average emf has magnitude

$$
N\frac{\Delta\Phi}{\Delta t}=200\times\frac{0.30\times1.0\times10^{-3}}{0.020}\unit{V}=3.0\unit{V} .
$$

**A generator.** A coil of $N$ turns and area $A$ rotates with angular velocity $\omega$ in a uniform field. Its flux per turn is $BA\cos\omega t$, so $\mathcal E=NBA\omega\sin\omega t$. With $N=100$, $B=0.20\unit{T}$, $A=100\unit{cm^2}$ and $50$ turns per second, the peak is $63\unit{V}$. It occurs when the flux is *zero*, because that is when the flux changes fastest.

**The field itself.** Let a uniform field $B(t)$ fill a long cylinder. By symmetry the induced $\vec E$ runs in circles round the axis. At radius $r$ inside, $2\pi rE=-\pi r^2\dot B$, so $E=-r\dot B/2$. For $\dot B=0.50\unit{T/s}$ and $r=2.0\unit{cm}$ its size is $5.0\unit{mV/m}$.

## Checks

**Dimensions.** $\mathrm{Wb/s=T\,m^2/s=N\,m/(A\,s)=J/C=V}$.

**Limits.** With $\Phi$ constant the emf vanishes, and with $\partial\vec B/\partial t=0$ we recover the electrostatic result $\nabla\times\vec E=0$. If $R\to\infty$ (a cut in the loop) the emf is still there but no current flows, and moving the loop costs no work.

## Common mistakes and limits

- **"The induced current opposes the field."** It opposes the *change*. When the flux decreases, the induced field is along the original one.
- **Large flux, large emf.** Only the rate of change matters, as the generator shows.
- **Speaking of the voltage between two points.** With a changing flux, $\int\vec E\cdot\dd\vec\ell$ depends on the path, so a voltmeter's reading depends on how its leads are laid.
- **Applying the flux rule when no definite loop of material moves.** In Faraday's rotating disc the circuit slides over the metal; a loop drawn fixed in space has constant flux, yet there is an emf. In such cases go back to $\vec E+\vec u\times\vec B$, which always works.

The flux in the law is the total one, including the part made by the induced current itself.

Faraday discovered induction in 1831, and Joseph Henry found it independently. Emil Lenz gave the rule for the direction in 1834, and Franz Neumann the mathematical form in 1845.

## Connections

The motional half of the law comes from the [Lorentz force](../magnetostatics/lorentz-force.md); the other half extends the [electric field](../electrostatics-in-vacuum/electric-field.md) beyond electrostatics. A circuit's effect on itself and on its neighbours is described by *self-inductance and mutual inductance*, which lead to *magnetic energy*. The equation $\nabla\times\vec E=-\partial\vec B/\partial t$ is one of *Maxwell's equations*. Its partner, in which a changing electric field creates a magnetic one, is the *displacement current*, and the two together make electromagnetic waves possible.
