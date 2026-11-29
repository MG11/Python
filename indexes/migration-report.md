# Migration report

- Original tracked files/directories considered: 446
- Canonical problems: 223
- Exact duplicate problem files removed: 16
- Supporting files moved: 19
- Distinct implementations and documents were retained as variants.
- High-confidence title aliases for the same problem were consolidated.
- Same-ID collisions were retained when the source names indicate different problems or a likely incorrect legacy ID.
- Six legacy redirect READMEs were link-corrected; their exact original bytes remain in adjacent `legacy-readme.txt` files.
- Four Python syntax errors existed before the migration and are documented below.

## Intentionally retained ID collisions

- `73`: Edit Distance and Set Matrix Zero
- `151`: Reverse Words in String and Reverse String
- `703`: Kth Largest Element in a Stream and a legacy Kth Largest Element file

## Pre-existing Python syntax errors

- `problems/binary-search/cutting-wood/solutions/python.py`
- `problems/stacks-queues/next-largest-number-to-the-right/solutions/python.py`
- `problems/tries/0208-implement-trie/solutions/python.py`
- `problems/tries/0211-design-word-dictionary/solutions/python.py`
