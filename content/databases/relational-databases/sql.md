---
id: databases/relational-databases/sql
title: SQL
summary: Asking questions of relational data by describing the result, with joins, grouping, subqueries and the three-valued logic of NULL.
prerequisites: [databases/relational-databases/relational-algebra]
tags: [databases, sql, queries]
aliases: [linguaggio SQL, Structured Query Language]
references:
  - title: "Null (SQL)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Null_(SQL)
    license: CC-BY-SA-4.0
    note: Checked three-valued logic, WHERE with unknown conditions, nulls in aggregates and grouping, and outer joins.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

SQL is the language in which most relational databases are defined, changed and queried. A query describes the table you want: which tables it comes from, which rows qualify, how rows are grouped and which columns appear. It does not say which file to read first or which loop to run. The database system translates the description into operations close to those of [relational algebra](relational-algebra.md) and is free to choose any plan that gives the described result.

This page covers queries. All examples run on two small tables: students, some of whom have another student as mentor, and exam results out of 30.

```sql
CREATE TABLE student (id INTEGER PRIMARY KEY, name TEXT NOT NULL,
                      mentor INTEGER REFERENCES student(id));
CREATE TABLE exam (student INTEGER NOT NULL REFERENCES student(id),
                   course TEXT NOT NULL, grade INTEGER NOT NULL,
                   PRIMARY KEY (student, course));
INSERT INTO student VALUES (1,'Ada',NULL), (2,'Bruno',1), (3,'Carla',1), (4,'Dario',3);
INSERT INTO exam VALUES (1,'Algebra',28), (1,'Logic',30), (2,'Algebra',24),
                        (2,'Logic',17), (3,'Algebra',27), (3,'Logic',21);
```

## The clauses and the order of their meaning

A query is written starting with `SELECT`, but its meaning is defined in a different order:

1. `FROM` and `JOIN` build one wide table by combining the source tables.
2. `WHERE` keeps the rows for which a condition is true.
3. `GROUP BY` partitions the remaining rows into groups with equal values in the listed columns.
4. `HAVING` keeps the groups for which a condition is true.
5. `SELECT` computes the output columns, one row per surviving row or group; `DISTINCT` then removes duplicates.
6. `ORDER BY` sorts the output.

This order explains several rules. `WHERE` cannot contain `COUNT(*)`, because the groups do not exist yet when it is applied, while `HAVING` can. Standard SQL does not let `WHERE` use a column name invented in `SELECT`, whereas `ORDER BY` may use one. Without `ORDER BY` the order of the rows is unspecified, even if a system happens to return them sorted today.

It is an order of meaning, not of execution. A system may filter a table before joining it, or stop early, provided the result is one that the description allows.

## A query step by step

Which students passed at least two exams (18 or more), and with what mean grade?

```sql
SELECT s.name, COUNT(*) AS passed, AVG(e.grade) AS mean
FROM student AS s
JOIN exam AS e ON e.student = s.id
WHERE e.grade >= 18
GROUP BY s.id, s.name
HAVING COUNT(*) >= 2
ORDER BY mean DESC;
```

```output
name | passed | mean
Ada | 2 | 29.0
Carla | 2 | 24.0
```

The join pairs each exam with its student, giving six rows; Dario has no exam, so no row mentions him. `WHERE` drops Bruno's 17 and leaves five rows. Grouping gives three groups: Ada with 28 and 30, Bruno with 24, Carla with 27 and 21. `HAVING` removes Bruno's group, which has one row. `SELECT` then collapses each group into one row, with means $(28+30)/2 = 29$ and $(27+21)/2 = 24$.

![The example query followed clause by clause: the join gives six rows, WHERE removes the row with grade 17, GROUP BY makes three groups, HAVING removes the group with a single row, and SELECT turns each remaining group into one output row.](../../../figures/databases/relational-databases/sql-query-stages.svg)

The grouping is by `s.id` as well as `s.name` because two students could share a name. Every column in the output must be either a grouping column or inside an aggregate, unless it is determined by the grouping columns; otherwise a group could offer several values for one cell. Some systems, SQLite among them, accept such a query and pick a value from some row of the group, which hides the mistake.

## Joins, inner and outer

`A JOIN B ON condition` is the theta join of the algebra: the pairs of rows from the Cartesian product that satisfy the condition. A row with no partner disappears. To keep it, use an outer join: `A LEFT JOIN B` also returns each unmatched row of `A` once, with `NULL` in the columns of `B`.

```sql
SELECT s.name, COUNT(e.course) AS exams
FROM student AS s
LEFT JOIN exam AS e ON e.student = s.id
GROUP BY s.id, s.name
ORDER BY s.id;
```

```output
name | exams
Ada | 2
Bruno | 2
Carla | 2
Dario | 0
```

Dario's zero depends on counting `e.course`. `COUNT(*)` counts rows, and the left join gives Dario one row padded with nulls, so it would report 1. `COUNT(e.course)` counts the values that are not null.

A related trap is to filter the right-hand table in `WHERE`. Adding `WHERE e.grade >= 18` to this query would remove Dario, whose grade is null, and undo the effect of the outer join. A condition that should restrict only the matches belongs in `ON`.

## Subqueries

A query can appear inside another one, as a table in `FROM`, as a set after `IN`, or as a single value. If it mentions a row of the outer query it is called correlated, and its value is defined separately for each outer row. Here the inner query gives the mean of the course of the current exam `e`:

```sql
SELECT s.name, e.course, e.grade
FROM exam AS e JOIN student AS s ON s.id = e.student
WHERE e.grade > (SELECT AVG(x.grade) FROM exam AS x WHERE x.course = e.course)
ORDER BY e.course, s.name;
```

```output
name | course | grade
Ada | Algebra | 28
Carla | Algebra | 27
Ada | Logic | 30
```

By hand, the Algebra mean is $(28+24+27)/3 = 26.3$ and the Logic mean is $(30+17+21)/3 = 22.7$, which confirms the three rows. `EXISTS (subquery)` tests whether the subquery returns any row at all, and suits questions of the form "is there at least one".

## NULL and three-valued logic

`NULL` marks a missing value. A comparison with it, such as `grade > NULL` or even `NULL = NULL`, is neither true nor false but *unknown*. The connectives extend naturally: `false AND unknown` is false and `true OR unknown` is true, because the unknown part cannot change the answer, while `true AND unknown` and `NOT unknown` are unknown. `WHERE` keeps rows whose condition is true, so it drops both false and unknown. To test for a missing value, write `mentor IS NULL`.

The most surprising consequence concerns `NOT IN`. Who mentors nobody? Bruno and Dario, yet this query finds no one:

```sql
SELECT name FROM student WHERE id NOT IN (SELECT mentor FROM student);
```

```output
name
```

The subquery returns `NULL, 1, 1, 3`. For Bruno the condition means $2 \ne \text{NULL}$ and $2 \ne 1$ and $2 \ne 1$ and $2 \ne 3$: one term is unknown and the rest are true, so the whole is unknown. For Ada and Carla it is false. `NOT EXISTS` asks the intended question and has no such problem:

```sql
SELECT s.name FROM student AS s
WHERE NOT EXISTS (SELECT * FROM student AS t WHERE t.mentor = s.id)
ORDER BY s.name;
```

```output
name
Bruno
Dario
```

`SUM`, `AVG`, `MIN`, `MAX` and `COUNT` of a column skip nulls; `COUNT(*)` does not look at values. An average over a column with nulls is therefore the average of the known values, not an average that treats missing ones as zero.

## How SQL differs from the algebra

`SELECT DISTINCT` corresponds to projection $\pi$, `WHERE` to selection $\sigma$, and `UNION`, `INTERSECT` and `EXCEPT` to the set operations. The classical algebra works on sets, however, while a SQL result may contain duplicate rows: `SELECT course FROM exam` returns six rows, and `DISTINCT` reduces them to two. Keeping duplicates avoids the cost of removing them and matters for sums, since two students with the same grade must both count. Grouping, sorting and nulls also lie outside the basic algebra of the [relational model](relational-model.md).

Because a query fixes the result and not the method, the same text can run in very different times depending on the plan and on the available indexes. Those are the subjects of the later pages on database indexes and query optimisation. Statements that change data are grouped into transactions, also treated later.
