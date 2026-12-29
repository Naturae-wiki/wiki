---
id: solar-physics/solar-activity-and-heliosphere/heliosphere-and-heliopause
title: The heliosphere, termination shock and heliopause
summary: The bubble the solar wind blows in the interstellar medium and its boundaries as measured by the Voyager spacecraft.
prerequisites: [solar-physics/solar-activity-and-heliosphere/parker-spiral-and-heliospheric-current-sheet]
tags: [solar-physics, heliosphere, solar-wind, interstellar-medium, voyager]
aliases: [eliosfera, eliopausa, shock di terminazione]
references:
  - title: "Observations of the Outer Heliosphere, Heliosheath, and Interstellar Medium"
    author: J. D. Richardson, L. F. Burlaga, H. Elliott et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC9156517/
    license: CC-BY-4.0
    note: Checked shock and heliopause crossings, speeds, temperatures, fields and densities, the energy split at the shock, pickup ions, cosmic rays and heliosheath thickness.
  - title: "Oblique and rippled heliosphere structures from the Interstellar Boundary Explorer"
    author: E. J. Zirnstein, B. L. Shrestha, D. J. McComas et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC9744672/
    license: CC-BY-4.0
    note: Checked the table of Voyager crossing distances and dates and the response of the boundaries to the 2014 rise in wind pressure.
  - title: "Shocks in the Very Local Interstellar Medium"
    author: P. Mostafavi, L. F. Burlaga, I. H. Cairns et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC9085707/
    license: CC-BY-4.0
    note: Checked the Voyager 1 crossing date, the plasma-frequency formula, the density jump explained by pressure balance and the open question of the bow shock.
  - title: "The Heliosphere and Local Interstellar Medium from Neutral Atom Observations at Energies Below 10 keV"
    author: A. Galli, I. I. Baliukin, M. Bzowski et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC9165285/
    license: CC-BY-4.0
    note: Checked interstellar speed (25.9 km/s), temperature (6150 K) and field (0.29 nT), energetic neutral atoms, and the debate on the shape of the tail.
  - title: "Astronomy 2e, The Origin and Fate of Comets and Related Objects"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59869/index.cnxml
    license: CC-BY-4.0
    note: Checked that the Oort cloud, near 50,000 au, lies at the edge of the region of the Sun's gravitational influence.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Turn on a tap over a flat sink. The water spreads in a thin, fast, smooth disc, and at a certain radius it suddenly becomes deep and slow. The solar wind does something similar. It rushes out supersonically past all the planets, and then, far beyond Neptune, it slows abruptly in a shock, because the gas between the stars resists. The shocked wind drifts on, turns, and is swept away downstream.

The region filled by plasma from the Sun is the **heliosphere**. The place where the wind becomes subsonic is the **termination shock**. The surface where solar plasma ends and interstellar plasma begins is the **heliopause**, and the layer between the two is the **heliosheath**. As of 2026 only two working spacecraft, Voyager 1 and Voyager 2, have crossed these boundaries and sent back measurements.

## The medium outside

The Sun moves through a warm, thin, partly ionised cloud. Relative to the Sun, the gas arrives at about $25.9\unit{km/s}$ with a temperature near $6000\unit K$, and it carries a magnetic field estimated at $0.29\unit{nT}$. Roughly two thirds of the atoms are neutral and one third is plasma.

The two parts behave differently. Solar and interstellar plasma are each frozen to their own magnetic field, so to a good approximation they cannot mix, and the interstellar plasma has to flow around. Neutral atoms do not feel the field and many drift straight in. Some of them lose an electron on the way, to sunlight or to a wind proton. The new ion is at once caught by the moving field and becomes a **pickup ion**, with a thermal speed comparable to the speed of the wind. Making pickup ions costs the wind momentum: by the shock it has slowed by about 17 percent.

![Left: the simplest flow model, a source in a uniform stream, cut in a plane containing the direction of motion, with interstellar gas arriving from the left. The solar wind goes straight to the termination shock, then bends back inside the heliopause; interstellar plasma flows around. The Voyager directions are schematic. Right: ion density along a path like that of Voyager 2, for a wind of 5 ions per cubic centimetre at 1 au that doubles at a shock at 84 au. At the heliopause the density rises steeply, because the gas outside is cooler; beyond it the line joins the densities found by the Voyagers near the boundary and 20 au further out.](../../../figures/solar-physics/solar-activity-and-heliosphere/heliosphere-boundaries.svg)

## Why the wind stops where it does

In the supersonic wind nearly all the pressure is ram pressure, $\rho u^2$. At constant speed the density falls as $1/r^2$, so

$$
\rho u^2=P_1\left(\frac{r_1}{r}\right)^2 ,
$$

with $P_1$ the value at $r_1=1\unit{au}$. Follow it through the shock. Mass and momentum conservation read $\rho_1u_1=\rho_2u_2$ and, neglecting the small pressure ahead, $\rho_1u_1^2=p_2+\rho_2u_2^2$. A strong [shock](../../fluid-dynamics/compressible-flow/rankine-hugoniot-relations.md) in a monatomic gas compresses by 4, so $u_2=u_1/4$ and $p_2=\tfrac34\rho_1u_1^2$. Bringing the slow flow to rest adds about $\tfrac12\rho_2u_2^2=\tfrac18\rho_1u_1^2$. The pressure of the shocked wind is thus $\tfrac78$ of the ram pressure ahead of the shock.

The heliosheath is subsonic, so its pressure is nearly uniform, and at the heliopause it must equal the interstellar pressure $P_\text{IS}$. Hence

$$
r_\text{TS}\approx r_1\sqrt{\frac{7P_1}{8P_\text{IS}}} .
$$

A shock too far out would have too little pressure behind it, and the outside gas would push it back in.

The interstellar pressure can be estimated from what the Voyagers found just outside. A field of $0.4$ to $0.7\unit{nT}$ has $B^2/2\mu_0=0.06$ to $0.19\unit{pPa}$, and plasma with $4\times10^4$ ions per cubic metre at $30\,000$ to $50\,000\unit K$ has $2nk_BT=0.03$ to $0.06\unit{pPa}$. Take $P_\text{IS}=0.2\unit{pPa}$, between the totals at the two crossings. A wind with $5\times10^6\unit{m^{-3}}$ at $400\unit{km/s}$ gives $P_1=1.34\unit{nPa}$, and

$$
r_\text{TS}\approx1\unit{au}\times\sqrt{\frac{0.875\times1.34\times10^{-9}}{2\times10^{-13}}}=77\unit{au}.
$$

The real values are 84 and $94\unit{au}$. Because of the square root, an uncertain pressure does little harm. The formula also says that the boundaries breathe: in equilibrium, a 50 percent rise in ram pressure moves the shock out by $\sqrt{1.5}$, or 22 percent. Such a rise did happen in late 2014. Signals need years to cross these distances, though, and equilibrium is never quite reached.

## What the Voyagers met

| | Voyager 1 | Voyager 2 |
|---|---|---|
| Termination shock | $94.0\unit{au}$, December 2004 | $83.7\unit{au}$, August 2007 |
| Heliopause | $121.6\unit{au}$, August 2012 | $119.0\unit{au}$, November 2018 |
| Heliosheath thickness | $28\unit{au}$ | $35\unit{au}$ |

The southern shock was $10\unit{au}$ closer. Changes in the wind explain only 2 or 3 of these; the rest is attributed to a tilted interstellar field that presses harder on the south.

**Energy at the shock.** Voyager 2, whose plasma instrument still worked, saw the speed halve. Take $310\unit{km/s}$ before and $155\unit{km/s}$ after. Each proton loses

$$
\tfrac12m_p(u_1^2-u_2^2)=6.0\times10^{-17}\unit J .
$$

If this went into the enthalpy $\tfrac52k_BT$ of the protons, they would heat by $1.7\times10^6\unit K$. The instrument found only about $10^5\unit K$. The missing energy went mostly to the pickup ions, too few and too hot for the detector: they took about 65 percent, against 20 for the ordinary protons and 15 for more energetic particles.

A compression of 2 is also well short of 4. For a gas with $\gamma=\tfrac53$ the ratio is $4M^2/(M^2+3)$, so $M=\sqrt3=1.7$: with hot pickup ions raising the speed of sound, the shock is weak.

**How to recognise the heliopause.** At both crossings the particles accelerated in the heliosphere disappeared, galactic [cosmic rays](../../astrophysics/high-energy-astrophysics/cosmic-rays.md) jumped to a higher level, and the magnetic field became stronger. The expected change in the field's *direction* was not seen, and for Voyager 1, with no plasma instrument, this left room for doubt. The proof came from oscillations of the electrons, whose frequency depends on density alone:

$$
f_p=8980\sqrt{n}\unit{Hz},\qquad n\ \text{in}\ \mathrm{cm^{-3}} .
$$

Close to the heliopause $1.8\unit{kHz}$ gives $n=0.04\unit{cm^{-3}}$, nearly 30 times the heliosheath density in the figure, and about $20\unit{au}$ further out $n$ has grown to $0.12\unit{cm^{-3}}$. The jump is a consequence of pressure balance: the two sides push equally, and the interstellar side is much cooler, so it must be denser.

## Shape, tail and bow

Outside the Voyager paths the heliosphere is studied through *energetic neutral atoms*. A fast ion that takes an electron from a slow atom flies off in a straight line, free of the field, and some reach the Earth. The IBEX satellite has mapped them since 2008.

They show boundaries that are uneven and lopsided, but do not settle the shape of the tail. Some models give a long comet-like tail, others two short lobes. Models also make the heliosheath nearly twice as thick as the 28 and 35 au observed, a sign that some physics is missing.

A *bow shock* should form in front only if the Sun moves faster than waves can travel in the interstellar plasma. With $B=0.29\unit{nT}$ and $0.08$ protons per cubic centimetre, a middle value of those above, the Alfvén speed is $22\unit{km/s}$ and the sound speed $13\unit{km/s}$. The fastest magnetosonic wave has $\sqrt{22^2+13^2}\approx26\unit{km/s}$, just the speed of the flow. The outcome therefore depends on poorly known numbers. Data from IBEX suggest a gentle *bow wave*, but the question is open.

## Checks

- **No interstellar pressure.** For $P_\text{IS}\to0$, $r_\text{TS}\to\infty$: the wind would expand for ever.
- **Voyager's speed.** From $94.0$ to $121.6\unit{au}$ in $7.7$ years is $3.6\unit{au}$ a year, or $17\unit{km/s}$, right for a probe coasting away from the Sun.

## Common mistakes and limits

- **"Voyager has left the Solar System."** It has left the Sun's *plasma*. The Sun's gravity dominates much further out, to the distant comets of the Oort cloud.
- **"The heliopause is a wall."** Neutral atoms, cosmic rays and dust cross it, and disturbances from the Sun pass through and are felt outside.
- **"Interstellar space is emptier than the wind."** Near the Earth the wind is denser, but beyond about $11\unit{au}$ it is thinner than the plasma outside the heliopause.
- **Taking the half-body picture literally.** It ignores magnetic fields, neutral atoms and the changing wind.

## Connections

This is where the [Parker spiral](parker-spiral-and-heliospheric-current-sheet.md) ends, wound almost into circles and compressed against the heliopause. The heliosphere shields the planets from part of the galactic cosmic rays, and more so when the Sun is active, which is why isotopes made by cosmic rays record [past solar activity](../solar-magnetism/grand-minima-and-long-term-solar-activity.md). Other stars with winds blow similar bubbles, called *astrospheres*.
