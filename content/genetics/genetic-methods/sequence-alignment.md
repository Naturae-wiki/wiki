---
id: genetics/genetic-methods/sequence-alignment
title: "Sequence alignment"
summary: "Comparing two sequences by dynamic programming, scoring matches and gaps, and telling a real similarity from chance."
prerequisites: [genetics/mutation-and-repair/point-mutations]
tags: [genetics, bioinformatics, sequence-alignment, homology, dynamic-programming]
aliases: [allineamento di sequenze, allineamento globale e locale, confronto di sequenze biologiche]
references:
  - title: "Sequence alignment"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sequence_alignment"
    license: "CC-BY-SA-4.0"
    note: "Global and local alignment, Needleman-Wunsch and Smith-Waterman, substitution matrices, affine gap costs, dependence of chance matches on database size and composition."
  - title: "The Construction and Use of Log-Odds Substitution Scores for Multiple Sequence Alignment"
    author: "Stephen F. Altschul, John C. Wootton, Elena Zaslavsky, Yi-Kuo Yu"
    url: "https://doi.org/10.1371/journal.pcbi.1000852"
    license: "CC0-1.0"
    note: "Pairwise scores as log-odds of related against unrelated pairs, units of bits, PAM and BLOSUM families for different divergence, affine gap scores."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two genes that descend from one ancestral gene were once identical. Since then each has collected its own substitutions, insertions and deletions. What we see is the two results, not the events. An **alignment** is a hypothesis about those events: it writes one sequence above the other so that bases derived from the same ancestral base share a column. A column with two different letters stands for at least one substitution. A letter facing a gap stands for an insertion in one lineage or a deletion in the other, and since the two can't be told apart from a pair of sequences, both are called an **indel**.

Two problems follow. Which of the many possible alignments is the best? And is the best one good enough to mean anything? The second is easily forgotten, because the best alignment of two unrelated sequences also exists.

## Scoring an alignment

A **score** adds up points for the columns: positive for a match, negative for a mismatch, more negative for a gap. In this page a match counts $+1$, a mismatch $-1$ and a gapped position $-2$. Gaps cost more because small indels arise less often than substitutions in most sequences.

The number of alignments grows exponentially with length, so they can't be listed. They need not be. The last column of any alignment is a pair of letters, or a letter of the first sequence above a gap, or a letter of the second below one. Remove it, and what remains must be a best alignment of shorter pieces. Let $H(i,j)$ be the best score for the first $i$ letters of $a$ and the first $j$ of $b$, and $s(a_i,b_j)$ the points for a pair. Then

$$H(i,j)=\max\begin{cases}H(i-1,j-1)+s(a_i,b_j)\\ H(i-1,j)-2\\ H(i,j-1)-2\end{cases}$$

with $H(0,0)=0$, $H(i,0)=-2i$ and $H(0,j)=-2j$. The table is filled row by row, and the alignment is read by walking back from the last cell through the choices that produced each value. This is the **Needleman–Wunsch** method, a case of dynamic programming; the page on [edit distance](../../algorithms-and-data-structures/design-techniques/edit-distance-and-sequence-alignment.md) proves its correctness and discusses time and memory.

### Worked example

Take $a=\text{TCGTCTT}$ (rows) and $b=\text{ACTCTT}$ (columns).

| | – | A | C | T | C | T | T |
|---|---|---|---|---|---|---|---|
| **–** | **0** | −2 | −4 | −6 | −8 | −10 | −12 |
| **T** | −2 | **−1** | −3 | −3 | −5 | −7 | −9 |
| **C** | −4 | −3 | **0** | −2 | −2 | −4 | −6 |
| **G** | −6 | −5 | **−2** | −1 | −3 | −3 | −5 |
| **T** | −8 | −7 | −4 | **−1** | −2 | −2 | −2 |
| **C** | −10 | −9 | −6 | −3 | **0** | −2 | −3 |
| **T** | −12 | −11 | −8 | −5 | −2 | **1** | −1 |
| **T** | −14 | −13 | −10 | −7 | −4 | −1 | **2** |

The cell for G and C (row 3, column 2) is the largest of $-3-1$, $0-2$ and $-5-2$, which is $-2$, a gap. The bold cells give the alignment

```text
T C G T C T T
A C - T C T T
```

Check by adding the columns: five matches, one mismatch and one gap make $5-1-2=2$, the value of the last cell.

## Global and local

The method above is **global**: every letter must be placed. That suits two versions of one gene of similar length. Often only a part is shared, for example one domain in two otherwise different proteins. Then we want the best-scoring pair of *segments*. Add a fourth option, 0, to the maximum, set the borders to 0, and start the walk back from the largest cell anywhere until a 0 is met. A zero means that whatever came before does more harm than good and is dropped. This is **Smith–Waterman** local alignment. In the example it keeps TCTT against TCTT, with score 4.

## Better scores

**Gaps.** A single event can remove many bases, so one gap of six is more plausible than six separate gaps. **Affine** gap costs express this: a larger price $d$ to open a gap and a smaller price $e$ for each further position, $d+e(g-1)$ for length $g$. If the gap falls in a coding sequence, lengths divisible by 3 are favoured by selection, since the others shift the [reading frame](../mutation-and-repair/point-mutations.md).

**Pairs.** Not all replacements are equally likely. The best justified points compare two explanations of a column:

$$s(x,y)=\frac1\lambda\ln\frac{q_{xy}}{p_x\,p_y}.$$

Here $q_{xy}$ is the frequency of the pair in correct alignments of related sequences, $p_x$ and $p_y$ are the frequencies of the letters, and $\lambda$ sets the scale. The score is positive when the pair is more frequent among relatives than by chance. For proteins, exchanges between similar amino acids can thus score above zero. The PAM and BLOSUM families of tables are made for different degrees of divergence: no single table suits all comparisons.

**What our simple score assumes.** Turn the formula round: $q_{xy}=p_xp_y\,e^{\lambda s(x,y)}$. The $q$ must add up to 1. With four equally frequent bases, a random pair matches with probability $\tfrac14$, so

$$\tfrac14e^{\lambda}+\tfrac34e^{-\lambda}=1 .$$

With $z=e^\lambda$ this is $z^2-4z+3=0$, so $z=3$ (the root $z=1$ means $\lambda=0$, no information). Hence $\lambda=\ln3$, and matches make up $\tfrac14\times3=75\%$ of the related pairs. The choice $+1/-1$ is tuned to sequences about 75% identical, whether or not its user knows it.

## Is the similarity real?

Compare two unrelated random sequences of lengths $m$ and $n$. What local score arises by chance? For alignments without gaps, scored $+1/-1$, the answer can be derived.

**One starting point.** From a given pair of positions move along both sequences. The running score goes up with probability $\tfrac14$ and down with $\tfrac34$. Let $h$ be the probability that it ever gets one above its start. Either the first step goes up, or it goes down and the walk must then climb two levels:

$$h=\tfrac14+\tfrac34h^2 .$$

The solutions are $1$ and $\tfrac13$. As the walk drifts downwards, the right one is $h=\tfrac13$. To reach $S$ it must gain one level $S$ times, so the probability is $3^{-S}$.

**All starting points.** There are about $mn$ of them, but neighbouring ones often belong to the same alignment. To count each alignment once, start only where Smith–Waterman would.

1. The value before the start is 0, so no segment ending there has a positive score. Going backwards, the walk never rises above its start: probability $1-\tfrac13=\tfrac23$.
2. The first column is a match: probability $\tfrac14$.
3. From 1, the score reaches $S$ before falling back to 0. Call this probability $u$. The chance of ever reaching $S$ from 1 is $3^{-(S-1)}$, and it includes walks that touch 0 first and then climb: $3^{-(S-1)}=u+(1-u)3^{-S}$. For large $S$ this gives $u\approx3\cdot3^{-S}-3^{-S}=2\cdot3^{-S}$.

The product is $\tfrac23\cdot\tfrac14\cdot2\cdot3^{-S}=\tfrac13\,3^{-S}$. The expected number of separate chance alignments with score at least $S$ is therefore

$$E=\frac{mn}{3}\,3^{-S},\qquad\text{in general}\qquad E=K\,mn\,e^{-\lambda S}.$$

This is the **E-value**. Since such alignments are rare and nearly independent, their number is close to [Poisson](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md), and the probability of at least one is $P=1-e^{-E}$.

![Left: best local score of 5000 simulated pairs of unrelated sequences of 200 bases (bars) and the prediction of the formula (dots); scores of 7 to 10 are typical of chance. Right: expected number of chance hits against the score, on a logarithmic scale, for a comparison of 200 bases with 200 and with a database of a billion. The score 20, marked by the vertical line, is significant in the first case and not in the second.](../../../figures/genetics/genetic-methods/chance-scores-and-search-space.svg)

**Check.** For $m=n=200$ and $S=12$ the formula gives $E=0.025$ and $P=0.025$; in the simulation 2.2% of the pairs reached 12. The formula is slightly high because an alignment that starts near the end of a sequence runs out of letters. Search programs correct for this.

**One score, two verdicts.** A score of 20 between two chosen sequences of 200 bases has $E=\tfrac{40000}{3}\,3^{-20}=3.8\times10^{-6}$: chance is a poor explanation. The same score, found by searching a database of $10^9$ bases with a query of 200, has $E=19$. About nineteen such hits are expected from unrelated sequences. To reach $E\le0.01$ there, the score must be at least 27.

With gaps, the same form of law is found to hold as long as gaps cost enough, but $\lambda$ and $K$ are estimated by simulation. Programs such as BLAST report a **bit score** $S'=(\lambda S-\ln K)/\ln2$, so that $E=mn\,2^{-S'}$ whatever the scoring system. They also avoid filling the whole table, which here would have $2\times10^{11}$ cells: they look for short matching words and extend only those, at the risk of missing some weak similarities.

## Common mistakes and limits

- **"40% homologous."** Homology means common descent, and two positions either have it or not. What has a percentage is *identity* or similarity, which is evidence for homology.
- **"No significant score, so no relationship."** Distant relatives may have diverged too far. Comparing proteins instead of DNA often helps, because many changes of the third codon base are silent.
- **"A small E proves homology."** It rejects the random model. Sequences of biased composition, such as long runs of A and T, violate that model and score well without common descent.
- **Trusting every column.** The best score under the chosen costs is not necessarily the true history. Other costs may move the gaps, most of all in divergent regions.
- **Identity is not the number of events.** Two substitutions at one site show as one difference or none.

## Connections

The columns of an alignment are the events of [point mutations](../mutation-and-repair/point-mutations.md), read backwards. Alignment of reads to a reference is a step in *gene expression profiling*, and overlaps between reads are the basis of *genome assembly*. Aligned sequences are the raw material of [phylogenetic trees](../../evolutionary-biology/speciation-and-phylogeny/phylogenetic-trees.md) and of the *molecular clock*.
