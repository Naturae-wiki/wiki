---
id: zoology/animal-behaviour/optimal-foraging
title: "Optimal foraging"
summary: "What to eat and when to leave a patch: the marginal value theorem and tests with real animals."
prerequisites: [zoology/animal-behaviour/proximate-and-ultimate-causes-of-behaviour]
tags: [foraging, optimality-models, marginal-value-theorem, behavioural-ecology]
aliases: ["foraggiamento ottimale", "teorema del valore marginale", "teoria dell'approvvigionamento ottimale"]
references:
  - title: "Marginal value theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Marginal_value_theorem"
    license: "CC-BY-SA-4.0"
    note: "Checked: Charnov 1976, statement and assumptions; great tits (Cowie 1977); armadillos and guinea pigs; dung flies, 40 min predicted and 36 observed; criticisms."
  - title: "Social resource foraging is guided by the principles of the Marginal Value Theorem"
    author: "Courtney Turrin, Nicholas A. Fagan, Olga Dal Monte, Steve W. C. Chang"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC5596022/"
    license: "CC-BY-4.0"
    note: "Checked: statement of the theorem; three macaques stayed longer when travel time was longer, but with a flatter slope than predicted; systematic bias in many tests."
  - title: "Biology 2e, Behavioral Biology: Proximate and Ultimate Causes of Behavior"
    author: "Mary Ann Clark, Matthew Douglas, Jung Choi"
    url: "https://github.com/openstax/osbooks-biology-bundle/blob/d2779c2edfb435e75047325434fe2fe93d5aa120/modules/m66699/index.cnxml"
    license: "CC-BY-4.0"
    note: "Checked: definition of foraging and of optimal foraging behaviour."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Anyone who has picked berries knows the problem. The first handfuls from a bush come quickly, the last ones slowly. At some point it is better to walk to the next bush, although this one is not empty. When exactly? A bird searching a pine cone for insects faces the same question, and so does a bee on a flower head.

**Foraging** is searching for food and exploiting it. Optimal foraging theory asks which behaviour would bring the greatest return, and compares the answer with what animals do. It is a tool for the question of *function*, one of the [four questions about behaviour](proximate-and-ultimate-causes-of-behaviour.md). The picture to keep in mind is a shopkeeper who counts not only the income but also the time it costs, including the income lost elsewhere.

## The parts of an optimality model

Every model of this kind has three parts, and each is a hypothesis.

1. **A decision**: which prey to accept, or how long to stay.
2. **A currency**: what is maximised. The usual choice is the long-term rate of energy intake, $R = \text{energy gained}/\text{total time}$, in $\mathrm{J/s}$. The assumption is that a higher rate has, on average, meant more descendants.
3. **Constraints**: what the animal cannot change, such as its speed, the time to open a shell or what it is able to recognise.

The animal need not calculate. If inherited differences in foraging rules affect survival and reproduction, selection favours rules that do well under usual conditions.

## When to leave a patch: the marginal value theorem

Food often occurs in **patches**: bushes, flower heads, shoals. Let $\tau$ be the mean travel time between patches and $g(t)$ the food obtained after a time $t$ in one. The patch is being depleted, so $g$ rises ever more slowly: $g'' < 0$. If all patches are alike, each cycle of travel and search takes $\tau + t$ and the rate of intake is

$$
R(t) = \frac{g(t)}{\tau + t} .
$$

At the maximum the derivative is zero:

$$
\frac{\dd R}{\dd t} = \frac{g'(t)(\tau + t) - g(t)}{(\tau + t)^2} = 0
\quad\Rightarrow\quad
g'(t^*) = \frac{g(t^*)}{\tau + t^*} = R(t^*) .
$$

It is a maximum because the numerator has derivative $g''(t)(\tau + t) < 0$: it falls steadily, so $R$ rises before $t^*$ and falls after it. This is the **marginal value theorem**, proposed by Eric Charnov in 1976: *leave when the rate of gain in the patch has fallen to the average rate for the whole habitat*, travel included.

There is a graphical form. Plot $g$ against time in the patch, and mark $\tau$ to the left of the origin. The slope of a line from that mark to a point of the curve is $R$. The steepest such line that still touches the curve is the tangent, and it touches at $t^*$. Moving the mark to the left makes the tangent flatter and moves the contact to the right. Hence the main prediction: **the longer the journey, the longer the stay**, and the more thoroughly each patch is used.

If patches differ, the same rule applies to each: leave every patch when its own rate has fallen to the common value $R$ of the habitat. Patches that differ only in how much they hold are then kept longer the richer they are, but all are left at the same *final* rate.

## Worked example: a bird and its larvae

Suppose, with invented numbers, that a patch holds $G = 24$ larvae and that a bird finds each remaining one with the same probability per second, so that

$$
g(t) = G\,(1 - e^{-t/T}), \qquad T = 40\unit{s}.
$$

Put $u = t^*/T$. The theorem requires $\dfrac{G}{T}e^{-u} = \dfrac{G(1 - e^{-u})}{\tau + uT}$. Multiplying by $(\tau + uT)\,e^{u}/G$ gives

$$
e^{u} = 1 + u + \frac{\tau}{T} .
$$

$G$ has dropped out: if all patches become richer in the same proportion, the best time does not change. The equation is solved numerically.

- **Near patches**, $\tau = 20\unit{s}$: $u = 0.858$, so $t^* = 34\unit{s}$. The bird takes $13.8$ larvae, or 58%, at a rate of $0.254$ per second.
- **Distant patches**, $\tau = 80\unit{s}$: $t^* = 60\unit{s}$. It takes $18.7$ larvae, or 78%, at $0.133$ per second.

Travel is four times as long, but the stay is less than twice as long. The peak is also broad: with $\tau = 20\unit{s}$ a stay of $24\unit{s}$ or $45\unit{s}$ still gives over 96% of the best rate. Selection against small errors is weak, and an observer needs many data to detect them.

**Two kinds of patch.** Let half of the patches hold 24 larvae and half 12, with $\tau = 20\unit{s}$. The best rate is $0.200$ per second. The bird should stay $44\unit{s}$ in rich patches and $16\unit{s}$ in poor ones, and leave $8.0$ larvae behind in both.

**Limiting case.** For $\tau \ll T$, expanding $e^u \approx 1 + u + u^2/2$ gives $t^* \approx \sqrt{2\tau T}$. As $\tau \to 0$ the stay tends to zero: if moving costs nothing, one should take only the easiest item everywhere.

![Left: larvae found against time in the patch (black curve). Tangents drawn from travel times of 20 s (solid) and 80 s (dashed), marked to the left of the origin, touch the curve at 34 s and 60 s: the longer journey goes with the longer stay. Right: rate of intake against encounters with the better prey. Below 0.067 encounters per second taking both kinds (dashed) is better, above it taking the better kind only (solid).](../../../figures/zoology/animal-behaviour/marginal-value-and-prey-choice.svg)

## What to eat: the prey model

A predator meets two kinds of prey while searching. Kind $i$ gives energy $E_i$, takes a **handling time** $h_i$ to catch and eat, and is met $\lambda_i$ times per second of search. Number them so that kind 1 has the greater **profitability**, $E_1/h_1 > E_2/h_2$. In a search time $T_s$ a predator that takes only kind 1 gains $\lambda_1 E_1 T_s$ and spends $T_s + \lambda_1 h_1 T_s$, so

$$
R_1 = \frac{\lambda_1 E_1}{1 + \lambda_1 h_1}, \qquad
R_{12} = \frac{\lambda_1 E_1 + \lambda_2 E_2}{1 + \lambda_1 h_1 + \lambda_2 h_2}
$$

for the specialist and for one that takes both. $R_{12}$ is an average of $R_1$ and $E_2/h_2$, with weights $1 + \lambda_1 h_1$ and $\lambda_2 h_2$. It therefore exceeds $R_1$ exactly when

$$
\frac{E_2}{h_2} > R_1 .
$$

In words: accept the poorer item if eating it pays better than going on searching. Three predictions follow. The better prey is always taken. The poorer kind is either always taken or never. And the choice depends on how common the *better* prey is, not on $\lambda_2$.

Let $E_1 = 100\unit{J}$, $h_1 = 10\unit{s}$, $E_2 = 20\unit{J}$, $h_2 = 5\unit{s}$ and $\lambda_2 = 0.1\unit{s^{-1}}$. The profitabilities are $10$ and $4\unit{J/s}$. With $\lambda_1 = 0.02\unit{s^{-1}}$, $R_1 = 1.67\unit{J/s}$ and $R_{12} = 2.35\unit{J/s}$: take both. With $\lambda_1 = 0.1\unit{s^{-1}}$, $R_1 = 5.0$ and $R_{12} = 4.8\unit{J/s}$: ignore the poorer kind, however abundant. The switch comes at $R_1 = 4\unit{J/s}$, that is $\lambda_1 = 1/15 = 0.067\unit{s^{-1}}$.

## Tests with real animals

**Great tits** (*Parus major*). Richard Cowie, in 1977, let birds search patches in two environments that differed in the distance between patches. They stayed longer where the patches were farther apart, as predicted.

**Dung flies.** The theorem applies to any gain with diminishing returns. A male that goes on copulating fertilises more eggs, but ever more slowly, while other females are to be found elsewhere. The model predicted about 40 minutes; the observed mean was about 36.

**Armadillos and guinea pigs.** Both followed the prediction qualitatively, but used each patch more than the optimum.

**Macaques.** Three rhesus macaques (*Macaca mulatta*) could look at pictures of faces and pass to the next after a delay. They looked longer when the delay was longer, but the effect was weaker than calculated.

**Diet.** Birds offered large and small prey in the laboratory become selective when large prey is frequent, but usually still take a small item now and then. The all-or-nothing rule is thus only approximate. Errors of recognition and sampling of the alternatives are possible reasons.

The common result is that the *direction* of the predictions is often right, and the exact values often are not.

## Common mistakes and limits

- **"Leave when the patch is empty."** The optimum leaves food behind.
- **"Leave when the rate falls below the average *in the patch*."** The comparison is with the habitat, travel included.
- **"A failed prediction shows that animals are badly adapted."** It shows that some part of the model is wrong: currency, constraint or assumed knowledge. The opposite danger is to keep adjusting the model until it fits; a changed model needs a new test.
- **"Animals maximise energy."** They also avoid predators, need particular nutrients and look for mates. A small bird facing a cold night may do best by reducing the risk of starving, not by raising the mean intake.
- The simple theorem assumes that the animal knows the average rate. In reality it must estimate it, and gathering information takes time.

## Connections

The page develops the cost–benefit reasoning introduced with the [ultimate causes of behaviour](proximate-and-ultimate-causes-of-behaviour.md). Here the best choice does not depend on what others do; when it does, as with competitors in the same patch, *evolutionary game theory* is needed. Handling time returns in *ecology*, in the response of predators to the density of their prey, and *mating systems and parental care* applies the same accounting to time spent on the young.
