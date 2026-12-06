import contextlib
import copy
import hashlib
import io
import itertools
import json
import math
import os
import random
import re
import sqlite3
import subprocess
import sys
import tempfile
import traceback
from collections import Counter, OrderedDict, deque
from datetime import date
from pathlib import Path
from typing import List, Optional

ROOT = Path(__file__).resolve().parent
MANIFEST = json.loads((ROOT / "manifest.json").read_text())
BY_ID = {item["id"]: item for item in MANIFEST}
EXPECTED_IDS = [
    1, 2, 9, 14, 22, 42, 56, 121, 560, 7, 146, 20, 21, 380, 33, 11,
    399, 88, 496, 128, 136, 875, 169, 611, 977, 198, 1929, 48, 209,
    410, 78, 347, 27, 104, 98, 6, 16, 92, 704, 28, 118, 115, 215,
    197, 836, 84, 1169, 35, 835, 901, 1658, 1581, 239, 257, 921,
    1541, 2778, 69, 815, 217, 1569, 74, 328, 767, 402, 181, 1523,
    260, 57, 387, 258, 134, 200, 167, 207, 1512, 23, 199, 1251, 32,
    1661, 17, 4067, 189, 70, 184, 53, 867, 394,
]
COUNTS = Counter()


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def linked(values):
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def nodes(head):
    result, seen = [], set()
    while head:
        assert id(head) not in seen, "linked-list cycle"
        seen.add(id(head))
        result.append(head)
        head = head.next
    return result


def tree(values):
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue, index = deque([root]), 1
    while queue and index < len(values):
        parent = queue.popleft()
        for attribute in ("left", "right"):
            if index >= len(values):
                break
            value = values[index]
            index += 1
            if value is not None:
                child = TreeNode(value)
                setattr(parent, attribute, child)
                queue.append(child)
    return root


def load(number):
    source = (ROOT / BY_ID[number]["solution_path"]).read_text()
    namespace = dict(
        __name__=f"bloomberg_{number}", List=List, Optional=Optional,
        ListNode=ListNode, TreeNode=TreeNode, math=math, sys=sys,
        heapq=__import__("heapq"), random=random, deque=deque, Deque=deque,
    )
    exec(compile(source, BY_ID[number]["solution_path"], "exec"), namespace)
    return namespace


def call(number, method, *args):
    namespace = load(number)
    with contextlib.redirect_stdout(io.StringIO()):
        return getattr(namespace["Solution"](), method)(*args)


def equal(number, actual, expected):
    assert actual == expected, f"{number}: actual={actual!r}, expected={expected!r}"
    COUNTS[number] += 1


METHODS = {
    1: "twoSum", 9: "isPalindrome", 14: "longestCommonPrefix",
    22: "generateParenthesis", 42: "trap", 56: "merge", 121: "maxProfit",
    560: "subarraySum", 7: "reverse", 20: "isValid", 33: "search",
    11: "maxArea", 399: "calcEquation", 496: "nextGreaterElement",
    128: "longestConsecutive", 136: "singleNumber", 875: "minEatingSpeed",
    169: "majorityElement", 611: "triangleNumber", 977: "sortedSquares",
    198: "rob", 1929: "getConcatenation", 209: "minSubArrayLen",
    410: "splitArray", 78: "subsets", 347: "topKFrequent",
    6: "convert", 16: "threeSumClosest", 28: "strStr", 115: "numDistinct",
    836: "isRectangleOverlap", 84: "largestRectangleArea",
    1169: "invalidTransactions", 35: "searchInsert", 835: "largestOverlap",
    1658: "minOperations", 921: "minAddToMakeValid", 1541: "minInsertions",
    2778: "sumOfSquares", 69: "mySqrt", 815: "numBusesToDestination",
    217: "containsDuplicate", 1569: "numOfWays", 74: "searchMatrix",
    767: "reorganizeString", 402: "removeKdigits", 1523: "countOdds",
    260: "singleNumber", 258: "addDigits", 134: "canCompleteCircuit",
    200: "numIslands", 167: "twoSum", 207: "canFinish",
    1512: "numIdenticalPairs", 32: "longestValidParentheses",
    17: "letterCombinations", 4067: "maxSubarray", 70: "climbStairs",
    53: "maxSubArray", 867: "transpose", 394: "decodeString",
}

# The first case in each group is the guide's custom dry run.
CASES = {
    1: [(([4, 9, 6], 10), [0, 2]), (([3, 3], 6), [0, 1]),
        (([-4, 0, 7], 3), [0, 2])],
    9: [((7337,), True), ((0,), True), ((12321,), True),
        ((-121,), False), ((10,), False), ((2147483647,), False)],
    14: [((["stone", "stop", "story"],), "sto"), ((["", "a"],), ""),
         ((["x"],), "x"), ((["ab", "cd"],), "")],
    22: [((2,), ["(())", "()()"]), ((1,), ["()"])],
    42: [(([4, 0, 1, 4],), 7), (([0],), 0), (([0, 1, 2],), 0)],
    56: [(([[2, 5], [4, 8], [10, 12]],), [[2, 8], [10, 12]]),
         (([[3, 3], [3, 5], [1, 3]],), [[1, 5]])],
    121: [(([8, 3, 6, 2, 7],), 5), (([3, 2, 1],), 0), (([0],), 0)],
    560: [(([2, -1, 2], 3), 1), (([0, 0, 0], 0), 6),
          (([-1, -1, 1], -1), 3)],
    7: [((-230,), -32), ((0,), 0), ((1534236469,), 0),
        ((-1563847412,), 0), ((1463847412,), 2147483641),
        ((-2147483648,), 0), ((2147483647,), 0)],
    20: [(("{[()]}",), True), (("([)]",), False), ((")",), False), (("(",), False)],
    33: [(([8, 10, 1, 3, 5], 3), 3), (([1], 2), -1), (([1, 2, 3], 1), 0)],
    11: [(([2, 7, 3, 8],), 14), (([0, 0],), 0), (([4, 4],), 4)],
    399: [(([["a", "b"], ["b", "c"]], [4.0, 0.5],
            [["a", "c"], ["c", "a"], ["a", "a"], ["z", "z"]]),
           [2.0, 0.5, 1.0, -1.0]),
          (([["a", "b"], ["c", "d"]], [2.0, 3.0], [["a", "d"]]), [-1.0])],
    496: [(([2, 5, 4], [4, 2, 6, 5]), [6, -1, 6]),
          (([3, 2, 1], [3, 2, 1]), [-1, -1, -1])],
    128: [(([9, 3, 5, 4, 3],), 3), (([],), 0), (([-2, -1, 0, 0],), 3)],
    136: [(([6, -2, 6],), -2), (([0],), 0)],
    875: [(([4, 9], 5), 3), (([1000000000], 1), 1000000000),
          (([1000000000], 1000000000), 1)],
    169: [(([5, 2, 5, 5, 3],), 5), (([-4],), -4)],
    611: [(([2, 3, 4, 4],), 4), (([0, 0, 0],), 0),
          (([1, 2],), 0), (([1, 2, 3],), 0)],
    977: [(([-5, -1, 3],), [1, 9, 25]), (([0],), [0]),
          (([-4, -4],), [16, 16])],
    198: [(([3, 8, 4, 6],), 14), (([0],), 0), (([4, 1],), 4)],
    1929: [(([4, 7],), [4, 7, 4, 7]), (([2],), [2, 2])],
    209: [((7, [1, 4, 2, 5]), 2), ((1, [3]), 1), ((7, [1, 2]), 0)],
    410: [(([3, 1, 4, 2], 2), 6), (([0, 0, 0], 3), 0),
          (([1, 5], 1), 6), (([1, 5], 2), 5)],
    78: [(([4, 7],), [[], [4], [7], [4, 7]]), (([-3],), [[], [-3]])],
    347: [(([4, 4, 4, 7, 7, 9], 2), [4, 7]), (([-1], 1), [-1])],
    6: [(("ABCDEFG", 3), "AEBDFCG"), (("abc", 1), "abc"),
        (("abc", 7), "abc")],
    16: [(([0, 2, 5, 9], 8), 7), (([-4, -1, 2], 0), -3),
         (([2, 2, 2], 6), 6)],
    28: [(("ababac", "abac"), 2), (("a", "a"), 0),
         (("abc", "d"), -1), (("ab", "abc"), -1)],
    115: [(("aaab", "ab"), 3), (("a", "aa"), 0),
          (("aaa", "a"), 3), (("abc", "abc"), 1)],
    836: [(([0, 0, 3, 2], [2, 1, 5, 4]), True),
          (([0, 0, 3, 2], [3, 1, 5, 4]), False),
          (([-2, -2, 2, 2], [-1, -1, 1, 1]), True)],
    84: [(([3, 1, 3],), 3), (([0],), 0), (([2, 2, 2],), 6)],
    1169: [((["ana,10,500,rome", "ana,70,600,oslo", "ben,20,1001,rome"],),
             ["ana,10,500,rome", "ana,70,600,oslo", "ben,20,1001,rome"]),
           ((["a,0,0,x", "a,61,0,y"],), []),
           ((["a,0,0,x", "a,0,0,x", "a,1,0,y"],),
             ["a,0,0,x", "a,0,0,x", "a,1,0,y"])],
    35: [(([2, 6, 9], 7), 2), (([2], 1), 0), (([2], 3), 1), (([2], 2), 0)],
    835: [(([[1, 0], [1, 0]], [[0, 1], [0, 1]]), 2),
          (([[0]], [[1]]), 0)],
    1658: [(([2, 3, 1, 4], 6), 2), (([1, 2], 3), 2),
           (([1, 2], 7), -1), (([2, 3], 1), -1)],
    921: [((")(()",), 2), (("()",), 0), (("(((",), 3), ((")))",), 3)],
    1541: [(("(()",), 3), (("())",), 0), (("))",), 1),
           (("(",), 2), ((")(",), 4)],
    2778: [(([2, 5, 3, 7],), 78), (([3],), 9)],
    69: [((15,), 3), ((0,), 0), ((1,), 1),
         ((2147483647,), 46340), ((16,), 4)],
    815: [(([[1, 4, 7], [7, 8]], 4, 8), 2),
          (([[1]], 9, 9), 0), (([[1], [2]], 1, 2), -1),
          (([[1, 2]], 7, 2), -1)],
    217: [(([4, 8, 2, 8],), True), (([1],), False), (([-1, 0],), False)],
    1569: [(([3, 1, 2, 5, 4],), 5), (([1],), 0), (([1, 2, 3],), 0)],
    74: [(([[1, 4], [7, 10]], 7), True), (([[1]], 2), False),
         (([[1, 3, 5]], 3), True)],
    767: [(("aaabb",), None), (("aaaab",), None), (("z",), None)],
    402: [(("7652", 2), "52"), (("10200", 1), "200"),
          (("9", 1), "0"), (("1234", 2), "12")],
    1523: [((4, 9), 3), ((0, 0), 0), ((3, 3), 1), ((4, 4), 0)],
    260: [(([4, 7, 4, 9],), [7, 9]), (([-1, 0],), [-1, 0]),
          (([-2, -2, -1, 0],), [-1, 0])],
    258: [((86,), 5), ((0,), 0), ((9,), 9), ((2147483647,), 1)],
    134: [(([1, 5, 2], [3, 2, 3]), 1), (([0], [1]), -1), (([0], [0]), 0)],
    200: [(([list("110"), list("010"), list("001")],), 2),
          (([["0"]],), 0), (([["1"]],), 1)],
    167: [(([1, 4, 6, 8], 10), [2, 3]), (([2, 2], 4), [1, 2])],
    207: [((3, [[1, 0], [2, 1]]), True), ((1, [[0, 0]]), False),
          ((4, [[2, 1], [1, 2]]), False), ((2, []), True)],
    1512: [(([4, 7, 4, 4],), 3), (([1],), 0)],
    32: [(("()(()",), 2), (("",), 0), (("(())()",), 6), ((")))",), 0)],
    17: [(("24",), ["ag", "ah", "ai", "bg", "bh", "bi", "cg", "ch", "ci"]),
         (("7",), ["p", "q", "r", "s"])],
    4067: [(([1, 4, 5, 4],), 3), (([2, 2, 4],), 2),
           (([4, 2, 2],), 2), (([2, 4, 2],), 2),
           (([7, 7, 7, 7],), 4), (([500],), 1)],
    70: [((4,), 5), ((1,), 1), ((2,), 2), ((45,), 1836311903)],
    53: [(([-4, 6, -2, 5, -9],), 9), (([-3, -1],), -1), (([0],), 0)],
    867: [(([[2, 5, 8], [1, 4, 7]],), [[2, 1], [5, 4], [8, 7]]),
          (([[1]],), [[1]])],
    394: [(("2[x3[y]]",), "xyyyxyyy"), (("12[a]b",), "a" * 12 + "b"),
          (("abc",), "abc")],
}


def verify_answer(number, args, actual, expected):
    if number in (22, 17):
        equal(number, sorted(actual), sorted(expected))
        equal(number, len(actual), len(set(actual)))
    elif number == 78:
        equal(number, sorted(map(tuple, actual)), sorted(map(tuple, expected)))
    elif number in (347, 260):
        equal(number, set(actual), set(expected))
        equal(number, len(actual), len(expected))
    elif number == 767:
        s = args[0]
        possible = max(Counter(s).values()) <= (len(s) + 1) // 2
        equal(number, bool(actual), possible)
        if possible:
            equal(number, Counter(actual), Counter(s))
            equal(number, all(a != b for a, b in zip(actual, actual[1:])), True)
    elif number == 399:
        equal(number, len(actual), len(expected))
        for a, b in zip(actual, expected):
            equal(number, math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9), True)
    else:
        equal(number, actual, expected)


def pairs_sum(values, target):
    return [(i, j) for i in range(len(values)) for j in range(i + 1, len(values))
            if values[i] + values[j] == target]


def subarray_sums(values):
    for start in range(len(values)):
        subtotal = 0
        for end in range(start, len(values)):
            subtotal += values[end]
            yield start, end, subtotal


def histogram_reference(values):
    best = 0
    for start in range(len(values)):
        minimum = math.inf
        for end in range(start, len(values)):
            minimum = min(minimum, values[end])
            best = max(best, minimum * (end - start + 1))
    return best


def merge_reference(intervals):
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result


def islands_reference(grid):
    seen, count = set(), 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] != "1" or (r, c) in seen:
                continue
            count += 1
            queue = [(r, c)]
            seen.add((r, c))
            while queue:
                x, y = queue.pop()
                for a, b in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                    if (0 <= a < len(grid) and 0 <= b < len(grid[0])
                            and grid[a][b] == "1" and (a, b) not in seen):
                        seen.add((a, b))
                        queue.append((a, b))
    return count


def valid_parentheses(s, double=False):
    if double:
        balance, index = 0, 0
        while index < len(s):
            if s[index] == "(":
                balance += 1
                index += 1
            else:
                if balance == 0 or s[index:index + 2] != "))":
                    return False
                balance -= 1
                index += 2
        return balance == 0
    balance = 0
    for character in s:
        balance += 1 if character == "(" else -1
        if balance < 0:
            return False
    return balance == 0


def subsequence(s, target):
    index = 0
    for character in s:
        if index < len(target) and character == target[index]:
            index += 1
    return index == len(target)


def insertion_reference(s, double=False):
    if not s:
        return 0
    max_pairs = len(s)
    candidates = []
    for pairs in range(1, max_pairs + 1):
        for bits in itertools.product("()", repeat=2 * pairs):
            ordinary = "".join(bits)
            if valid_parentheses(ordinary):
                expanded = ordinary.replace(")", "))") if double else ordinary
                if subsequence(expanded, s):
                    candidates.append(len(expanded) - len(s))
        if candidates:
            break
    return min(candidates)


def restricted_reference(values):
    best = 0
    for left in range(len(values)):
        for right in range(left, len(values)):
            part = values[left:right + 1]
            invalid = any(a + b == c or a + c == b or b + c == a
                          for a, b, c in itertools.combinations(part, 3))
            if not invalid:
                best = max(best, len(part))
    return best


def bst_shape(values):
    if not values:
        return None
    root = values[0]
    return (root, bst_shape([x for x in values[1:] if x < root]),
            bst_shape([x for x in values[1:] if x > root]))


def graph_acyclic(n, edges):
    reach = [[False] * n for _ in range(n)]
    for a, b in edges:
        reach[b][a] = True
    for k in range(n):
        for i in range(n):
            for j in range(n):
                reach[i][j] = reach[i][j] or (reach[i][k] and reach[k][j])
    return not any(reach[i][i] for i in range(n))


def random_checks(number):
    rng = random.Random(20261206 + number)
    for _ in range(80):
        values = [rng.randrange(-5, 6) for _ in range(rng.randrange(1, 9))]
        positives = [rng.randrange(1, 8) for _ in values]
        n = len(values)
        args = expected = None
        if number in (1, 167):
            a = sorted(values) if number == 167 else values
            target = rng.randrange(-10, 11)
            pairs = pairs_sum(a, target)
            if len(pairs) == 1:
                offset = 1 if number == 167 else 0
                actual = call(number, METHODS[number], a, target)
                equal(number, sorted(actual), [x + offset for x in pairs[0]])
            continue
        if number == 7:
            x = rng.randrange(-2**31, 2**31)
            reverse = int(str(abs(x))[::-1]) * (-1 if x < 0 else 1)
            args, expected = (x,), reverse if -2**31 <= reverse < 2**31 else 0
        elif number == 9:
            x = rng.randrange(-1000, 10000)
            args, expected = (x,), str(x) == str(x)[::-1]
        elif number == 14:
            strings = ["".join(rng.choices("abc", k=rng.randrange(6))) for _ in range(3)]
            prefix = strings[0]
            while not all(s.startswith(prefix) for s in strings):
                prefix = prefix[:-1]
            args, expected = (strings,), prefix
        elif number == 42:
            a = [abs(x) for x in values]
            args = (a,)
            expected = sum(min(max(a[:i + 1]), max(a[i:])) - a[i] for i in range(n))
        elif number == 56:
            a = [sorted([rng.randrange(10), rng.randrange(10)]) for _ in values]
            args, expected = (a,), merge_reference(a)
        elif number == 121:
            args, expected = (positives,), max([0] + [positives[j] - positives[i]
                for i in range(n) for j in range(i + 1, n)])
        elif number == 560:
            k = rng.randrange(-5, 6)
            args, expected = (values, k), sum(total == k for _, _, total in subarray_sums(values))
        elif number == 11 and n >= 2:
            args, expected = (positives,), max((j - i) * min(positives[i], positives[j])
                for i in range(n) for j in range(i + 1, n))
        elif number == 33:
            a = sorted(set(values))
            pivot = rng.randrange(len(a))
            a = a[pivot:] + a[:pivot]
            target = rng.randrange(-6, 7)
            args, expected = (a, target), a.index(target) if target in a else -1
        elif number == 496:
            a = rng.sample(range(15), n)
            query = rng.sample(a, rng.randrange(1, n + 1))
            expected = [next((x for x in a[a.index(v) + 1:] if x > v), -1) for v in query]
            args = query, a
        elif number == 128:
            distinct = set(values)
            expected = max([0] + [next((k for k in range(1, n + 1) if v + k not in distinct), n)
                                 for v in distinct])
            args = (values,)
        elif number == 136:
            unique = rng.sample(range(-20, 20), 5)
            a = unique[:4] * 2 + unique[4:]
            rng.shuffle(a)
            args, expected = (a,), unique[4]
        elif number == 875:
            hours = rng.randrange(n, n * 8 + 1)
            expected = next(speed for speed in range(1, max(positives) + 1)
                            if sum((p + speed - 1) // speed for p in positives) <= hours)
            args = positives, hours
        elif number == 169:
            candidate = rng.randrange(-10, 11)
            a = values + [candidate] * (n + 1)
            rng.shuffle(a)
            args, expected = (a,), candidate
        elif number == 611:
            a = [abs(x) for x in values]
            expected = sum(sum(t) > 2 * max(t) for t in itertools.combinations(a, 3))
            args = (a,)
        elif number == 977:
            args, expected = (sorted(values),), sorted(x * x for x in values)
        elif number == 198:
            expected = max(sum(positives[i] for i in range(n) if mask & (1 << i))
                           for mask in range(1 << n) if not mask & (mask << 1))
            args = (positives,)
        elif number == 1929:
            args, expected = (positives,), positives + positives
        elif number == 209:
            target = rng.randrange(1, 30)
            expected = min([end - start + 1 for start, end, total in subarray_sums(positives)
                            if total >= target], default=0)
            args = target, positives
        elif number == 410:
            k = rng.randrange(1, n + 1)
            expected = min(max(sum(positives[a:b]) for a, b in zip((0,) + cuts, cuts + (n,)))
                           for cuts in itertools.combinations(range(1, n), k - 1))
            args = positives, k
        elif number == 78:
            a = list(dict.fromkeys(values))
            expected = [list(t) for length in range(len(a) + 1)
                        for t in itertools.combinations(a, length)]
            args = (a,)
        elif number == 347:
            frequencies = Counter(values)
            k = rng.randrange(1, len(frequencies) + 1)
            ordered = sorted(frequencies, key=frequencies.get, reverse=True)
            if k < len(ordered) and frequencies[ordered[k - 1]] == frequencies[ordered[k]]:
                continue
            args, expected = (values, k), ordered[:k]
        elif number == 16 and n >= 3:
            target = rng.randrange(-10, 11)
            totals = {sum(t) for t in itertools.combinations(values, 3)}
            distance = min(abs(t - target) for t in totals)
            winners = [t for t in totals if abs(t - target) == distance]
            if len(winners) != 1:
                continue
            args, expected = (values, target), winners[0]
        elif number == 28:
            haystack = "".join(rng.choices("ab", k=n))
            needle = "".join(rng.choices("ab", k=rng.randrange(1, 5)))
            args, expected = (haystack, needle), haystack.find(needle)
        elif number == 115:
            s = "".join(rng.choices("ab", k=n))
            t = "".join(rng.choices("ab", k=rng.randrange(1, 4)))
            expected = sum("".join(s[i] for i in indices) == t
                           for indices in itertools.combinations(range(len(s)), len(t)))
            args = s, t
        elif number == 84:
            args, expected = (positives,), histogram_reference(positives)
        elif number == 35:
            a = sorted(set(values))
            target = rng.randrange(-8, 9)
            args, expected = (a, target), sum(v < target for v in a)
        elif number == 835:
            side = rng.randrange(1, 4)
            a = [[rng.randrange(2) for _ in range(side)] for _ in range(side)]
            b = [[rng.randrange(2) for _ in range(side)] for _ in range(side)]
            expected = max(sum(a[r][c] and b[r + dr][c + dc]
                               for r in range(side) for c in range(side)
                               if 0 <= r + dr < side and 0 <= c + dc < side)
                           for dr in range(-side + 1, side)
                           for dc in range(-side + 1, side))
            args = a, b
        elif number == 1658:
            x = rng.randrange(1, sum(positives) + 4)
            choices = [left + right for left in range(n + 1) for right in range(n - left + 1)
                       if sum(positives[:left]) + (sum(positives[n - right:]) if right else 0) == x]
            args, expected = (positives, x), min(choices, default=-1)
        elif number == 2778:
            args, expected = (positives,), sum(positives[i - 1]**2 for i in range(1, n + 1) if n % i == 0)
        elif number == 69:
            x = rng.randrange(2**31)
            args, expected = (x,), math.isqrt(x)
        elif number == 217:
            args, expected = (values,), len(values) != len(set(values))
        elif number == 767:
            args, expected = ("".join(rng.choices("abc", k=n)),), None
        elif number == 402:
            digits = str(rng.randrange(1, 10)) + "".join(rng.choices("0123456789", k=n - 1))
            k = rng.randrange(1, n + 1)
            expected = str(min(int("".join(digits[i] for i in indices) or "0")
                               for indices in itertools.combinations(range(n), n - k)))
            args = digits, k
        elif number == 1523:
            low = rng.randrange(100)
            high = rng.randrange(low, 110)
            args, expected = (low, high), sum(x % 2 for x in range(low, high + 1))
        elif number == 260:
            unique = rng.sample(range(-20, 20), 5)
            a = unique[:3] * 2 + unique[3:]
            rng.shuffle(a)
            args, expected = (a,), unique[3:]
        elif number == 258:
            x = rng.randrange(2**31)
            ans = x
            while ans >= 10:
                ans = sum(map(int, str(ans)))
            args, expected = (x,), ans
        elif number == 134:
            cost = [rng.randrange(8) for _ in values]
            starts = [i for i in range(n) if all(sum(positives[(i + j) % n] - cost[(i + j) % n]
                         for j in range(length)) >= 0 for length in range(1, n + 1))]
            actual = call(number, METHODS[number], positives, cost)
            equal(number, actual in starts if starts else actual == -1, True)
            continue
        elif number == 200:
            grid = [[rng.choice("01") for _ in range(4)] for _ in range(3)]
            args, expected = (grid,), islands_reference(grid)
        elif number == 207:
            courses = rng.randrange(1, 6)
            edges = [[a, b] for a in range(courses) for b in range(courses) if rng.random() < 0.2]
            args, expected = (courses, edges), graph_acyclic(courses, edges)
        elif number == 1512:
            args, expected = (positives,), sum(a == b for a, b in itertools.combinations(positives, 2))
        elif number == 32:
            s = "".join(rng.choices("()", k=n))
            expected = max([0] + [j - i for i in range(n) for j in range(i + 1, n + 1)
                                 if valid_parentheses(s[i:j])])
            args = (s,)
        elif number == 4067:
            args, expected = (positives,), restricted_reference(positives)
        elif number == 53:
            args, expected = (values,), max(total for _, _, total in subarray_sums(values))
        elif number == 867:
            matrix = [[rng.randrange(-8, 9) for _ in range(3)] for _ in range(2)]
            args, expected = (matrix,), list(map(list, zip(*matrix)))
        if args is not None:
            actual = call(number, METHODS[number], *copy.deepcopy(args))
            verify_answer(number, args, actual, expected)


def additional_checks(number):
    if number == 22:
        result = call(number, METHODS[number], 8)
        equal(number, len(result), math.comb(16, 8) // 9)
        equal(number, len(set(result)), len(result))
        equal(number, all(len(s) == 16 and valid_parentheses(s) for s in result), True)
    elif number == 6:
        for rows in range(1, 8):
            s = "ABCDEFGHI"
            cycle = max(1, 2 * rows - 2)
            expected = "".join(s[i] for row in range(rows) for i in range(len(s))
                               if min(i % cycle, cycle - i % cycle) == row)
            equal(number, call(number, METHODS[number], s, rows), expected)
    elif number in (921, 1541):
        for length in range(1, 5):
            for bits in itertools.product("()", repeat=length):
                s = "".join(bits)
                equal(number, call(number, METHODS[number], s), insertion_reference(s, number == 1541))
    elif number == 1569:
        for n in range(1, 7):
            values = list(range(1, n + 1))
            random.Random(n).shuffle(values)
            expected = sum(bst_shape(list(p)) == bst_shape(values)
                           for p in itertools.permutations(values)) - 1
            equal(number, call(number, METHODS[number], values), expected)
        equal(number, call(number, METHODS[number], list(range(1, 1001))), 0)
    elif number == 4067:
        for length in range(1, 5):
            for values in itertools.product(range(1, 5), repeat=length):
                equal(number, call(number, METHODS[number], list(values)), restricted_reference(values))
        equal(number, call(number, METHODS[number], [500] * 1000), 1000)
    elif number == 17:
        result = call(number, METHODS[number], "7979")
        equal(number, len(result), 256)
        equal(number, len(set(result)), 256)
    elif number == 394:
        equal(number, call(number, METHODS[number], "100[a]"), "a" * 100)
        equal(number, call(number, METHODS[number], "10[10[10[10[a]]]]"), "a" * 10000)
    elif number == 1169:
        rng = random.Random(1169)
        for _ in range(40):
            rows = [(rng.choice("ab"), rng.randrange(101), rng.randrange(2001), rng.choice("xy"))
                    for _ in range(10)]
            strings = [",".join(map(str, row)) for row in rows]
            expected = [strings[i] for i, (name, time, amount, city) in enumerate(rows)
                        if amount > 1000 or any(name == n and abs(time - t) <= 60 and city != c
                                               for n, t, _, c in rows)]
            equal(number, call(number, METHODS[number], strings), expected)
    elif number == 399:
        equations, weights = [], []
        for i in range(5):
            equations.append([str(i), str(i + 1)])
            weights.append(2.0)
        equations.append(["0", "5"])
        weights.append(32.0)
        verify_answer(number, (), call(number, METHODS[number], equations, weights,
                                       [["5", "0"], ["0", "5"]]), [1 / 32, 32.0])
    elif number == 815:
        rng = random.Random(815)
        for _ in range(50):
            routes = [rng.sample(range(8), rng.randrange(1, 5)) for _ in range(4)]
            source, target = rng.randrange(8), rng.randrange(8)
            queue = deque((i, 1) for i, r in enumerate(routes) if source in r)
            seen = {i for i, _ in queue}
            expected = 0 if source == target else -1
            while queue and source != target:
                bus, cost = queue.popleft()
                if target in routes[bus]:
                    expected = cost
                    break
                for neighbor in range(len(routes)):
                    if neighbor not in seen and set(routes[bus]) & set(routes[neighbor]):
                        seen.add(neighbor)
                        queue.append((neighbor, cost + 1))
            equal(number, call(number, METHODS[number], routes, source, target), expected)
        equal(number, call(number, METHODS[number], [list(range(100000))], 0, 99999), 1)
    elif number == 74:
        for rows, columns in ((1, 5), (5, 1), (5, 5)):
            flat = list(range(0, rows * columns * 2, 2))
            matrix = [flat[i:i + columns] for i in range(0, len(flat), columns)]
            for target in range(-1, flat[-1] + 2):
                equal(number, call(number, METHODS[number], matrix, target), target in flat)
    elif number == 70:
        a, b = 1, 1
        for n in range(1, 46):
            equal(number, call(number, METHODS[number], n), b)
            a, b = b, a + b
    scales = {
        121: ([0] * 99999 + [10000], 10000),
        128: (list(range(100000)), 100000),
        84: ([10000] * 100000, 1000000000),
        53: ([1] * 100000, 100000),
    }
    if number in scales:
        values, expected = scales[number]
        equal(number, call(number, METHODS[number], values), expected)
    if number == 200:
        equal(number, call(number, METHODS[number], [["1"] * 300 for _ in range(300)]), 1)
    if number == 28:
        equal(number, call(number, METHODS[number], "a" * 9999 + "b", "a" * 4999 + "b"), 5000)
    if number == 115:
        equal(number, call(number, METHODS[number], "a" * 1000, "a" * 1000), 1)
    if number == 209:
        equal(number, call(number, METHODS[number], 100000, [1] * 100000), 100000)
    if number == 875:
        equal(number, call(number, METHODS[number], [10**9] * 10000, 10000), 10**9)


def pure_checks(number):
    for args, expected in CASES[number]:
        actual = call(number, METHODS[number], *copy.deepcopy(args))
        verify_answer(number, args, actual, expected)
    random_checks(number)
    additional_checks(number)


def mutable_array_checks(number):
    rng = random.Random(number)
    if number == 88:
        cases = [([2, 6, 0, 0], 2, [1, 7], 2), ([0], 0, [1], 1), ([1], 1, [], 0)]
        for _ in range(80):
            a, b = sorted(rng.choices(range(-5, 6), k=rng.randrange(8))), sorted(rng.choices(range(-5, 6), k=rng.randrange(8)))
            if a or b:
                cases.append((a + [0] * len(b), len(a), b, len(b)))
        for a, m, b, n in cases:
            expected = sorted(a[:m] + b)
            equal(number, call(number, "merge", a, m, b, n), None)
            equal(number, a, expected)
    elif number == 27:
        cases = [([4, 2, 4, 7], 4), ([], 4), ([4, 4], 4), ([2, 7], 4)]
        cases += [(rng.choices(range(5), k=rng.randrange(15)), rng.randrange(5)) for _ in range(80)]
        for values, val in cases:
            expected = [x for x in values if x != val]
            count = call(number, "removeElement", values, val)
            equal(number, count, len(expected))
            equal(number, values[:count], expected)
    elif number == 189:
        cases = [([1, 2, 3, 4, 5], 2), ([1], 100000), ([1, 2], 0)]
        cases += [(rng.choices(range(10), k=rng.randrange(1, 15)), rng.randrange(30)) for _ in range(80)]
        for values, k in cases:
            offset = k % len(values)
            expected = values[-offset:] + values[:-offset] if offset else values[:]
            equal(number, call(number, "rotate", values, k), None)
            equal(number, values, expected)


def linked_checks(number):
    rng = random.Random(number)
    cases = {
        2: [([8, 7], [5]), ([9, 9], [1]), ([0], [0])],
        21: [([1, 5], [2, 4]), ([], []), ([], [2])],
        23: [([1, 6], [2, 5], []), (), ([],)],
        92: [([4, 7, 2, 9], 2, 4), ([1], 1, 1), ([1, 2], 1, 2)],
        328: [([4, 7, 2, 9, 5],), ([],), ([1],), ([1, 2],)],
    }[number]
    for _ in range(80):
        if number == 2:
            a, b = rng.randrange(10**12), rng.randrange(10**12)
            cases.append((list(map(int, str(a)[::-1])), list(map(int, str(b)[::-1]))))
        elif number == 21:
            cases.append(tuple(sorted(rng.choices(range(6), k=rng.randrange(8))) for _ in range(2)))
        elif number == 23:
            cases.append(tuple(sorted(rng.choices(range(6), k=rng.randrange(8))) for _ in range(rng.randrange(5))))
        elif number == 92:
            values = list(range(rng.randrange(1, 12)))
            left = rng.randrange(1, len(values) + 1)
            right = rng.randrange(left, len(values) + 1)
            cases.append((values, left, right))
        else:
            cases.append((list(range(rng.randrange(12))),))
    if number == 328:
        cases.append((list(range(10000)),))
    for case in cases:
        if number in (2, 21, 23):
            heads = [linked(values) for values in case]
            input_nodes = [node for head in heads for node in nodes(head)]
            if number == 2:
                integers = [sum(digit * 10**i for i, digit in enumerate(values)) for values in case]
                expected = list(map(int, str(sum(integers))[::-1]))
                output = call(number, "addTwoNumbers", *heads)
            else:
                expected = sorted(itertools.chain.from_iterable(case))
                output = call(number, "mergeTwoLists", *heads) if number == 21 else call(number, "mergeKLists", heads)
        else:
            head = linked(case[0])
            input_nodes = nodes(head)
            if number == 92:
                values, left, right = case
                expected = values[:left - 1] + values[left - 1:right][::-1] + values[right:]
                output = call(number, "reverseBetween", head, left, right)
            else:
                expected = case[0][::2] + case[0][1::2]
                output = call(number, "oddEvenList", head)
        output_nodes = nodes(output)
        equal(number, [node.val for node in output_nodes], expected)
        output_ids, input_ids = {id(node) for node in output_nodes}, {id(node) for node in input_nodes}
        equal(number, output_ids.isdisjoint(input_ids) if number == 2 else output_ids == input_ids, True)
        equal(number, len(output_ids), len(output_nodes))


def tree_checks(number):
    cases = {
        104: [([4, 2, 8, None, None, None, 9], 3), ([], 0), ([1], 1)],
        98: [([8, 4, 12, None, None, 6], False), ([2, 1, 3], True),
             ([2, 2, 3], False), ([0, -2147483648, 2147483647], True)],
        199: [([4, 2, 8, 1], [4, 8, 1]), ([], []), ([1], [1])],
        257: [([4, 2, 8], ["4->2", "4->8"]), ([1], ["1"])],
    }[number]
    methods = {104: "maxDepth", 98: "isValidBST", 199: "rightSideView", 257: "binaryTreePaths"}
    for values, expected in cases:
        actual = call(number, methods[number], tree(values))
        equal(number, sorted(actual) if number == 257 else actual, sorted(expected) if number == 257 else expected)
    if number in (104, 98):
        root = TreeNode(0)
        tail = root
        for i in range(1, 10000):
            tail.right = TreeNode(i)
            tail = tail.right
        equal(number, call(number, methods[number], root), 10000 if number == 104 else True)
    rng = random.Random(number)
    for _ in range(50):
        values = [rng.randrange(-10, 11) for _ in range(12)]
        root = tree(values)
        levels, queue = [], deque([(root, 0)])
        paths, stack = [], [(root, [root.val])]
        while queue:
            node, depth = queue.popleft()
            if len(levels) == depth:
                levels.append([])
            levels[depth].append(node.val)
            for child in (node.left, node.right):
                if child:
                    queue.append((child, depth + 1))
        while stack:
            node, path = stack.pop()
            if not node.left and not node.right:
                paths.append("->".join(map(str, path)))
            for child in (node.left, node.right):
                if child:
                    stack.append((child, path + [child.val]))
        if number == 104:
            expected = len(levels)
        elif number == 199:
            expected = [level[-1] for level in levels]
        elif number == 257:
            expected = sorted(paths)
        else:
            inorder, stack, current = [], [], root
            while stack or current:
                while current:
                    stack.append(current)
                    current = current.left
                current = stack.pop()
                inorder.append(current.val)
                current = current.right
            expected = all(a < b for a, b in zip(inorder, inorder[1:]))
        actual = call(number, methods[number], root)
        equal(number, sorted(actual) if number == 257 else actual, expected)


def state_checks(number):
    rng = random.Random(number)
    namespace = load(number)
    if number == 146:
        cache = namespace["LRUCache"](2)
        for method, args, expected in [
            ("put", (4, 40), None), ("put", (7, 70), None), ("get", (4,), 40),
            ("put", (9, 90), None), ("get", (7,), -1),
            ("put", (4, 0), None), ("get", (4,), 0),
        ]:
            equal(number, getattr(cache, method)(*args), expected)
        for capacity in (1, 3, 5):
            cache = namespace["LRUCache"](capacity)
            reference = OrderedDict()
            for _ in range(1200):
                key = rng.randrange(8)
                if rng.random() < 0.6:
                    value = rng.randrange(10)
                    cache.put(key, value)
                    reference.pop(key, None)
                    reference[key] = value
                    if len(reference) > capacity:
                        reference.popitem(last=False)
                else:
                    expected = reference.get(key, -1)
                    equal(number, cache.get(key), expected)
                    if key in reference:
                        reference.move_to_end(key)
                order, seen, previous, node = [], set(), cache.head, cache.head.next
                while node is not cache.tail:
                    assert id(node) not in seen, "LRU cycle"
                    seen.add(id(node))
                    equal(number, node.prev is previous, True)
                    equal(number, cache.data[node.key] is node, True)
                    equal(number, node.val, reference[node.key])
                    order.append(node.key)
                    previous, node = node, node.next
                equal(number, cache.tail.prev is previous, True)
                equal(number, order, list(reversed(reference)))
                equal(number, set(cache.data), set(reference))
    else:
        state = namespace["RandomizedSet"]()
        reference = set()
        for method, val, expected in [("insert", 4, True), ("insert", 9, True),
                                      ("insert", 6, True), ("remove", 9, True),
                                      ("insert", 4, False)]:
            equal(number, getattr(state, method)(val), expected)
            if method == "insert":
                reference.add(val)
            else:
                reference.discard(val)
        equal(number, state.getRandom() in {4, 6}, True)
        for _ in range(2000):
            val = rng.randrange(-15, 16)
            if rng.random() < 0.5:
                equal(number, state.insert(val), val not in reference)
                reference.add(val)
            else:
                equal(number, state.remove(val), val in reference)
                reference.discard(val)
            equal(number, set(state.arr), reference)
            equal(number, len(state.arr), len(reference))
            equal(number, state.d, {value: i for i, value in enumerate(state.arr)})
            if reference:
                equal(number, state.getRandom() in reference, True)


def checked_run(command, cwd):
    result = subprocess.run(command, cwd=cwd, text=True, capture_output=True, timeout=120)
    if result.returncode:
        raise RuntimeError(f"{command[0]} exited {result.returncode}:\n{result.stdout}\n{result.stderr}")
    return result.stdout


def cpp_checks(number):
    compiler = os.environ.get("CXX", "c++")
    rng = random.Random(number)
    expected, literals = [], []
    if number == 118:
        expected = [[[math.comb(i, j) for j in range(i + 1)] for i in range(n)] for n in range(1, 31)]
        body = "for(int n=1;n<=30;n++){ Solution s; emit(s.generate(n)); cout << '\\n'; }"
    elif number == 215:
        cases = [([4, 9, 2, 9], 2), ([-1], 1)]
        cases += [(rng.choices(range(-10, 11), k=30), rng.randrange(1, 31)) for _ in range(80)]
        cases.append(([i % 20001 - 10000 for i in range(100000)], 50000))
        for values, k in cases:
            expected.append(sorted(values, reverse=True)[k - 1])
            literals.append("{vector<int> a=" + cpp_literal(values) + f"; Solution s; cout<<s.findKthLargest(a,{k})<<'\\n';" + "}")
        body = "\n".join(literals)
    elif number == 57:
        cases = [([[1, 2], [6, 8]], [3, 7]), ([], [1, 3]),
                 ([[1, 2], [5, 6]], [0, 8]), ([[1, 2]], [5, 6])]
        for _ in range(80):
            cuts = sorted(rng.sample(range(50), 10))
            intervals = [cuts[i:i + 2] for i in range(0, 10, 2)]
            cases.append((intervals, sorted(rng.sample(range(50), 2))))
        for intervals, new in cases:
            expected.append(merge_reference(intervals + [new]))
            literals.append("{vector<vector<int>> a=" + cpp_literal(intervals) + "; vector<int> b="
                            + cpp_literal(new) + "; Solution s; ostringstream debug; auto saved=cout.rdbuf(debug.rdbuf()); "
                            + "auto result=s.insert(a,b); cout.rdbuf(saved); emit(result); cout<<'\\n';}")
        body = "\n".join(literals)
    else:
        cases = [[8, 5, 7, 9], [4, 4, 4], list(range(1, 10001)), list(range(10000, 0, -1))]
        cases += [rng.choices(range(1, 100), k=20) for _ in range(50)]
        for values in cases:
            spans = []
            for i, price in enumerate(values):
                span = 1
                while span <= i and values[i - span] <= price:
                    span += 1
                spans.append(span)
            expected.append(spans)
            literals.append("{StockSpanner s; vector<int> p=" + cpp_literal(values)
                            + "; vector<int> result; for(int v:p) result.push_back(s.next(v)); emit(result); cout<<'\\n';}")
        body = "\n".join(literals)
    source = (ROOT / BY_ID[number]["solution_path"]).read_text()
    headers = "#include <vector>\n#include <queue>\n#include <stack>\n#include <iostream>\n#include <sstream>\n#include <functional>\n#include <algorithm>\nusing namespace std;\n"
    emit = "void emit(const vector<int>& v){cout<<'['; for(size_t i=0;i<v.size();i++){if(i)cout<<','; cout<<v[i];}cout<<']';}\n"
    emit += "void emit(const vector<vector<int>>& v){cout<<'[';for(size_t i=0;i<v.size();i++){if(i)cout<<',';emit(v[i]);}cout<<']';}\n"
    with tempfile.TemporaryDirectory(prefix=f"bloomberg-{number}-") as directory:
        path = Path(directory)
        (path / "main.cpp").write_text(headers + source + "\n" + emit + "int main(){\n" + body + "\n}")
        checked_run([compiler, "-std=c++17", "-O2", "main.cpp", "-o", "check"], path)
        output = checked_run([str(path / "check")], path)
    actual = [json.loads(line) for line in output.splitlines()]
    equal(number, len(actual), len(expected))
    for a, b in zip(actual, expected):
        equal(number, a, b)


def cpp_literal(value):
    return json.dumps(value).replace("[", "{").replace("]", "}")


def java_checks(number):
    home = os.environ.get("JAVA_HOME")
    javac = str(Path(home) / "bin/javac") if home else "javac"
    java = str(Path(home) / "bin/java") if home else "java"
    rng = random.Random(number)
    expected, literals = [], []
    if number == 48:
        cases = [[[2, 5], [7, 9]], [[1]]]
        for side in range(1, 8):
            cases.append([[rng.randrange(-1000, 1001) for _ in range(side)] for _ in range(side)])
        for matrix in cases:
            expected.append([list(row) for row in zip(*matrix[::-1])])
            literals.append("{int[][] a=" + cpp_literal(matrix)
                            + ";new Solution().rotate(a);System.out.println(java.util.Arrays.deepToString(a));}")
    elif number == 704:
        cases = [([-4, 1, 6, 10], 6), ([1], 2), ([1], 1)]
        cases += [(sorted(rng.sample(range(-100, 100), 30)), rng.randrange(-110, 110)) for _ in range(80)]
        for values, target in cases:
            expected.append(values.index(target) if target in values else -1)
            literals.append("{int[] a=" + cpp_literal(values)
                            + f";System.out.println(new Solution().search(a,{target}));" + "}")
    else:
        cases = ["ccadadbe", "aabb", "z"]
        cases += ["".join(rng.choices("abcd", k=20)) for _ in range(80)]
        cases.append("a" * 99999 + "z")
        for s in cases:
            expected.append(next((i for i, c in enumerate(s) if s.count(c) == 1), -1))
            if len(s) > 1000:
                literals.append('System.out.println(new Solution().firstUniqChar("a".repeat(99999)+"z"));')
            else:
                literals.append("System.out.println(new Solution().firstUniqChar(" + json.dumps(s) + "));")
    source = (ROOT / BY_ID[number]["solution_path"]).read_text()
    with tempfile.TemporaryDirectory(prefix=f"bloomberg-{number}-") as directory:
        path = Path(directory)
        (path / "Solution.java").write_text(source)
        (path / "Main.java").write_text("public class Main { public static void main(String[] args) {\n"
                                      + "\n".join(literals) + "\n}}")
        checked_run([javac, "Solution.java", "Main.java"], path)
        output = checked_run([java, "-cp", str(path), "Main"], path)
    actual = [json.loads(line) for line in output.splitlines()]
    equal(number, len(actual), len(expected))
    for a, b in zip(actual, expected):
        equal(number, a, b)


SQL_CASES = {
    197: [
        ({"Weather": ("id INTEGER, recordDate TEXT, temperature INTEGER",
                     [(8, "2026-01-10", 12), (9, "2026-01-11", 16), (10, "2026-01-13", 30)])},
         ["id"], [(9,)]),
        ({"Weather": ("id INTEGER, recordDate TEXT, temperature INTEGER",
                     [(1, "2025-12-31", 1), (2, "2026-01-01", 2), (3, "2026-01-02", 2)])},
         ["id"], [(2,)]),
    ],
    1581: [
        ({"Visits": ("visit_id INTEGER, customer_id INTEGER", [(1, 4), (2, 4), (3, 8)]),
          "Transactions": ("transaction_id INTEGER, visit_id INTEGER, amount INTEGER",
                           [(1, 1, 10), (2, 1, 20)])},
         ["customer_id", "count_no_trans"], [(4, 1), (8, 1)]),
        ({"Visits": ("visit_id INTEGER, customer_id INTEGER", [(1, 4), (2, 4)]),
          "Transactions": ("transaction_id INTEGER, visit_id INTEGER, amount INTEGER", [])},
         ["customer_id", "count_no_trans"], [(4, 2)]),
    ],
    181: [
        ({"Employee": ("id INTEGER, name TEXT, salary INTEGER, managerId INTEGER",
                       [(1, "Ari", 80, 2), (2, "Bea", 70, None), (3, "Cam", 70, 2)])},
         ["Employee"], [("Ari",)]),
        ({"Employee": ("id INTEGER, name TEXT, salary INTEGER, managerId INTEGER", [(1, "A", 5, None)])},
         ["Employee"], []),
    ],
    1251: [
        ({"Prices": ("product_id INTEGER, start_date TEXT, end_date TEXT, price INTEGER",
                     [(4, "2026-01-01", "2026-01-31", 3), (4, "2026-02-01", "2026-02-28", 7),
                      (8, "2026-01-01", "2026-01-31", 5)]),
          "UnitsSold": ("product_id INTEGER, purchase_date TEXT, units INTEGER",
                        [(4, "2026-01-31", 2), (4, "2026-02-01", 1)])},
         ["product_id", "average_price"], [(4, 4.33), (8, 0)]),
        ({"Prices": ("product_id INTEGER, start_date TEXT, end_date TEXT, price INTEGER",
                     [(1, "2026-01-01", "2026-01-31", 9)]),
          "UnitsSold": ("product_id INTEGER, purchase_date TEXT, units INTEGER",
                        [(1, "2026-01-01", 2), (1, "2026-01-01", 2)])},
         ["product_id", "average_price"], [(1, 9)]),
    ],
    1661: [
        ({"Activity": ("machine_id INTEGER, process_id INTEGER, activity_type TEXT, timestamp REAL",
                       [(4, 1, "start", 1), (4, 1, "end", 3.5), (4, 2, "start", 4), (4, 2, "end", 5),
                        (5, 1, "start", 2), (5, 1, "end", 2)])},
         ["machine_id", "processing_time"], [(4, 1.75), (5, 0)]),
        ({"Activity": ("machine_id INTEGER, process_id INTEGER, activity_type TEXT, timestamp REAL",
                       [(1, 1, "start", 0.1), (1, 1, "end", 0.4334)])},
         ["machine_id", "processing_time"], [(1, 0.333)]),
    ],
    184: [
        ({"Department": ("id INTEGER, name TEXT", [(4, "Ops"), (5, "Empty")]),
          "Employee": ("id INTEGER, name TEXT, salary INTEGER, departmentId INTEGER",
                       [(1, "Ari", 80, 4), (2, "Bea", 80, 4), (3, "Cam", 70, 4)])},
         ["Department", "Employee", "Salary"], [("Ops", "Ari", 80), ("Ops", "Bea", 80)]),
        ({"Department": ("id INTEGER, name TEXT", [(1, "One"), (2, "Two")]),
          "Employee": ("id INTEGER, name TEXT, salary INTEGER, departmentId INTEGER",
                       [(1, "A", 5, 1), (2, "A", 6, 2)])},
         ["Department", "Employee", "Salary"], [("One", "A", 5), ("Two", "A", 6)]),
    ],
}


def sql_checks(number):
    query = (ROOT / BY_ID[number]["solution_path"]).read_text()
    for tables, columns, expected in SQL_CASES[number]:
        with sqlite3.connect(":memory:") as connection:
            connection.create_function("DATEDIFF", 2,
                                       lambda a, b: (date.fromisoformat(a) - date.fromisoformat(b)).days)
            for name, (schema, rows) in tables.items():
                connection.execute(f"CREATE TABLE {name} ({schema})")
                if rows:
                    placeholders = ",".join("?" for _ in rows[0])
                    connection.executemany(f"INSERT INTO {name} VALUES ({placeholders})", rows)
            cursor = connection.execute(query)
            equal(number, [field[0] for field in cursor.description], columns)
            equal(number, sorted(cursor.fetchall()), sorted(expected))


def structural_checks():
    assert [item["id"] for item in MANIFEST] == EXPECTED_IDS
    assert len(BY_ID) == 89
    assert [item["rank"] for item in MANIFEST] == list(range(1, 90))
    provenance = json.loads((ROOT / "provenance.json").read_text())
    fidelity = json.loads((ROOT / "source-fidelity.json").read_text())
    assert provenance["filter_label"] == "3 months"
    assert provenance["favorite_slug"] == "bloomberg-three-months"
    assert provenance["filtered_count"] == 89
    assert provenance["source_counts"] == {"user_accepted": 54, "original": 35}
    assert Counter(item["difficulty"] for item in MANIFEST) == {"Easy": 34, "Medium": 46, "Hard": 9}
    assert Counter(item["source_kind"] for item in MANIFEST) == {"user_accepted": 54, "original": 35}
    assert Counter(item["language"] for item in MANIFEST) == {"Python3": 76, "C++": 4, "Java": 3, "MySQL": 6}
    assert [item["id"] for item in provenance["problems"]] == EXPECTED_IDS
    assert all(item["description_access"] == item["history_access"] == "accessible"
               for item in provenance["problems"])
    assert len(fidelity["sources"]) == fidelity["accepted_sources_compared"] == 54
    guide = (ROOT / "README.md").read_text()
    sections = re.split(r'<a id="p(\d+)"></a>', guide)[1:]
    assert [int(sections[i]) for i in range(0, len(sections), 2)] == EXPECTED_IDS
    for item in MANIFEST:
        source = (ROOT / item["solution_path"]).read_text()
        assert hashlib.sha256(source.encode()).hexdigest() == item["source_sha256"]
        section = sections[2 * (item["rank"] - 1) + 1]
        assert source in section
        assert item["question_url"] in section
        for heading in ("Contract (original paraphrase)", "Verified constraints",
                        "Intuition, algorithm and correctness", "Dry run (custom example)",
                        "Complexity", "Edge cases and caveats"):
            assert heading in section, (item["id"], heading)
    for item in fidelity["sources"]:
        actual = BY_ID[item["id"]]["source_sha256"]
        assert item["matches"] and actual == item["sha256"] == item["reopened_sha256"]
    for target in re.findall(r"\]\(([^)]+)\)", guide):
        if target.startswith("https://"):
            continue
        if target.startswith("#"):
            assert target == "#inventory" or f'<a id="{target[1:]}"></a>' in guide
        else:
            assert (ROOT / target).is_file(), target
    actual_files = {path.relative_to(ROOT).as_posix() for path in (ROOT / "problems").rglob("solution.*")}
    assert actual_files == {item["solution_path"] for item in MANIFEST}


def run_problem(item):
    number = item["id"]
    if item["language"] == "C++":
        cpp_checks(number)
    elif item["language"] == "Java":
        java_checks(number)
    elif item["language"] == "MySQL":
        sql_checks(number)
    elif number in (2, 21, 23, 92, 328):
        linked_checks(number)
    elif number in (104, 98, 199, 257):
        tree_checks(number)
    elif number in (146, 380):
        state_checks(number)
    elif number in (88, 27, 189):
        mutable_array_checks(number)
    elif number == 239:
        cases = [([4, 1, 5, 2], 2), ([3], 1), ([4, 4, 4], 2)]
        rng = random.Random(number)
        cases += [(rng.choices(range(-10, 11), k=20), rng.randrange(1, 21)) for _ in range(80)]
        for values, k in cases:
            equal(number, call(number, "maxSlidingWindow", values, k),
                  [max(values[i:i + k]) for i in range(len(values) - k + 1)])
        equal(number, call(number, "maxSlidingWindow", list(range(100000)), 1000),
              list(range(999, 100000)))
    else:
        pure_checks(number)


def main():
    sys.setrecursionlimit(200000)
    report = {
        "capture_date": "2026-12-06",
        "python": sys.version.split()[0], "sqlite": sqlite3.sqlite_version,
        "cpp_standard": "C++17", "java_required": "Java 21",
        "mysql_live_validation": False,
        "sql_note": "SQLite execution; DATEDIFF(date,date) registered for problem 197",
        "python_recursion_limit": sys.getrecursionlimit(),
        "random_seeds": "20261206 + problem id, plus explicitly fixed supplemental seeds",
        "structural_status": "pending", "problems": [],
        "new_leetcode_submissions": 0,
    }
    try:
        structural_checks()
        report["structural_status"] = "passed"
    except Exception:
        report["structural_status"] = "failed"
        report["structural_error"] = traceback.format_exc()
        print(report["structural_error"], file=sys.stderr)
    for item in MANIFEST:
        entry = {"id": item["id"], "language": item["language"],
                 "source_sha256": item["source_sha256"]}
        try:
            run_problem(item)
            assert COUNTS[item["id"]] > 0
            entry["status"] = "passed"
        except Exception:
            entry["status"] = "failed"
            entry["error"] = traceback.format_exc()
            print(entry["error"], file=sys.stderr)
        entry["checks"] = COUNTS[item["id"]]
        report["problems"].append(entry)
        print(f'{item["id"]}: {entry["status"]} ({entry["checks"]} checks)')
    report["total_checks"] = sum(entry["checks"] for entry in report["problems"])
    report["passed_problems"] = sum(entry["status"] == "passed" for entry in report["problems"])
    report["status"] = "passed" if report["structural_status"] == "passed" and report["passed_problems"] == 89 else "failed"
    home = os.environ.get("JAVA_HOME")
    javac = str(Path(home) / "bin/javac") if home else "javac"
    try:
        report["cpp_version"] = checked_run([os.environ.get("CXX", "c++"), "--version"], ROOT).splitlines()[0]
        report["javac_version"] = checked_run([javac, "--version"], ROOT).strip()
    except Exception:
        report["runtime_error"] = traceback.format_exc()
        report["status"] = "failed"
        print(report["runtime_error"], file=sys.stderr)
    (ROOT / "validation.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f'{report["status"]}: {report["passed_problems"]}/89 problems, {report["total_checks"]} checks')
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
