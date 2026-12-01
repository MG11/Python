from collections import Counter


class Solution:
    def countOfAtoms(self, formula: str) -> str:
        counts = Counter()
        multipliers = []
        multiplier = 1
        repeat = 1
        index = len(formula) - 1
        while index >= 0:
            char = formula[index]
            if char.isdigit():
                end = index + 1
                while index >= 0 and formula[index].isdigit():
                    index -= 1
                repeat = int(formula[index + 1:end])
            elif char == ")":
                multipliers.append(multiplier)
                multiplier *= repeat
                repeat = 1
                index -= 1
            elif char == "(":
                multiplier = multipliers.pop()
                index -= 1
            else:
                end = index + 1
                while formula[index].islower():
                    index -= 1
                atom = formula[index:end]
                counts[atom] += multiplier * repeat
                repeat = 1
                index -= 1
        return "".join(atom + (str(counts[atom]) if counts[atom] > 1 else "")
                       for atom in sorted(counts))

"""
## Problem

Parse a chemical formula and count every element.

## Algorithm

This implementation scans the formula from right to left.

- Digits are converted into a pending repeat count.
- `)` saves the current multiplier and applies the pending count.
- `(` restores the previous multiplier.
- An element adds `multiplier * repeat` to its count.

The elements are sorted by name before constructing the output.

## Complexity

- Time: `O(n + u log u)` where `u` is the number of unique elements
- Space: `O(n)` for the multipliers and counter

## Dry Run: `"H2O"`

| Character | Current action | Counter |
|---|---|---|
| `H` | Add `H` with multiplier `1` | `{H: 1}` |
| `2` | Set pending repeat to `2` | Still `{H: 1}` |
| `O` | Add `O` and apply the previous atom's repeat to `H` | `{H: 2, O: 1}` |

The implementation scans from right to left, but the resulting counts are:

| Atom | Count |
|---|---:|
| `H` | `2` |
| `O` | `1` |

Final result: `"H2O"`.

## Example

`H2O` becomes `"H2O"`.
`Mg(OH)2` becomes `"H2MgO2"`.

## Edge Cases

- Elements may have multiple letters, such as `"Mg"`.
- Nested groups are supported.
- Counts equal to `1` omit the numeric suffix.
"""
