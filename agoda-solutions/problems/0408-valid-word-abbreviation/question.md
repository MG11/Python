# 408. Valid Word Abbreviation

**Difficulty:** Easy. [Original problem](https://leetcode.com/problems/valid-word-abbreviation/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Check whether abbr describes word using literal letters and positive decimal lengths for skipped nonempty segments. Numeric runs must have no leading zero; the whole word must be consumed.
Entry point: `validWordAbbreviation`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= word length <= 20; 1 <= abbreviation length <= 10; lowercase ASCII letters and digits; numbers fit signed 32-bit integers.

## Examples and edge cases

- Arguments `["internationalization", "i12iz4n"]` -> `true`.
- Arguments `["apple", "a2e"]` -> `false`.
- Arguments `["apple", "5"]` -> `true`.
- Arguments `["apple", "a04"]` -> `false`.
- Arguments `["a", "2147483647"]` -> `false`.
- Arguments `["apple", "a0pple"]` -> `false`.

## Primary solution

**Original implementation; Python3.**
Written for this collection after inspecting the live contract. Not submitted to LeetCode and not claimed as previously accepted.

Parse each numeric run as one skip, rejecting leading zeroes and overshoots; otherwise compare the literal with the current word character.

O(len(abbr)) time; O(1) auxiliary space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
