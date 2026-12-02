# 176. Second Highest Salary

**Medium; SQL** | [Actual LeetCode question](https://leetcode.com/problems/second-highest-salary/description/)

**Original paraphrase**, verified through signed-in Copilot Browser on
December 2, 2026. Follow the link for the full statement.

## Schema and output

`Employee(id INT PRIMARY KEY, salary INT)` contains one row per employee.
Return a single row with column name `SecondHighestSalary` containing the
second-largest **distinct** salary. If fewer than two distinct salaries
exist, the one output value must be SQL `NULL`, not an empty result set.

The page also offers a Pandas variant; this collection supplies SQL.
No numerical row-count or salary-range constraints were stated on the page.

## Original examples and boundaries

Salaries `[450,450,280,90] -> [(280,)]`.
Salaries `[450,450] -> [(NULL,)]`. Duplicate maxima do not occupy second rank.

## Solution and evidence

[Original SQL solution](solution.sql) | [Explanation and dry run](README.md).
Two aggregate scans: `O(n)` time without an index. Actual query plans vary.
Validated using standard-library SQLite; syntax also works in MySQL.
No live MySQL or LeetCode execution is claimed.
Local results: [validation.json](../../validation.json).
