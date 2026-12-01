# 726. Number of Atoms

**Difficulty:** Hard. [Original problem](https://leetcode.com/problems/number-of-atoms/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Count element names in a valid chemical formula with concatenation, nested parentheses, and optional positive multipliers. Return alphabetically sorted names followed by counts, omitting a count of one.
Entry point: `countOfAtoms`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= formula length <= 1000; ASCII letters, digits and parentheses; valid syntax; final atom counts fit signed 32-bit integers. Element names start uppercase and may continue lowercase.

## Examples and edge cases

- Arguments `["H2O"]` -> `"H2O"`.
- Arguments `["Mg(OH)2"]` -> `"H2MgO2"`.
- Arguments `["K4(ON(SO3)2)2"]` -> `"K4N2O14S4"`.
- Arguments `["(He12O)10"]` -> `"He120O10"`.

## Primary solution

**Original implementation; Python3.**
Written for this collection after inspecting the live contract. Not submitted to LeetCode and not claimed as previously accepted.

Parse right-to-left. A stack tracks group multipliers, so each atom can immediately add its fully multiplied count without repeatedly merging maps. Parse whole multi-digit counts and multi-letter names.

O(L + A log A) time under bounded element-name comparisons; O(L+A) auxiliary space, where A is the number of distinct atoms.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
