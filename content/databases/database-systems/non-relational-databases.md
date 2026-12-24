---
id: databases/database-systems/non-relational-databases
title: Non-relational databases
summary: Key-value, document, wide-column and graph stores, the same data in each of them, and the trade-offs that make each one useful.
prerequisites: [databases/database-systems/transactions, computer-networks/distributed-systems/cap-theorem]
tags: [databases, nosql, data-models]
aliases: [database non relazionali, NoSQL]
references:
  - title: "NoSQL"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/NoSQL
    license: CC-BY-SA-4.0
    note: Checked the four families and their example systems, limits on joins and ACID transactions, eventual consistency, denormalisation and nesting, and the history of the name.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A web shop shows an order: customer, address, and a list of products with quantities. In a relational database that page is assembled from several tables by joins, because each fact is stored once, in its own place. If nearly every request asks for exactly this page, one may prefer to store the page as a single object and fetch it in one step, accepting that some facts are now written in many places.

**Non-relational databases** start from such choices. Each family fixes a shape for the data that makes certain requests very cheap, often because all the data for a request sits on one machine, and gives up some of what the [relational model](../relational-databases/relational-model.md) offers: joins between any tables, rules checked across tables, or [transactions](transactions.md) over any group of rows. They are also called **NoSQL**, usually read as "not only SQL". The name in this sense dates from 2009, though databases without relations are older than the relational ones.

## One order in four shapes

The example has two orders. Order 1, by Ada, contains a lamp and a desk; order 2, by Bruno, contains two lamps. The figure shows how each family would hold order 1.

![The same order in four shapes. A key-value store maps the key to a value that it does not interpret, a document store sees the nested fields, a wide-column store keeps sorted cells under a row key, and a graph store keeps nodes joined by labelled edges.](../../../figures/databases/database-systems/four-data-models.svg)

**Key-value stores** offer the operations of a dictionary: put, get and delete by key. In the pure form, the value is a string of bytes that the store does not look into. Everything depends on knowing the key. Finding all the orders that contain a lamp means reading every value, or maintaining a second entry such as `orders-with:p1` by hand. Stores that keep their keys sorted can also return a range of keys. Memcached is close to the pure form. Redis goes further: its values can also be lists, sets and other structures, which it can change in place. Both serve caches, sessions and counters.

**Document stores** hold nested records, commonly in a format such as JSON, and can look inside them. One can ask for the documents whose field `customer` is `ada`, and build an index on that field. Two documents in the same collection may have different fields. MongoDB and CouchDB belong here.

**Wide-column stores**, such as Cassandra, HBase and Bigtable, arrange cells by a row key and, within a row, by a sorted column key. Different rows may have different columns, and a row can have very many. Since the cells of a row are stored in order, "the last ten readings of sensor 7 today" is one short read, if the row key is (sensor, day) and the column key is the time.

**Graph stores**, such as Neo4j, keep nodes and labelled edges and are built for following edges: friends of friends, routes, dependencies.

## Looking inside a document

SQLite can store JSON and extract fields from it, which is enough to imitate a small document store.

```sql
CREATE TABLE doc (key TEXT PRIMARY KEY, body TEXT NOT NULL);
INSERT INTO doc VALUES
 ('order:1', '{"customer": "ada", "lines": [
     {"product": "p1", "name": "Lamp", "qty": 1},
     {"product": "p2", "name": "Desk", "qty": 1}]}'),
 ('order:2', '{"customer": "bruno", "gift": true, "lines": [
     {"product": "p1", "name": "Lamp", "qty": 2}]}');
SELECT line.value->>'$.name' AS product, SUM(line.value->>'$.qty') AS sold
FROM doc, json_each(doc.body, '$.lines') AS line
GROUP BY product
ORDER BY sold DESC;
```

```output
product | sold
Lamp | 3
Desk | 1
```

Only the second order has the field `gift`, and no table had to be altered for it. The query goes *across* the grain of the documents: it wants products, while the data are grouped by order, so it opens every document. The request the layout was designed for, one order by its key, reads a single document.

## What nesting saves and what it costs

Compare an order with $k$ lines in two designs. In a normalised relational design, showing it reads one order, one customer, $k$ lines and $k$ products, that is $2k+2$ rows. For order 1, $k = 2$ and this makes 6 rows. The document takes one read.

Now the shop renames "Lamp" to "Desk lamp". The relational design changes one row. The documents repeat the name in every order that contains the product, here 2, and in a real shop perhaps thousands. Until all are rewritten, some show the old name, and if the job stops halfway they stay that way. Storing the same fact in many places to make reads cheap is called **denormalisation**. It pays when the fact is read far more often than it changes.

Repetition is not always redundancy, though. The price *at the time of purchase* belongs to the order and must not follow later changes of the price list. A relational design would also store it in the order line.

A common guideline follows: nest what is read together with its parent and has no life of its own, such as order lines. Refer by key to what is shared or grows without limit, such as products, or the full history of a customer.

## Why the shape helps with many machines

When data exceed one machine, they are divided by key, for instance by [consistent hashing](../../computer-networks/distributed-systems/consistent-hashing.md). An operation on a single key goes to one machine (and its replicas), so with the load spread evenly over the keys, twice as many machines can serve about twice as many requests. An operation that needs several keys may involve several machines, and doing it atomically requires them to agree before any of them commits.

This is why many of these systems guarantee atomicity only for one document or one row. The unit of nesting is then also the unit of safety. An order with its lines in a single document is written entirely or not at all, with no explicit transaction. Moving stock from one product document to another has no such protection, unless the system supports transactions over several documents. Some now do, at a cost in speed.

A query by anything other than the key must either ask every machine or use a second structure divided by the queried field, an index or another copy of the data, which has to be updated too. In wide-column stores, therefore, one often begins from the list of queries and writes the same data into one table for each.

## Consistency between replicas

Each piece is usually copied to several machines, and by the [CAP theorem](../../computer-networks/distributed-systems/cap-theorem.md) the store must choose what to do when they cannot communicate. Some systems refuse operations on the side without a majority; others, such as Cassandra and CouchDB, can accept writes on both sides and settle conflicts afterwards.

Suppose that two replicas of Ada's basket both hold {lamp}. During a split one receives "add desk" and the other "add chair". Keeping the version with the later time stamp loses one of the items. Taking the union gives {lamp, desk, chair}, which is right here, but would bring back an item that one side had removed. The store cannot know which rule fits: the application has to. Many stores let the programmer choose, for each operation, how many replicas must answer.

## Following edges

"Which products were bought by people who bought what Ada bought?" is a walk along edges. In a graph store each node typically leads directly to its neighbours, so once the starting node has been found the cost depends on the edges visited and not on the size of the whole graph.

```python
bought = {"ada": ["lamp", "desk"], "bruno": ["lamp"], "carla": ["desk", "chair"]}
buyers = {}
for person, products in bought.items():
    for product in products:
        buyers.setdefault(product, []).append(person)

found, edges = set(), 0
for product in bought["ada"]:
    edges += 1
    for person in buyers[product]:
        edges += 1
        for other in bought[person]:
            edges += 1
            found.add(other)
print(sorted(found - set(bought["ada"])), edges)
```

```output
['chair'] 13
```

(Carla has been added to the two customers above, to have something to find.) The count is $2 + 4 + 7 = 13$: two products, four pairs of product and buyer, seven purchases of those buyers. A relational database expresses the same walk with joins of a table of purchases with itself, and with indexes it may be fast as well. The graph form is most convenient when the number of steps is large or not known in advance.

## Choosing, and common mistakes

| Model | Cheap request | Awkward request |
|---|---|---|
| key-value | value of a known key | search by content |
| document | one nested record, or by an indexed field | facts shared by many records |
| wide-column | a range inside one row | queries not planned for |
| graph | paths from a given node | totals over all nodes |
| relational | varied questions, joins, rules across tables | spreading joins and writes over many machines |

**"No schema" does not mean no structure.** The programs that read `customer` and `lines` rely on them. If the database does not check the fields, every reader must cope with all the versions ever written.

**Wide-column is not columnar.** A columnar database is typically a relational system for analysis that stores each column contiguously, to add up one column over many rows.

**"Relational databases cannot grow" and "NoSQL has no transactions" are both too strong.** Relational data can be divided among machines too, and several non-relational systems offer transactions, sometimes with restrictions.

A sound order of work is to write down the requests, their frequency, and which facts must never disagree, and only then to choose. If the questions are varied or not yet known, the relational model is a good default, since it favours no single one of them.
