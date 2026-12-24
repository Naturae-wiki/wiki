---
id: databases/relational-databases/entity-relationship-model
title: Entity-relationship model
summary: Designing a database from entities, attributes and relationships, and turning the diagram into tables with keys and foreign keys.
prerequisites: [databases/relational-databases/relational-model]
tags: [databases, data-modelling, design]
aliases: [modello entità-relazione, modello entità-associazione, ER model]
references:
  - title: "Entity–relationship model"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Entity%E2%80%93relationship_model
    license: CC-BY-SA-4.0
    note: Checked entities, attributes, participation, crow's foot symbols, storage of relationships as foreign keys, the fan trap and Chen's 1976 paper.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Before creating tables one has to decide what the database is about. The entity-relationship model, set out by Peter Chen in a 1976 paper, describes that part of the world as things (entities), facts about them (attributes) and links between them (relationships). The description is drawn as a diagram that the future users can read and correct, and it is then translated into tables almost mechanically. The decisions happen in the diagram; the translation only records them.

The running example is a small library. Books have authors, the library owns several copies of a book, and members borrow copies.

## Entities, attributes and relationships

An **entity** is something that can be told apart from others of its kind: the book with a given ISBN, a certain member. Entities of the same kind form an **entity type**, such as `Book`, drawn as a box. An **attribute** is a value recorded for each entity, such as a title. A set of attributes whose values identify an entity within its type, with none to spare, is a key; the one chosen as the main identifier is underlined.

A **relationship type** links entity types. Mathematically it is a set of tuples of entities: `wrote` is a set of pairs (author, book), a [relation](../../discrete-mathematics/logic-and-proof/sets-relations-and-functions.md) between authors and books. Since it is a set, the same pair cannot occur twice. A relationship can have attributes of its own. The position of an author on the title page belongs neither to the author, who may come first on one book and second on another, nor to the book, but to the pair.

A **weak entity** cannot be identified by its own attributes. The library numbers the copies of each book 1, 2, 3, so "copy 2" means nothing until the book is named. Its key is the key of the owner, the book, together with its own partial key, the copy number.

## Cardinality and participation

For a relationship between types $A$ and $B$, two questions must be answered in each direction. How many $B$ can one $A$ be linked to at most: one or many? And must it be linked to at least one? The first is the **cardinality** and the second the **participation**, which is total if every entity must take part and partial otherwise.

By their maxima, binary relationships are one-to-one, one-to-many or many-to-many. The answers are rules of the organisation, valid for every future state of the data. That no book in today's catalogue has two authors does not make `wrote` one-to-many.

In the widespread crow's foot notation each end of a line carries two symbols. The one nearer the box gives the maximum (a bar for one, a three-pronged foot for many) and the other gives the minimum (a ring for zero, a bar for one). The symbols at the `Copy` end say how many copies one book can have. For the library:

| Relationship | Reading in one direction | Reading in the other |
|---|---|---|
| wrote | an author wrote one or more books | a book has one or more authors |
| has | a book has zero or more copies | a copy belongs to exactly one book |
| borrows | a member borrows zero or more copies now | a copy is on loan to at most one member |

![Diagram of the library in crow's foot notation, with the four entity types above and the five tables obtained from them below. Underlined columns form the primary key and FK marks foreign keys: the many-to-many relationship wrote became a table, while has and borrows became foreign keys inside copy.](../../../figures/databases/relational-databases/er-library.svg)

## From the diagram to tables

The translation follows a rule for each kind of element.

1. An ordinary entity type becomes a table with its attributes as columns and its key as primary key.
2. A weak entity type becomes a table whose primary key combines the owner's key, which is also a foreign key, with the partial key.
3. A one-to-many relationship becomes a foreign key on the *many* side, together with the attributes of the relationship. If participation on that side is total, the column is `NOT NULL`.
4. A many-to-many relationship becomes a table of its own, holding the keys of both sides. The pair is the primary key.
5. A one-to-one relationship becomes a foreign key on either side, declared `UNIQUE`. The side with total participation is preferable, since the column is then never null.

Rule 3 works because each copy has at most one borrower, so one cell is enough to name that member. Putting the link in `member` would fail: a member with three books would need three values in one cell. Rule 4 is needed because in a many-to-many relationship both sides have this problem.

```sql
CREATE TABLE author (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE book   (isbn TEXT PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE member (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE wrote  (author INTEGER NOT NULL REFERENCES author(id),
                     isbn TEXT NOT NULL REFERENCES book(isbn),
                     position INTEGER NOT NULL,
                     PRIMARY KEY (author, isbn));
CREATE TABLE copy   (isbn TEXT NOT NULL REFERENCES book(isbn),
                     number INTEGER NOT NULL,
                     member INTEGER REFERENCES member(id),
                     due TEXT,
                     PRIMARY KEY (isbn, number),
                     CHECK ((member IS NULL) = (due IS NULL)));
```

Four entity types and three relationships gave five tables: one for each entity type, plus one for the single many-to-many relationship. The `CHECK` says that a due date exists exactly when a borrower does, as it must, because the date is an attribute of the relationship.

One kind of rule was lost. Nothing above forces a book to have an author, or an author a book: a foreign key makes each row of `wrote` point to a book, but does not make each book be pointed to. A minimum of one at a *many* end needs a trigger or a check in the application.

## Checking a design with data

A good test is to insert a few rows and ask the questions the users will ask. Take one book with two authors and three copies, one of them on loan:

```sql
INSERT INTO author VALUES (1, 'Rossi'), (2, 'Bianchi');
INSERT INTO book VALUES ('111', 'Graphs');
INSERT INTO member VALUES (7, 'Carla');
INSERT INTO wrote VALUES (1, '111', 1), (2, '111', 2);
INSERT INTO copy VALUES ('111', 1, 7, '2026-03-01'), ('111', 2, NULL, NULL), ('111', 3, NULL, NULL);
SELECT COUNT(*) AS joined_rows, COUNT(DISTINCT c.number) AS copies
FROM book AS b JOIN wrote AS w ON w.isbn = b.isbn JOIN copy AS c ON c.isbn = b.isbn;
```

```output
joined_rows | copies
6 | 3
```

Joining a book to both its authors and its copies pairs every author with every copy, so $2 \times 3 = 6$ rows appear and a naive count doubles the copies. This is called a fan trap: two *many* relationships spread out from the same entity, although authors and copies have nothing to do with each other. The tables are right; the query must count each branch separately.

The data also expose a limit of the diagram. When the copy comes back, `member` and `due` are erased and the loan is forgotten. If the library wants a history, one copy is linked to many members over time, and possibly to the same member twice. A set of pairs cannot hold the same pair twice, so the loan has to become an entity in its own right, `Loan`, identified for example by copy and starting date if a copy is lent at most once a day.

## Common mistakes

**Attribute or entity.** Something with facts of its own, or shared by several entities, should be an entity. Storing a publisher's address among the attributes of a book repeats it for every title.

**Lists in an attribute.** A column `authors` containing "Rossi, Bianchi" hides a many-to-many relationship and makes "all books by Bianchi" a search inside text.

**Splitting a relationship among three types.** "Supplier $s$ delivers part $p$ to project $j$" is a set of triples. The three sets of pairs (who delivers what, who serves which project, which project uses which part) do not determine it in general: every pair of a triple can be present thanks to different deliveries, though that triple never happened.

**Reading the symbols at the wrong end.** Notations differ, and some write the minimum at the opposite end of the line. Say the sentence aloud in both directions and check it with someone who knows the organisation.

## Where it fits

The model sits before the [relational model](relational-model.md): it fixes the meaning, and the tables, keys and foreign keys implement it. [Normalisation](database-normalisation.md) then checks the result from another angle, through the dependencies among the columns. A careful diagram often gives tables that already pass, and a table that fails usually reveals an entity that was overlooked. The tables are queried with [SQL](sql.md).
