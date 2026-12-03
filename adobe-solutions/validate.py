"""Offline contract checks for the Adobe six-month collection (Python 3.9+)."""

import bisect
import heapq
import itertools
import json
import math
import random
import re
import runpy
import sqlite3
import statistics
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional


ROOT = Path(__file__).resolve().parent
SEED = 20261202
ORDER = [146, 2444, 849, 430, 21, 295, 1739, 176, 5, 1797, 162]
ACCEPTED_IDS = {146, 849, 21, 295, 5, 162}
PRIMARY_ACCEPTED_IDS = ACCEPTED_IDS - {849}
sys.dont_write_bytecode = True


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class CollectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads((ROOT / "manifest.json").read_text())
        cls.entries = {entry["id"]: entry for entry in cls.manifest["problems"]}
        judge_globals = {
            "List": List,
            "Optional": Optional,
            "ListNode": ListNode,
            "heapq": heapq,
        }
        cls.modules = {
            problem_id: runpy.run_path(
                str(ROOT / entry["solution"]), init_globals=judge_globals
            )
            for problem_id, entry in cls.entries.items()
            if entry["language"] == "Python3"
        }

    def test_collection_contract_and_links(self):
        manifest = self.manifest
        self.assertEqual([p["id"] for p in manifest["problems"]], ORDER)
        self.assertEqual(manifest["total"], len(ORDER))
        self.assertEqual(manifest["filter"], "6 months")
        self.assertEqual(manifest["company_heading_total"], 134)
        self.assertEqual(manifest["coverage_gaps"], [])
        self.assertEqual(manifest["user_accepted"], len(PRIMARY_ACCEPTED_IDS))
        self.assertEqual(manifest["original"], len(ORDER) - len(PRIMARY_ACCEPTED_IDS))
        self.assertEqual(manifest["preserved_user_accepted"], len(ACCEPTED_IDS))
        self.assertEqual(sum(p["language"] == "Python3"
                             for p in manifest["problems"]), 10)
        provenance = json.loads((ROOT / "provenance.json").read_text())
        self.assertEqual(provenance["description_pages_read"], ORDER)
        self.assertEqual(provenance["list_observations"]["order"], ORDER)
        index = (ROOT / "INDEX.md").read_text()
        self.assertEqual(
            [int(value) for value in re.findall(r"^\| \d+ \| (\d+) \|", index, re.M)],
            ORDER,
        )
        self.assertEqual(
            {path.name for path in (ROOT / "problems").iterdir() if path.is_dir()},
            {Path(entry["path"]).name for entry in manifest["problems"]},
        )
        for entry in manifest["problems"]:
            folder = ROOT / entry["path"]
            solution = ROOT / entry["solution"]
            self.assertEqual(solution.parent, folder)
            self.assertTrue(solution.is_file(), str(solution))
            self.assertEqual(entry["description_access"], "full")
            if entry["id"] in PRIMARY_ACCEPTED_IDS:
                self.assertEqual(entry["provenance"], "User accepted")
                self.assertTrue(entry["previously_solved"])
                self.assertIn("/submissions/", entry["submission_url"])
                self.assertGreater(entry["historical_tests_passed"], 0)
            elif entry.get("accepted_solution"):
                self.assertEqual(entry["provenance"], "Original implementation")
                self.assertTrue(entry["previously_solved"])
                self.assertTrue((ROOT / entry["accepted_solution"]).is_file())
            else:
                self.assertEqual(entry["provenance"], "Original implementation")
                self.assertEqual(entry["submission_history"], "No data")
            question = (folder / "question.md").read_text()
            explanation = (folder / "README.md").read_text()
            self.assertIn(entry["url"], question)
            if entry["id"] in ACCEPTED_IDS:
                self.assertIn(entry["submission_url"], question)
            self.assertIn("Original paraphrase", question)
            self.assertIn("## Dry run", explanation)
            self.assertIn("## Why it works", explanation)
        for document in ROOT.rglob("*.md"):
            for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", document.read_text()):
                if not target.startswith(("https://", "http://", "#")):
                    destination = document.parent / target.split("#")[0]
                    self.assertTrue(destination.exists(), f"{document}: {target}")

    def test_accepted_source_fidelity(self):
        evidence = json.loads((ROOT / "source-fidelity.json").read_text())
        self.assertEqual(set(map(int, evidence["accepted_sources"])), ACCEPTED_IDS)
        for problem_id in ACCEPTED_IDS:
            entry = self.entries[problem_id]
            path = ROOT / entry.get("accepted_solution", entry["solution"])
            normalized = "\n".join(
                line.rstrip() for line in path.read_text().splitlines()
            ).rstrip("\n")
            value = 2166136261
            for character in normalized:
                value = ((value ^ ord(character)) * 16777619) & 0xFFFFFFFF
            self.assertEqual(
                [f"{value:08x}", len(normalized)],
                evidence["accepted_sources"][str(problem_id)],
                f"Preserved source differs from browser: {path}",
            )

    def test_lru_cache(self):
        cache_type = self.modules[146]["LRUCache"]
        cache = cache_type(2)
        cache.put(7, 70)
        cache.put(8, 80)
        self.assertEqual(cache.get(7), 70)
        cache.put(9, 90)
        self.assertEqual(cache.get(8), -1)
        cache.put(7, 0)
        self.assertEqual(cache.get(7), 0)
        self.assertEqual(cache.get(100), -1)
        cache.put(10, 10)
        self.assertEqual(cache.get(9), -1)
        rng = random.Random(SEED + 146)
        for capacity in range(1, 6):
            cache = cache_type(capacity)
            values, recency = {}, []
            for _ in range(1000):
                key = rng.randrange(9)
                if rng.random() < 0.6:
                    value = rng.randrange(6)
                    cache.put(key, value)
                    values[key] = value
                    if key in recency:
                        recency.remove(key)
                    recency.append(key)
                    if len(recency) > capacity:
                        del values[recency.pop(0)]
                else:
                    self.assertEqual(cache.get(key), values.get(key, -1))
                    if key in values:
                        recency.remove(key)
                        recency.append(key)
        cache = cache_type(3000)
        for index in range(100000):
            key = index % 10000
            cache.put(key, index)
            self.assertEqual(cache.get(key), index)

    def test_fixed_bound_subarrays(self):
        solution = self.modules[2444]["Solution"]()

        def brute(nums, lower, upper):
            return sum(
                min(nums[left:right]) == lower and max(nums[left:right]) == upper
                for left in range(len(nums))
                for right in range(left + 1, len(nums) + 1)
            )

        self.assertEqual(solution.countSubarrays([2, 4, 2, 6], 2, 4), 3)
        self.assertEqual(solution.countSubarrays([3, 3, 3], 3, 3), 6)
        for size in range(2, 7):
            for nums in itertools.product((1, 2, 3), repeat=size):
                for lower, upper in ((1, 3), (2, 2), (3, 1), (2, 3)):
                    self.assertEqual(
                        solution.countSubarrays(list(nums), lower, upper),
                        brute(nums, lower, upper),
                        (nums, lower, upper),
                    )
        self.assertEqual(solution.countSubarrays([1] * 100000, 1, 1), 5000050000)

    def test_seat_distance(self):
        solution = self.modules[849]["Solution"]()
        archived = runpy.run_path(
            str(ROOT / self.entries[849]["accepted_solution"])
        )["Solution"]()
        for size in range(2, 10):
            for seats in itertools.product((0, 1), repeat=size):
                if not 0 < sum(seats) < size:
                    continue
                occupied = [i for i, value in enumerate(seats) if value]
                expected = max(
                    min(abs(i - j) for j in occupied)
                    for i, value in enumerate(seats) if not value
                )
                values = list(seats)
                self.assertEqual(solution.maxDistToClosest(values), expected, seats)
                self.assertEqual(values, list(seats), "Input seats were modified")
                self.assertEqual(archived.maxDistToClosest(list(seats)), expected)
        for seats, expected in (
            ([0, 0, 0, 1, 0, 0, 0, 0, 1], 3),
            ([1, 0, 0, 0, 0, 1, 0, 0, 0], 3),
            ([1, 0, 0, 0, 1], 2),
            ([0, 1], 1),
            ([1, 0], 1),
        ):
            self.assertEqual(solution.maxDistToClosest(seats), expected)
        self.assertEqual(
            solution.maxDistToClosest([0, 0, 1, 0, 0, 0, 0, 1, 0]), 2
        )
        self.assertEqual(solution.maxDistToClosest([1] + [0] * 19998 + [1]), 9999)
        self.assertEqual(solution.maxDistToClosest([1] + [0] * 19999), 19999)
        self.assertEqual(solution.maxDistToClosest([0] * 19999 + [1]), 19999)

    def test_flatten_multilevel_list(self):
        node_type = self.modules[430]["Node"]
        solution = self.modules[430]["Solution"]()

        def check(head, expected):
            self.assertIs(solution.flatten(head), head)
            actual, seen = [], set()
            previous, current = None, head
            while current is not None:
                self.assertNotIn(id(current), seen, "Cycle in flattened list")
                seen.add(id(current))
                self.assertIs(current.prev, previous)
                self.assertIsNone(current.child)
                actual.append(current)
                previous, current = current, current.next
            self.assertEqual(actual, expected)
            backward = []
            while previous is not None:
                backward.append(previous)
                previous = previous.prev
                self.assertLessEqual(len(backward), len(expected))
            self.assertEqual(backward, expected[::-1])

        check(None, [])
        four, nine, six, seven, eight = [node_type(v) for v in (4, 9, 6, 7, 8)]
        four.next, nine.prev, four.child = nine, four, six
        six.next, seven.prev, six.child = seven, six, eight
        check(four, [four, six, eight, seven, nine])
        only = node_type(1)
        check(only, [only])
        rng = random.Random(SEED + 430)

        def build(count):
            head = previous = None
            preorder = []
            while count:
                node = node_type(rng.randrange(1, 5))
                count -= 1
                if previous is None:
                    head = node
                else:
                    previous.next, node.prev = node, previous
                previous = node
                preorder.append(node)
                if count and rng.random() < 0.5:
                    child_count = rng.randint(1, count)
                    node.child, descendants = build(child_count)
                    preorder.extend(descendants)
                    count -= child_count
            return head, preorder

        for _ in range(300):
            check(*build(rng.randrange(41)))
        parents = [node_type(1) for _ in range(500)]
        siblings = [node_type(2) for _ in range(500)]
        for index, (parent, sibling) in enumerate(zip(parents, siblings)):
            parent.next, sibling.prev = sibling, parent
            if index < len(parents) - 1:
                parent.child = parents[index + 1]
        check(parents[0], parents + siblings[::-1])
        deep = [node_type(1) for _ in range(1000)]
        for first, second in zip(deep, deep[1:]):
            first.child = second
        check(deep[0], deep)

    def test_merge_sorted_lists(self):
        node_type = self.modules[21]["ListNode"]
        solution = self.modules[21]["Solution"]()

        def build(values):
            nodes = [node_type(value) for value in values]
            for first, second in zip(nodes, nodes[1:]):
                first.next = second
            return (nodes[0] if nodes else None), nodes

        def check(first, second):
            head1, nodes1 = build(first)
            head2, nodes2 = build(second)
            current = solution.mergeTwoLists(head1, head2)
            actual, seen = [], set()
            while current is not None:
                self.assertNotIn(id(current), seen, "Cycle in merged list")
                seen.add(id(current))
                actual.append(current.val)
                current = current.next
            self.assertEqual(actual, sorted(first + second))
            self.assertEqual(seen, {id(node) for node in nodes1 + nodes2})

        for first, second in (
            ([], []), ([], [5]), ([5], []), ([-3, 2, 8], [-3, 4]),
            ([-100, 0, 100], [-100, 0, 100]),
        ):
            check(first, second)
        rng = random.Random(SEED + 21)
        for _ in range(300):
            first = sorted(rng.randint(-100, 100) for _ in range(rng.randrange(26)))
            second = sorted(rng.randint(-100, 100) for _ in range(rng.randrange(26)))
            check(first, second)

    def test_median_stream(self):
        accepted_type = self.modules[295]["MedianFinder"]
        accepted = accepted_type()
        for value in (1, 2):
            accepted.addNum(value)
        self.assertEqual(accepted.findMedian(), 1.5)
        accepted.addNum(3)
        self.assertEqual(accepted.findMedian(), 2)
        archived_failure = accepted_type()
        for value in (-8, -5, -4):
            archived_failure.addNum(value)
        self.assertEqual(archived_failure.findMedian(), -4)
        self.assertNotEqual(archived_failure.findMedian(), -5)
        correction = runpy.run_path(str(ROOT / self.entries[295]["corrected_solution"]))
        finder_type = correction["MedianFinder"]
        fixed = finder_type()
        for value in (-8, -5, -4):
            fixed.addNum(value)
        self.assertEqual(fixed.findMedian(), -5)
        rng = random.Random(SEED + 295)
        for stream in (
            [8, 2, -1, 5], [-8, -5, -4], [-4, -5, -8], [0] * 100, list(range(1000)),
            list(range(999, -1, -1)),
            [rng.randint(-100000, 100000) for _ in range(1000)],
        ):
            finder, ordered = finder_type(), []
            for value in stream:
                finder.addNum(value)
                bisect.insort(ordered, value)
                middle = len(ordered) // 2
                expected = (
                    ordered[middle] if len(ordered) % 2
                    else (ordered[middle - 1] + ordered[middle]) / 2
                )
                self.assertEqual(finder.findMedian(), expected)
        stream = [rng.randint(-100000, 100000) for _ in range(49999)]
        finder = finder_type()
        for value in stream:
            finder.addNum(value)
        self.assertEqual(finder.findMedian(), statistics.median(stream))

    def test_building_boxes(self):
        solution = self.modules[1739]["Solution"]()

        def partitions(total, limit):
            if total == 0:
                yield ()
            for first in range(min(total, limit), 0, -1):
                for rest in partitions(total - first, first):
                    yield (first,) + rest

        def shape_capacity(shape):
            layer = {(x, y) for x, width in enumerate(shape) for y in range(width)}
            total = 0
            while layer:
                total += len(layer)
                layer = {
                    (x, y) for x, y in layer
                    if all(
                        nx < 0 or ny < 0 or (nx, ny) in layer
                        for nx, ny in ((x - 1, y), (x + 1, y),
                                       (x, y - 1), (x, y + 1))
                    )
                }
            return total

        capacities = {
            floor: max(shape_capacity(shape) for shape in partitions(floor, floor))
            for floor in range(1, 16)
        }
        for count in range(1, 36):
            expected = min(floor for floor, cap in capacities.items() if cap >= count)
            self.assertEqual(solution.minimumBoxes(count), expected, count)
        self.assertEqual(solution.minimumBoxes(5), 4)
        self.assertEqual(solution.minimumBoxes(14), 9)
        for height in list(range(1, 101)) + [500, 1000, 1815]:
            floor = height * (height + 1) // 2
            total = height * (height + 1) * (height + 2) // 6
            self.assertEqual(solution.minimumBoxes(total), floor)
            for extra in {1, 2, max(1, height // 2), height, height + 1}:
                first_needing_extra = total + extra * (extra - 1) // 2 + 1
                full_extra = total + extra * (extra + 1) // 2
                if full_extra <= 1000000000:
                    self.assertEqual(
                        solution.minimumBoxes(first_needing_extra), floor + extra
                    )
                    self.assertEqual(solution.minimumBoxes(full_extra), floor + extra)

        def capacity(floor):
            height = (math.isqrt(8 * floor + 1) - 1) // 2
            rest = floor - height * (height + 1) // 2
            return height * (height + 1) * (height + 2) // 6 + rest * (rest + 1) // 2

        result = solution.minimumBoxes(1000000000)
        self.assertLess(capacity(result - 1), 1000000000)
        self.assertGreaterEqual(capacity(result), 1000000000)

    def test_second_highest_salary(self):
        query = (ROOT / self.entries[176]["solution"]).read_text()
        rng = random.Random(SEED + 176)
        cases = [
            [], [450, 450], [450, 450, 280, 90], [10],
            [-8, -3, -3, -20], [None], [None, 5, 5], [None, 5, 2],
        ] + [
            [rng.choice([None] + list(range(-5, 6))) for _ in range(rng.randrange(31))]
            for _ in range(300)
        ]
        with sqlite3.connect(":memory:") as connection:
            connection.execute("CREATE TABLE Employee (id INT PRIMARY KEY, salary INT)")
            for salaries in cases:
                connection.execute("DELETE FROM Employee")
                connection.executemany(
                    "INSERT INTO Employee VALUES (?, ?)", enumerate(salaries, 1)
                )
                ordered = sorted({s for s in salaries if s is not None}, reverse=True)
                expected = ordered[1] if len(ordered) > 1 else None
                cursor = connection.execute(query)
                self.assertEqual([c[0] for c in cursor.description], ["SecondHighestSalary"])
                self.assertEqual(cursor.fetchall(), [(expected,)], salaries)

    def test_longest_palindrome(self):
        solution = self.modules[5]["Solution"]()

        def check(value):
            actual = solution.longestPalindrome(value)
            best_length = max(
                (right - left
                 for left in range(len(value))
                 for right in range(left + 1, len(value) + 1)
                 if value[left:right] == value[left:right][::-1]),
                default=0,
            )
            self.assertIn(actual, value)
            self.assertEqual(actual, actual[::-1])
            self.assertEqual(len(actual), best_length, value)

        for value in ("", "cabaq", "zaabbq", "7777", "Aa", "a", "abc", "abccba"):
            check(value)
        for size in range(1, 10):
            for letters in itertools.product("ab", repeat=size):
                check("".join(letters))
        rng = random.Random(SEED + 5)
        for _ in range(200):
            check("".join(rng.choice("abAB1") for _ in range(rng.randint(1, 20))))
        self.assertEqual(solution.longestPalindrome("a" * 1000), "a" * 1000)

    def test_authentication_manager(self):
        manager_type = self.modules[1797]["AuthenticationManager"]
        manager = manager_type(4)
        manager.renew("fox", 1)
        manager.generate("ant", 2)
        manager.renew("ant", 5)
        self.assertEqual(manager.countUnexpiredTokens(6), 1)
        manager.renew("ant", 9)
        self.assertEqual(manager.countUnexpiredTokens(10), 0)
        rng = random.Random(SEED + 1797)

        def token_name(index):
            name = ""
            while True:
                name = chr(ord("a") + index % 26) + name
                index = index // 26 - 1
                if index < 0:
                    return name

        for ttl in (1, 4, 50):
            manager, active, generated = manager_type(ttl), {}, []
            now = 0
            for _ in range(1999):
                now += rng.randint(1, 5)
                active = {key: expiry for key, expiry in active.items() if expiry > now}
                operation = rng.randrange(3)
                if operation == 0:
                    token = token_name(len(generated))
                    generated.append(token)
                    manager.generate(token, now)
                    active[token] = now + ttl
                elif operation == 1:
                    token = rng.choice(generated + ["zzzzz"])
                    manager.renew(token, now)
                    if token in active:
                        active[token] = now + ttl
                else:
                    self.assertEqual(manager.countUnexpiredTokens(now), len(active))
            now += ttl
            self.assertEqual(manager.countUnexpiredTokens(now), 0)
        manager = manager_type(100000000)
        manager.generate("large", 99999999)
        self.assertEqual(manager.countUnexpiredTokens(100000000), 1)

    def test_peak_element(self):
        solution = self.modules[162]["Solution"]()

        def check(nums):
            index = solution.findPeakElement(nums)
            self.assertIsInstance(index, int)
            self.assertTrue(0 <= index < len(nums))
            self.assertTrue(index == 0 or nums[index] > nums[index - 1], nums)
            self.assertTrue(index == len(nums) - 1 or nums[index] > nums[index + 1], nums)

        for size in range(1, 8):
            for nums in itertools.product((-1, 0, 1), repeat=size):
                if all(first != second for first, second in zip(nums, nums[1:])):
                    check(list(nums))
        for nums in ([2, 5, 3, 7, 4], [9], [-2147483648, 2147483647],
                     list(range(1000)), list(range(999, -1, -1))):
            check(nums)

        class CountedArray:
            def __init__(self):
                self.reads = 0

            def __len__(self):
                return 1000

            def __getitem__(self, index):
                if not 0 <= index < len(self):
                    raise IndexError(index)
                self.reads += 1
                return index

        nums = CountedArray()
        self.assertEqual(solution.findPeakElement(nums), 999)
        self.assertLessEqual(nums.reads, 6 * math.ceil(math.log2(len(nums))) + 3)


def main():
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(CollectionTests)
    test_names = [test.id() for test in suite]
    (ROOT / "validation.json").write_text(
        json.dumps({"status": "running", "command": "python3 adobe-solutions/validate.py"})
        + "\n"
    )
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    failures = [
        {"test": test.id(), "traceback": traceback}
        for test, traceback in result.failures + result.errors
    ]
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "command": "python3 adobe-solutions/validate.py",
        "python": sys.version.split()[0],
        "random_seed": SEED,
        "problems": ORDER,
        "test_groups_run": result.testsRun,
        "status": "passed_with_known_source_issue" if result.wasSuccessful() else "failed",
        "tests": [
            {
                "name": name,
                "status": "failed" if any(
                    error["test"] == name for error in failures
                ) or result.testsRun != len(test_names) else "passed",
            }
            for name in test_names
        ],
        "failures": failures,
        "known_source_issues": json.loads(
            (ROOT / "manifest.json").read_text()
        )["known_source_issues"],
        "limitations": [
            "Local checks, not a LeetCode submission or hidden-test acceptance.",
            "Median accepted snapshot has a reproduced negative-input failure; comprehensive correctness tests validate solution_fixed.py instead.",
            "SQL executed with SQLite; no live MySQL server used.",
            "Small box geometry checks enumerate corner-compressed floor shapes.",
        ],
    }
    (ROOT / "validation.json").write_text(json.dumps(report, indent=2) + "\n")
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())
