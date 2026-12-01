class Solution:
    def longestStrChain(self, words: list[str]) -> int:
        best = {}
        longest = 0
        for word in sorted(words, key=len):
            length = 1
            for index in range(len(word)):
                predecessor = word[:index] + word[index + 1:]
                length = max(length, best.get(predecessor, 0) + 1)
            best[word] = length
            longest = max(longest, length)
        return longest

"""
## Problem

Find the longest chain where each word is formed by inserting exactly one
character into the previous word.

## Algorithm

Sort words by length. For each word, remove each character once to create every
possible predecessor.

If that predecessor already has a chain length, this word can extend it.
`best[word]` stores the longest chain ending at `word`.

## Complexity

- Time: `O(n * L^2)` if `L` is the maximum word length
- Space: `O(n)`

## Dry Run: `["a", "b", "ba", "bca", "bda", "bdca"]`

Words are processed in increasing length.

| Word | Removed-character predecessor | `best[word]` |
|---|---|---:|
| `a` | No predecessor with a chain | `1` |
| `b` | No predecessor with a chain | `1` |
| `ba` | Predecessor `a` or `b` | `2` |
| `bca` | Predecessor `ba` | `3` |
| `bda` | Predecessor `ba` | `3` |
| `bdca` | Predecessor `bca` or `bda` | `4` |

A longest chain is `"a" -> "ba" -> "bda" -> "bdca"`.

Final result: `4`.

## Example

`["a","b","ba","bca","bda","bdca"]` can produce the chain
`["a","ba","bda","bdca"]`.

## Edge Cases

- Duplicate words are allowed in input but do not extend a chain.
- A chain may have length `1`.
"""
