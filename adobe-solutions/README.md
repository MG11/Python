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
editorials are reproduced. **6 user-accepted Python3 submissions** are preserved,
selected as the most recent displayed Accepted submission for each solved
question. Five remain primary solutions. At the user's request on December 3,
the seat-distance primary solution now scans zero-runs in `O(n)` time and
`O(1)` auxiliary space; its accepted two-pass source remains separately in
`solution_accepted.py`. The other five questions retain original implementations
because their histories displayed **No data**. Thus there are five accepted
and six original primary solutions, plus the preserved seat-distance reference.

**Known issue in an accepted snapshot:** the median-stream submission returns
`-4` for `[-8,-5,-4]`, whose median is `-5`. Its original source is preserved
in `solution.py`; the separately labeled
[solution_fixed.py](problems/0295-find-median-from-data-stream/solution_fixed.py)
corrects one heap-root comparison and imports `heapq`. The correction passes
local checks but was not submitted. Historical acceptance is not a guarantee
that a source passes every valid case.

`manifest.json` preserves the order and machine-readable paths.
`provenance.json` records browser access, scope, and implementation provenance.
All 11 histories were checked through the authorized browser; there were no
access gaps. Accepted submission URLs, displayed dates, and historical testcase
counts are recorded per problem. `source-fidelity.json` and the validator check
the six preserved sources against browser-computed fingerprints.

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

Accepted sources keep their original code, comments, names, and judge-provided
dependencies. Only browser line-number decorations and trailing whitespace
were removed. The harness supplies `List`, `Optional`, `ListNode`, and `heapq`
where LeetCode normally provides them; it does not edit accepted source files.
For independent execution of those snapshots, supply the same judge context.
Other Python solutions include their imports and models.

The report uses `passed_with_known_source_issue` when all checks succeed while
also confirming the archived median failure. Comprehensive median correctness
checks run against the corrected variant, not falsely against the archived one.

Local checks are not a LeetCode submission or proof of hidden-test acceptance.
No solutions were submitted to LeetCode. Publishing this collection to GitHub
does not imply judge acceptance.
