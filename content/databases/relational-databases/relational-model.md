---
id: databases/relational-databases/relational-model
title: Relational model
summary: Data as relations with keys and constraints, separate from how it is stored.
prerequisites: [discrete-mathematics/logic-and-proof/sets-relations-and-functions]
tags: [databases, relations, data-modelling]
aliases: [modello relazionale, relazione (basi di dati), chiave primaria]
references:
  - title: "Relational model"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Relational_model
    license: CC-BY-SA-4.0
    note: Checked relation, heading, tuple, superkey, candidate key and foreign key, the differences from SQL and Codd's papers of 1969 and 1970.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A small library wants to record its members, its books and its loans. One way is to give each member a record with a pointer to the first loan, each loan a pointer to the next, and so on. Then every question must be answered by a program that follows pointers, and a question in the other direction ("who has borrowed this book?") may need new pointers and new programs.

The relational model removes the pointers. All information is held as values in tables, and tables are treated as mathematical sets of facts. Two facts are connected because they contain an equal value, such as the same member number. Questions are asked about the sets, and how they are laid out on a disk is somebody else's problem. Edgar F. Codd described the model in an IBM report of 1969 and published it in 1970; it underlies the databases that speak SQL.

## Relations, attributes and tuples

In mathematics a [relation](../../discrete-mathematics/logic-and-proof/sets-relations-and-functions.md) on sets $D_1, \dots, D_n$ is a subset of $D_1 \times \dots \times D_n$. Databases use the same idea with one change: positions get names.

- An **attribute** is a name with a **domain**, the set of values it may take. For instance `day` has the domain of whole numbers.
- A **heading** is a finite set of attributes.
- A **tuple** over a heading assigns to each attribute one value from its domain. It is a function from names to values, such as $\{\text{member} \mapsto 1,\ \text{name} \mapsto \text{Ada},\ \text{city} \mapsto \text{Turin}\}$.
- A **relation** is a heading together with a finite set of tuples over it.

The number of attributes is the **degree** and the number of tuples the **cardinality**. A relation is drawn as a table, with a column for each attribute and a row for each tuple, but three features of the drawing mean nothing. The rows have no order, because a set has none. The columns have no order, because attributes are found by name. And no two rows are equal, because a set contains an element or does not. Stating a fact twice does not make it more true.

Each relation can be read as a predicate: *Loan* means "member $m$ borrowed book $b$ on day $d$". The tuples present are the combinations for which the sentence holds.

We must also separate the **schema**, which is the heading with its constraints and rarely changes, from the **instance**, the set of tuples at a given moment, which changes with every loan.

## The library as three relations

![Three relations with sample tuples. Highlighted attributes form the primary key of each relation, and the arrows show the attributes of Loan that refer to a key of another relation.](../../../figures/databases/relational-databases/library-relations.svg)

*Member* has degree 3 and cardinality 3, *Loan* degree 3 and cardinality 4. To find out who borrowed "Dracula", look up its code, B2, in *Book*; find the tuples of *Loan* with that code, which name members 1 and 3; look these up in *Member* and read Ada and Carla. Equal values did the work of pointers, and they work equally well in the opposite direction, from a member to the titles.

## Keys

A **superkey** of a relation schema is a set of attributes on which no two different tuples of any permitted instance agree. The whole heading is always a superkey, since different tuples differ somewhere. A **candidate key** is a superkey that is minimal: remove any attribute and it stops being a superkey. One candidate key is chosen as the **primary key** and used to refer to the tuples. A schema may have several candidate keys.

Every superkey contains a candidate key: if it is not minimal, drop an attribute that can be spared and repeat; the set is finite, so this ends. In the other direction, any set that contains a superkey is a superkey. If a schema of degree $n$ has a single candidate key, with $k$ attributes, its superkeys are therefore that key plus any subset of the other attributes: $2^{\,n-k}$ of them. For *Book* with key {book} that gives $2^{2} = 4$.

The words "any permitted instance" are essential. A key is a rule about the world, not an observation about today's data. The program below looks for sets of attributes without repeated values in the *Loan* tuples of the figure.

```python
from itertools import combinations

names = ("member", "book", "day")
loan = {(1, "B1", 3), (1, "B2", 3), (2, "B1", 9), (3, "B2", 9)}

def unique(attrs):
    cols = [names.index(a) for a in attrs]
    return len({tuple(t[c] for c in cols) for t in loan}) == len(loan)

for k in (1, 2, 3):
    for attrs in combinations(names, k):
        print(attrs, unique(attrs))
```

```output
('member',) False
('book',) False
('day',) False
('member', 'book') True
('member', 'day') False
('book', 'day') True
('member', 'book', 'day') True
```

The pair (member, book) has no repetition so far, but only by chance: nothing stops Ada from borrowing "Emma" again on day 20, so it is not a key. The library's rule is that a book is lent at most once a day, and this rule makes {book, day} a superkey. It is minimal, because a book can be lent on several days and several books on one day. Data can refute a proposed key, as it does for (member, day), but can never prove one.

## Constraints between relations

What if *Loan* contained the member number 7? It would refer to nobody. A **foreign key** is a set of attributes in one relation whose values must occur as values of a candidate key in another (or the same) relation. Here `Loan.member` refers to *Member* and `Loan.book` to *Book*. The requirement is called **referential integrity**, and it says that one set is contained in another. In the instance above the values of `Loan.member` are $\{1, 2, 3\}$ and the keys of *Member* are $\{1, 2, 3\}$; the values of `Loan.book` are $\{\text{B1}, \text{B2}\} \subseteq \{\text{B1}, \text{B2}, \text{B3}\}$. Both hold. The inclusion goes in one direction: "Ulysses" has never been lent, and that is allowed.

The constraints limit changes. A loan for member 7 must be refused. Deleting Bruno would leave the loan $(2, \text{B1}, 9)$ without a member, so the system must refuse the deletion or remove the loan too. Since the database checks these rules itself, no program that uses it can forget them. There are three common kinds: domain constraints (a day is a number), key constraints, and foreign keys.

## Independence from storage

Nothing so far mentioned files, blocks or pointers. That is deliberate, and it is called **physical data independence**: the same relation may be kept as a file in order of arrival, sorted by key, or split over several machines, and an index can be added to speed up a search. Questions give the same answer before and after, since they are defined on the sets. The time they take may change a great deal.

The price is that somebody must turn a question about sets into an efficient sequence of disk accesses. A component of the database, the query optimiser, does this automatically.

## Where practice differs, and common mistakes

SQL databases follow the model with some departures. A SQL table may hold duplicate rows if no key is declared, so it is a multiset and not a set. Its columns have an order. And a field may be `NULL`, a mark for a missing value that is not itself a value of the domain; comparisons with it are neither true nor false, which leads to surprises.

- **Taking "relational" to refer to the links between tables.** A relation is the table itself. The links are foreign keys.
- **Using a name as a key.** Two members may be called Ada. A key must be unique for all data to come.
- **Relying on row order.** The order seen on the screen is an accident of storage unless a query asks for one.
- **Storing a list in one field.** A member's loans written as "B1, B2" in a single text cannot be matched with *Book* by equality. A separate relation with one tuple per loan can.

[Relational algebra](relational-algebra.md) comes next: a small set of operations that take relations and return relations, with which the three-step search for the readers of "Dracula" becomes one expression. [SQL](sql.md) turns this into a practical language, the [entity-relationship model](entity-relationship-model.md) helps to find the relations for a given problem, and [normalisation](database-normalisation.md) judges whether they are well chosen.
