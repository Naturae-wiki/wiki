---
id: databases/database-systems/database-indexes
title: Database indexes
summary: Extra structures that find rows without reading the whole table, when they help, when a full scan is cheaper, and what they cost on writes.
prerequisites: [databases/relational-databases/sql, algorithms-and-data-structures/data-structures/b-trees, algorithms-and-data-structures/data-structures/hash-tables]
tags: [databases, indexes, performance, sql]
aliases: [indici di database, indice secondario, database index]
references:
  - title: "Operating Systems and Middleware, chapter Files and Other Persistent Storage"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/persistence.tex
    license: CC-BY-SA-3.0
    note: Checked that indexes are mostly B+-trees, that their leaves hold the entries, and that hash indexes do not support access by order or range.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

To find every page of a textbook that mentions a word, you can read the whole book, or turn to the index at the back, where the words are in alphabetical order and each carries a list of page numbers. The second way is faster if the word is rare. If it appears on most pages, jumping back and forth is slower than reading straight through. And whenever the text changes, the index has to be corrected too.

A database index is the same bargain. It is a separate structure, derived from one table, that maps values of some columns to the places where the matching rows are stored. It does not change which rows a [query](../relational-databases/sql.md) returns, only the work needed to find them.

## What is stored, and what is counted

A database reads and writes storage in **pages** of a fixed size, often 4 to 16 kilobytes. As long as the data are not in memory already, the cost of a simple query is dominated by the number of pages it reads. Without an index, the only general way to find the rows that satisfy a condition is a **full scan** of all the pages of the table.

An index normally contains one **entry** for each row: the key, which is the value of the indexed columns, and a **row locator**, which says where the row is, for example a page number and a position in that page. The entries are usually kept in a B$^+$-tree. This is a [B-tree](../../algorithms-and-data-structures/data-structures/b-trees.md) in which all the entries sit in the leaves, in key order, while the inner nodes contain only separating keys and pointers. Each node fills one page, and in most implementations each leaf also points to the next one, so that a run of consecutive keys can be read without going back up.

## A small index by hand

A table of twelve orders occupies four pages of three rows. The customers of orders 1 to 12 are 7, 3, 9, 3, 5, 1, 9, 7, 3, 8, 2, 5. The index on `customer` has three leaves with four entries each, sorted by customer and, among equal customers, by order number.

![An index on customer above a table stored in four pages. A search for customer 3 goes from the root to the first leaf that can contain the value, follows the leaves to the right while the key is 3, and uses the locators to fetch orders 2, 4 and 9 from three different pages.](../../../figures/databases/database-systems/index-lookup.svg)

To find customer 2, read the root, the first leaf and page 4 of the table: three pages instead of four. To find customer 3, read the root, two leaves and the pages containing orders 2, 4 and 9, which are three different pages. That makes six reads, more than the four of a full scan. The matching entries are neighbours in the index, but the rows they point to are scattered, because the table is not stored in the order of customers.

## The same count at a realistic size

Take a million rows of 100 bytes and pages of 8,192 bytes, ignoring page headers and free space. A page holds 81 rows, so the table has $\lceil 10^6/81 \rceil = 12\,346$ pages. If an index entry takes 16 bytes, a page holds 512 of them. The leaves number $\lceil 10^6/512\rceil = 1954$; with the same fan-out, four inner nodes point to them, and one root points to those four.

Finding one row by a unique key takes three index pages and one table page: 4 reads instead of 12,346. The five pages of the two upper levels occupy only 40 kilobytes and normally stay in memory, which leaves two reads. In general the number of levels grows as $\log_f n$, where $n$ is the number of entries and $f$ the fan-out. With $f = 512$, three levels are enough for up to $512^3 \approx 1.3 \times 10^8$ entries. Real nodes are partly empty, so the actual capacity is lower.

## When the scan wins

The fraction of rows that satisfy a condition is called its **selectivity**. Suppose that $k$ matching rows are scattered at random over the $P$ pages of the table, independently of one another. A given page contains none of them with probability $(1 - 1/P)^k$, so the expected number of table pages to read is

$$
P\left(1 - \left(1 - \frac1P\right)^{k}\right) .
$$

For small $k$ this is close to $k$, one page per row. With $P = 12\,346$ and $k = 10\,000$, which is only 1% of the rows, it is 6,854, or 56% of all pages. For $k = 100\,000$ it is 12,342: practically the whole table, plus the index.

The comparison is less favourable still when time is counted instead of pages, because a scan reads consecutive pages. Use a hard disc with 12.17 ms of positioning per random access and a transfer rate of 150 MB/s, round figures chosen for illustration. One random page costs 12.22 ms, and the entire scan $12.17 + 674.26 \approx 686$ ms. So the scan takes as long as 56 random reads. If more than 56 matching rows lie on different pages, the scan is the better plan although it looks at a million rows. On a flash drive with 80 μs per access and 3 GB/s the same calculation gives about 408 reads, if they are made one at a time.

This is why a database may ignore an index that exists. Many systems also have an intermediate plan: collect all the locators first, sort them by page, and visit each page once, in order.

## Several columns and covering indexes

An index can have a list of columns as its key. Its entries are sorted by the first column, then by the second among equal values of the first, like a telephone directory sorted by surname and then by first name. An index on `(customer, day)` therefore serves a condition on `customer`, or an equality on `customer` together with a range of `day`. In both cases the matching entries are consecutive. A condition on `day` alone matches entries spread through the whole index.

SQLite can report the plan it would use. `SEARCH` means that an index leads to the rows and `SCAN` that everything is read.

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer INTEGER, day INTEGER, total INTEGER)")
db.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)",
               [(i, i * 37 % 100, i // 3, i * 53 % 500) for i in range(1000)])

def plan(columns, condition):
    query = f"SELECT {columns} FROM orders WHERE {condition}"
    print(condition, "->", db.execute("EXPLAIN QUERY PLAN " + query).fetchone()[3])

plan("*", "customer = 7")
db.execute("CREATE INDEX by_customer ON orders (customer, day)")
plan("*", "customer = 7")
plan("*", "customer = 7 AND day > 200")
plan("*", "day > 200")
plan("*", "customer + 0 = 7")
plan("customer, day", "customer = 7")
```

```output
customer = 7 -> SCAN orders
customer = 7 -> SEARCH orders USING INDEX by_customer (customer=?)
customer = 7 AND day > 200 -> SEARCH orders USING INDEX by_customer (customer=? AND day>?)
day > 200 -> SCAN orders
customer + 0 = 7 -> SCAN orders
customer = 7 -> SEARCH orders USING COVERING INDEX by_customer (customer=?)
```

In the last query every requested column is in the index, so the table is not touched. Such an index is said to **cover** the query, and it removes the scattered reads that made large results expensive.

## Clustered tables and hash indexes

Instead of adding a sorted structure beside the table, one can keep the table itself in key order, as the leaves of a B$^+$-tree. The index is then called **clustered**. A range of keys occupies consecutive leaves, and reading 10,000 rows of the example costs about $10\,000/81 \approx 124$ pages instead of 6,854. The rows can be stored in only one order, so without duplicating them a table has at most one clustered index. The others, called **secondary**, often use the clustering key as their locator, and each lookup through them then goes down two trees.

Some systems also offer indexes built on a [hash table](../../algorithms-and-data-structures/data-structures/hash-tables.md). They answer an equality such as `customer = 7` in a constant expected number of page reads. They are useless for `day > 200`, for sorting and for the leading column of a longer key, because hashing destroys the order. A tree of three levels is so shallow that the gain on equality is usually small, which explains why trees are the default.

## The price of writing

Inserting a row into a table with four indexes means one change to the table and four to the indexes, each in a different tree. Keys that arrive in increasing order all go to the rightmost leaf, which tends to be in memory. Random keys, such as random identifiers, go to random leaves; in the example that means one of 1,954, and possibly a read before the write. A full leaf must also be split. Deleting a row affects all its indexes, sooner or later, and an update affects at least those whose columns change. Finally, the index takes space: here 1,959 pages, 16% of the table.

Uniqueness gives something back. To enforce a primary key the database must check at each insertion whether the value exists, and without an index it would have to scan the table. That is why declaring a key normally creates an index.

## Common mistakes

**Hiding the column in an expression.** The tree is sorted by `customer`, not by `customer + 0`, so the fifth query above scans. The same happens with `lower(name) = 'ada'` on an index on `name`, unless the system allows an index on the expression itself.

**Wrong column order.** Columns compared with `=` should normally come before the one with a range. With `(day, customer)`, the condition `day > 200 AND customer = 7` must pass over the entries of all customers after day 200.

**An index for every column.** Each costs on every insertion, and two separate indexes on `customer` and `day` do not equal one on both.

**Judging on a tiny table.** With four pages a scan can be the better plan, as for customer 3 in the figure, and the plan chosen in a test may not be the one chosen in production.

How the database estimates $k$ and compares plans is the subject of the page on query optimisation.
