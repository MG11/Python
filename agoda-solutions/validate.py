"""Offline checks for collected solutions; accepted files remain unchanged."""

import argparse
import contextlib
import copy
import io
import itertools
import json
import math
import random
import runpy
import subprocess
import tempfile
from collections import Counter, deque
from pathlib import Path
from typing import List


ROOT = Path(__file__).resolve().parent
CATALOG = json.loads((ROOT / "catalog.json").read_text())
MANIFEST = json.loads((ROOT / "manifest.json").read_text())
PROBLEMS = {p["id"]: p for p in MANIFEST["problems"]}
RESULTS = {i: {"examples": 0, "differential": 0, "scale": 0, "stdout_observed": False}
           for i in PROBLEMS}
CLASSES = {}
RNG = random.Random(20261130)


def source_fidelity_checks():
    evidence = json.loads((ROOT / "source-fidelity.json").read_text())
    accepted_ids = {str(i) for i, p in PROBLEMS.items() if p["previously_solved"]}
    assert set(evidence["accepted_sources"]) == accepted_ids
    for key, (expected_hash, expected_length) in evidence["accepted_sources"].items():
        source = (ROOT / PROBLEMS[int(key)]["solution"]).read_text()
        normalized = "\n".join(line.rstrip() for line in source.splitlines()).rstrip()
        checksum = 2166136261
        for char in normalized:
            checksum = ((checksum ^ ord(char)) * 16777619) & 0xffffffff
        assert (f"{checksum:08x}", len(normalized)) == (expected_hash, expected_length), (
            "Accepted source differs from browser evidence", key,
            f"{checksum:08x}", len(normalized), expected_hash, expected_length,
        )
    return len(accepted_ids)


def invoke(problem_id, args):
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        if problem_id not in CLASSES:
            namespace = runpy.run_path(
                str(ROOT / PROBLEMS[problem_id]["solution"]),
                init_globals={"List": List, "math": math, "itertools": itertools,
                              "deque": deque},
            )
            CLASSES[problem_id] = namespace["Solution"]
        instance = CLASSES[problem_id]()
        actual = getattr(instance, CATALOG[str(problem_id)]["method"])(*args)
    RESULTS[problem_id]["stdout_observed"] |= bool(output.getvalue())
    return actual


def check(problem_id, args, expected, group="examples"):
    copied = copy.deepcopy(args)
    actual = invoke(problem_id, copied)
    mode = CATALOG[str(problem_id)].get("comparison")
    if mode == "inplace":
        assert actual is None, (problem_id, "Expected an in-place method returning None")
        actual = copied[0]
    elif mode == "triplets":
        actual = sorted(tuple(sorted(t)) for t in actual)
        expected = sorted(tuple(sorted(t)) for t in expected)
    elif mode == "reorganized":
        text = args[0]
        possible = max(Counter(text).values()) <= (len(text) + 1) // 2
        if possible:
            assert Counter(actual) == Counter(text), (problem_id, args, actual)
            assert all(a != b for a, b in zip(actual, actual[1:])), (args, actual)
        else:
            assert actual == "", (args, actual)
        RESULTS[problem_id][group] += 1
        return
    assert actual == expected, (problem_id, args, actual, expected)
    RESULTS[problem_id][group] += 1


def cpp_checks():
    happy_inputs = [args[0] for args, _ in CATALOG["202"]["cases"]]
    happy_inputs += list(range(1, 501))
    happy_inputs += [RNG.randint(1, 2147483647) for _ in range(200)]
    subset_inputs = [args[0] for args, _ in CATALOG["78"]["cases"]]
    subset_inputs += [[-10, -1, 2, 5], list(range(10))]
    for problem_id, inputs in [(202, happy_inputs), (78, subset_inputs)]:
        source = (ROOT / PROBLEMS[problem_id]["solution"]).read_text()
        prelude = "#include <vector>\n#include <iostream>\nusing namespace std;\n"
        if problem_id == 202:
            driver = """
int main() {
    int n;
    while (cin >> n) { Solution s; cout << (s.isHappy(n) ? "true" : "false") << '\\n'; }
}
"""
            input_text = "\n".join(map(str, inputs)) + "\n"
        else:
            driver = """
int main() {
    int n;
    while (cin >> n) {
        vector<int> a(n); for (int &x : a) cin >> x;
        Solution s; auto output = s.subsets(a);
        cout << '[';
        for (size_t i=0; i<output.size(); ++i) {
            if (i) cout << ','; cout << '[';
            for (size_t j=0; j<output[i].size(); ++j) {
                if (j) cout << ','; cout << output[i][j];
            }
            cout << ']';
        }
        cout << "]\\n";
    }
}
"""
            input_text = "\n".join(
                str(len(a)) + " " + " ".join(map(str, a)) for a in inputs
            ) + "\n"
        with tempfile.TemporaryDirectory(prefix="agoda-validation-") as directory:
            binary = str(Path(directory) / "solution")
            subprocess.run(["c++", "-std=c++17", "-O2", "-x", "c++", "-", "-o", binary],
                           input=prelude + source + driver, text=True, check=True,
                           timeout=120)
            completed = subprocess.run([binary], input=input_text, text=True,
                                       capture_output=True, check=True, timeout=30)
        actuals = [json.loads(line) for line in completed.stdout.splitlines()]
        assert len(actuals) == len(inputs)
        for index, (args, actual) in enumerate(zip(inputs, actuals)):
            if problem_id == 202:
                visited = set()
                value = args
                while value != 1 and value not in visited:
                    visited.add(value)
                    value = sum(int(digit) ** 2 for digit in str(value))
                assert actual == (value == 1), (problem_id, args, actual)
            else:
                expected = [
                    tuple(sorted(args[i] for i in range(len(args)) if mask & (1 << i)))
                    for mask in range(1 << len(args))
                ]
                assert sorted(tuple(sorted(s)) for s in actual) == sorted(expected)
            example_count = len(CATALOG[str(problem_id)]["cases"])
            group = "examples" if index < example_count else "differential"
            RESULTS[problem_id][group] += 1


def atom_reference(formula):
    index = 0

    def number():
        nonlocal index
        start = index
        while index < len(formula) and formula[index].isdigit():
            index += 1
        return int(formula[start:index]) if index > start else 1

    def group():
        nonlocal index
        counts = Counter()
        while index < len(formula) and formula[index] != ")":
            if formula[index] == "(":
                index += 1
                inner = group()
                assert formula[index] == ")"
                index += 1
                repeat = number()
                for atom, count in inner.items():
                    counts[atom] += count * repeat
            else:
                start = index
                index += 1
                while index < len(formula) and formula[index].islower():
                    index += 1
                atom = formula[start:index]
                counts[atom] += number()
        return counts

    counts = group()
    assert index == len(formula)
    return "".join(atom + (str(count) if count != 1 else "")
                   for atom, count in sorted(counts.items()))


def random_formula(depth=0):
    parts = []
    for _ in range(RNG.randint(1, 3)):
        if depth < 3 and RNG.randrange(3) == 0:
            part = "(" + random_formula(depth + 1) + ")"
        else:
            part = RNG.choice(["H", "He", "Na", "Cl", "Mg", "O"])
        count = RNG.randint(1, 12)
        parts.append(part + (str(count) if count > 1 else ""))
    return "".join(parts)


def tree_reference(n, edges):
    graph = [[] for _ in range(n)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    eccentricities = []
    for source in range(n):
        distances = [-1] * n
        distances[source] = 0
        queue = deque([source])
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if distances[neighbor] == -1:
                    distances[neighbor] = distances[node] + 1
                    queue.append(neighbor)
        eccentricities.append(max(distances))
    diameter = max(eccentricities)
    return "".join("1" if e == diameter else "0" for e in eccentricities)


def chain_reference(words):
    def predecessor(short, long):
        if len(long) != len(short) + 1:
            return False
        index = 0
        for char in long:
            if index < len(short) and short[index] == char:
                index += 1
        return index == len(short)

    ordered = sorted(set(words), key=len)
    best = [1] * len(ordered)
    for i, word in enumerate(ordered):
        for j in range(i):
            if predecessor(ordered[j], word):
                best[i] = max(best[i], best[j] + 1)
    return max(best)


def removal_reference(text, k):
    while True:
        for i in range(len(text) - k + 1):
            if len(set(text[i:i + k])) == 1:
                text = text[:i] + text[i + k:]
                break
        else:
            return text


def valid_abbreviations(word):
    abbreviations = set()
    for mask in range(1 << len(word)):
        parts = []
        count = 0
        for i, char in enumerate(word):
            if mask & (1 << i):
                count += 1
            else:
                if count:
                    parts.append(str(count))
                    count = 0
                parts.append(char)
        if count:
            parts.append(str(count))
        abbreviations.add("".join(parts))
    return abbreviations


def randomized_checks():
    for n in range(2, 51):
        for k in range(1, 51):
            position = 0
            direction = 1
            for _ in range(k):
                position += direction
                if position in (0, n - 1):
                    direction *= -1
            check(3178, [n, k], position, "differential")
    for _ in range(300):
        nums = [RNG.randint(1, 10) for _ in range(RNG.randint(1, 10))]
        k = RNG.randint(0, 200)
        count = sum(math.prod(nums[i:j]) < k
                    for i in range(len(nums)) for j in range(i + 1, len(nums) + 1))
        check(713, [nums, k], count, "differential")
        values = [RNG.randint(-5, 5) for _ in range(RNG.randint(1, 10))]
        pivots = [i for i in range(len(values)) if sum(values[:i]) == sum(values[i + 1:])]
        check(724, [values], pivots[0] if pivots else -1, "differential")
        formula = random_formula()
        check(726, [formula], atom_reference(formula), "differential")
        words = ["".join(RNG.choice("abc") for _ in range(RNG.randint(1, 5)))
                 for _ in range(RNG.randint(1, 15))]
        check(1048, [words], chain_reference(words), "differential")
        n = RNG.randint(2, 30)
        edges = [[i, RNG.randrange(i)] for i in range(1, n)]
        check(3787, [n, edges], tree_reference(n, edges), "differential")
        text = "".join(RNG.choice("abc") for _ in range(RNG.randint(1, 15)))
        k = RNG.randint(2, 5)
        check(1209, [text, k], removal_reference(text, k), "differential")
        check(1331, [values], [1 + len({x for x in values if x < v}) for v in values],
              "differential")
        intervals = []
        for _ in range(RNG.randint(1, 15)):
            start = RNG.randint(0, 20)
            intervals.append((start, RNG.randint(start, 25)))
        expected = max(sum(a <= end and b >= start for a, b in intervals)
                       for start, end in intervals)
        check(3893, [[a for a, _ in intervals], [b for _, b in intervals]],
              expected, "differential")
        degree = max(Counter(values).values())
        shortest = min(j - i for i in range(len(values))
                       for j in range(i + 1, len(values) + 1)
                       if max(Counter(values[i:j]).values()) == degree)
        # Nonnegative transformation keeps equality classes and meets problem 697's contract.
        check(697, [[v + 5 for v in values]], shortest, "differential")
    for length in range(1, 9):
        for letters in itertools.product("abc", repeat=length):
            check(767, ["".join(letters)], "valid", "differential")
    for _ in range(100):
        word = "".join(RNG.choice("abc") for _ in range(RNG.randint(1, 7)))
        valid = valid_abbreviations(word)
        candidates = sorted(valid)
        candidates += ["0" + a for a in sorted(valid)[:10]]
        candidates += ["".join(RNG.choice("abc01239") for _ in range(RNG.randint(1, 10)))
                       for _ in range(20)]
        for abbr in candidates:
            if len(abbr) <= 10:
                check(408, [word, abbr], abbr in valid, "differential")


def scale_checks():
    check(3178, [50, 50], 48, "scale")
    check(713, [[1] * 30000, 2], 30000 * 30001 // 2, "scale")
    check(724, [[1] * 10000], -1, "scale")
    check(726, ["(" * 499 + "He" + ")" * 499], "He", "scale")
    words = ["a" * i for i in range(1, 17)]
    check(1048, [words * 62 + words[:8]], 16, "scale")
    check(767, ["a" * 250 + "b" * 250], "valid", "scale")
    check(767, ["a" * 251 + "b" * 249], "", "scale")
    n = 100000
    check(3787, [n, [[i - 1, i] for i in range(1, n)]],
          "1" + "0" * (n - 2) + "1", "scale")
    check(3787, [n, [[0, i] for i in range(1, n)]], "0" + "1" * (n - 1), "scale")
    check(1209, ["a" * 100000, 10000], "", "scale")
    check(1209, ["ab" * 50000, 2], "ab" * 50000, "scale")
    check(1331, [list(range(99999, -1, -1))], list(range(100000, 0, -1)), "scale")
    points = list(range(0, 200000, 2))
    check(3893, [points, points], 1, "scale")
    check(3893, [[0] + points[1:], [1000000000] + points[1:]], 100000, "scale")
    check(408, ["a" * 20, "20"], True, "scale")
    check(408, ["a" * 20, "2147483647"], False, "scale")
    check(697, [[49999] * 50000], 50000, "scale")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--python-only", action="store_true",
                        help="Explicitly skip the C++ checks when the compiler is unavailable.")
    options = parser.parse_args()
    assert len(PROBLEMS) == 35
    sources_verified = source_fidelity_checks()
    for problem_id in PROBLEMS:
        if PROBLEMS[problem_id]["language"] == "C++":
            continue
        for args, expected in CATALOG[str(problem_id)]["cases"]:
            check(problem_id, args, expected)
    if not options.python_only:
        cpp_checks()
    randomized_checks()
    scale_checks()
    assert all(RESULTS[i]["examples"] > 0 for i, p in PROBLEMS.items()
               if p["language"] != "C++" or not options.python_only)
    original_ids = {p["id"] for p in MANIFEST["problems"] if not p["previously_solved"]}
    assert len(original_ids) == 12
    assert all(RESULTS[i]["differential"] and RESULTS[i]["scale"] for i in original_ids)
    report = {
        "status": "passed-python-with-cpp-unverified" if options.python_only else "passed",
        "problems_tested": 33 if options.python_only else 35,
        "python_solutions_tested": 33,
        "cpp_solutions_compiled_and_tested": 0 if options.python_only else 2,
        "cpp_unverified_problem_ids": [202, 78] if options.python_only else [],
        "original_solutions_differential_and_scale_tested": 12,
        "accepted_sources_matching_browser_checksums": sources_verified,
        "seed": 20261130,
        "total_checks": sum(sum(r[k] for k in ("examples", "differential", "scale"))
                            for r in RESULTS.values()),
        "per_problem": RESULTS,
        "limitations": [
            "Local examples, independent small-input oracles, and scale checks are not hidden-judge acceptance.",
            "The 23 previously accepted submissions retain their displayed historical acceptance metadata.",
            "Judge-provided imports/types are supplied by the harness; accepted source files remain unchanged.",
            "Fresh instances match the online judge's single-method-call lifecycle.",
        ],
    }
    if options.python_only:
        report["limitations"].append(
            "C++ local execution was explicitly skipped. On the capture machine, c++ "
            "exited 69 because the Xcode license had not been accepted. Historical "
            "LeetCode acceptance of both C++ submissions was verified in Chrome."
        )
    (ROOT / "validation.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"Passed {report['total_checks']} checks covering "
          f"{report['problems_tested']} problems.")
    if options.python_only:
        print("Two C++ sources retain verified historical acceptance but were not run locally.")


if __name__ == "__main__":
    main()
