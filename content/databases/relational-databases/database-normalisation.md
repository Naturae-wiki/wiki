---
id: databases/relational-databases/database-normalisation
title: Database normalisation
summary: Splitting tables along functional dependencies to remove redundancy without losing information, up to third and Boyce-Codd normal form.
prerequisites: [databases/relational-databases/relational-model]
tags: [databases, functional-dependencies, design]
aliases: [normalizzazione, forme normali, database normalization]
references:
  - title: "Boyce–Codd normal form"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Boyce%E2%80%93Codd_normal_form
    license: CC-BY-SA-4.0
    note: Checked how BCNF differs from 3NF and that the dependencies AB → C, C → B have no BCNF design that preserves them.
  - title: "Third normal form"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Third_normal_form
    license: CC-BY-SA-4.0
    note: Checked the definition of 3NF with prime attributes, its relation to BCNF and that a lossless split preserving the dependencies always exists.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A table that mixes several kinds of facts stores some of them many times. If the office of a teacher is written on every exam record, changing office means changing many rows, and forgetting one leaves the database contradicting itself. Normalisation finds such mixtures by looking at which columns determine which others, and splits the table so that each fact has one place. The split must be done so that joining the parts gives back exactly the original.

## The anomalies of a mixed table

Consider exam results, with key $\{\text{student}, \text{course}\}$:

| student | course | teacher | office | grade |
|---|---|---|---|---|
| Ada | Algebra | Neri | B12 | 28 |
| Bruno | Algebra | Neri | B12 | 24 |
| Ada | Logic | Neri | B12 | 30 |
| Carla | Physics | Galli | C03 | 27 |

That Neri's office is B12 is stated three times. Three problems follow. An **update anomaly**: moving Neri requires three changes to stay consistent. An **insertion anomaly**: a new course cannot be recorded until a student takes it, since `student` is part of the key. A **deletion anomaly**: removing Carla's exam also erases where Galli works.

## Functional dependencies

Let $X$ and $Y$ be sets of columns. The **functional dependency** $X \to Y$ holds if any two rows that agree on $X$ also agree on $Y$, in every legal state of the table. It is a rule about the world, not an observation about the present rows: in the table above `grade` happens to determine `student`, but nobody would promise that for the future. Data can refute a dependency, never establish it.

Here the rules are

$$
\text{student},\text{course} \to \text{grade}, \qquad \text{course} \to \text{teacher}, \qquad \text{teacher} \to \text{office}.
$$

They imply others: $\text{course} \to \text{office}$ follows from the last two. A dependency is **trivial** if $Y \subseteq X$. The **closure** $X^+$ is the set of all columns determined by $X$. To compute it, start from $X$ and, while some rule has its left side inside the set, add its right side. A set $X$ is a **superkey** if $X^+$ contains every column, and a **candidate key** if no column can be removed from it without losing that property. A column that belongs to some candidate key is called **prime**.

```python
from itertools import combinations

def closure(X, rules):
    result = set(X)
    while True:
        new = {c for left, right in rules if set(left) <= result for c in right}
        if new <= result:
            return result
        result |= new

def candidate_keys(columns, rules):
    keys = []
    for size in range(len(columns) + 1):
        for X in combinations(columns, size):
            if closure(X, rules) == set(columns) and not any(set(k) <= set(X) for k in keys):
                keys.append(X)
    return keys

columns = ["student", "course", "teacher", "office", "grade"]
rules = [(["student", "course"], ["grade"]), (["course"], ["teacher"]), (["teacher"], ["office"])]
print(sorted(closure(["course"], rules)))
print(candidate_keys(columns, rules))
```

```output
['course', 'office', 'teacher']
[('student', 'course')]
```

By hand, $\{\text{course}\}$ gains `teacher`, then `office`, and stops. Adding `student` allows the first rule and completes the table. No rule has `student` or `course` on its right, so both belong to every key, and this is the only candidate key.

## The normal forms

Each form presupposes the previous one. **First normal form** asks that each cell hold a single value of its column's type, not a list. The next ones concern dependencies.

- **Second normal form (2NF):** no non-prime column depends on a proper part of a candidate key. The example fails, since `teacher` depends on `course` alone.
- **Third normal form (3NF):** for every nontrivial dependency $X \to A$ that holds, with $A$ a single column, $X$ is a superkey or $A$ is prime.
- **Boyce-Codd normal form (BCNF):** for every nontrivial dependency $X \to A$ that holds, $X$ is a superkey.

BCNF states the goal exactly. If $X \to A$ repeats a fact, two different rows agree on $X$ and so on $A$. When $X$ is a superkey this cannot happen, because rows that agree on a superkey are the same row. A BCNF table therefore has no redundancy caused by functional dependencies. Third normal form tolerates one exception, for a reason shown below.

## Splitting without loss

Splitting is safe only if a join recovers the original table and nothing more. The criterion, due to Heath, is the following: if $X \to Y$ holds in a table $R$ with columns $X \cup Y \cup Z$, where the three sets are disjoint, then $R$ is the natural join of its projections on $X \cup Y$ and $X \cup Z$.

Each row $(x,y,z)$ of $R$ gives $(x,y)$ and $(x,z)$, whose join contains it, so nothing is lost. Conversely, suppose the join produces $(x,y,z)$. Then $R$ contains a row $(x,y,z')$ and a row $(x,y',z)$. They agree on $X$, so $y = y'$, and the second row is $(x,y,z)$ itself. Nothing is invented.

The dependency is what makes this work. Split the exam table into (student, teacher) and (teacher, course) and the join on `teacher` yields the row Bruno, Neri, Logic, an exam Bruno never took. More rows, less information.

Now decompose the example. The rule $\text{teacher} \to \text{office}$ violates 3NF, so take out (teacher, office). In what remains, $\text{course} \to \text{teacher}$ violates it, so take out (course, teacher). This leaves

$$
\text{Exam}(\underline{\text{student}}, \underline{\text{course}}, \text{grade}), \quad
\text{Course}(\underline{\text{course}}, \text{teacher}), \quad
\text{Teacher}(\underline{\text{teacher}}, \text{office}).
$$

In each table the left side of the only rule is the key, so all three are in BCNF. The figure shows the data: B12 is written once, and a course without students or a teacher without exams can be stored.

![The exam table above, with the repeated facts shaded, and the three tables obtained by splitting it along the dependencies course to teacher and teacher to office. Neri's office appears three times before the split and once after it.](../../../figures/databases/relational-databases/normalisation-split.svg)

## When BCNF costs a rule

Suppose each tutor teaches one subject, and a student has at most one tutor per subject:

$$
\text{student},\text{subject} \to \text{tutor}, \qquad \text{tutor} \to \text{subject}.
$$

The candidate keys are $\{\text{student},\text{subject}\}$ and $\{\text{student},\text{tutor}\}$, so all three columns are prime and the table is in 3NF. It is not in BCNF, because `tutor` alone is not a superkey, and indeed a tutor's subject is repeated for each student. Heath's criterion splits it into (tutor, subject) and (student, tutor). The join is lossless, but the first rule now spans two tables. If Rossi and Verdi both teach maths, the rows (Ada, Rossi) and (Ada, Verdi) satisfy the key of each table, yet give Ada two maths tutors. Detecting that requires a join.

This is why 3NF is defined with its exception. By a theorem that we state without proof, every table can be split losslessly into 3NF tables that **preserve the dependencies**, so that each original rule follows from rules checkable inside single tables. A lossless split into BCNF tables always exists too, but it may not preserve them, as here. The designer then chooses between a little redundancy and a rule that is harder to enforce.

## Common mistakes and limits

Splitting along a guess rather than a dependency produces false rows, as shown. Another error is to check only the rules written down: a dependency that follows from them counts as well, so closures are needed. BCNF also does not remove every redundancy. If a teacher has several languages and several hobbies, independent of each other, a table (teacher, language, hobby) must list all combinations though no nontrivial functional dependency holds; fourth normal form deals with such cases.

Finally, normal forms protect updates and say nothing about speed. A report may need several joins that the mixed table avoided, so some systems keep deliberate copies and accept the duty of updating them.

Normalisation works from columns, whereas the [entity-relationship model](entity-relationship-model.md) works from things and links; here both lead to teachers, courses and exams as separate tables. It rests on the keys of the [relational model](relational-model.md), and the joins that reassemble the tables are written in [SQL](sql.md).
