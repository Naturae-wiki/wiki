---
id: databases/database-systems/column-stores-and-data-warehouses
title: Column stores and data warehouses
summary: Storing tables by column to analyse them fast, with run-length and dictionary compression, block summaries and star schemas.
prerequisites: [databases/database-systems/database-indexes, databases/database-systems/query-optimisation]
tags: [databases, data-warehousing, compression]
aliases: [database a colonne, data warehouse, schema a stella]
references:
  - title: "The System Design Primer (section on denormalization)"
    author: Donne Martin
    url: https://github.com/donnemartin/system-design-primer/blob/master/README.md
    license: CC-BY-4.0
    note: Checked only that denormalisation stores redundant copies to avoid joins, at the expense of writes.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A shop's database answers two kinds of question. "Show order 4711" touches one row and wants all of it. "How much did we sell in each country last year?" touches millions of rows and wants two or three values from each. The first kind, many small reads and writes, is called **transaction processing**. The second, few queries that each read a great deal, is called **analytical processing**.

Most databases for transactions store a table row by row, which suits the first question. For the second, the same table can be stored column by column: all countries together, all dates together, all amounts together. A query then reads only the columns it mentions, and values of one kind lying side by side compress very well.

## Two layouts and their cost

Take a table with $n$ rows and $k$ columns of $w$ bytes each. In a **row store** a full scan reads $n k w$ bytes, whatever the query needs, because the columns of a row share a page. In a **column store** each column is a separate sequence, and a query that uses $c$ columns reads $n c w$ bytes. The ratio is $k/c$.

With invented but plausible sizes, let $n = 10^8$, $k = 20$ and $w = 8$. The table occupies $1.6 \times 10^{10}$ bytes, or 16 GB. A query on two columns reads 1.6 GB from the column store. If the storage delivers 1 GB per second, the two scans take 16 seconds and 1.6 seconds.

The columns must be put together again when rows are needed. All columns list the rows in the same order, so the value at position $i$ in each column belongs to row $i$, and no row number has to be stored. Fetching one complete row costs up to $k$ separate reads instead of one. That is the limiting case in which the layout loses: with $c = k$ a scan saves nothing, and for a single row the column store does more work.

An [index](database-indexes.md) in a row store does not solve the analytical problem in general. A covering index holds just the needed columns, and is in effect a narrow copy of the table made for one kind of query. But analysts ask new questions every day, and one cannot keep an index for each combination.

## Why columns compress well

A column contains values of one type, often few distinct ones. Two simple encodings use this.

**Dictionary encoding** replaces each value by a small number. With 50 countries, 6 bits suffice, since $2^6 = 64 \ge 50$. The column of $10^8$ countries takes $10^8 \times 6 / 8 = 7.5 \times 10^7$ bytes, or 75 MB, instead of 800 MB at 8 bytes each. A condition such as `country = 'IT'` is translated once into a comparison with a number.

**Run-length encoding** stores a value and how often it is repeated in succession. If the table is sorted by country, the column has just 50 runs. At 16 bytes per run that is 800 bytes for a hundred million rows.

The encoding helps with computing as well as with reading. To count the rows of Italy, one adds the lengths of its runs. To sum a constant stretch, one multiplies the value by the length.

Sorting is thus a choice with consequences. One copy of a table can be stored in only one order, and the first sort column gains most. The second is sorted within each value of the first, so its runs are shorter, and later columns may gain nothing. A common rule is to begin with columns that have few distinct values and appear in many conditions.

## A small table by hand

Eight sales, sorted by country and then by product:

| country | product | amount |
|---|---|---|
| FR | lamp | 30 |
| FR | lamp | 25 |
| FR | desk | 90 |
| IT | lamp | 20 |
| IT | lamp | 35 |
| IT | desk | 80 |
| IT | desk | 95 |
| IT | desk | 85 |

(Products are listed with lamp before desk.) The country column becomes FR × 3, IT × 5. The product column becomes lamp × 2, desk × 1, lamp × 2, desk × 3. The amounts have no repetition and are stored as they are.

Now ask for the total amount of desks sold in Italy. The runs say that Italy occupies rows 4 to 8 and desks occupy rows 3 and 6 to 8. The intersection is rows 6 to 8. Only these three amounts are read: $80 + 95 + 85 = 260$. Columns were combined by comparing positions, and no row was ever assembled. Delaying the assembly in this way is called **late materialisation**.

![Eight sales stored by row and by column. The runs of the first two columns give the rows for desks in Italy, 6 to 8, and only those three amounts are added.](../../../figures/databases/database-systems/column-layout.svg)

## Skipping blocks and working in batches

A column is divided into blocks of, say, some tens of thousands of values, and for each block the system stores the smallest and the largest value. This summary is often called a **zone map**. A query for dates in March skips every block whose range does not meet March. The test is safe, since a skipped block cannot contain a match. It is effective only if values close together in the table are close in value too, as dates are when data is loaded day by day. If the dates were shuffled, nearly every block would span nearly the whole range, and none could be skipped.

The processor gains as well. A row-at-a-time engine calls several functions for each row. A column engine can apply one operation to a batch of perhaps a thousand values in a tight loop, which uses the caches well and allows several values to be processed by one vector instruction.

## The star schema

A **data warehouse** is a separate database that collects data from the operational systems for analysis. Copying keeps long analytical queries away from the machines that serve customers, and brings data from several sources into one form.

Its tables are often arranged as a **star schema**. In the centre is a **fact table**, with one row for each event measured, such as a line on a receipt. It holds the numbers to be added up and keys that refer to **dimension tables**: date, product, shop, customer. The dimensions are small, wide and descriptive, and the conditions and groupings of queries usually come from them.

```sql
CREATE TABLE product (id INTEGER PRIMARY KEY, name TEXT, category TEXT);
CREATE TABLE shop (id INTEGER PRIMARY KEY, city TEXT, country TEXT);
CREATE TABLE sale (product_id INTEGER, shop_id INTEGER, amount INTEGER);
INSERT INTO product VALUES (1,'lamp','light'), (2,'desk','furniture'), (3,'chair','furniture');
INSERT INTO shop VALUES (1,'Lyon','FR'), (2,'Pisa','IT'), (3,'Bari','IT');
INSERT INTO sale VALUES (1,1,30), (2,1,90), (1,2,20), (2,2,80), (3,3,45), (2,3,95);

SELECT country, category, SUM(amount) AS total, COUNT(*) AS sales
FROM sale JOIN shop ON shop.id = shop_id
          JOIN product ON product.id = product_id
GROUP BY country, category ORDER BY country, category;
```
```output
country | category | total | sales
FR | furniture | 90 | 1
FR | light | 30 | 1
IT | furniture | 220 | 3
IT | light | 20 | 1
```

The dimensions are deliberately not in the highest [normal form](../relational-databases/database-normalisation.md): the country is repeated for every shop in the same city. Storing it redundantly avoids another join when reading and makes changes more laborious. In a warehouse, which is loaded by controlled jobs and mostly read, that is usually a good bargain.

Such a query is typically executed by building a hash table for each dimension in memory and streaming the fact table past them. Each fact row refers to one row in each dimension, so the joins do not multiply the rows.

The **grain** of the fact table, what exactly one row stands for, has to be decided first. If some rows are receipts and others single items, the sums count the same money twice.

## Writing to a column store

Inserting one row means changing $k$ columns, each compressed and perhaps sorted. Column stores therefore collect new rows in a small write-friendly area, and convert many at once into compressed column files. Files already written are not modified: deletions are marked in a separate list, and a background process merges files. This is the plan of [log-structured storage](log-structured-storage.md). Queries have to read both the compressed files and the recent area, so that new rows are not missed.

## Common mistakes

**Confusing column stores with wide-column stores.** The latter are [non-relational databases](non-relational-databases.md) that group cells by row key. Despite the name, they are not built for scanning one column over all rows.

**Selecting every column.** `SELECT *` gives away the main advantage of the layout.

**Overwriting history.** If a customer moves and the dimension row is changed in place, last year's sales move to the new city as well. A usual remedy is to add a new dimension row with a period of validity and its own key.

**Expecting the ratio $k/c$ exactly.** Compression increases the gain, wide text columns distort it, and data already in memory reduces the importance of reading altogether.

## Where it fits

The [optimiser](query-optimisation.md) works in the same way for both layouts, but with other costs: reading a column is cheap, assembling a row is dear. The encodings are simple relatives of the methods in source coding. For larger data, the columns are divided among many machines, each of which computes partial sums that are then combined, as in [MapReduce](../../computer-networks/distributed-systems/mapreduce.md).
