# 176. Second Highest Salary

[Question](question.md) | [Solution](solution.sql)

## Approach

Find the overall maximum salary. Exclude all salaries equal to that maximum,
then take the maximum of the remaining salaries. This naturally implements
distinct rank without sorting or selecting duplicate maximum rows.

## Query state and operations

The scalar subquery `(SELECT MAX(salary) FROM Employee)` supplies the largest
salary. The outer `WHERE salary < ...` keeps only lower values.
The ungrouped outer `MAX` always returns exactly one row, with `NULL` when
there are no qualifying values. The alias supplies the required column name.

## Dry run

| Phase | Values / result |
|---|---|
| Employee salaries | `[450,450,280,90]` |
| Inner maximum | `450` |
| Rows surviving `< 450` | `[280,90]` |
| Outer maximum | `280` |
| Output | One column `SecondHighestSalary`, one row containing `280` |

For `[450,450]`, no row passes the filter, but the outer aggregate still
returns one row containing `NULL`.

## Why it works

Removing every occurrence of the global maximum leaves exactly the salaries
at rank two or lower. Their maximum is the second-largest distinct salary.
If that set is empty, the aggregate's `NULL` is exactly the required result.

## Complexity and edge cases

Without a salary index, two scans take `O(n)` time with constant aggregate
state. The database optimizer controls actual workspace and execution.
A salary index may accelerate maximum/range access. Sorting distinct values
is an alternative, typically `O(n log n)` without helpful indexing; a naked
`OFFSET` query needs an outer scalar/aggregate to preserve the `NULL` row.

Empty tables, a single salary, duplicate maxima, negatives, and SQL `NULL`
values are covered locally. `MAX` ignores `NULL`, and the comparison excludes
it. Local execution uses SQLite, not a MySQL service.
