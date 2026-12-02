# Agoda LeetCode solution collection

All **35 problems** in the signed-in Premium account's [Agoda All-time company list](https://leetcode.com/company/agoda/?favoriteSlug=agoda-all), inspected through Copilot Browser in Chrome on November 30, 2026.

The primary solutions reuse **23 user-accepted submissions** in their original languages (21 Python3, 2 C++). The other **12** are original Python3 implementations. All 35 descriptions and all 23 accepted submission sources were accessible; no retrieval gaps remain.

Start with [the question index](INDEX.md). Each problem directory contains `question.md` with a paraphrased contract, constraints, examples, algorithm, complexity, source link, and provenance, plus `solution.py` or `solution.cpp`. Each also has a `README.md` explaining the actual solution's approach, DP state and transition (or algorithm state and updates for non-DP solutions), step-by-step dry-run tables, complexity, and edge cases. Dry runs use examples from the question or existing solution comments; solution source files remain unchanged. `manifest.json` is the machine-readable index. No proprietary editorials or full problem statements were copied.

## Running the collection

Run from this directory:

```bash
python3 validate.py
```

Requires Python 3.9+ and a C++17 compiler (`c++`) for the two preserved C++ solutions. Uses only standard libraries; no packages or network access are needed. The harness supplies LeetCode's normal `List`, `itertools`, `math`, and C++ `vector` environment without editing accepted source files. Every test gets a fresh solution instance. Temporary C++ build files are removed automatically.

`validation.json` records local example/edge-case results, randomized checks, and scale checks. A passing local suite is not a new LeetCode submission or proof of acceptance against hidden cases. The 23 historical acceptances are separately documented with submission URLs and displayed timestamps.

**Capture-machine limitation:** the installed C++ compiler exits with code 69 because its Xcode license has not been accepted. No independent alternative compiler was installed. Both C++ sources retain browser-verified historical acceptance, but local compilation could not proceed. The Python checks can be run independently with `python3 validate.py --python-only`; the resulting report explicitly marks problems 202 and 78 as locally unverified. Accepting license terms must be done by the user, not the agent.

## Preservation and scope

User source content is preserved, including debug prints, redundant classes, comments, and judge-supplied dependencies; browser-rendered line-number decorations were removed and a final newline added. Important implementation caveats are documented rather than silently corrected. In particular, the user's LIS implementation is quadratic, and their Sort Colors implementation makes two passes; their optional follow-ups call for different approaches.

All 23 saved accepted sources are also checked against normalized lengths and checksums from freshly reopened submission pages. `source-fidelity.json` documents the normalization and evidence; it ignores only trailing whitespace, not code or indentation.

"All" means the **35 company-tagged problems visible in this All-time list at capture time**, not every question Agoda has ever asked. The default 3-month list contained only 3 problems. Architecture, booking-platform, code-review, and behavioral prompts from interview reports are a separate scope and are not included here.

The collection is local. It has not been uploaded, made public, or submitted to LeetCode. Accepted source code and submission metadata should remain in the user's private storage.

To regenerate notes and the index after editing the curated catalog:

```bash
python3 build_collection.py
```
