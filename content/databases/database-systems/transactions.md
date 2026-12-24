---
id: databases/database-systems/transactions
title: Transactions
summary: Groups of operations that happen entirely or not at all, with atomicity, consistency, isolation and durability.
prerequisites: [databases/relational-databases/sql]
tags: [databases, transactions, sql]
aliases: [transazioni, proprietà ACID, ACID]
references:
  - title: "Operating Systems and Middleware: Supporting Controlled Interaction, chapter Transactions"
    author: Max Hailperin
    url: https://github.com/max-hailperin/operating-systems-and-middleware--supporting-controlled-interaction/blob/master/transactions.tex
    license: CC-BY-SA-3.0
    note: Checked the ACID properties, serialisable executions, undo and redo logging, commit and abort, nonrepeatable reads and the behaviour of read committed.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Moving 30 euros from one account to another takes two updates: subtract 30 here, add 30 there. Between them the database is in a state that should not exist, with 30 euros missing. If the machine stops at that moment, or the second update fails, or somebody computes the bank's total just then, the intermediate state does harm.

A **transaction** is a group of operations that the database treats as one unit. Either all of its changes take effect or none does, and other transactions should not see it half done. The programmer marks where the unit begins and ends; the database deals with failures and with other users.

## Beginning, committing, rolling back

`BEGIN` opens a transaction. `COMMIT` ends it and makes its changes permanent, while `ROLLBACK` ends it and cancels them. The first transaction of the example creates a table with two accounts and a rule that no balance may be negative.

```sql
BEGIN;
CREATE TABLE account (name TEXT PRIMARY KEY,
                      balance INTEGER NOT NULL CHECK (balance >= 0));
INSERT INTO account VALUES ('Ada', 100), ('Bruno', 50);
COMMIT;
```

A transaction sees its own changes before it ends, and after a rollback they are gone:

```sql
BEGIN;
UPDATE account SET balance = balance - 30 WHERE name = 'Ada';
SELECT * FROM account ORDER BY name;
```

```output
name | balance
Ada | 70
Bruno | 50
```

```sql
ROLLBACK;
SELECT * FROM account ORDER BY name;
```

```output
name | balance
Ada | 100
Bruno | 50
```

Outside `BEGIN` ... `COMMIT`, most systems run in *autocommit* mode, in which each statement is a transaction of its own. A single `UPDATE` that changes a thousand rows therefore changes all of them or none. The transfer needs two statements, so it needs an explicit transaction.

## The four properties

The usual summary is the acronym **ACID**.

**Atomicity.** All the changes of a transaction take effect, or none. It covers every reason for stopping: the program rolls back, a statement fails, the machine crashes. After a failed statement, however, some systems, SQLite among them, undo only that statement and leave the transaction open, so the program must send the `ROLLBACK` itself.

**Consistency.** A transaction that starts from a state satisfying the rules of the data leaves a state that satisfies them. The database checks the rules it has been told about, such as keys and `CHECK` conditions. Other rules, for instance that a transfer adds exactly what it subtracts, are the job of whoever writes the transaction.

**Isolation.** Transactions that run at the same time do not disturb one another. In its full form, called **serialisability**, the result is the same as if they had run one after another, in *some* order.

**Durability.** Once `COMMIT` has reported success, the changes survive a crash of the system.

The four are not independent. If each transaction, run alone, preserves the rules, the database provides atomicity and full isolation, and the initial state satisfies the rules, then consistency follows. Any execution has the effect of a sequence of complete transactions, each of which starts from a state that satisfies the rules and leaves another such state, so by induction the last state satisfies them.

## A transfer that fails halfway

The function below adds to the receiver first and then subtracts from the sender, so that a transfer that is too large fails after one update has already been made.

```python
import sqlite3

db = sqlite3.connect(":memory:", isolation_level=None)      # we write BEGIN ourselves
db.execute("CREATE TABLE account (name TEXT PRIMARY KEY, "
           "balance INTEGER NOT NULL CHECK (balance >= 0))")
db.execute("INSERT INTO account VALUES ('Ada', 100), ('Bruno', 50)")

def transfer(source, target, amount):
    db.execute("BEGIN")
    try:
        db.execute("UPDATE account SET balance = balance + ? WHERE name = ?", (amount, target))
        db.execute("UPDATE account SET balance = balance - ? WHERE name = ?", (amount, source))
        db.execute("COMMIT")
        return "committed"
    except sqlite3.Error as error:
        db.execute("ROLLBACK")
        return f"rolled back, {error}"

for amount in (30, 500):
    print(transfer("Ada", "Bruno", amount))
    print(db.execute("SELECT * FROM account ORDER BY name").fetchall())
```

```output
committed
[('Ada', 70), ('Bruno', 80)]
rolled back, CHECK constraint failed: balance >= 0
[('Ada', 70), ('Bruno', 80)]
```

In the second call Bruno's balance rises to 580 inside the transaction. The next statement would take Ada to $-430$ and is refused. The rollback then removes the 500 euros from Bruno too, and the total is 150 before and after.

The function still has a flaw: it does not check that both names exist. An `UPDATE` that matches no row is not an error, so a transfer to a misspelt name would commit and lose the money. Atomicity guarantees that the whole transaction happens, not that it is the right one.

## How all-or-nothing is possible

A disk cannot change two distant places in one step, so the database must be able to finish or undo work found half done. A common method is to keep a **log**, to which the database adds, for each change, the old and the new value of the item, and at the end of the transaction a commit record.

To roll back, it reads the entries of the transaction from last to first and restores the old values. The order matters: if an item went from 100 to 70 to 40, undoing in the order of writing would restore 100 and then 70, and leave the wrong value.

After a crash, the log on disk settles each case. If the commit record of a transaction is there, its new values are written again where necessary; if it is not, its old values are restored. The writing of that one record is the instant at which the transaction happens, and `COMMIT` reports success only when the record is safely stored. The later page on write-ahead logging and recovery gives the rules that make this correct even when the crash comes during recovery.

## Two transactions at once

Accounts $A$ and $B$ hold 100 each. Transaction $T_1$ moves 20 from $A$ to $B$, and $T_2$ pays 10% interest on both. One after the other, in either order, the total becomes 220. Now interleave the steps in all six ways that keep the order inside each transaction, treating each update as a single step:

```python
from itertools import combinations

steps = {"T1": [("A", lambda x: x - 20), ("B", lambda x: x + 20)],
         "T2": [("A", lambda x: x * 110 // 100), ("B", lambda x: x * 110 // 100)]}

for places in combinations(range(4), 2):            # where the two steps of T1 go
    order = ["T1" if i in places else "T2" for i in range(4)]
    balance, todo = {"A": 100, "B": 100}, {t: iter(s) for t, s in steps.items()}
    for t in order:
        account, change = next(todo[t])
        balance[account] = change(balance[account])
    print(" ".join(order), balance, "total", sum(balance.values()))
```

```output
T1 T1 T2 T2 {'A': 88, 'B': 132} total 220
T1 T2 T1 T2 {'A': 88, 'B': 132} total 220
T1 T2 T2 T1 {'A': 88, 'B': 130} total 218
T2 T1 T1 T2 {'A': 90, 'B': 132} total 222
T2 T1 T2 T1 {'A': 90, 'B': 130} total 220
T2 T2 T1 T1 {'A': 90, 'B': 130} total 220
```

The first and last lines are the serial executions. Lines 2 and 5 overlap in time but give the same results as line 1 and line 6, so they are serialisable: on both accounts the same transaction comes first. In line 3, $T_1$ comes first on $A$ and $T_2$ first on $B$. The 20 in transit earned no interest, and the total is 2 short. In line 4 they earned it twice. No serial order gives either result.

![Three interleavings of the transfer T1 and the interest payment T2, with the balances after each step. The two serial orders end with different balances but the same total, 220. In the third row the interest is paid while 20 is in transit, and the total is 218.](../../../figures/databases/database-systems/transaction-interleavings.svg)

## Isolation can be weakened

Full isolation costs waiting or repeated work, so systems offer weaker **isolation levels**, and in many the default is not the strongest. The failures they admit have names:

- **Dirty read**: reading a change that has not been committed. In line 3, $T_2$ reads the 80 in account $A$ while $T_1$ is still running.
- **Nonrepeatable read**: reading the same row twice and finding a different value, because another transaction committed in between.
- **Lost update**: two transactions read 100, each computes a new balance in the program, and the second write covers the first.

The common level *read committed* forbids only the first of these. It would not make every transaction above safe: if $T_2$ reads $B$ before $T_1$ writes it and $A$ after $T_1$ commits, it can still see a total that never existed. How databases provide isolation, with locks or with several versions of each row, is the subject of the later page on concurrency control.

## Common mistakes

**Reading, deciding and writing without protection.** Code that selects the balance, checks it in the program and then writes a computed value is open to lost updates at weak levels. Prefer `SET balance = balance - 30` with a constraint, or a serialisable transaction.

**Not being ready to repeat.** A database may abort a correct transaction, for example to resolve a deadlock between two that wait for each other. The program should then run the *whole* transaction again, including its reads.

**Putting outside effects inside.** A rollback does not recall an e-mail. Send it after the commit.

**Trusting silence.** If the connection breaks during `COMMIT`, the program does not know whether the transaction took effect. Giving each transfer a unique number, stored in a table with a key, makes it safe to try again.

**Taking durability for backup.** The guarantee concerns crashes. It does not cover a destroyed disk, or a wrong `DELETE` that was committed.

Transactions complete the picture given by the [relational model](../relational-databases/relational-model.md) and [SQL](../relational-databases/sql.md), in which the database moves from one valid state to another. Stores that relax them, and what they gain, are discussed under [non-relational databases](non-relational-databases.md); when copies are kept on several machines, the [CAP theorem](../../computer-networks/distributed-systems/cap-theorem.md) adds a limit of its own.
