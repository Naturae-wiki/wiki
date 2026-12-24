---
id: software-engineering/building-software/version-control
title: Version control
summary: Keeping the history of a project as a graph of snapshots, with branches as movable names and merges computed from a common ancestor.
prerequisites: [discrete-mathematics/graph-theory/graphs, cryptography/symmetric-cryptography/cryptographic-hash-functions]
tags: [version-control, git, software-tools]
aliases: [controllo di versione, sistema di controllo delle versioni, git]
references:
  - title: "The Turing Way: Merging Branches in Git"
    author: The Turing Way Community
    url: https://github.com/the-turing-way/the-turing-way/blob/main/book/website/reproducible-research/vcs/vcs-git-merge.md
    license: CC-BY-4.0
    note: Checked when merge conflicts arise and the advice to integrate often.
  - title: "The Turing Way: The git commit Command; General information about git"
    author: The Turing Way Community
    url: https://github.com/the-turing-way/the-turing-way/blob/main/book/website/reproducible-research/vcs/vcs-git-commit.md
    license: CC-BY-4.0
    note: Checked that a commit is a stored version with author, date and message, identified by a hash.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Anyone who has kept files called `report-final` and `report-final-2` has done version control by hand. The copies show what the work looked like, but not which came from which, who changed what, or how to combine two sets of changes made at the same time. A version control system records these things. The idea to keep in mind is a graph: each vertex is a snapshot of the whole project, and each edge points from a snapshot to the one it was made from. This page describes the model of Git, a widely used system; others differ in details.

## Commits form a graph

A **commit** is a record containing a snapshot of all tracked files, the identifiers of its **parents**, an author, a date and a message explaining the change. The first commit has no parent, an ordinary commit has one, and a **merge commit** has two or more. The history is thus a directed [graph](../../discrete-mathematics/graph-theory/graphs.md) with edges from child to parent.

This graph has no directed cycle. A commit names its parents by identifiers computed from their contents, as described below, so the parents must exist before it does. Following edges leads to commits made earlier, and a path can never return to its start. The commits that can be reached from $X$ along the edges are the **ancestors** of $X$; here we count $X$ among them.

A **branch** is a name that points to one commit. Committing on a branch creates a new vertex whose parent is the commit the name pointed to, then moves the name to the new vertex. Creating a branch therefore copies no files, and it is only a way to give a second name a different future.

## Names computed from contents

Git identifies each stored object by a [cryptographic hash](../../cryptography/symmetric-cryptography/cryptographic-hash-functions.md) of its content. A file is stored as a *blob*, a directory as a *tree* that lists names with the identifiers of blobs and other trees, and a commit contains the identifier of its top tree. For a file, the hashed text is the word `blob`, the length in bytes, a zero byte and the content. In the traditional format the function is SHA-1.

```python
import hashlib

def blob_id(content):
    header = b"blob %d\0" % len(content)
    return hashlib.sha1(header + content).hexdigest()

print(blob_id(b"hello\n"))
print(blob_id(b"hello!\n"))
```
```output
ce013625030ba8dba906f756967f9e9ca394464a
4effa19f4f75f846c3229b9dbdbad14eff362f32
```

Three properties follow. Equal files have equal identifiers, so a file unchanged between two commits is stored once and snapshots are cheap. In a project with 100 files in one directory, a commit that edits one of them adds three objects: a blob, a tree and the commit. Second, a commit's identifier depends on its parents' identifiers, and through them on the entire history: altering an old file changes its blob, the trees above it, that commit and every descendant. An alteration is thus visible to anyone who knows the latest identifier, unless the attacker can supply a second content with the same hash. For SHA-1, pairs of different contents with equal hashes can now be constructed, although no practical way is known to match a given content that was not prepared for it. Git therefore also offers a format based on SHA-256. Third, "changing" a commit is impossible in the strict sense. Commands that rewrite history create new commits and move a name to them.

## Merging with a common ancestor

Two people start from the same version and work separately. To combine the results it is not enough to compare the two final versions. Where they differ, the comparison cannot say who made the change. A third version is needed: the **merge base**, a common ancestor of both commits that is not an ancestor of another common ancestor.

A **three-way merge** then decides each piece of the file from its value in the base, $o$, and in the two versions, $a$ and $b$:

- if $a = b$, take that value;
- if $a = o$, only the other side changed it: take $b$;
- if $b = o$, take $a$;
- otherwise both sides changed it differently: this is a **conflict**, left for a person to resolve.

Take a configuration file with four lines. Commits are made in the order A, B, C on the branch `main`, and D, E on a branch `feature` that starts at B.

```python
parents = {"A": [], "B": ["A"], "C": ["B"], "D": ["B"], "E": ["D"]}
files = {
    "B": ["port 80", "log off", "size 10", "lang en"],
    "C": ["port 80", "log on", "size 20", "lang en"],
    "E": ["port 8080", "log off", "size 30", "lang en"],
}

def ancestors(c):
    return {c}.union(*(ancestors(p) for p in parents[c]))

def merge_bases(x, y):
    common = ancestors(x) & ancestors(y)
    return [c for c in sorted(common)
            if not any(c in ancestors(d) for d in common - {c})]

def merge(o, a, b):
    if a == b or b == o:
        return a
    return b if a == o else f"CONFLICT ({a} / {b})"

base, = merge_bases("C", "E")
print("base", base)
for o, a, b in zip(files[base], files["C"], files["E"]):
    print(merge(o, a, b))
```
```output
base B
port 8080
log on
CONFLICT (size 20 / size 30)
lang en
```

By hand: the ancestors of C are A, B, C and those of E are A, B, D, E. The common ones are A and B, and A is an ancestor of B, so the base is B. The port was changed on `feature` alone and the log setting on `main` alone, so both changes are kept. The size went from 10 to 20 on one side and to 30 on the other, and no rule can tell which was meant. After a person chooses, the result is recorded as a commit M with parents C and E.

![The commit graph of the example, with edges pointing to parents and the merge commit M joining C and E, above a table of the four lines in the base and both versions with the result of the three-way rule.](../../../figures/software-engineering/building-software/version-control-merge.svg)

The example pairs lines by position. Real tools first align the versions, since lines may have been added or removed, and treat changes that touch or overlap the same region as a conflict.

**A limiting case.** If `main` had stayed at B, the merge base would be B itself, and each line of $a$ would equal $o$. The rules then take the version from E everywhere. No new content is needed, so Git can simply move the name `main` forward to E, which is called a **fast-forward**. In some histories, on the other hand, there are several merge bases, for example after two branches have each merged the other's earlier state, and the tool must combine them first.

## Working with others

In a **distributed** system such as Git, each developer normally has a full copy of the history. Copies exchange the commits the other side lacks, and equal identifiers mean equal contents, so finding what is missing needs no central numbering. Work then follows a rhythm: branch, commit in small steps, bring in the others' changes, merge.

Small commits with one purpose each are valuable later. A message that gives the reason for a change answers the question a reader will ask in a year. If a fault appeared somewhere among 1,000 successive commits and one can test any of them, binary search finds the first bad one in about ten tests, since $2^{10} = 1024$, provided that once the fault appears it stays.

## Common mistakes

A merge without conflicts is not necessarily correct. If one branch renames a function and the other adds a call to the old name in a different file, the text merges cleanly and the program breaks, so tests should run on the merged result. Branches that live for months accumulate conflicts, and integrating often keeps them small. Rewriting commits that others have already received leaves two versions of the same work in circulation. Passwords committed by accident stay in the history after the file is deleted, so they must be replaced, not just removed. Large binary files that change often enlarge every full copy, and line-based merging does not help with them.

Version control is the ground on which [software testing](software-testing.md) and [continuous integration](continuous-integration-and-delivery.md) stand: each commit is an exact state that can be built and tested again, as far as the files determine it.
