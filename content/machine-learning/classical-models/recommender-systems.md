---
id: machine-learning/classical-models/recommender-systems
title: Recommender systems
summary: Predicting what someone will like from the ratings of others, by neighbours and matrix factorisation.
prerequisites: [machine-learning/learning-foundations/gradient-descent, machine-learning/classical-models/k-nearest-neighbours]
tags: [machine-learning, collaborative-filtering, matrix-factorisation]
aliases: [sistemi di raccomandazione, filtraggio collaborativo, collaborative filtering]
references:
  - title: "Dive into Deep Learning: Matrix Factorization"
    author: Zhang et al.
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_recommender-systems/mf.md
    license: CC-BY-SA-4.0
    note: Checked the factor model, the bias terms and the regularised squared loss over known ratings.
  - title: "Dive into Deep Learning: Overview of Recommender Systems"
    author: Zhang et al.
    url: https://github.com/d2l-ai/d2l-en/blob/master/chapter_recommender-systems/recsys-intro.md
    license: CC-BY-SA-4.0
    note: Checked neighbour-based and model-based collaborative filtering, implicit feedback and cold start.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A shop or a film service knows a little about each customer: a few items bought, watched or rated. It wants to guess how the same customer would rate everything else. Collaborative filtering makes the guess from the behaviour of other people, without looking at what the items are. If two people have agreed on many films, the opinion of one is evidence about the other. The data form a large table with one row per user and one column per item, mostly empty, and the task is to fill the gaps.

## The rating matrix

Let $r_{ui}$ be the rating of user $u$ for item $i$, and let $\mathcal K$ be the set of pairs $(u, i)$ for which it is known. A prediction is written $\hat r_{ui}$. The example used on this page is invented: four people have rated four films from 1 to 5, and Ann has not seen the fourth.

| | Film 1 | Film 2 | Film 3 | Film 4 |
|---|---|---|---|---|
| Ann | 5 | 4 | 1 | ? |
| Bob | 4 | 5 | 2 | 1 |
| Cleo | 1 | 2 | 5 | 4 |
| Dan | 2 | 1 | 4 | 5 |

The empty cell is missing, not zero. Treating it as a rating of 0 would tell the method that Ann hates the film.

## Prediction from neighbours

The first method is [k-nearest neighbours](k-nearest-neighbours.md) applied to rows of the table. Two adjustments are needed. People use the scale differently, so subtract from each rating the mean $\bar r_u$ of its user. And rows have gaps, so compare two users on the set $I_{uv}$ of items both have rated. A common similarity is the cosine of the angle between the centred rows:

$$
s_{uv} = \frac{\sum_{i \in I_{uv}} (r_{ui} - \bar r_u)(r_{vi} - \bar r_v)}{\sqrt{\sum_{i \in I_{uv}} (r_{ui} - \bar r_u)^2}\,\sqrt{\sum_{i \in I_{uv}} (r_{vi} - \bar r_v)^2}}
$$

It lies between $-1$, opposite tastes, and $1$, the same pattern of preferences. It is undefined when one of the two users has rated every shared item exactly at their own mean, because a length is then zero. The prediction is the user's own mean plus a weighted average of how far the neighbours $v$ who rated item $i$ departed from theirs:

$$
\hat r_{ui} = \bar r_u + \frac{\sum_v s_{uv}\,(r_{vi} - \bar r_v)}{\sum_v |s_{uv}|}
$$

**Example.** Ann's mean is $10/3$ and her centred ratings are $(5/3,\ 2/3,\ -7/3)$. The other three have mean 3, and on the first three films their centred ratings are $(1, 2, -1)$ for Bob, $(-2, -1, 2)$ for Cleo and $(-1, -2, 1)$ for Dan. For Bob the numerator is $5/3 + 4/3 + 7/3 = 16/3$ and the lengths are $\sqrt{78}/3$ and $\sqrt 6$, so the similarity is $0.740$. Dan's row is the negative of Bob's, giving $-0.740$, and Cleo's similarity is $-0.981$.

On film 4 the departures from the mean are $-2$ for Bob, $+1$ for Cleo and $+2$ for Dan. With all three as neighbours,

$$
\hat r = \frac{10}{3} + \frac{0.740(-2) - 0.981(1) - 0.740(2)}{0.740 + 0.981 + 0.740} = 3.33 - 1.60 = 1.73
$$

Ann is predicted to dislike the film. Cleo and Dan contribute although they disagree with her: a reliable opposite is as informative as a friend. Many systems nevertheless keep positive similarities alone, since strong opposites are less dependable when few items are shared.

The same calculation can be done between columns, comparing items instead of users.

## Matrix factorisation

Neighbours work poorly when most pairs of users have few items in common. The second method assumes that a small number $k$ of hidden factors explain the ratings. Give each user a vector $p_u$ and each item a vector $q_i$, both with $k$ components, and predict

$$
\hat r_{ui} = \mu + b_u + c_i + p_u \cdot q_i
$$

where $\mu$ is the mean of the known ratings, $b_u$ says how generous the user is and $c_i$ how well liked the item is. A component of $q_i$ might correspond to how much action a film contains, and the same component of $p_u$ to how much the user enjoys it. Nobody supplies these meanings, and learnt factors often have none that can be named.

The saving is large. For $100\,000$ users, $10\,000$ items and $k = 50$, the vectors contain $50 \times 110\,000 = 5.5$ million numbers, while the table has $10^9$ cells. A user who shares no item with Ann can still help her prediction, by improving the item vectors that hers is multiplied with.

The parameters minimise the squared error on the known cells plus a penalty on size, which limits [overfitting](../learning-foundations/overfitting-and-regularisation.md):

$$
\frac12 \sum_{(u,i) \in \mathcal K} \left[ (r_{ui} - \hat r_{ui})^2 + \lambda\left(|p_u|^2 + |q_i|^2 + b_u^2 + c_i^2\right) \right]
$$

Take one known rating and let $e = r_{ui} - \hat r_{ui}$. The derivative of its term with respect to $p_u$ is $-e\,q_i + \lambda p_u$, and with respect to $q_i$ it is $-e\,p_u + \lambda q_i$. Stochastic [gradient descent](../learning-foundations/gradient-descent.md) with rate $\eta$ moves against both, using the old values on the right:

$$
p_u \leftarrow p_u + \eta\,(e\,q_i - \lambda p_u), \qquad q_i \leftarrow q_i + \eta\,(e\,p_u - \lambda q_i)
$$

**One step by hand.** Leave out $\mu$ and the biases. Let $p = (1, 0.5)$, $q = (1, 2)$, the true rating $4$, and $\eta = \lambda = 0.1$. The prediction is $1 + 1 = 2$, so $e = 2$. The new vectors are $p = (1 + 0.1(2 - 0.1),\ 0.5 + 0.1(4 - 0.05)) = (1.19,\ 0.895)$ and $q = (1 + 0.1(2 - 0.1),\ 2 + 0.1(1 - 0.2)) = (1.19,\ 2.08)$. The new prediction is $1.416 + 1.862 = 3.278$, much closer to 4.

## The example, factorised

The program fits the small table with a single factor and the overall mean, without biases.

```python
import random
ratings = {"Ann": [5, 4, 1, None], "Bob": [4, 5, 2, 1],
           "Cleo": [1, 2, 5, 4], "Dan": [2, 1, 4, 5]}

def factorise(ratings, k=1, rate=0.02, lam=0.05, sweeps=3000):
    rng = random.Random(1)
    known = [(u, i, r) for u in ratings for i, r in enumerate(ratings[u]) if r]
    mean = sum(r for _, _, r in known) / len(known)
    P = {u: [rng.gauss(0, 0.1) for _ in range(k)] for u in ratings}
    Q = [[rng.gauss(0, 0.1) for _ in range(k)] for _ in range(4)]
    for _ in range(sweeps):
        rng.shuffle(known)
        for u, i, r in known:
            e = r - mean - sum(a * b for a, b in zip(P[u], Q[i]))
            for f in range(k):
                p, q = P[u][f], Q[i][f]
                P[u][f] += rate * (e * q - lam * p)
                Q[i][f] += rate * (e * p - lam * q)
    return {u: [mean + sum(a * b for a, b in zip(P[u], q)) for q in Q] for u in P}

for user, row in factorise(ratings).items():
    print(user, [round(x, 1) for x in row])
```

```output
Ann [4.7, 4.6, 1.5, 1.3]
Bob [4.5, 4.5, 1.6, 1.5]
Cleo [1.7, 1.7, 4.5, 4.6]
Dan [1.7, 1.7, 4.5, 4.7]
```

The gap in Ann's row is filled with $1.3$. The two methods agree on the direction and differ in the amount. One factor is enough to separate two groups of taste, but it smooths over details: Bob preferred film 2 to film 1, and the model predicts nearly the same for both.

![The known ratings on the left and the one-factor predictions on the right: the factor of each person and film is printed beside its row and column, and equal signs of the two factors give a prediction above the mean. The heavy box marks the cell that was missing.](../../../figures/machine-learning/classical-models/rating-matrix-factorised.svg)

## Judging a recommender

Hide some known ratings, fit on the rest, and measure the error on the hidden ones, commonly as the root mean squared error. Always compare with a simple baseline such as the user's mean or the item's mean. When the product shows a ranked list, the quality of the first few places matters more than the average error, and ranking measures are preferable. If the system will predict the future, hide the latest ratings and not random ones.

Known ratings are not a random sample. People tend to rate what they chose to watch, so error on hidden ratings can be a poor guide to items they would not have chosen. Recommendations also change later data, because users can only react to what they are shown.

## Common mistakes and limits

A new user or item with no ratings has no neighbours and no trained vector. This is the cold start problem. Usual answers are popular items, a few questions at registration, or features of the item such as genre and author.

Many systems record clicks or purchases rather than ratings. In such implicit feedback an absence may mean dislike or simply that the item was never seen. Fitting the observed ones alone would be useless, since predicting 1 everywhere has zero error, so unobserved pairs must enter with a low weight or by sampling.

Finally, the factors are not unique. Rotating all user and item vectors by the same rotation leaves every product $p_u \cdot q_i$ unchanged, so two runs may give different factors and equal predictions. [Word embeddings](../neural-networks/word-embeddings.md) use the same idea of learning vectors whose products explain a table of observations.
