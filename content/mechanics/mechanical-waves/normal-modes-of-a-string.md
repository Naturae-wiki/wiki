---
id: mechanics/mechanical-waves/normal-modes-of-a-string
title: "Normal modes of a string"
summary: "Harmonics of a string fixed at both ends and the general solution as a Fourier series."
prerequisites: [mechanics/mechanical-waves/standing-waves, analysis/fourier-analysis-and-transforms/fourier-series]
tags: [waves, standing-waves, normal-modes, fourier]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 6, sections \"Standing waves\" and \"Standing-wave patterns of air columns\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 14.4 \"Sound Interference and Resonance\"."
aliases: [modi normali di una corda, modi normali di vibrazione di una corda]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Pluck a guitar string and it gives a definite note. Yet a pluck is a sudden, shapeless event: nothing in it mentions a frequency. The note comes from the string's two fixed ends, which allow only certain patterns of vibration, those that fit a whole number of loops between them. These patterns are the **normal modes** of the string. In a normal mode every point oscillates at the same frequency and passes through its rest position at the same moment. Every other motion, however complicated, is a sum of normal modes. This page finds the modes, shows how to split any motion into them, and works out what a plucked string contains.

## Which waves fit

Let the string have length $L$, in metres, and be fixed at $x = 0$ and $x = L$. Its transverse displacement $y(x, t)$ obeys the wave equation with speed $v = \sqrt{T/\mu}$, where $T$ is the tension in newtons and $\mu$ the mass per unit length in $\mathrm{kg/m}$ ([waves on a string](waves-on-a-string.md)).

A normal mode is a [standing wave](standing-waves.md), a fixed shape times an oscillation in time. The general shape with wavenumber $k$ is $A\sin kx + B\cos kx$, and its angular frequency is $\omega = vk$.

- At $x = 0$ the shape has the value $B$. The string is fixed there, so $B = 0$.
- At $x = L$ the shape has the value $A\sin kL$. This must also vanish. Since $A = 0$ would mean no motion at all, $\sin kL = 0$, so $kL$ is a multiple of $\pi$.

The allowed wavenumbers and wavelengths are therefore

$$
k_n = \frac{n\pi}{L}, \qquad \lambda_n = \frac{2\pi}{k_n} = \frac{2L}{n}, \qquad n = 1, 2, 3, \dots
$$

A whole number $n$ of half wavelengths fits in the string. The value $n = 0$ gives a string at rest, and a negative $n$ only repeats the shape of the positive one with the sign reversed.

## Frequencies and harmonics

Since $f = v/\lambda$, the mode frequencies are

$$
f_n = \frac{nv}{2L} = \frac{n}{2L}\sqrt{\frac{T}{\mu}} = n f_1 .
$$

The mode $n = 1$ is the **fundamental**, or first harmonic; $f_2$, $f_3$ and so on are the second and third **harmonics**. The word *overtone* counts only the frequencies above the fundamental, so the first overtone is the second harmonic. Mode $n$ has $n$ loops and $n - 1$ nodes between the ends.

![The first four normal modes of a string fixed at both ends, with frequencies $f_1$, $2f_1$, $3f_1$, $4f_1$.](../../../figures/mechanics/mechanical-waves/string-modes.svg)

The formula shows the three ways to change a note: shorten $L$ by pressing the string on a fret, raise $T$ with the tuning peg, or choose a string with a different $\mu$.

**Check.** $\sqrt{T/\mu}$ is a speed, so $v/L$ has units $(\mathrm{m/s})/\mathrm m = \mathrm{Hz}$. As $L \to \infty$ the spacing $f_1 = v/2L$ between modes goes to zero: on an endless string every frequency is allowed again.

## Any motion is a sum of modes

The wave equation is linear, so modes can be added, each with its own amplitude and phase:

$$
y(x, t) = \sum_{n=1}^{\infty}\sin\frac{n\pi x}{L}\left(a_n\cos\omega_nt + b_n\sin\omega_nt\right), \qquad \omega_n = \frac{n\pi v}{L} .
$$

At $t = 0$ this reads $y(x, 0) = \sum a_n\sin(n\pi x/L)$, a [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) of sines. To isolate one coefficient, multiply by $\sin(m\pi x/L)$ and integrate over the string. The product of two different modes integrates to zero, and the square of a mode integrates to $L/2$, so only the term $n = m$ survives:

$$
a_n = \frac2L\int_0^L y(x, 0)\sin\frac{n\pi x}{L}\,\dd x, \qquad
b_n = \frac{2}{\omega_nL}\int_0^L \left.\frac{\partial y}{\partial t}\right|_{t=0}\sin\frac{n\pi x}{L}\,\dd x .
$$

The second formula follows in the same way from the velocity at $t = 0$, whose coefficients are $\omega_nb_n$. The initial shape and the initial velocity fix everything that happens later. Because all the $f_n$ are multiples of $f_1$, the whole motion repeats after the time $1/f_1$, whatever its shape.

## The plucked string

Pull the string aside by $h$ at the point $x = d$ and let go. The starting shape is a triangle and the starting velocity is zero, so every $b_n = 0$. The triangle is $hx/d$ up to $d$ and $h(L - x)/(L - d)$ beyond it. Integrating by parts twice leaves only a contribution from the corner, where the slope jumps by $-h/d - h/(L - d) = -hL/[d(L - d)]$:

$$
a_n = \frac2L\left(\frac{L}{n\pi}\right)^2\frac{hL}{d(L - d)}\sin\frac{n\pi d}{L}
= \frac{2hL^2}{n^2\pi^2\,d\,(L - d)}\,\sin\frac{n\pi d}{L} .
$$

Two features stand out. The factor $1/n^2$ makes high harmonics weak. The sine vanishes for any mode that has a node at the plucking point: *a pluck cannot excite a mode where that mode does not move*.

![Left: a string plucked at one fifth of its length (thin line) and its first three modes; their sum (thick line) already follows the shape closely, except at the corner. Right: sizes of the harmonics relative to the first. Plucking at the midpoint removes all even harmonics; plucking at one fifth removes the fifth and strengthens the second and third.](../../../figures/mechanics/mechanical-waves/plucked-string-harmonics.svg)

A string plucked at its middle has only odd harmonics. Plucked closer to an end it has relatively stronger high harmonics, which is why a guitar sounds brighter near the bridge. The mix of harmonics is a large part of an instrument's **timbre**.

## Worked example: a guitar string

A string with $L = 0.648\unit{m}$ and $v = 427.2\unit{m/s}$ has $f_1 = 427.2/(2\times0.648) = 329.6\unit{Hz}$. Its next harmonics lie at $659.2$, $988.8$ and $1318.4\unit{Hz}$. Pressing it at the twelfth fret halves $L$ and doubles $f_1$ to $659.2\unit{Hz}$, one octave higher.

Pluck it with $h = 3.0\unit{mm}$ at $d = L/5$. Then $d(L - d) = 0.16\,L^2$, and

$$
a_n = \frac{2\times3.0\unit{mm}}{0.16\,\pi^2n^2}\sin\frac{n\pi}{5}
\quad\Rightarrow\quad a_1 = 2.23\unit{mm},\; a_2 = 0.90\unit{mm},\; a_3 = 0.40\unit{mm},\; a_4 = 0.14\unit{mm},\; a_5 = 0 .
$$

Plucked at the middle instead, the string has $a_1 = 2.43\unit{mm}$, $a_2 = 0$ and $a_3 = -0.27\unit{mm}$.

**Where the energy goes.** Mode $n$ stores the energy $E_n = \frac14\mu L\omega_n^2a_n^2$. Since $\omega_n^2 \propto n^2$, high harmonics hold more energy than their small amplitudes suggest. For the pluck at $L/5$ the fundamental has $44\,\%$ of the total and the second harmonic $29\,\%$; for the pluck at the middle the fundamental has $81\,\%$. The energies add with no cross terms, because the products of different modes integrate to zero along the string.

## Limits and common mistakes

- **Real strings are slightly stiff.** Bending raises high modes a little more than low ones, so the overtones are not exact multiples of $f_1$. The effect is audible in a piano.
- **Real strings lose energy**, usually faster at high frequency, so the timbre mellows as the note fades.
- **Counting nodes.** Mode $n$ has $n + 1$ nodes if the ends are included and $n - 1$ if they are not.
- **Thinking that the string picks one mode.** A pluck excites many at once. To hear one alone, touch the string lightly at a node of that mode: guitarists call the result a harmonic.
- **Assuming every resonator has all harmonics.** In a pipe closed at one end, the closed end is a displacement node and the open end an antinode. An odd number of quarter wavelengths must fit, so $\lambda_n = 4L/n$ with $n$ odd, and only odd harmonics occur.

## Connections

This page adds a second end to the [standing wave](standing-waves.md). A string is also the limit of a chain of many masses joined by springs. A chain of $N$ masses moving sideways has $N$ [normal modes](../oscillations/normal-modes.md), and the string has infinitely many. The method of finding shapes that satisfy the boundary conditions and then adding them is [separation of variables](../../differential-equations/partial-differential-equations/separation-of-variables.md), and it reappears wherever waves are confined, from drums to electrons in atoms.
