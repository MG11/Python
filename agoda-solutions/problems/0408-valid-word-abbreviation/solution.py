class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        position = 0
        index = 0
        while index < len(abbr):
            if abbr[index].isdigit():
                if abbr[index] == "0":
                    return False
                skipped = 0
                while index < len(abbr) and abbr[index].isdigit():
                    skipped = skipped * 10 + int(abbr[index])
                    index += 1
                position += skipped
                if position > len(word):
                    return False
            else:
                if position >= len(word) or word[position] != abbr[index]:
                    return False
                position += 1
                index += 1
        return position == len(word)

"""
## Problem

Check whether an abbreviation represents the exact word.

## Algorithm

Scan the abbreviation and keep a current position in `word`.

- A digit sequence means skip that many characters.
- A leading zero or skip past the word makes it invalid.
- A letter must match the character at the current word position.
- At the end, every character in the word must have been covered.

## Complexity

- Time: `O(len(word) + len(abbr))`
- Space: `O(1)`

## Dry Run: `word = "internationalization"`, `abbr = "i12iz4n"`

| Abbreviation part | Word position before | Action | Position after |
|---|---:|---|---:|
| `i` | `0` | Match `word[0]` | `1` |
| `12` | `1` | Skip 12 characters | `13` |
| `i` | `13` | Match `word[13]` | `14` |
| `z` | `14` | Match `word[14]` | `15` |
| `4` | `15` | Skip 4 characters | `19` |
| `n` | `19` | Match final character | `20` |

Final position equals `len(word) = 20`, so the result is `true`.

## Edge Cases

- `"internationalization"` / `"i12iz4n"` is valid.
- `"a"` / `"01"` is invalid because abbreviations cannot start with zero.
- `"word"` / `"4x"` is invalid.
"""
