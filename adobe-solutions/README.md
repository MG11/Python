# Adobe six-month LeetCode solution collection

The **11 problems**, in displayed order, from the signed-in Premium account's
[Adobe six-month list](https://leetcode.com/company/adobe/?favoriteSlug=adobe-six-months),
verified through the Copilot Browser extension on **December 2, 2026**.
The company heading displayed **134 questions**, but the selected **6 months**
filter and rendered list contained **11**: 1 Easy, 7 Medium, and 3 Hard.
This is a snapshot of that filter, not an all-time collection or a guarantee
about future interviews.

Start with [the question index](INDEX.md). Like `agoda-solutions`, each problem
directory contains:

- `question.md`: a useful original paraphrase of the verified contract,
  constraints, original examples, and a link to the actual LeetCode question.
- `solution.py` (10 Python 3 solutions) or `solution.sql` (Second Highest Salary).
- `README.md`: approach, algorithm state/updates, a step-by-step dry run,
  correctness reasoning, complexity, and edge cases.

All 11 description pages were accessible. No full proprietary statements or
editorials are reproduced. Solutions are original implementations for this
collection, **not retrieved accepted submissions**. Existing repository
implementations were inspected for prior art; the collection uses the same
standard techniques where appropriate, with self-contained imports and linked
list models. In particular, Merge Two Sorted Lists reuses the input nodes,
as required by the current contract, rather than copying their values.

`manifest.json` preserves the order and machine-readable paths.
`provenance.json` records browser access, scope, and implementation provenance.
There are no description-access gaps. Submission histories were not requested
or accessed, and no acceptance claims are made.

## Running the collection

From the repository root:

```bash
python3 adobe-solutions/validate.py
```

Or from this directory:

```bash
python3 validate.py
```

Requires Python **3.9+**, standard library only. SQL is executed locally with
Python's SQLite engine; the query also uses MySQL-compatible syntax. No MySQL
server or LeetCode judge was run. The harness covers original examples, boundary
cases, seeded randomized reference checks, linked-node identity and reverse
links, exhaustive small seat/array cases, small box-support layouts, and scale
cases. It also checks collection order, paths, and documentation links.
`validation.json` is regenerated with the actual results; a failure exits
nonzero and is recorded explicitly.

Run individual Python modules by importing the problem's `solution.py` and
calling its LeetCode-compatible entry point; linked-list classes are included
for local use. LeetCode supplies equivalent classes in its own judge.

Local checks are not a LeetCode submission or proof of hidden-test acceptance.
No solutions were submitted to LeetCode. Publishing this collection to GitHub
does not imply judge acceptance.
