---
id: operating-systems/protection/access-control
title: Access control
summary: Who may do what to which object, expressed with permission lists, capabilities and roles, and checked by the system at each request.
prerequisites: [operating-systems/processes-and-scheduling/operating-system-kernel, operating-systems/memory-and-storage/file-systems]
tags: [security, protection, permissions]
aliases: [controllo degli accessi, autorizzazione, authorisation]
references:
  - title: "Operating Systems and Middleware: Supporting Controlled Interaction, chapter on processes and protection"
    author: Max Hailperin
    url: https://github.com/Max-Hailperin/Operating-Systems-and-Middleware--Supporting-Controlled-Interaction/blob/master/processes.tex
    license: CC-BY-SA-3.0
    note: Checked the access matrix, capabilities and access control lists, setuid programs, discretionary and mandatory control.
  - title: "Authorization Cheat Sheet"
    author: OWASP Cheat Sheet Series team
    url: https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authorization_Cheat_Sheet.md
    license: CC-BY-SA-4.0
    note: Checked least privilege, denial by default and the definition of role-based access control.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A computer shared by several people, or by several programs that do not trust one another, needs an answer to one question that comes up at every request: may this subject perform this operation on this object? Access control is the part of a system that stores the answers and enforces them. It is distinct from authentication, which establishes who is asking. Knowing that a request comes from Ada says nothing yet about whether Ada may read the payroll; deciding that is **authorisation**.

## The access matrix

Three kinds of thing take part. A **subject** is an active entity, such as a user or a process acting for a user. An **object** is something to be protected: a file, a directory, a device, another process. A **right** is an operation, such as read, write or execute. The complete state of the protection can be pictured as a matrix $M$ with one row for each subject and one column for each object, where the entry $M[s, o]$ is the set of rights that subject $s$ holds on object $o$. A request $(s, o, r)$ is allowed exactly when $r \in M[s, o]$.

Here is a small invented example with three users and three files.

| | notes | report | payroll |
|---|---|---|---|
| ada | read, write | read | |
| bo | read | read, write | |
| cy | | read | read, write |

The matrix is a model, not a data structure to be stored as it stands. With 1,000 users and 1,000,000 files it would have $10^9$ entries, most of them empty. Real systems store it either by columns or by rows, and the choice has consequences.

## Lists by object, capabilities by subject

Storing the matrix by columns gives each object an **access control list**, or ACL: the subjects that may use it, with their rights. For `report` the list is ada: read; bo: read, write; cy: read. The system checks a request by looking for the subject in the list of the object.

Storing it by rows gives each subject a set of **capabilities**. A capability names an object together with rights on it, and holding it is what grants the access. Ada's capabilities are (notes, read and write) and (report, read). A capability must be impossible to forge, so the kernel keeps it in its own memory and gives the process only an index, or else it is protected by hardware or cryptography.

![The same access matrix cut in two ways: a column gives the access control list of the report, and a row gives the capabilities of ada. Both agree on the shared entry, read.](../../../figures/operating-systems/protection/access-matrix-slices.svg)

Each form makes one question cheap. With ACLs it is easy to see who can use `payroll`, and to withdraw a right by editing one list, but finding everything Cy can reach requires a search through all objects. With capabilities it is the other way round. Passing on a right is natural with capabilities, since a process can hand one over, and withdrawing it is harder, because copies may have spread.

Unix combines both. When a process opens a file, the [kernel](../processes-and-scheduling/operating-system-kernel.md) checks the permissions stored with the file, a short form of ACL. If the check succeeds the process receives a file descriptor, which behaves as a capability: later reads through it are not checked against the file's permissions again. If the owner removes the read permission a minute later, the open descriptor on an ordinary local file continues to work.

## Unix permission bits

The classical Unix scheme compresses the ACL to nine bits kept in the [inode](../memory-and-storage/file-systems.md): read, write and execute for the owner, for one group, and for everybody else. They are written as three octal digits with read = 4, write = 2 and execute = 1. Mode 640 thus means read and write for the owner ($4+2$), read for the group, nothing for others.

The rule for choosing the digit is easy to get wrong. The kernel selects one class and uses that one alone: the owner's digit if the process runs as the owner, otherwise the group's digit if it belongs to the group, otherwise the last digit. It does not combine them.

```python
def allowed(user, groups, owner, group, mode, right):
    if user == owner:
        digit = mode >> 6 & 7
    elif group in groups:
        digit = mode >> 3 & 7
    else:
        digit = mode & 7
    return digit & {"r": 4, "w": 2, "x": 1}[right] != 0

for mode in (0o640, 0o604):
    print(oct(mode), [allowed(u, g, "ada", "staff", mode, "r")
          for u, g in (("ada", {"staff"}), ("bo", {"staff"}), ("cy", set()))])
```
```output
0o640 [True, True, False]
0o604 [True, False, True]
```

With mode 604, Bo is refused precisely because Bo is in the group, while Cy, a stranger, may read. The superuser is an exception: a process with full privileges bypasses the read and write checks of this scheme. On a directory the bits have another meaning. Write permission, together with execute, allows entries to be created and removed, so deleting a file normally depends on the permissions of its directory and not on those of the file.

## Roles

When people join, leave and change position, lists of individuals become impossible to keep correct. **Role-based access control** puts a level in between: users are assigned roles, and rights are given to roles. A user's rights are the union of the rights of the roles that are active. With 200 employees who each need the same 30 rights, direct assignment takes $200 \times 30 = 6000$ entries, against $200 + 30 = 230$ with one role. A new employee requires one entry instead of 30. Roles express poorly the rules that depend on the particular object, such as "a doctor may read the records of the patients under their care"; for these, systems compare attributes or relationships of subject and object.

## Who sets the rules

Under **discretionary** access control, the owner of an object decides who may use it. Ordinary file permissions work so. Under **mandatory** access control, a system-wide policy decides, and the creator of a document cannot relax it. The difference shows when a program misbehaves. A program started by Ada runs with Ada's rights and, under a discretionary scheme, can copy anything Ada can read to a place that others can read. The matrix is respected at each step and the information still escapes. A mandatory policy can forbid the second step.

Some tasks need rights that the user lacks. Changing a password means writing a file that ordinary users cannot write. Unix solves this with the setuid bit: a program so marked runs with the rights of the program file's owner. The program must then check for itself what its caller may do, and an error in it is an error with the owner's power.

## Principles and common mistakes

Two principles limit the damage of errors. **Least privilege** gives each subject the rights its task requires and no more. **Denial by default** treats a missing rule as a refusal, so that something forgotten causes a complaint and not a leak. A third, complete mediation, asks that each access be checked; descriptors that stay valid after a permission is withdrawn are a deliberate departure from it, made for speed and simplicity.

A frequent mistake is to check a right at one moment and act on it later. If a program first tests whether a path may be written and then opens it, the path may refer to another file by then; the check and the use should be one operation, such as opening the file with the right identity and handling the refusal. Another is to check in the wrong place: hiding a button in an interface protects nothing if the server accepts the request anyway. Finally, access control holds only where the system that enforces it is running. Someone who removes the disk and reads it on another machine is not asked for permission, which is why encryption of stored data complements it.
