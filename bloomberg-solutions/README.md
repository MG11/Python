# Bloomberg past-three-month LeetCode study collection

All **89 problems** from the authorized Premium account's
[Bloomberg three-month list](https://leetcode.com/company/bloomberg/?favoriteSlug=bloomberg-three-months),
captured through the Copilot Browser extension on **December 6, 2026**.
The rendered filter explicitly read **3 months**, with **34 Easy, 46 Medium and
9 Hard** problems. The company heading's **1,210 questions** is the broader
company total, not this filtered inventory. This is a dated snapshot, not a
guarantee about future interviews. No six-month-only questions were included.

This consolidated Markdown contains the index and every complete solution,
intuition, algorithm/correctness argument, custom dry run, complexity and edge
cases. Like the Agoda collection, runnable archived sources live in individual
problem directories. The Markdown is the study material; executable files avoid
having to copy code out of a long document.

**54 user Accepted sources** are preserved: **47 Python3, 4 C++, 3 Java**.
**35 original solutions** cover problems whose accessible history contained no
Accepted entry: **29 Python3 and 6 MySQL queries**. All 89 descriptions and
histories were inspected. The 54 actual submission sources were reopened and
compared; selection favors the newest Accepted Python3, otherwise the newest
Accepted source in its original language. This does not restrict historical
submission dates to three months: the time filter applies to the company list.
No inaccessible history was classified as empty. No new solution was submitted.

Contracts and examples are original paraphrases, not copied full problem
statements or editorials. Original source comments, redundant classes, and debug
prints remain faithful. Normalization removes sequential browser line-number
decorations, converts rendered nonbreaking spaces to ordinary spaces, and
normalizes trailing end-of-file whitespace to one newline; internal indentation
and trailing spaces on nonfinal lines are retained. `source-fidelity.json`
contains exact SHA-256 comparisons against fresh reopens. In particular, a
comment claiming O(n) space is not treated as proof of complexity.

The user explicitly confirmed publication of accepted code and displayed
submission dates to the **public MG11/Python repository**, alongside Agoda/Adobe
on the verified default branch **master**.

## Running and interpreting validation

From the repository root:

```bash
python3 bloomberg-solutions/validate.py
```

Requires Python **3.10+**, a **C++17** compiler (`c++`, or set `CXX`), and a
**Java 21** JDK (`java`/`javac`, or set `JAVA_HOME` to the JDK home).
No Python packages or network calls are needed by the harness. It compiles the
actual archived C++/Java sources in temporary directories and supplies ordinary
judge imports, ListNode and TreeNode to Python sources without editing them.
For a locally installed JDK:

```bash
JAVA_HOME=/path/to/jdk/Contents/Home python3 bloomberg-solutions/validate.py
```

The harness explicitly raises Python's recursion limit for the accepted recursive
tree/island algorithms. This is a local execution-environment accommodation, not
a silent rewrite; using those sources in a stock interpreter may require the
same adjustment. Stateful single-answer methods use fresh instances, consistent
with their judge invocation; LRUCache, RandomizedSet and StockSpanner are checked
across operation sequences.

`validation.json` records results and current source hashes. Checks include every
custom example, boundaries, seeded reference comparisons, linked-node identity,
cycles, LRU forward/backward consistency, SQL column names, and contract-scale
stress cases. SQL is executed by **SQLite**; problem 197 uses a registered
`DATEDIFF` compatibility function. Other queries use SQLite/MySQL-compatible
syntax. This is **not live MySQL validation** or LeetCode hidden-test acceptance.
Missing compilers, runtime errors and failing checks are explicit failures.
Debug stdout is captured; it is not removed from the archived source.

For standalone experimentation with a Python judge-compatible module, the
harness's `load(id)` returns its namespace and `linked(values)` / `TreeNode`
provide local models. For example:

```bash
cd bloomberg-solutions
python3 - <<'PY'
from validate import load
print(load(1)["Solution"]().twoSum([4, 9, 6], 10))
PY
```

Output: `[0, 2]`.

`manifest.json` preserves browser order and file paths. `provenance.json` records
the exact filter, access and source classification. Supplemental checks do not
claim the optional follow-ups were achieved by older accepted implementations:
see notes for Top K Frequent Elements, Reverse Integer and recursive traversals.

## Inventory

| Order | Problem | Difficulty | Source | Language |
| --- | --- | --- | --- | --- |
| 1 | [1. Two Sum](#p1) | Easy | User Accepted | Python3 |
| 2 | [2. Add Two Numbers](#p2) | Medium | User Accepted | Python3 |
| 3 | [9. Palindrome Number](#p9) | Easy | Original | Python3 |
| 4 | [14. Longest Common Prefix](#p14) | Easy | User Accepted | Python3 |
| 5 | [22. Generate Parentheses](#p22) | Medium | User Accepted | Python3 |
| 6 | [42. Trapping Rain Water](#p42) | Hard | User Accepted | Python3 |
| 7 | [56. Merge Intervals](#p56) | Medium | User Accepted | Python3 |
| 8 | [121. Best Time to Buy and Sell Stock](#p121) | Easy | User Accepted | Python3 |
| 9 | [560. Subarray Sum Equals K](#p560) | Medium | User Accepted | Python3 |
| 10 | [7. Reverse Integer](#p7) | Medium | User Accepted | Python3 |
| 11 | [146. LRU Cache](#p146) | Medium | User Accepted | Python3 |
| 12 | [20. Valid Parentheses](#p20) | Easy | User Accepted | Python3 |
| 13 | [21. Merge Two Sorted Lists](#p21) | Easy | User Accepted | Python3 |
| 14 | [380. Insert Delete GetRandom O(1)](#p380) | Medium | User Accepted | Python3 |
| 15 | [33. Search in Rotated Sorted Array](#p33) | Medium | User Accepted | Python3 |
| 16 | [11. Container With Most Water](#p11) | Medium | User Accepted | Python3 |
| 17 | [399. Evaluate Division](#p399) | Medium | Original | Python3 |
| 18 | [88. Merge Sorted Array](#p88) | Easy | User Accepted | Python3 |
| 19 | [496. Next Greater Element I](#p496) | Easy | Original | Python3 |
| 20 | [128. Longest Consecutive Sequence](#p128) | Medium | User Accepted | Python3 |
| 21 | [136. Single Number](#p136) | Easy | User Accepted | Python3 |
| 22 | [875. Koko Eating Bananas](#p875) | Medium | User Accepted | Python3 |
| 23 | [169. Majority Element](#p169) | Easy | User Accepted | Python3 |
| 24 | [611. Valid Triangle Number](#p611) | Medium | Original | Python3 |
| 25 | [977. Squares of a Sorted Array](#p977) | Easy | User Accepted | Python3 |
| 26 | [198. House Robber](#p198) | Medium | User Accepted | Python3 |
| 27 | [1929. Concatenation of Array](#p1929) | Easy | User Accepted | Python3 |
| 28 | [48. Rotate Image](#p48) | Medium | User Accepted | Java |
| 29 | [209. Minimum Size Subarray Sum](#p209) | Medium | User Accepted | Python3 |
| 30 | [410. Split Array Largest Sum](#p410) | Hard | Original | Python3 |
| 31 | [78. Subsets](#p78) | Medium | User Accepted | Python3 |
| 32 | [347. Top K Frequent Elements](#p347) | Medium | User Accepted | Python3 |
| 33 | [27. Remove Element](#p27) | Easy | User Accepted | Python3 |
| 34 | [104. Maximum Depth of Binary Tree](#p104) | Easy | User Accepted | Python3 |
| 35 | [98. Validate Binary Search Tree](#p98) | Medium | User Accepted | Python3 |
| 36 | [6. Zigzag Conversion](#p6) | Medium | Original | Python3 |
| 37 | [16. 3Sum Closest](#p16) | Medium | Original | Python3 |
| 38 | [92. Reverse Linked List II](#p92) | Medium | Original | Python3 |
| 39 | [704. Binary Search](#p704) | Easy | User Accepted | Java |
| 40 | [28. Find the Index of the First Occurrence in a String](#p28) | Easy | Original | Python3 |
| 41 | [118. Pascal's Triangle](#p118) | Easy | User Accepted | C++ |
| 42 | [115. Distinct Subsequences](#p115) | Hard | Original | Python3 |
| 43 | [215. Kth Largest Element in an Array](#p215) | Medium | User Accepted | C++ |
| 44 | [197. Rising Temperature](#p197) | Easy | Original | MySQL |
| 45 | [836. Rectangle Overlap](#p836) | Easy | Original | Python3 |
| 46 | [84. Largest Rectangle in Histogram](#p84) | Hard | User Accepted | Python3 |
| 47 | [1169. Invalid Transactions](#p1169) | Medium | Original | Python3 |
| 48 | [35. Search Insert Position](#p35) | Easy | User Accepted | Python3 |
| 49 | [835. Image Overlap](#p835) | Medium | Original | Python3 |
| 50 | [901. Online Stock Span](#p901) | Medium | User Accepted | C++ |
| 51 | [1658. Minimum Operations to Reduce X to Zero](#p1658) | Medium | Original | Python3 |
| 52 | [1581. Customer Who Visited but Did Not Make Any Transactions](#p1581) | Easy | Original | MySQL |
| 53 | [239. Sliding Window Maximum](#p239) | Hard | User Accepted | Python3 |
| 54 | [257. Binary Tree Paths](#p257) | Easy | Original | Python3 |
| 55 | [921. Minimum Add to Make Parentheses Valid](#p921) | Medium | Original | Python3 |
| 56 | [1541. Minimum Insertions to Balance a Parentheses String](#p1541) | Medium | Original | Python3 |
| 57 | [2778. Sum of Squares of Special Elements](#p2778) | Easy | Original | Python3 |
| 58 | [69. Sqrt(x)](#p69) | Easy | Original | Python3 |
| 59 | [815. Bus Routes](#p815) | Hard | Original | Python3 |
| 60 | [217. Contains Duplicate](#p217) | Easy | User Accepted | Python3 |
| 61 | [1569. Number of Ways to Reorder Array to Get Same BST](#p1569) | Hard | Original | Python3 |
| 62 | [74. Search a 2D Matrix](#p74) | Medium | User Accepted | Python3 |
| 63 | [328. Odd Even Linked List](#p328) | Medium | User Accepted | Python3 |
| 64 | [767. Reorganize String](#p767) | Medium | Original | Python3 |
| 65 | [402. Remove K Digits](#p402) | Medium | Original | Python3 |
| 66 | [181. Employees Earning More Than Their Managers](#p181) | Easy | Original | MySQL |
| 67 | [1523. Count Odd Numbers in an Interval Range](#p1523) | Easy | Original | Python3 |
| 68 | [260. Single Number III](#p260) | Medium | Original | Python3 |
| 69 | [57. Insert Interval](#p57) | Medium | User Accepted | C++ |
| 70 | [387. First Unique Character in a String](#p387) | Easy | User Accepted | Java |
| 71 | [258. Add Digits](#p258) | Easy | Original | Python3 |
| 72 | [134. Gas Station](#p134) | Medium | User Accepted | Python3 |
| 73 | [200. Number of Islands](#p200) | Medium | User Accepted | Python3 |
| 74 | [167. Two Sum II - Input Array Is Sorted](#p167) | Medium | User Accepted | Python3 |
| 75 | [207. Course Schedule](#p207) | Medium | User Accepted | Python3 |
| 76 | [1512. Number of Good Pairs](#p1512) | Easy | Original | Python3 |
| 77 | [23. Merge k Sorted Lists](#p23) | Hard | User Accepted | Python3 |
| 78 | [199. Binary Tree Right Side View](#p199) | Medium | User Accepted | Python3 |
| 79 | [1251. Average Selling Price](#p1251) | Easy | Original | MySQL |
| 80 | [32. Longest Valid Parentheses](#p32) | Hard | Original | Python3 |
| 81 | [1661. Average Time of Process per Machine](#p1661) | Easy | Original | MySQL |
| 82 | [17. Letter Combinations of a Phone Number](#p17) | Medium | User Accepted | Python3 |
| 83 | [4067. Longest Subarray With Restricted Pair Sums](#p4067) | Medium | Original | Python3 |
| 84 | [189. Rotate Array](#p189) | Medium | User Accepted | Python3 |
| 85 | [70. Climbing Stairs](#p70) | Easy | User Accepted | Python3 |
| 86 | [184. Department Highest Salary](#p184) | Medium | Original | MySQL |
| 87 | [53. Maximum Subarray](#p53) | Medium | User Accepted | Python3 |
| 88 | [867. Transpose Matrix](#p867) | Easy | User Accepted | Python3 |
| 89 | [394. Decode String](#p394) | Medium | User Accepted | Python3 |

<a id="p1"></a>

## 1. 1. Two Sum (Easy)

[LeetCode description](https://leetcode.com/problems/two-sum/description/) · [Saved source](problems/0001-two-sum/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Aug 26, 2026 10:30](https://leetcode.com/problems/two-sum/submissions/2120374026/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return two different zero-based indices whose values sum to target; exactly one pair exists and either output order is allowed.

**Verified constraints:** 2-10,000 integers; values and target from -10^9 to 10^9.

**Intuition, algorithm and correctness:** Hash lookup stores only earlier indices. For each value, look for its complement before inserting it, so the same index cannot be reused. A valid pair is found when its later endpoint is visited.

```python
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}

        for i in range(len(nums)):
            if (target - nums[i] in map):
                return [map[target - nums[i]], i]
            else:
                map[nums[i]] = i
        return [-1, -1]
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [4,9,6], target=10; begin with empty map |
| 2 | 4 needs 6; store 4:0. 9 needs 1; store 9:1 |
| 3 | 6 finds 4:0; return [0,2] |

**Complexity:** O(n) expected time; O(n) auxiliary space.

**Edge cases and caveats:** Duplicate values can form a pair at different indices; negatives and zero work. The fallback is unreachable for valid inputs.

---

<a id="p2"></a>

## 2. 2. Add Two Numbers (Medium)

[LeetCode description](https://leetcode.com/problems/add-two-numbers/description/) · [Saved source](problems/0002-add-two-numbers/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Aug 26, 2026 23:34](https://leetcode.com/problems/add-two-numbers/submissions/2121148794/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Add nonnegative integers stored as reverse-order decimal linked lists and return a newly allocated reverse-order result.

**Verified constraints:** Each list has 1-100 nodes, digits 0-9; no leading zero except the number zero.

**Intuition, algorithm and correctness:** Traverse both lists together, emitting sum modulo 10 and carrying sum divided by 10. Then drain the remaining list with the same carry. Append a final carry node only if needed. Every emitted digit is the correct next decimal position.

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        start = ListNode(-1)
        head = start
        carry = 0
        while l1 and l2:
            sum = l1.val + l2.val + carry
            currentVal = sum%10
            carry = sum//10
            head.next = ListNode(currentVal)
            head = head.next
            l1 = l1.next
            l2 = l2.next
        l1 = l1 if l1 else l2

        while l1:
            sum = l1.val + carry
            currentVal = sum%10
            carry = sum//10
            head.next = ListNode(currentVal)
            head = head.next
            l1 = l1.next
        head.next = ListNode(carry) if carry else None
        return start.next
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [8,7] plus [5], representing 78+5 |
| 2 | 8+5=13; emit 3 and carry 1 |
| 3 | Remaining 7+1=8; emit 8; result [3,8] |

**Complexity:** O(m+n) time; O(1) auxiliary space excluding O(max(m,n)) new result nodes.

**Edge cases and caveats:** Unequal lengths, zero, and a carry that extends the result; input nodes are not reused.

---

<a id="p9"></a>

## 3. 9. Palindrome Number (Easy)

[LeetCode description](https://leetcode.com/problems/palindrome-number/description/) · [Saved source](problems/0009-palindrome-number/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Decide whether a signed decimal integer reads identically forwards and backwards without converting it to text.

**Verified constraints:** Signed 32-bit input.

**Intuition, algorithm and correctness:** Reject negatives and nonzero trailing-zero inputs. Reverse only the low half until it reaches the remaining high half. Equal halves match even lengths; removing the middle digit from the reversed half handles odd lengths.

```python
class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x != 0 and x % 10 == 0):
            return False
        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10
        return x == reversed_half or x == reversed_half // 10
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | x=7337; reversed_half=0 |
| 2 | Move 7 then 3: x=73, reversed_half=73 |
| 3 | Equal halves: return True |

**Complexity:** O(log(x+1)) time for nonnegative x; O(1) space.

**Edge cases and caveats:** Zero is a palindrome; negatives and nonzero multiples of ten are not; middle digit is ignored.

---

<a id="p14"></a>

## 4. 14. Longest Common Prefix (Easy)

[LeetCode description](https://leetcode.com/problems/longest-common-prefix/description/) · [Saved source](problems/0014-longest-common-prefix/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Dec 29, 2021 13:38](https://leetcode.com/problems/longest-common-prefix/submissions/609042990/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return the longest initial string shared by every input string.

**Verified constraints:** 1-200 strings, each length 0-200; lowercase when nonempty.

**Intuition, algorithm and correctness:** Use the first string as the candidate prefix. At each position check every other string for length and equality; stop at the first mismatch. No longer common prefix can pass that position.

```python
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        output = []
        for i in range(0, len(strs[0])):
            for j in range(1, len(strs)):
                if(len(strs[j]) <= i or strs[j][i] != strs[0][i]):
                    return ''.join(output)
            output.append(strs[0][i])
        return ''.join(output)
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | ['stone','stop','story']; output=[] |
| 2 | Positions 0,1,2 agree; append s,t,o |
| 3 | Position 3 differs; return 'sto' |

**Complexity:** O(k*L) time for k strings and first-string length L; O(L) auxiliary/output space.

**Edge cases and caveats:** Empty member, single string, and mismatch at the first character. The array itself is nonempty by contract.

---

<a id="p22"></a>

## 5. 22. Generate Parentheses (Medium)

[LeetCode description](https://leetcode.com/problems/generate-parentheses/description/) · [Saved source](problems/0022-generate-parentheses/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Mar 12, 2022 00:47](https://leetcode.com/problems/generate-parentheses/submissions/658021454/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Generate every well-formed string containing n opening and n closing parentheses.

**Verified constraints:** 1 <= n <= 8.

**Intuition, algorithm and correctness:** DFS backtracking tracks opening and closing counts. Add '(' while opening<n and ')' only while closing<opening. Every prefix stays valid; reaching both counts n yields one answer. The active Solution class uses counts placed, not the remaining-count alternative also preserved.

```python
class Solution1:
    def __init__(self):
        self.arr = []
    def backtrackPar(self, ans, open, close):
        if(open == close == 0):
            self.arr.append(ans) 
            return
        if(open == close):
            self.backtrackPar(ans + "(", open -1, close)
        if(open < close):
            self.backtrackPar(ans + ")", open, close -1)
            if(open != 0):
                self.backtrackPar(ans + "(", open -1, close)
        
        
    def generateParenthesis(self, n: int) -> List[str]:
        self.backtrackPar("", n,n)
        return self.arr
    
class Solution:
    def __init__(self):
        self.arr = []
    def backtrackPar(self, ans, open, close, n):
        if(open == close == n):
            self.arr.append(ans) 
            return
        if(open < n):
            self.backtrackPar(ans + "(", open +1, close, n)
        if(open > close):
            self.backtrackPar(ans + ")", open, close +1, n)
            # if(open != n):
            #     self.backtrackPar(ans + "(", open +1, close, n)
        
        
    def generateParenthesis(self, n: int) -> List[str]:
        self.backtrackPar("", 0,0, n)
        return self.arr
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | n=2; begin (open,close)=(0,0) |
| 2 | Choose '(' then '('; two forced closes yield '(())' |
| 3 | Backtrack to '('; close then open/close yields '()()'; two answers |

**Complexity:** O(n*C_n) time and result space for Catalan count C_n; O(n) recursion depth excluding results.

**Edge cases and caveats:** Use a fresh instance for each judge call: self.arr is not reset on repeated calls. Both historical classes/comments are preserved.

---

<a id="p42"></a>

## 6. 42. Trapping Rain Water (Hard)

[LeetCode description](https://leetcode.com/problems/trapping-rain-water/description/) · [Saved source](problems/0042-trapping-rain-water/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Aug 13, 2021 00:41](https://leetcode.com/problems/trapping-rain-water/submissions/537521862/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Compute total water held between nonnegative unit-width bars after rain.

**Verified constraints:** 1-20,000 bars; heights 0-100,000.

**Intuition, algorithm and correctness:** Build prefix maxima and suffix maxima, align the reversed suffix array, then add min(left[i],right[i])-height[i] at every bar. The lower boundary is the highest possible waterline without spilling.

```python
class Solution:
    def trap(self, height: List[int]) -> int:
        left = [height[0]]
        right = [height[-1]]
        for i in height[1:]:
            max_l = max(left[-1], i)
            left.append(max_l)
        for i in reversed(height[:-1]):
            max_r = max(right[-1], i)
            right.append(max_r)
        right.reverse()
        water = 0
        for i in range(len(height)):
            water += min(left[i], right[i]) - height[i]
        return water
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | height=[4,0,1,4] |
| 2 | Prefix and suffix maxima are [4,4,4,4] |
| 3 | Depths [0,4,3,0] sum to 7 |

**Complexity:** O(n) time; O(n) auxiliary space.

**Edge cases and caveats:** One bar, flat bars, monotone bars, and zero valleys. Optional two-pointer approach reduces space, but is not the archived implementation.

---

<a id="p56"></a>

## 7. 56. Merge Intervals (Medium)

[LeetCode description](https://leetcode.com/problems/merge-intervals/description/) · [Saved source](problems/0056-merge-intervals/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Aug 28, 2026 19:42](https://leetcode.com/problems/merge-intervals/submissions/2122944936/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Merge overlapping closed intervals into a disjoint covering; touching endpoints count as overlap.

**Verified constraints:** 1-10,000 intervals; 0 <= start <= end <= 10,000.

**Intuition, algorithm and correctness:** Sort intervals, seed output with the first, and extend its last end whenever the next start is within that end. Otherwise append a new interval. Sorted starts make only the last output interval eligible for merging.

```python
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals)

        ans = [intervals[0]]

        for i in range(1, len(intervals)):
            if intervals[i][0] <= ans[-1][1]:
                ans[-1][1] = max(ans[-1][1], intervals[i][1])
            else:
                ans.append(intervals[i])
        return ans
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [[2,5],[4,8],[10,12]] |
| 2 | [4,8] starts before 5; extend [2,5] to [2,8] |
| 3 | 10 starts after 8; append [10,12] |

**Complexity:** O(n log n) time; O(n) auxiliary space for sorted references/output.

**Edge cases and caveats:** Nested intervals, identical intervals and touching endpoints. Output aliases input interval lists and can mutate their end values.

---

<a id="p121"></a>

## 8. 121. Best Time to Buy and Sell Stock (Easy)

[LeetCode description](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/description/) · [Saved source](problems/0121-best-time-to-buy-and-sell-stock/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Nov 29, 2026 09:23](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/submissions/2205548348/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Find the largest profit from one purchase followed by a later sale, or zero if no profitable trade exists.

**Verified constraints:** 1-100,000 prices; each 0-10,000.

**Intuition, algorithm and correctness:** Track the smallest price seen and the best sale profit. The minimum earlier purchase price is optimal for any sale day, so one scan covers all candidate sales.

```python
# traverse the prices list and keep track of maxprofit and minPrice.
# minPrice will be the one where we buy stock and if the current num is not minPrice, we try to sell
# stock, if this is greater than maxProfit, we update maxProfit.
# T: O(n), S: O(n)

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minPrice = 10**5
        maxProfit = 0

        for price in prices:
            if price < minPrice:
                minPrice = price
            elif price - minPrice > maxProfit:
                maxProfit = price - minPrice
        return maxProfit
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [8,3,6,2,7]; minimum starts at 100000 |
| 2 | 3 lowers minimum; 6 gives profit 3; 2 lowers minimum |
| 3 | 7 gives profit 5; return 5 |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** Decreasing/equal prices and one day. The source comment says O(n) space, but the actual saved implementation uses O(1).

---

<a id="p560"></a>

## 9. 560. Subarray Sum Equals K (Medium)

[LeetCode description](https://leetcode.com/problems/subarray-sum-equals-k/description/) · [Saved source](problems/0560-subarray-sum-equals-k/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Jan 11, 2022 00:41](https://leetcode.com/problems/subarray-sum-equals-k/submissions/617122396/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Count nonempty contiguous subarrays whose sum equals k; negative numbers are allowed.

**Verified constraints:** 1-20,000 numbers in [-1000,1000]; k in [-10^7,10^7].

**Intuition, algorithm and correctness:** Prefix-sum frequencies start with {0:1}. At each new sum, add the count of earlier sums equal to sum-k, then increment this sum's frequency. Each matching earlier prefix defines a different subarray.

```python
# https://leetcode.com/problems/subarray-sum-equals-k/
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        data = {0:1} # key stores sum, value stores number of times this sum occured
        counter = 0
        sum = 0
        for i in nums:
            sum += i
            if data.get(sum - k):
                counter += data[sum-k]
            if not data.get(sum):
                data[sum] = 1
            else:
                data[sum] += 1
        return counter
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[2,-1,2], k=3; data={0:1} |
| 2 | Prefix 2 and 1 have no matching earlier prefix |
| 3 | Final prefix 3 matches 0 once; return 1 |

**Complexity:** O(n) expected time; O(n) space.

**Edge cases and caveats:** Repeated prefixes, zeros, negative k and overlapping subarrays. Counting happens before storing the current prefix.

---

<a id="p7"></a>

## 10. 7. Reverse Integer (Medium)

[LeetCode description](https://leetcode.com/problems/reverse-integer/description/) · [Saved source](problems/0007-reverse-integer/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Feb 25, 2022 20:30](https://leetcode.com/problems/reverse-integer/submissions/648706020/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Reverse decimal digits of a signed integer; return zero when the reversed result is outside signed 32-bit range.

**Verified constraints:** Input in [-2^31,2^31-1]; problem asks to avoid a wider integer storage type.

**Intuition, algorithm and correctness:** The archived Python code uses math.fmod for a sign-preserving remainder and int(x/10) for truncation toward zero. Before appending a digit it checks bound thresholds. Explain these operations rather than using Python's negative // and % as if they truncated.

```python
class Solution:
    def reverse(self, x: int) -> int:
        sum = 0
        while(x):
            q = int(math.fmod(x, 10)) # quotient -1 %10 = 9
            x = int(x/10) # divide by 10, -1 // 10 = -1
            maximum = 2**31 -1
            minimum = -2**31
            if(sum > maximum//10 or (sum == maximum//10 and  q > maximum%10)):
                return 0
            if(sum < minimum//10 or (sum == minimum//10 and q < minimum%10)):
                return 0
            sum = sum*10 + q
        return sum
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | x=-230; accumulator=0 |
| 2 | Remainders 0,-3,-2; x truncates to -23,-2,0 |
| 3 | Accumulator becomes 0,-3,-32; return -32 |

**Complexity:** O(number of digits) time; O(1) space.

**Edge cases and caveats:** Trailing zeros, both signs, zero and overflow. Python has arbitrary-precision integers; this faithfully archived code is not a fixed-width-language implementation of the storage restriction.

---

<a id="p146"></a>

## 11. 146. LRU Cache (Medium)

[LeetCode description](https://leetcode.com/problems/lru-cache/description/) · [Saved source](problems/0146-lru-cache/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Aug 28, 2026 17:02](https://leetcode.com/problems/lru-cache/submissions/2122828214/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Implement LRUCache(capacity), get(key) returning value or -1, and put(key,value) with least-recently-used eviction and average O(1) operations.

**Verified constraints:** Capacity 1-3000; keys 0-10,000; values 0-100,000; at most 200,000 operations.

**Intuition, algorithm and correctness:** A dictionary maps keys to doubly linked nodes. Head/tail sentinels delimit recency order. Gets and puts detach and move a node to the front; a full cache removes tail.prev. Dictionary and list always describe the same resident keys.

```python
class DoublyLinkedList:

    def __init__(self, key, val, prev=None, next=None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.head = DoublyLinkedList(-1, -1)
        self.tail = DoublyLinkedList(-1, -1)
        self.capacity = capacity
        self.data = {}
        self.head.next = self.tail
        self.tail.prev = self.head

    def moveFront(self, node):
        #detatch
        prevNode = node.prev
        nextNode = node.next
        if prevNode:
            prevNode.next = nextNode
        if nextNode:
            nextNode.prev = prevNode

        nextNode = self.head.next
        nextNode.prev = node
        node.next = nextNode
        self.head.next = node
        node.prev = self.head
    
    def deleteLast(self):
        temp = self.tail.prev
        if not temp or temp == self.head:
            return
        temp.prev.next = self.tail
        self.tail.prev = temp.prev
        self.data.pop(temp.key)
        del temp

    def get(self, key: int) -> int:
        data = self.data
        if not data.get(key, None):
            return -1
        node = data[key]
        self.moveFront(node)
        return node.val
        
    def put(self, key: int, value: int) -> None:
        data = self.data
        if data.get(key):
            node = data[key]
            node.val = value
        else:
            if len(data) >= self.capacity:
                self.deleteLast()
            node = DoublyLinkedList(key, value)
            data[key] = node
        self.moveFront(node)        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | Capacity 2; put(4,40), put(7,70): order 7,4 |
| 2 | get(4)=40 moves 4 to front; order 4,7 |
| 3 | put(9,90) evicts 7; get(7)=-1 |

**Complexity:** O(1) expected time per get/put; O(capacity) space.

**Edge cases and caveats:** Existing-key updates, stored zero, capacity one and repeated misses. Validator checks prev/next symmetry and exact dictionary-node identity.

---

<a id="p20"></a>

## 12. 20. Valid Parentheses (Easy)

[LeetCode description](https://leetcode.com/problems/valid-parentheses/description/) · [Saved source](problems/0020-valid-parentheses/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Aug 28, 2026 21:31](https://leetcode.com/problems/valid-parentheses/submissions/2123043311/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Decide whether the bracket string is correctly nested with matching (), [] and {}.

**Verified constraints:** 1-10,000 bracket characters.

**Intuition, algorithm and correctness:** Use a stack of unresolved characters. A closing bracket pops only when its expected opener is on top; every other character is pushed. An invalid close cannot be removed by a future matching opener, so an empty final stack is equivalent to validity.

```python
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        mapping = {"}": "{", ")": "(", "]": "["}
        for c in s:
            if c in mapping and stack and stack[-1] == mapping.get(c):
                stack.pop()
            else:
                stack.append(c)
        return len(stack) == 0
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | s='{[()]}' |
| 2 | Push {,[,(; ) pops (, ] pops [ |
| 3 | } pops {; stack empty, return True |

**Complexity:** O(n) time; O(n) space.

**Edge cases and caveats:** Crossed brackets, an initial close, a lone opener, and a valid nested sequence.

---

<a id="p21"></a>

## 13. 21. Merge Two Sorted Lists (Easy)

[LeetCode description](https://leetcode.com/problems/merge-two-sorted-lists/description/) · [Saved source](problems/0021-merge-two-sorted-lists/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Dec 03, 2025 21:50](https://leetcode.com/problems/merge-two-sorted-lists/submissions/1846062273/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Merge two sorted linked lists by splicing their existing nodes into a sorted result.

**Verified constraints:** 0-50 nodes per list; values -100 to 100; nondecreasing input.

**Intuition, algorithm and correctness:** A dummy head keeps the output anchor. Repeatedly attach the smaller current node and advance that input and the output tail. Attach the remaining suffix. Choosing the smaller head preserves sorted order and retains all original nodes.

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        start = ListNode()
        p1 = list1
        p2 = list2

        temp = start
        while p1 and p2:
            if p1.val < p2.val:
                start.next = p1
                p1 = p1.next
            else:
                start.next = p2
                p2 = p2.next
            start = start.next
        start.next = p1 if p1 else p2
        return temp.next
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | A=[1,5], B=[2,4] |
| 2 | Attach original nodes 1(A),2(B),4(B) |
| 3 | B is exhausted; attach remaining 5(A); values [1,2,4,5] |

**Complexity:** O(m+n) time; O(1) auxiliary space.

**Edge cases and caveats:** Both empty, one empty and equal values. Validator checks node identities and absence of cycles, not just values.

---

<a id="p380"></a>

## 14. 380. Insert Delete GetRandom O(1) (Medium)

[LeetCode description](https://leetcode.com/problems/insert-delete-getrandom-o1/description/) · [Saved source](problems/0380-insert-delete-getrandom-o1/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Jul 28, 2024 14:38](https://leetcode.com/problems/insert-delete-getrandom-o1/submissions/1336055709/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Implement a set supporting insert/remove with boolean success and getRandom uniformly among current elements in average O(1).

**Verified constraints:** Signed 32-bit values; up to 200,000 operations; getRandom is called only when nonempty.

**Intuition, algorithm and correctness:** Store values in an array and map each to its index. Remove by moving the last value into the deleted slot, updating its index, then dropping the final slot. random.choice samples equal-probability array positions.

```python
class RandomizedSet:

    def __init__(self):
        self.arr = []
        self.d = {}
        
    def insert(self, val: int) -> bool:
        if val in self.d:
            return False
        self.d[val] = len(self.arr)
        self.arr.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.d:
            return False
        idx = self.d[val]
        self.arr[idx] = self.arr[-1]
        self.d[self.arr[-1]] = idx
        del self.d[val]
        del self.arr[-1]
        return True

    def getRandom(self) -> int:
        return random.choice(self.arr)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | insert(4), insert(9), insert(6): arr=[4,9,6] |
| 2 | remove(9) swaps 6 into index 1; arr=[4,6] |
| 3 | insert(4)=False; random result must be 4 or 6 |

**Complexity:** O(1) expected insert/remove/getRandom; O(n) space.

**Edge cases and caveats:** Removing the last value, duplicate insert, absent delete and reinsertion. Uniformity follows from random.choice, not from claiming a statistical proof from finite samples.

---

<a id="p33"></a>

## 15. 33. Search in Rotated Sorted Array (Medium)

[LeetCode description](https://leetcode.com/problems/search-in-rotated-sorted-array/description/) · [Saved source](problems/0033-search-in-rotated-sorted-array/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Jan 11, 2025 17:53](https://leetcode.com/problems/search-in-rotated-sorted-array/submissions/1505036715/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Find target's index in an ascending distinct-value array that may have been rotated; return -1 if absent.

**Verified constraints:** 1-5000 elements; values and target in [-10,000,10,000].

**Intuition, algorithm and correctness:** Binary search identifies which half is sorted. Use the target's membership in that half's endpoint range to discard one half. Distinct values guarantee at least one half is unambiguous.

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        start = 0
        end = len(nums) - 1

        while start <= end:
            mid = end + (start - end)//2
            if nums[mid] == target:
                return mid
            if nums[start] <= nums[mid]:
                if target < nums[start] or target > nums[mid]:
                    start = mid + 1
                else:
                    end = mid - 1
            else:
                if target > nums[end] or target < nums[mid]:
                    end = mid - 1
                else:
                    start = mid + 1
        return -1
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[8,10,1,3,5], target=3 |
| 2 | mid=2 has 1; right half sorted and contains 3; start=3 |
| 3 | mid=3 has 3; return index 3 |

**Complexity:** O(log n) time; O(1) space.

**Edge cases and caveats:** Unrotated input, one element, absent target and rotation at an endpoint; duplicates are outside scope.

---

<a id="p11"></a>

## 16. 11. Container With Most Water (Medium)

[LeetCode description](https://leetcode.com/problems/container-with-most-water/description/) · [Saved source](problems/0011-container-with-most-water/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Sep 11, 2026 15:08](https://leetcode.com/problems/container-with-most-water/submissions/2138407064/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Choose two bars whose height-limited container has the largest area; bars cannot be tilted.

**Verified constraints:** 2-100,000 heights in [0,10,000].

**Intuition, algorithm and correctness:** Start at both endpoints and compute width times the smaller height. Move the shorter boundary because any narrower pair retaining it cannot improve its area. Preserve the maximum across visited pairs.

```python
class Solution:
    def maxArea(self, height: List[int]) -> int:
        maxWater = 0
        start, end = 0, len(height) - 1

        while start <= end:
            water = (end - start)*min(height[start], height[end])
            maxWater = max(water, maxWater)
            if height[start] < height[end]:
                start += 1
            else:
                end -= 1
        return maxWater
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | height=[2,7,3,8] |
| 2 | Endpoints give 3*2=6; move left to 7 |
| 3 | Pair (1,3) gives 2*7=14; later widths cannot beat it |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** Two bars, zeros, equal heights and tallest bars near one another. The source's start<=end final zero-width check is harmless.

---

<a id="p399"></a>

## 17. 399. Evaluate Division (Medium)

[LeetCode description](https://leetcode.com/problems/evaluate-division/description/) · [Saved source](problems/0399-evaluate-division/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Answer ratio queries implied by positive equations; unknown or disconnected variables yield -1.0, including unknown self-queries.

**Verified constraints:** 1-20 consistent equations and 1-20 queries; values in (0,20]; variable names length 1-5.

**Intuition, algorithm and correctness:** Build weighted reciprocal edges, then BFS per query with the ratio from the source. Multiplying edge weights composes equations; consistency means any discovered route gives the same ratio. Check known variables before handling source==target.

```python
from collections import defaultdict, deque

class Solution:
    def calcEquation(self, equations, values, queries):
        graph = defaultdict(list)
        for (a, b), value in zip(equations, values):
            graph[a].append((b, value))
            graph[b].append((a, 1.0 / value))
        answers = []
        for source, target in queries:
            if source not in graph or target not in graph:
                answers.append(-1.0)
                continue
            queue = deque([(source, 1.0)])
            visited = {source}
            answer = -1.0
            while queue:
                node, ratio = queue.popleft()
                if node == target:
                    answer = ratio
                    break
                for neighbor, weight in graph[node]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, ratio * weight))
            answers.append(answer)
        return answers
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | a/b=4, b/c=0.5; query a/c |
| 2 | BFS a at ratio 1, then b at 4 |
| 3 | Reach c at 2; unknown z/z instead returns -1.0 |

**Complexity:** O(E+Q*(V+E)) time; O(V+E) graph plus O(V) search space.

**Edge cases and caveats:** Known self-query returns 1; unknown self-query, disconnected components, reciprocal queries and cycles.

---

<a id="p88"></a>

## 18. 88. Merge Sorted Array (Easy)

[LeetCode description](https://leetcode.com/problems/merge-sorted-array/description/) · [Saved source](problems/0088-merge-sorted-array/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Jul 09, 2024 18:46](https://leetcode.com/problems/merge-sorted-array/submissions/1315189048/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Merge nums2 into nums1 in place; only nums1's first m entries initially count, followed by n reserved slots.

**Verified constraints:** m,n in [0,200], 1 <= m+n <= 200; both valid prefixes sorted.

**Intuition, algorithm and correctness:** Use three pointers from the ends. Write the larger remaining value into the last free output position, so no unread nums1 value is overwritten. Copy remaining nums2 when nums1 is exhausted; untouched nums1 entries are already correctly placed.

```python
class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i = m-1
        j = n-1
        k = m+n-1
        while(k >= 0 and i >= 0 and j >= 0):
            if nums1[i] <= nums2[j]:
                nums1[k] = nums2[j]
                j = j-1
            elif nums2[j] < nums1[i]:
                nums1[k] = nums1[i]
                i = i-1
            k = k-1
            print(nums1)
        
        if(i == -1):
            while(k >=0 and j >= 0):
                nums1[k] = nums2[j]
                k = k-1
                j = j-1
        print(nums1)
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums1=[2,6,0,0], m=2; nums2=[1,7] |
| 2 | Write 7 then 6 into slots 3 and 2 |
| 3 | Write 2 then remaining 1; nums1=[1,2,6,7] |

**Complexity:** O(m+n) time; O(1) space.

**Edge cases and caveats:** m=0, n=0 and equal values. Archived debug prints remain present; validator captures them without changing the source.

---

<a id="p496"></a>

## 19. 496. Next Greater Element I (Easy)

[LeetCode description](https://leetcode.com/problems/next-greater-element-i/description/) · [Saved source](problems/0496-next-greater-element-i/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** For each unique value in nums1, return the first strictly larger value to its right in nums2, or -1.

**Verified constraints:** 1 <= len(nums1) <= len(nums2) <= 1000; unique values 0-10,000; nums1 is a subset.

**Intuition, algorithm and correctness:** Maintain a decreasing stack of values awaiting a larger successor. A new value resolves every smaller stack top; it is their first greater because none of the intervening values resolved them. Map answers back in nums1 order.

```python
class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        greater = {}
        for value in nums2:
            while stack and stack[-1] < value:
                greater[stack.pop()] = value
            stack.append(value)
        return [greater.get(value, -1) for value in nums1]
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums2=[4,2,6,5], nums1=[2,5,4] |
| 2 | 6 resolves stack entries 2 and 4 to 6 |
| 3 | 5 has no later greater; output [6,-1,6] |

**Complexity:** O(n+m) time; O(n) space.

**Edge cases and caveats:** Last element, descending input and answers ordered by nums1 rather than nums2.

---

<a id="p128"></a>

## 20. 128. Longest Consecutive Sequence (Medium)

[LeetCode description](https://leetcode.com/problems/longest-consecutive-sequence/description/) · [Saved source](problems/0128-longest-consecutive-sequence/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Aug 19, 2026 00:32](https://leetcode.com/problems/longest-consecutive-sequence/submissions/2111913419/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return the length of the longest consecutive integer run, ignoring input order and duplicates, in linear expected time.

**Verified constraints:** 0-100,000 values in [-10^9,10^9].

**Intuition, algorithm and correctness:** Deduplicate into a set. Extend a run only when value-1 is absent, ensuring exactly one start per run. Each distinct value participates in only one successful extension.

```python
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)

        longest = 0
        for num in nums:
            if (num - 1) in nums:
                continue
            start = num
            size = 0
            while start in nums:
                size += 1
                start += 1
            longest = max(longest, size)
        return longest
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [9,3,5,4,3] becomes {3,4,5,9} |
| 2 | Start 3 extends through 4 and 5, length 3 |
| 3 | Skip 4 and 5 as starts; 9 has length 1; return 3 |

**Complexity:** O(n) expected time; O(n) space.

**Edge cases and caveats:** Empty array, duplicates, negatives and multiple tied runs.

---

<a id="p136"></a>

## 21. 136. Single Number (Easy)

[LeetCode description](https://leetcode.com/problems/single-number/description/) · [Saved source](problems/0136-single-number/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Aug 22, 2026 14:32](https://leetcode.com/problems/single-number/submissions/2115934943/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Find the one value appearing once when every other value appears exactly twice.

**Verified constraints:** 1-30,000 values in [-30,000,30,000].

**Intuition, algorithm and correctness:** XOR all values. Duplicate pairs cancel because x XOR x=0; order is irrelevant, leaving exactly the singleton. The archived implementation seeds from the first element.

```python
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        start = nums[0]
        for i in range(1, len(nums)):
            output = start^nums[i]
            start = output
        return start
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [6,-2,6]; seed=6 |
| 2 | XOR -2, then XOR 6 |
| 3 | Both 6 values cancel; return -2 |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** A one-element array, negative singleton and zero; empty input is outside contract.

---

<a id="p875"></a>

## 22. 875. Koko Eating Bananas (Medium)

[LeetCode description](https://leetcode.com/problems/koko-eating-bananas/description/) · [Saved source](problems/0875-koko-eating-bananas/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Nov 29, 2026 10:20](https://leetcode.com/problems/koko-eating-bananas/submissions/2205576548/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Find the smallest integer eating speed that finishes all banana piles within h hours; only one pile can be worked on per hour.

**Verified constraints:** 1-10,000 piles; each 1-10^9; len(piles) <= h <= 10^9.

**Intuition, algorithm and correctness:** Binary search speeds 1..max(piles). At a midpoint, sum ceil(pile/speed). Feasibility is monotone: faster speeds cannot need more hours. Keep the feasible half boundary until low==high.

```python
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        start, end = 1, max(piles)

        while start < end:
            mid = (start + end)//2

            hours = 0
            for pile in piles:
                hours += math.ceil(pile/mid)
            
            if hours <= h:
                end = mid
            else:
                start = mid + 1
        
        return start
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | piles=[4,9], h=5; bounds 1..9 |
| 2 | Speed 5 needs 1+2=3 hours; shrink high; speed 3 needs 2+3=5 |
| 3 | Speed 2 needs 2+5=7; minimum feasible speed is 3 |

**Complexity:** O(n log M) time for maximum pile M; O(1) space.

**Edge cases and caveats:** h equals number of piles, one pile and large values. Floating division in the accepted code is sufficient for these bounds; integer ceiling is an optional portability improvement.

---

<a id="p169"></a>

## 23. 169. Majority Element (Easy)

[LeetCode description](https://leetcode.com/problems/majority-element/description/) · [Saved source](problems/0169-majority-element/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Jul 16, 2024 19:29](https://leetcode.com/problems/majority-element/submissions/1322989152/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return the value occurring more than half the time; a majority is guaranteed.

**Verified constraints:** 1-50,000 values in [-10^9,10^9].

**Intuition, algorithm and correctness:** Boyer-Moore cancellation tracks a candidate and balance. Different values cancel one candidate occurrence; if balance reaches zero, choose the next value. The guaranteed majority survives every such cancellation.

```python
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        candidate = None

        for num in nums:
            if count == 0:
                candidate = num
            if candidate == num:
                count += 1
            else:
                count -= 1
        
        return candidate
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [5,2,5,5,3] |
| 2 | 5 gets balance 1, 2 cancels it; next 5 becomes candidate |
| 3 | Balance rises on another 5 then falls on 3; return 5 |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** One value, negatives and a majority near the end. Without the majority guarantee an additional verification pass would be required.

---

<a id="p611"></a>

## 24. 611. Valid Triangle Number (Medium)

[LeetCode description](https://leetcode.com/problems/valid-triangle-number/description/) · [Saved source](problems/0611-valid-triangle-number/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Count index triples whose lengths form a nondegenerate triangle; repeated lengths at different indices are distinct choices.

**Verified constraints:** 1-1000 values in [0,1000].

**Intuition, algorithm and correctness:** Sort lengths and fix the largest side. If left+right exceeds it, all sides between left and right also work with right, so count right-left and decrease right. Otherwise increase left. Sorted order makes the other two triangle inequalities automatic.

```python
class Solution:
    def triangleNumber(self, nums: list[int]) -> int:
        sides = sorted(nums)
        count = 0
        for largest in range(2, len(sides)):
            left, right = 0, largest - 1
            while left < right:
                if sides[left] + sides[right] > sides[largest]:
                    count += right - left
                    right -= 1
                else:
                    left += 1
        return count
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [2,3,4,4]; fix last 4 |
| 2 | 2+4>4 contributes 2 pairs; 2+3>4 contributes 1 |
| 3 | Fix earlier 4 adds one more; total 4 triangles |

**Complexity:** O(n^2) time; O(n) sorting-copy space.

**Edge cases and caveats:** Zeros, duplicate side lengths, fewer than three sides and equality a+b=c, which is invalid.

---

<a id="p977"></a>

## 25. 977. Squares of a Sorted Array (Easy)

[LeetCode description](https://leetcode.com/problems/squares-of-a-sorted-array/description/) · [Saved source](problems/0977-squares-of-a-sorted-array/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Aug 14, 2026 23:32](https://leetcode.com/problems/squares-of-a-sorted-array/submissions/2106922337/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return squared values in sorted order from a nondecreasing integer array.

**Verified constraints:** 1-10,000 elements; values -10,000 to 10,000.

**Intuition, algorithm and correctness:** The greatest remaining absolute value is at an endpoint. Append its square and move that endpoint; this constructs descending squares. Reverse once to obtain ascending order.

```python
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        start, end = 0, len(nums) - 1
        output = []

        while start <= end:
            if abs(nums[start]) >= abs(nums[end]):
                output.append(nums[start]**2)
                start += 1
            else:
                output.append(nums[end]**2)
                end -= 1
        output.reverse()
        return output
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [-5,-1,3] |
| 2 | Choose -5 then 3 then -1; descending squares [25,9,1] |
| 3 | Reverse to [1,9,25] |

**Complexity:** O(n) time; O(n) output space and O(1) auxiliary space excluding output.

**Edge cases and caveats:** All negative, all positive, zero and equal endpoint magnitudes.

---

<a id="p198"></a>

## 26. 198. House Robber (Medium)

[LeetCode description](https://leetcode.com/problems/house-robber/description/) · [Saved source](problems/0198-house-robber/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Dec 13, 2024 21:50](https://leetcode.com/problems/house-robber/submissions/1477963619/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Choose nonadjacent house values maximizing the sum.

**Verified constraints:** 1-100 house values in [0,400].

**Intuition, algorithm and correctness:** Top-down memoized DP: dp[start] is the best suffix profit. Compare taking this house plus solve(start+2) with skipping to start+1. The saved code also compares solve(start+2) inside the skip case; redundant but harmless for nonnegative values.

```python
class Solution:
    def robHelper(self, nums, dp, start):
        if (start >= len(nums)):
            return 0
        if dp[start] != -1:
            return dp[start]

        max1 = nums[start] + self.robHelper(nums, dp, start + 2)
        # ex: [4, 1, 1, 4]
        max2 = max(self.robHelper(nums, dp, start + 1), self.robHelper(nums, dp, start + 2))
        dp[start] = max(max1, max2)
        return dp[start]


    def rob(self, nums: List[int]) -> int:
        dp = [-1]*len(nums)  # (-1 to indicate dp is not filled )
        return self.robHelper(nums, dp, 0)
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [3,8,4,6]; evaluate from suffix |
| 2 | dp[3]=6, dp[2]=6, dp[1]=max(8+6,6)=14 |
| 3 | dp[0]=max(3+6,14)=14 |

**Complexity:** O(n) time; O(n) memo and recursion space.

**Edge cases and caveats:** One/two houses, zeros and a best solution that skips the first. Bottom-up constant-space DP is optional, not the saved source.

---

<a id="p1929"></a>

## 27. 1929. Concatenation of Array (Easy)

[LeetCode description](https://leetcode.com/problems/concatenation-of-array/description/) · [Saved source](problems/1929-concatenation-of-array/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Sep 11, 2026 14:34](https://leetcode.com/problems/concatenation-of-array/submissions/2138377396/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return two consecutive copies of the input array.

**Verified constraints:** 1-1000 positive values, each <=1000.

**Intuition, algorithm and correctness:** Allocate 2*n entries. For each index place its value at i and i+n. These two disjoint ranges cover every required output position exactly once.

```python
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0]*2*n

        for i in range(n):
            ans[i] = nums[i]
            ans[i+n] = nums[i]

        return ans
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [4,7] allocates four slots |
| 2 | i=0 writes slots 0 and 2 with 4 |
| 3 | i=1 writes slots 1 and 3 with 7; [4,7,4,7] |

**Complexity:** O(n) time; O(n) output space, O(1) extra beyond output.

**Edge cases and caveats:** One element and repeated values. The original allocation expression [0]*2*n is preserved.

---

<a id="p48"></a>

## 28. 48. Rotate Image (Medium)

[LeetCode description](https://leetcode.com/problems/rotate-image/description/) · [Saved source](problems/0048-rotate-image/solution.java) · [Inventory](#inventory)

**User Accepted Java**, [Oct 04, 2021 18:55](https://leetcode.com/problems/rotate-image/submissions/565627373/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Rotate a square matrix 90 degrees clockwise in place.

**Verified constraints:** Side length 1-20; values -1000 to 1000.

**Intuition, algorithm and correctness:** The accepted Java code transposes above the diagonal, then reverses each row. Coordinate (r,c) first becomes (c,r), then (c,n-1-r), exactly the clockwise mapping.

```java
class Solution {
    public void rotate(int[][] matrix) {
        for(int i = 0; i< matrix.length; i++){
            for(int j = i+1; j< matrix.length; j++){
                int temp = matrix[i][j];
                matrix[i][j] = matrix[j][i];
                matrix[j][i] = temp;
            }
        }
        
        for(int i = 0; i < matrix.length; i++){
            for(int j = 0; j < matrix.length/2; j++){
                int temp = matrix[i][j];
                matrix[i][j] = matrix[i][matrix.length-j-1];
                matrix[i][matrix.length-j-1] = temp;
            }
        }
    }
}
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [[2,5],[7,9]] |
| 2 | Transpose to [[2,7],[5,9]] |
| 3 | Reverse rows: [[7,2],[9,5]] |

**Complexity:** O(n^2) time; O(1) auxiliary space.

**Edge cases and caveats:** One cell, negative values and odd/even sizes. Original Java source is retained rather than replaced with Python.

---

<a id="p209"></a>

## 29. 209. Minimum Size Subarray Sum (Medium)

[LeetCode description](https://leetcode.com/problems/minimum-size-subarray-sum/description/) · [Saved source](problems/0209-minimum-size-subarray-sum/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Jul 23, 2024 23:21](https://leetcode.com/problems/minimum-size-subarray-sum/submissions/1330963695/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return the shortest nonempty contiguous positive-number subarray with sum at least target, or zero if none exists.

**Verified constraints:** 1-100,000 values in [1,10,000]; target 1-10^9.

**Intuition, algorithm and correctness:** Expand a sliding window by adding each value. While its sum reaches target, record the length and remove its left value. Positivity makes shrinking monotone and ensures the shortest qualifying window for each right endpoint is considered.

```python
class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        startindex = 0
        currentSum = 0
        minlength = 1000000
        for i in range(len(nums)):
            currentSum += nums[i]
            while(currentSum >= target):
                minlength = min(minlength, i - startindex+1)
                currentSum -= nums[startindex]
                startindex += 1
            
        return minlength if minlength != 1000000 else 0
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [1,4,2,5], target=7 |
| 2 | At 2, sum 7 records length 3 then shrinks |
| 3 | Adding 5 permits [4,2,5] then [2,5]; minimum length 2 |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** One-element answer, impossible target and whole-array answer. Negative numbers would invalidate this technique.

---

<a id="p410"></a>

## 30. 410. Split Array Largest Sum (Hard)

[LeetCode description](https://leetcode.com/problems/split-array-largest-sum/description/) · [Saved source](problems/0410-split-array-largest-sum/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Split a nonnegative array into exactly k nonempty contiguous parts, minimizing the largest part sum.

**Verified constraints:** 1-1000 values in [0,10^6]; 1 <= k <= min(50,n).

**Intuition, algorithm and correctness:** Binary search a largest-sum limit between max(nums) and sum(nums). Greedily extend each part until the next value would exceed the limit, giving the fewest needed groups. If at most k groups suffice, they can be subdivided to exactly k without increasing sums.

```python
class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        low, high = max(nums), sum(nums)
        while low < high:
            limit = (low + high) // 2
            groups, subtotal = 1, 0
            for value in nums:
                if subtotal + value > limit:
                    groups += 1
                    subtotal = value
                else:
                    subtotal += value
            if groups <= k:
                high = limit
            else:
                low = limit + 1
        return low
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [3,1,4,2], k=2; bounds 4..10 |
| 2 | Limit 5 needs [3,1],[4],[2]: three groups, infeasible |
| 3 | Limit 6 permits [3,1],[4,2]; optimum 6 |

**Complexity:** O(n log(sum(nums)-max(nums)+1)) time; O(1) space.

**Edge cases and caveats:** All zeros, k=1, k=n and a dominant element. Exact nonempty part count is possible because k<=n and values are nonnegative.

---

<a id="p78"></a>

## 31. 78. Subsets (Medium)

[LeetCode description](https://leetcode.com/problems/subsets/description/) · [Saved source](problems/0078-subsets/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Dec 01, 2026 22:44](https://leetcode.com/problems/subsets/submissions/2207361443/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Generate all subsets of a distinct-value array, without duplicate subsets; output order is unrestricted.

**Verified constraints:** 1-10 unique integers in [-10,10].

**Intuition, algorithm and correctness:** DFS backtracking makes an include/exclude decision at each index. At the leaf copy the current list. Each bitmask corresponds to exactly one branch path, so every subset appears once. The method resets self.output for each call.

```python
class Solution:
    output = []
    def subsethelper(self, nums, i, data):
        if i == len(nums):
            self.output.append(data[:])
            return
        data.append(nums[i])
        self.subsethelper(nums, i + 1, data)
        data.pop()
        self.subsethelper(nums, i + 1, data)


    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.output = []
        self.subsethelper(nums, 0, [])
        return self.output
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[4,7]; path=[] |
| 2 | Include 4: then include 7 gives [4,7], exclude 7 gives [4] |
| 3 | Exclude 4: gives [7] then []; four answers |

**Complexity:** O(n*2^n) time/result space; O(n) recursion/path space excluding results.

**Edge cases and caveats:** Single value, negatives and empty subset. Returned paths are copies, not references to the mutable path.

---

<a id="p347"></a>

## 32. 347. Top K Frequent Elements (Medium)

[LeetCode description](https://leetcode.com/problems/top-k-frequent-elements/description/) · [Saved source](problems/0347-top-k-frequent-elements/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Aug 17, 2026 23:47](https://leetcode.com/problems/top-k-frequent-elements/submissions/2110542059/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return the k most frequent distinct values, in any order; the selected top-k set is guaranteed unique.

**Verified constraints:** 1-100,000 values in [-10,000,10,000]; 1 <= k <= distinct count.

**Intuition, algorithm and correctness:** Count frequencies, then maintain a min-heap of at most k (frequency,value) tuples. Popping the minimum after overflow discards only a value that cannot belong to the current top k. Final heap keys form the requested set.

```python
"""
The heapq documentation suggests that heap elements could be tuples in which the first element is the priority and defines the sort order.

"""
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        data = Counter(nums)

        heap = []

        for (key, val) in data.items():
            heapq.heappush(heap, (val, key))

            if len(heap) > k:
                heapq.heappop(heap)
        
        return [key for (val, key) in heap]
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [4,4,4,7,7,9], k=2 |
| 2 | Push (3,4),(2,7); push (1,9) creates size 3 |
| 3 | Pop (1,9); keys are {4,7} |

**Complexity:** O(n+u log(k+1)) time; O(u+k) space for u unique values.

**Edge cases and caveats:** k=1, k=u and negative values. At k near n the accepted heap approach does not guarantee the optional better-than-O(n log n) follow-up; bucket counting is an alternative.

---

<a id="p27"></a>

## 33. 27. Remove Element (Easy)

[LeetCode description](https://leetcode.com/problems/remove-element/description/) · [Saved source](problems/0027-remove-element/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Jul 15, 2024 13:05](https://leetcode.com/problems/remove-element/submissions/1321539245/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Remove val from an array in place; return k with all retained values in the first k positions. Tail contents are irrelevant.

**Verified constraints:** 0-100 elements in [0,50]; val in [0,100].

**Intuition, algorithm and correctness:** A write pointer k never exceeds the current read position. Copy each nonmatching value to nums[k] and increment k. The prefix invariant is exactly the sequence of retained values already processed.

```python
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        for num in nums:
            if num != val:
                nums[k] = num
                k +=1
        return k
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[4,2,4,7], val=4 |
| 2 | Skip 4; write 2 at index 0; skip next 4 |
| 3 | Write 7 at index 1; return k=2, prefix [2,7] |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** Empty array, all removed, none removed and repeated targets; no promise about nums[k:].

---

<a id="p104"></a>

## 34. 104. Maximum Depth of Binary Tree (Easy)

[LeetCode description](https://leetcode.com/problems/maximum-depth-of-binary-tree/description/) · [Saved source](problems/0104-maximum-depth-of-binary-tree/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Sep 20, 2026 22:59](https://leetcode.com/problems/maximum-depth-of-binary-tree/submissions/2147939705/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return the maximum number of nodes on a root-to-leaf path, or zero for an empty tree.

**Verified constraints:** 0-10,000 nodes; values -100 to 100.

**Intuition, algorithm and correctness:** Recursive DFS returns zero for null and 1+max(left depth,right depth) for each node. Every longest root-to-leaf path must choose one child, so the recurrence is complete.

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | Tree 4 with left 2, right 8, and 8.right=9 |
| 2 | Leaves 2 and 9 return depth 1; node 8 returns 2 |
| 3 | Root returns 1+max(1,2)=3 |

**Complexity:** O(n) time; O(h) recursion space for height h.

**Edge cases and caveats:** Empty, one node and a skewed tree. Archived recursion can exceed a stock interpreter's default depth; the harness explicitly raises its limit for contract-scale checks.

---

<a id="p98"></a>

## 35. 98. Validate Binary Search Tree (Medium)

[LeetCode description](https://leetcode.com/problems/validate-binary-search-tree/description/) · [Saved source](problems/0098-validate-binary-search-tree/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Sep 15, 2024 12:32](https://leetcode.com/problems/validate-binary-search-tree/submissions/1390764664/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Check a binary tree is a strict BST: every left descendant is smaller and every right descendant larger.

**Verified constraints:** 1-10,000 nodes; signed 32-bit values.

**Intuition, algorithm and correctness:** Recursive DFS carries global open bounds, not just a parent comparison. A left subtree narrows its upper bound to root.val and a right subtree narrows its lower bound. Reject values at or beyond either bound.

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def isValidBSTHelper(self, root, maxValue, minValue):
        if(root is None):
            return True
        if root.val >= maxValue or root.val <= minValue:
            return False
        return self.isValidBSTHelper(root.left, root.val, minValue) and self.isValidBSTHelper(root.right, maxValue, root.val)

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if(root == None):
            return True
        max_size = sys.maxsize
        min_size = -sys.maxsize - 1
        return self.isValidBSTHelper(root, max_size, min_size)
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | Root 8, left 4, right 12 with right.left=6 |
| 2 | Right subtree gets lower bound 8 |
| 3 | Node 6 violates it; return False even though 6<12 |

**Complexity:** O(n) time; O(h) recursion space.

**Edge cases and caveats:** Duplicate values, distant ancestor violations and 32-bit extremes. The harness provides sys and a larger recursion limit without modifying source.

---

<a id="p6"></a>

## 36. 6. Zigzag Conversion (Medium)

[LeetCode description](https://leetcode.com/problems/zigzag-conversion/description/) · [Saved source](problems/0006-zigzag-conversion/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Read the rows of a string laid out by bouncing down and up through numRows rows.

**Verified constraints:** String length 1-1000; English letters, comma or period; numRows 1-1000.

**Intuition, algorithm and correctness:** Append each character to the current row. Flip direction at row zero and the last row, then concatenate row contents. This directly simulates the required placement; one row or enough rows leaves the string unchanged.

```python
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s
        rows = [[] for _ in range(numRows)]
        row, direction = 0, 1
        for character in s:
            rows[row].append(character)
            if row == 0:
                direction = 1
            elif row == numRows - 1:
                direction = -1
            row += direction
        return "".join("".join(part) for part in rows)
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | s='ABCDEFG', numRows=3 |
| 2 | Rows visited 0,1,2,1,0,1,2; rows become AE, BDF, CG |
| 3 | Concatenate rows to 'AEBDFCG' |

**Complexity:** O(n) time; O(n+numRows) space, reduced by the early return.

**Edge cases and caveats:** One row, more rows than characters and partial final zigzag cycles.

---

<a id="p16"></a>

## 37. 16. 3Sum Closest (Medium)

[LeetCode description](https://leetcode.com/problems/3sum-closest/description/) · [Saved source](problems/0016-3sum-closest/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Return the sum of three distinct-position numbers closest to target; the best sum is unique.

**Verified constraints:** 3-500 integers in [-1000,1000]; target in [-10,000,10,000].

**Intuition, algorithm and correctness:** Sort and fix one index; move two pointers inward. If a sum is too small, move left to increase it; if too large, move right. Discarded choices cannot be closer on that side than the boundary sum already examined.

```python
class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        values = sorted(nums)
        closest = sum(values[:3])
        for i in range(len(values) - 2):
            left, right = i + 1, len(values) - 1
            while left < right:
                total = values[i] + values[left] + values[right]
                if abs(total - target) < abs(closest - target):
                    closest = total
                if total == target:
                    return total
                if total < target:
                    left += 1
                else:
                    right -= 1
        return closest
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[0,2,5,9], target=8 |
| 2 | With 0 fixed, sums 11 then 7; best becomes 7 |
| 3 | With 2 fixed, only sum 16; return 7 |

**Complexity:** O(n^2) time; O(n) sorting-copy space.

**Edge cases and caveats:** Exactly three numbers, negatives, exact target and repeated values at distinct indices.

---

<a id="p92"></a>

## 38. 92. Reverse Linked List II (Medium)

[LeetCode description](https://leetcode.com/problems/reverse-linked-list-ii/description/) · [Saved source](problems/0092-reverse-linked-list-ii/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Reverse the linked-list nodes at one-based positions left through right, leaving the remainder unchanged.

**Verified constraints:** 1-500 nodes; values [-500,500]; 1 <= left <= right <= n.

**Intuition, algorithm and correctness:** Find the predecessor with a dummy head. Keep the first node as the segment's eventual tail; repeatedly extract its successor and insert that node immediately after the predecessor. This reverses one more node without losing the remaining chain.

```python
class Solution:
    def reverseBetween(self, head, left: int, right: int):
        dummy = ListNode(0, head)
        before = dummy
        for _ in range(left - 1):
            before = before.next
        first = before.next
        for _ in range(right - left):
            moving = first.next
            first.next = moving.next
            moving.next = before.next
            before.next = moving
        return dummy.next
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [4,7,2,9], left=2, right=4 |
| 2 | Move node 2 before 7: [4,2,7,9] |
| 3 | Move node 9 before 2: [4,9,2,7] |

**Complexity:** O(n) time; O(1) space excluding the dummy node.

**Edge cases and caveats:** Head/tail boundaries and left==right. No replacement data nodes; identity and cycle checks cover splicing.

---

<a id="p704"></a>

## 39. 704. Binary Search (Easy)

[LeetCode description](https://leetcode.com/problems/binary-search/description/) · [Saved source](problems/0704-binary-search/solution.java) · [Inventory](#inventory)

**User Accepted Java**, [Oct 28, 2021 21:08](https://leetcode.com/problems/binary-search/submissions/578585590/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Find target in a strictly ascending array by logarithmic search, returning its index or -1.

**Verified constraints:** 1-10,000 elements; values and target strictly between -10,000 and 10,000.

**Intuition, algorithm and correctness:** The accepted Java code keeps inclusive low/high bounds, compares the midpoint and discards the half that cannot contain target. The candidate interval always contains any possible answer.

```java
class Solution {
    public int search(int[] nums, int target) {
        int low = 0;
        int high = nums.length -1;
        
        while(low <= high){
            int mid = (low + high) / 2;
            
            if (nums[mid] == target){
                return mid;
            }else if(nums[mid] > target){
                high = mid -1;
            }else{
                low = mid +1;
            }
            
        }
        return -1;
    }
}
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [-4,1,6,10], target=6 |
| 2 | mid=1 contains 1; low becomes 2 |
| 3 | mid=2 contains 6; return 2 |

**Complexity:** O(log n) time; O(1) space.

**Edge cases and caveats:** First/last element, absent target and one element; original Java is preserved.

---

<a id="p28"></a>

## 40. 28. Find the Index of the First Occurrence in a String (Easy)

[LeetCode description](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/description/) · [Saved source](problems/0028-find-the-index-of-the-first-occurrence-in-a-string/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Return the zero-based start of needle's first contiguous occurrence in haystack, or -1.

**Verified constraints:** Both strings have length 1-10,000 and lowercase letters.

**Intuition, algorithm and correctness:** KMP precomputes prefix[j], the longest proper prefix matching a suffix through j. On mismatch, fall back through these lengths rather than restarting. During text search, matched tracks the longest pattern prefix ending at the current character; first full match is the earliest occurrence.

```python
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        prefix = [0] * len(needle)
        matched = 0
        for i in range(1, len(needle)):
            while matched and needle[i] != needle[matched]:
                matched = prefix[matched - 1]
            if needle[i] == needle[matched]:
                matched += 1
            prefix[i] = matched
        matched = 0
        for i, character in enumerate(haystack):
            while matched and character != needle[matched]:
                matched = prefix[matched - 1]
            if character == needle[matched]:
                matched += 1
            if matched == len(needle):
                return i - len(needle) + 1
        return -1
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | haystack='ababac', needle='abac'; prefix=[0,0,1,0] |
| 2 | Text 'aba' matches length 3; next b mismatches c, falls back to 1 then matches to 2 |
| 3 | Next a,c complete match at indices 2..5; return 2 |

**Complexity:** O(n+m) time; O(m) space.

**Edge cases and caveats:** Repeated-prefix patterns, no match, needle longer than text and one-character needle; empty needle is outside current contract.

---

<a id="p118"></a>

## 41. 118. Pascal's Triangle (Easy)

[LeetCode description](https://leetcode.com/problems/pascals-triangle/description/) · [Saved source](problems/0118-pascals-triangle/solution.cpp) · [Inventory](#inventory)

**User Accepted C++**, [Nov 01, 2021 10:33](https://leetcode.com/problems/pascals-triangle/submissions/580289400/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return the first numRows rows of Pascal's triangle.

**Verified constraints:** 1 <= numRows <= 30.

**Intuition, algorithm and correctness:** The accepted C++ code builds row i from binomial coefficients: start with 1, then next=previous*(i-j+1)/j. This is the exact binomial recurrence, so every row equals Pascal's additive construction without consulting the preceding row.

```cpp
class Solution {
public:
    vector<vector<int>> generate(int numRows) {
        vector<vector<int>> v(numRows, vector<int>(1,1));
        
        for(int i = 1; i <numRows; i++){
            for(int j = 1;j<=i ; j++){
               int value = (v[i].back()*(i - j +1))/j;
               v[i].push_back(value);
            }
        }
        return v;
    }
};
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | numRows=4; each row starts [1] |
| 2 | Row 3 appends 1*3/1=3, 3*2/2=3, 3*1/3=1 |
| 3 | Rows are [1],[1,1],[1,2,1],[1,3,3,1] |

**Complexity:** O(r^2) time/output space; O(1) extra beyond output.

**Edge cases and caveats:** One row and row 30. Integer intermediate products fit the current bounds; extending beyond them needs wider arithmetic.

---

<a id="p115"></a>

## 42. 115. Distinct Subsequences (Hard)

[LeetCode description](https://leetcode.com/problems/distinct-subsequences/description/) · [Saved source](problems/0115-distinct-subsequences/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Count distinct index selections from s forming t in order; the final answer fits signed 32-bit.

**Verified constraints:** 1-1000 English-letter characters in each string.

**Intuition, algorithm and correctness:** Bottom-up one-dimensional DP: ways[j] counts selections forming t[:j] from the source prefix. ways[0]=1. For each source character update j in descending order, adding ways[j-1] on equality so the same character is not reused.

```python
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        ways = [1] + [0] * len(t)
        for character in s:
            for j in range(len(t), 0, -1):
                if character == t[j - 1]:
                    ways[j] += ways[j - 1]
        return ways[-1]
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | s='aaab', t='ab'; ways=[1,0,0] |
| 2 | Three a characters yield ways=[1,3,0] |
| 3 | b adds ways[1] to ways[2]; return 3 |

**Complexity:** O(n*m) time; O(m) space. Python integers safely hold larger intermediate counts.

**Edge cases and caveats:** Target longer than source, repeated letters and impossible target; descending updates are essential.

---

<a id="p215"></a>

## 43. 215. Kth Largest Element in an Array (Medium)

[LeetCode description](https://leetcode.com/problems/kth-largest-element-in-an-array/description/) · [Saved source](problems/0215-kth-largest-element-in-an-array/solution.cpp) · [Inventory](#inventory)

**User Accepted C++**, [Dec 19, 2021 11:44](https://leetcode.com/problems/kth-largest-element-in-an-array/submissions/603894917/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return the kth largest array element, counting duplicate values as separate elements.

**Verified constraints:** 1 <= k <= n <= 100,000; values in [-10,000,10,000].

**Intuition, algorithm and correctness:** The accepted C++ min-priority-queue retains at most k elements. Push each value and pop the minimum if size exceeds k. The heap is the k largest processed elements, so its top is kth largest at completion.

```cpp
class Solution {
public:
    int findKthLargest(vector<int>& nums, int k) {
        priority_queue<int, vector<int>, greater <int>> q;
        for(auto num: nums){
            q.push(num);
            if(q.size() > k){
                q.pop();
            }
        }
        return q.top();
    }
};
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[4,9,2,9], k=2 |
| 2 | After 4,9 heap holds 4,9; adding 2 discards 2 |
| 3 | Adding second 9 discards 4; top=9 |

**Complexity:** O(n log(k+1)) time; O(k) space.

**Edge cases and caveats:** Duplicates, k=1, k=n and negative values; this is heap selection, not distinct-value ranking.

---

<a id="p197"></a>

## 44. 197. Rising Temperature (Easy)

[LeetCode description](https://leetcode.com/problems/rising-temperature/description/) · [Saved source](problems/0197-rising-temperature/solution.sql) · [Inventory](#inventory)

**Original MySQL solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** From Weather(id,recordDate,temperature), return ids warmer than the immediately previous calendar date.

**Verified constraints:** Unique id and recordDate; missing calendar days are possible; output order unspecified.

**Intuition, algorithm and correctness:** Self-join today to yesterday using DATEDIFF=1 and retain strict temperature increases. Calendar adjacency is explicit, so a missing day cannot be mistaken for the previous observed row.

```sql
SELECT today.id
FROM Weather AS today
JOIN Weather AS yesterday
  ON DATEDIFF(today.recordDate, yesterday.recordDate) = 1
WHERE today.temperature > yesterday.temperature;
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | Rows (8,2026-01-10,12),(9,2026-01-11,16),(10,2026-01-13,30) |
| 2 | Row 9 joins row 8 and is warmer |
| 3 | Row 10 has no yesterday row; return id 9 only |

**Complexity:** With a date index, O(n log n) lookups and O(n) result space; unindexed join may be O(n^2), plan-dependent.

**Edge cases and caveats:** Equal temperature, missing days and month/year rollover. Query targets MySQL; local SQLite checks register a date-difference compatibility function, not a live MySQL server.

---

<a id="p836"></a>

## 45. 836. Rectangle Overlap (Easy)

[LeetCode description](https://leetcode.com/problems/rectangle-overlap/description/) · [Saved source](problems/0836-rectangle-overlap/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Check whether two valid axis-aligned rectangles overlap with positive area; edge/corner contact is not overlap.

**Verified constraints:** Each rectangle [x1,y1,x2,y2] has nonzero area; coordinates [-10^9,10^9].

**Intuition, algorithm and correctness:** Positive intersection requires overlap of both open projections. Compare max(left edges)<min(right edges) and the analogous y inequality. Strict comparisons exclude zero-width or zero-height contact.

```python
class Solution:
    def isRectangleOverlap(self, rec1: list[int], rec2: list[int]) -> bool:
        return (max(rec1[0], rec2[0]) < min(rec1[2], rec2[2])
                and max(rec1[1], rec2[1]) < min(rec1[3], rec2[3]))
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | A=[0,0,3,2], B=[2,1,5,4] |
| 2 | x intersection 2..3 has positive width; y intersection 1..2 positive height |
| 3 | Both true; changing B's x1 to 3 makes overlap False |

**Complexity:** O(1) time; O(1) space.

**Edge cases and caveats:** Containment, disjoint rectangles, negative coordinates and touching edges/corners.

---

<a id="p84"></a>

## 46. 84. Largest Rectangle in Histogram (Hard)

[LeetCode description](https://leetcode.com/problems/largest-rectangle-in-histogram/description/) · [Saved source](problems/0084-largest-rectangle-in-histogram/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Oct 05, 2021 20:47](https://leetcode.com/problems/largest-rectangle-in-histogram/submissions/566262149/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Find the largest axis-aligned rectangle spanning consecutive unit-width histogram bars.

**Verified constraints:** 1-100,000 bars; heights 0-10,000.

**Intuition, algorithm and correctness:** Maintain nondecreasing-height indices. A shorter bar fixes the right limit for popped taller bars; their new stack top fixes the left limit. Compute height*(right-left-1). At the end, pop with right=n to resolve all remaining candidates.

```python
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxarea = 0
        i = 0
        while(i < len(heights)):
            if(not len(stack) or heights[stack[-1]] <= heights[i]):
                stack.append(i)
                i += 1
            else:
                tp = stack.pop()
                area = heights[tp]*(i if not len(stack) else (i - stack[-1] -1))
                maxarea = max(area, maxarea)
        
        while(len(stack)):
            tp = stack.pop()
            area = heights[tp]*(i if not len(stack) else (i - stack[-1] -1))
            maxarea = max(area, maxarea)
        return maxarea
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | heights=[3,1,3]; start stack=[0] |
| 2 | At 1 pop height 3, area 3; then push indices 1,2 |
| 3 | Flush: height 3 width 1, then height 1 width 3; maximum 3 |

**Complexity:** O(n) time; O(n) space.

**Edge cases and caveats:** Equal bars, zeros, ascending/descending input and one bar; each index is pushed and popped once.

---

<a id="p1169"></a>

## 47. 1169. Invalid Transactions (Medium)

[LeetCode description](https://leetcode.com/problems/invalid-transactions/description/) · [Saved source](problems/1169-invalid-transactions/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Return every transaction instance with amount>1000 or with a same-name, different-city transaction at most 60 minutes away.

**Verified constraints:** At most 1000 records name,time,amount,city; time 0-1000, amount 0-2000; names/cities lowercase length 1-10.

**Intuition, algorithm and correctness:** Group by name and sort by time. Mark expensive records, then examine time-near pairs until difference exceeds 60; mark both endpoints when cities differ. Track input indices, not string values, to retain duplicate records correctly.

```python
from collections import defaultdict

class Solution:
    def invalidTransactions(self, transactions: list[str]) -> list[str]:
        groups = defaultdict(list)
        invalid = set()
        for index, transaction in enumerate(transactions):
            name, time, amount, city = transaction.split(",")
            time, amount = int(time), int(amount)
            if amount > 1000:
                invalid.add(index)
            groups[name].append((time, city, index))
        for group in groups.values():
            group.sort()
            for i, (time, city, index) in enumerate(group):
                for other_time, other_city, other_index in group[i + 1:]:
                    if other_time - time > 60:
                        break
                    if city != other_city:
                        invalid.update((index, other_index))
        return [value for index, value in enumerate(transactions) if index in invalid]
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | ['ana,10,500,rome','ana,70,600,oslo','ben,20,1001,rome'] |
| 2 | Ana's records differ by exactly 60 and city; mark both |
| 3 | Ben exceeds 1000; all three records returned |

**Complexity:** O(n log n+n^2) worst-case time; O(n) space including grouping and temporary slices.

**Edge cases and caveats:** Exactly 60 minutes, same city, different names, expensive singleton and duplicate transaction strings.

---

<a id="p35"></a>

## 48. 35. Search Insert Position (Easy)

[LeetCode description](https://leetcode.com/problems/search-insert-position/description/) · [Saved source](problems/0035-search-insert-position/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Jul 31, 2024 18:26](https://leetcode.com/problems/search-insert-position/submissions/1339537969/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return target's index in a sorted distinct array, or its insertion index if absent.

**Verified constraints:** 1-10,000 values; numbers and target [-10,000,10,000].

**Intuition, algorithm and correctness:** The archived inclusive binary search returns on equality. After the loop, the last midpoint and target comparison distinguish insertion just before or just after it. This equals the boundary between values smaller and larger than target.

```python
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        start = 0
        end = len(nums) - 1
        mid = 0
        while(start <= end):
            mid = (start + end)//2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                start = mid + 1
            else:
                end = mid - 1
        if target < nums[mid]:
            return mid
        return mid + 1
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[2,6,9], target=7 |
| 2 | mid=1 has 6; search right, mid=2 has 9 |
| 3 | Bounds cross; target<9, return mid=2 |

**Complexity:** O(log n) time; O(1) space.

**Edge cases and caveats:** Before all, after all, exact hit and one element; empty input is outside contract.

---

<a id="p835"></a>

## 49. 835. Image Overlap (Medium)

[LeetCode description](https://leetcode.com/problems/image-overlap/description/) · [Saved source](problems/0835-image-overlap/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Translate one binary square image horizontally/vertically to maximize overlapping 1 cells; no rotation is allowed.

**Verified constraints:** Square side 1-30; cells 0 or 1.

**Intuition, algorithm and correctness:** List 1-cell coordinates in each image. Every pair induces one translation vector; count vectors. All pairs with the same vector are simultaneous overlaps, so the largest count is the optimal translation.

```python
from collections import Counter

class Solution:
    def largestOverlap(self, img1: list[list[int]], img2: list[list[int]]) -> int:
        first = [(r, c) for r, row in enumerate(img1) for c, value in enumerate(row) if value]
        second = [(r, c) for r, row in enumerate(img2) for c, value in enumerate(row) if value]
        offsets = Counter((r2 - r1, c2 - c1) for r1, c1 in first for r2, c2 in second)
        return max(offsets.values(), default=0)
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | img1=[[1,0],[1,0]], img2=[[0,1],[0,1]] |
| 2 | Both corresponding pairs induce offset (0,1) |
| 3 | That offset count is 2; no translation can exceed two 1 cells |

**Complexity:** O(n^2+A*B) time for A,B one-cell counts; O(n^2) space since distinct offsets are bounded by (2n-1)^2.

**Edge cases and caveats:** All-zero image, sparse images and translations that move cells out of bounds.

---

<a id="p901"></a>

## 50. 901. Online Stock Span (Medium)

[LeetCode description](https://leetcode.com/problems/online-stock-span/description/) · [Saved source](problems/0901-online-stock-span/solution.cpp) · [Inventory](#inventory)

**User Accepted C++**, [Dec 23, 2021 12:14](https://leetcode.com/problems/online-stock-span/submissions/605876246/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Implement StockSpanner.next(price), returning consecutive days ending today with price <= today's.

**Verified constraints:** Prices 1-100,000; at most 10,000 next calls.

**Intuition, algorithm and correctness:** The accepted C++ class stores all prices and a decreasing-price index stack. Pop prior indices with price<=current. The remaining top is the nearest blocking day; today's index minus that index, or -1, gives the span.

```cpp
class StockSpanner {
public:
    stack <int>s;
    vector <int>v;
    StockSpanner() {
    }
    
    int next(int price) {
        if(not v.size()){
            v.push_back(price);
            s.push(v.size() - 1);
            return 1;
        }
        
        while(!s.empty() && price >= v[s.top()])
            s.pop();
        int x = -1;
        if(!s.empty())x = s.top();
        v.push_back(price);
        s.push(v.size() - 1);
        return v.size() - 1 - x;
    }
};

/**
 * Your StockSpanner object will be instantiated and called as such:
 * StockSpanner* obj = new StockSpanner();
 * int param_1 = obj->next(price);
 */
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | Prices [8,5,7,9] |
| 2 | Spans start 1,1; price 7 pops day 1, blocker day 0 gives span 2 |
| 3 | Price 9 pops all blockers; span 4 |

**Complexity:** O(1) amortized per call, O(n) worst for one call; O(n) space.

**Edge cases and caveats:** Equal prices are included, rising/falling sequences and one day; historical code retains every price.

---

<a id="p1658"></a>

## 51. 1658. Minimum Operations to Reduce X to Zero (Medium)

[LeetCode description](https://leetcode.com/problems/minimum-operations-to-reduce-x-to-zero/description/) · [Saved source](problems/1658-minimum-operations-to-reduce-x-to-zero/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Remove numbers only from either array end until their sum is x; return the fewest removals or -1.

**Verified constraints:** 1-100,000 positive values <=10,000; x 1-10^9.

**Intuition, algorithm and correctness:** Keeping the middle is equivalent to finding the longest subarray with sum total-x. Use a positive-number sliding window and return n-longest. Handle target<0 as impossible and target=0 with an empty middle.

```python
class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        target = sum(nums) - x
        if target < 0:
            return -1
        longest = 0 if target == 0 else -1
        left, subtotal = 0, 0
        for right, value in enumerate(nums):
            subtotal += value
            while left <= right and subtotal > target:
                subtotal -= nums[left]
                left += 1
            if subtotal == target:
                longest = max(longest, right - left + 1)
        return len(nums) - longest if longest >= 0 else -1
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[2,3,1,4], x=6; target=4 |
| 2 | Longest middle summing 4 is [3,1], length 2 |
| 3 | Remove left 2 and right 4; result 2 |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** Remove everything, impossible x, one-end-only removals and multiple candidate middles.

---

<a id="p1581"></a>

## 52. 1581. Customer Who Visited but Did Not Make Any Transactions (Easy)

[LeetCode description](https://leetcode.com/problems/customer-who-visited-but-did-not-make-any-transactions/description/) · [Saved source](problems/1581-customer-who-visited-but-did-not-make-any-transactions/solution.sql) · [Inventory](#inventory)

**Original MySQL solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Count visits with no associated transaction per customer, returning customer_id and count_no_trans.

**Verified constraints:** Visits has unique visit_id; Transactions has unique transaction_id and may contain multiple transactions per visit.

**Intuition, algorithm and correctness:** Left-join visits to transactions, select null transaction ids, then group by customer. Only unmatched visits survive, so one customer is counted once per transaction-free visit, not once per purchased item.

```sql
SELECT v.customer_id, COUNT(*) AS count_no_trans
FROM Visits AS v
LEFT JOIN Transactions AS t ON t.visit_id = v.visit_id
WHERE t.transaction_id IS NULL
GROUP BY v.customer_id;
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | Visits (1,4),(2,4),(3,8); transactions on visit 1 twice |
| 2 | Visit 1 is excluded despite two purchases |
| 3 | Visit 2 and 3 are unmatched; output (4,1),(8,1) |

**Complexity:** With visit-id index O(V log T+J) time, O(J) intermediate/result space; unindexed join can be O(V*T). J is join output size.

**Edge cases and caveats:** Several transactions per visit, no transactions, repeat customers and no unmatched visits; order unspecified.

---

<a id="p239"></a>

## 53. 239. Sliding Window Maximum (Hard)

[LeetCode description](https://leetcode.com/problems/sliding-window-maximum/description/) · [Saved source](problems/0239-sliding-window-maximum/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Oct 12, 2026 11:30](https://leetcode.com/problems/sliding-window-maximum/submissions/2169891361/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return the maximum of each length-k contiguous window.

**Verified constraints:** 1-100,000 values in [-10,000,10,000]; 1 <= k <= n.

**Intuition, algorithm and correctness:** A deque holds candidate indices in decreasing value order. Remove smaller trailing candidates, add the current index and evict the front if left has passed it. Once the window is full, output its front value and advance left. Both archived class definitions are preserved; the latter is active.

```python
# from collections import deque
class Solution:
    def maxSlidingWindow(self, nums, k):
        # Write your code here
        pass

        l, r = 0, 0
        ans = []
        q = deque()

        while r < len(nums):
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            if l > q[0]:
                q.popleft()
            
            if (r -l + 1) >= k:
                ans.append(nums[q[0]])
                l += 1
            r += 1
        return ans

from collections import deque
class Solution:
    def maxSlidingWindow(self, nums, k):
        # Write your code here
        pass

        l, r = 0, 0
        ans = []
        q = deque()

        while r < len(nums):
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            if l > q[0]:
                q.popleft()
            
            if (r -l + 1) >= k:
                ans.append(nums[q[0]])
                l += 1
            r += 1
        return ans
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[4,1,5,2], k=2 |
| 2 | First window's deque front is 4; output 4 |
| 3 | 5 removes prior smaller candidates; next two maxima 5,5; result [4,5,5] |

**Complexity:** O(n) time; O(k) deque space excluding output.

**Edge cases and caveats:** k=1, k=n, equal maxima, decreasing input and expired maxima.

---

<a id="p257"></a>

## 54. 257. Binary Tree Paths (Easy)

[LeetCode description](https://leetcode.com/problems/binary-tree-paths/description/) · [Saved source](problems/0257-binary-tree-paths/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Return every root-to-leaf value path as strings separated by '->', in any order.

**Verified constraints:** 1-100 nodes; values [-100,100].

**Intuition, algorithm and correctness:** Iterative DFS keeps a node and its full path string. Append a result only when both children are absent; extend the path for each child. Pushing right before left yields left-first output without making ordering a contract requirement.

```python
class Solution:
    def binaryTreePaths(self, root) -> list[str]:
        result = []
        stack = [(root, str(root.val))]
        while stack:
            node, path = stack.pop()
            if node.left is None and node.right is None:
                result.append(path)
            if node.right:
                stack.append((node.right, path + "->" + str(node.right.val)))
            if node.left:
                stack.append((node.left, path + "->" + str(node.left.val)))
        return result
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | Tree 4 with left 2 and right 8 |
| 2 | Stack paths become '4->8' and '4->2'; pop leaf 2 first |
| 3 | Return ['4->2','4->8'] |

**Complexity:** O(n*h) worst-case time/string storage for height h, including copying/output; a chain also incurs growing prefix-copy cost.

**Edge cases and caveats:** Single-node path, negative values, asymmetric tree and leaf detection; no path stops at an internal node.

---

<a id="p921"></a>

## 55. 921. Minimum Add to Make Parentheses Valid (Medium)

[LeetCode description](https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/description/) · [Saved source](problems/0921-minimum-add-to-make-parentheses-valid/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Insert as few parentheses as possible to obtain ordinary balanced parentheses.

**Verified constraints:** 1-1000 '(' or ')' characters.

**Intuition, algorithm and correctness:** Track unmatched opens and mandatory additions. An unmatched close forces an inserted opener; otherwise consume one open. At the end every unmatched open forces a closing insertion. Each addition is unavoidable, proving minimality.

```python
class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        open_count, additions = 0, 0
        for character in s:
            if character == "(":
                open_count += 1
            elif open_count:
                open_count -= 1
            else:
                additions += 1
        return additions + open_count
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | s=')(()' |
| 2 | Initial ) needs one inserted (; next two ( produce open_count=2 |
| 3 | Final ) consumes one; one open remains; total additions 2 |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** All opens, all closes, already balanced and alternating unmatched boundaries.

---

<a id="p1541"></a>

## 56. 1541. Minimum Insertions to Balance a Parentheses String (Medium)

[LeetCode description](https://leetcode.com/problems/minimum-insertions-to-balance-a-parentheses-string/description/) · [Saved source](problems/1541-minimum-insertions-to-balance-a-parentheses-string/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Insert the fewest characters so each '(' is matched by two consecutive ')' characters, with proper nesting.

**Verified constraints:** 1-100,000 '(' or ')' characters.

**Intuition, algorithm and correctness:** needed counts closing characters still owed. Before a new opener, odd needed means one close is required to complete a consecutive pair; insert it. Each opener then owes two closes. A close with negative needed forces an opener and leaves one close owed. Final needed must be inserted.

```python
class Solution:
    def minInsertions(self, s: str) -> int:
        needed, additions = 0, 0
        for character in s:
            if character == "(":
                if needed % 2:
                    additions += 1
                    needed -= 1
                needed += 2
            else:
                needed -= 1
                if needed < 0:
                    additions += 1
                    needed = 1
        return additions + needed
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | s='(()' |
| 2 | Two opens set needed=4; the close reduces needed to 3 |
| 3 | End inserts three closes; return 3, yielding '(())))' |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** All closes, all opens, an odd unfinished close pair and already double-close-balanced strings.

---

<a id="p2778"></a>

## 57. 2778. Sum of Squares of Special Elements (Easy)

[LeetCode description](https://leetcode.com/problems/sum-of-squares-of-special-elements/description/) · [Saved source](problems/2778-sum-of-squares-of-special-elements/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Sum squares of values at one-based indices dividing the array length.

**Verified constraints:** 1-50 values in [1,50].

**Intuition, algorithm and correctness:** Enumerate indices starting at one and include value^2 exactly when n%index==0. The divisibility condition is tested independently for every position.

```python
class Solution:
    def sumOfSquares(self, nums: list[int]) -> int:
        n = len(nums)
        return sum(value * value for index, value in enumerate(nums, 1) if n % index == 0)
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[2,5,3,7], n=4 |
| 2 | Indices 1,2,4 divide 4; index 3 does not |
| 3 | Sum 4+25+49=78 |

**Complexity:** O(n) time; O(1) extra space.

**Edge cases and caveats:** Length one, prime lengths, repeated values and one-based indexing.

---

<a id="p69"></a>

## 58. 69. Sqrt(x) (Easy)

[LeetCode description](https://leetcode.com/problems/sqrtx/description/) · [Saved source](problems/0069-sqrtx/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Return floor(sqrt(x)) for a nonnegative integer without a built-in square-root/exponent function.

**Verified constraints:** 0 <= x <= 2^31-1.

**Intuition, algorithm and correctness:** Inclusive binary search finds the last midpoint whose square<=x. On success advance low; otherwise reduce high. When the interval empties, high is the greatest feasible value.

```python
class Solution:
    def mySqrt(self, x: int) -> int:
        low, high = 0, x
        while low <= high:
            mid = (low + high) // 2
            if mid * mid <= x:
                low = mid + 1
            else:
                high = mid - 1
        return high
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | x=15; begin 0..15 |
| 2 | Mid 7 is too large; later 3 is feasible and 5,4 are too large |
| 3 | Bounds cross with high=3; return 3 |

**Complexity:** O(log(x+1)) time; O(1) space.

**Edge cases and caveats:** Zero, one, perfect squares and the maximum input. Python's product does not overflow.

---

<a id="p815"></a>

## 59. 815. Bus Routes (Hard)

[LeetCode description](https://leetcode.com/problems/bus-routes/description/) · [Saved source](problems/0815-bus-routes/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Find the minimum buses needed to travel between stops along cyclic repeating routes, or -1.

**Verified constraints:** 1-500 routes; unique stops per route; total stops <=100,000; stop ids <10^6.

**Intuition, algorithm and correctness:** Index stop-to-bus membership. BFS on reachable stops carries buses taken; boarding any unvisited route reaches all its stops for one extra bus. Expand each bus once and each stop once. BFS layers minimize boardings rather than counting individual stops.

```python
from collections import defaultdict, deque

class Solution:
    def numBusesToDestination(self, routes, source: int, target: int) -> int:
        if source == target:
            return 0
        serving = defaultdict(list)
        for bus, stops in enumerate(routes):
            for stop in stops:
                serving[stop].append(bus)
        queue = deque([(source, 0)])
        seen_stops, seen_buses = {source}, set()
        while queue:
            stop, buses = queue.popleft()
            for bus in serving[stop]:
                if bus in seen_buses:
                    continue
                seen_buses.add(bus)
                for next_stop in routes[bus]:
                    if next_stop == target:
                        return buses + 1
                    if next_stop not in seen_stops:
                        seen_stops.add(next_stop)
                        queue.append((next_stop, buses + 1))
        return -1
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | routes=[[1,4,7],[7,8]], source=4,target=8 |
| 2 | Board first bus: reach 1 and 7 with one boarding |
| 3 | At 7 board second bus; reach 8 with two; return 2 |

**Complexity:** O(S+R) time and space for S total stop memberships and R routes.

**Edge cases and caveats:** source==target needs zero buses, absent stops, disconnected routes and many shared stops.

---

<a id="p217"></a>

## 60. 217. Contains Duplicate (Easy)

[LeetCode description](https://leetcode.com/problems/contains-duplicate/description/) · [Saved source](problems/0217-contains-duplicate/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Aug 14, 2026 23:03](https://leetcode.com/problems/contains-duplicate/submissions/2106886212/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return whether any array value occurs more than once.

**Verified constraints:** 1-100,000 values in [-10^9,10^9].

**Intuition, algorithm and correctness:** Scan with a set of seen values. A value already present proves a duplicate; otherwise add it. If the scan ends, every value was distinct.

```python
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        setData = set()

        for num in nums:
            if num in setData:
                return True
            setData.add(num)
        return False
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [4,8,2,8] |
| 2 | Insert 4,8,2 into seen |
| 3 | Second 8 is present; return True |

**Complexity:** O(n) expected time; O(n) space.

**Edge cases and caveats:** One value, negative values, duplicate at the end and all unique.

---

<a id="p1569"></a>

## 61. 1569. Number of Ways to Reorder Array to Get Same BST (Hard)

[LeetCode description](https://leetcode.com/problems/number-of-ways-to-reorder-array-to-get-same-bst/description/) · [Saved source](problems/1569-number-of-ways-to-reorder-array-to-get-same-bst/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Count reorderings other than the original that produce the same BST when inserted in order, modulo 1,000,000,007.

**Verified constraints:** 1-1000 distinct values forming a permutation of 1..n.

**Intuition, algorithm and correctness:** Build the BST with insertion-index children. Bottom-up DP processes indices backwards because children were inserted later. For left/right sizes a,b, ways=node_left_ways*node_right_ways*C(a+b,a). Interleavings preserve each subtree's relative insertion order; these choices exhaust all equivalent trees. Factorials/inverses compute combinations modulo the prime.

```python
class Solution:
    def numOfWays(self, nums: list[int]) -> int:
        mod = 1_000_000_007
        n = len(nums)
        left, right = [-1] * n, [-1] * n
        for node in range(1, n):
            parent = 0
            while True:
                children = left if nums[node] < nums[parent] else right
                if children[parent] == -1:
                    children[parent] = node
                    break
                parent = children[parent]
        factorial = [1] * (n + 1)
        for i in range(1, n + 1):
            factorial[i] = factorial[i - 1] * i % mod
        inverse = [1] * (n + 1)
        inverse[n] = pow(factorial[n], mod - 2, mod)
        for i in range(n, 0, -1):
            inverse[i - 1] = inverse[i] * i % mod
        size, ways = [0] * n, [0] * n
        for node in range(n - 1, -1, -1):
            a, b = left[node], right[node]
            sa, sb = (size[a] if a != -1 else 0), (size[b] if b != -1 else 0)
            wa, wb = (ways[a] if a != -1 else 1), (ways[b] if b != -1 else 1)
            size[node] = sa + sb + 1
            choices = factorial[sa + sb] * inverse[sa] * inverse[sb] % mod
            ways[node] = choices * wa * wb % mod
        return (ways[0] - 1) % mod
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[3,1,2,5,4]; root has two nodes on each side |
| 2 | Each subtree has one equivalent order; C(4,2)=6 interleavings |
| 3 | Subtract the original ordering; return 5 |

**Complexity:** O(n^2) worst-case tree construction plus O(n+log MOD) DP/precomputation; O(n) space.

**Edge cases and caveats:** Skewed BST has zero alternatives; one node; balanced subtrees; modulo subtraction. Iterative DP avoids recursion-depth dependence.

---

<a id="p74"></a>

## 62. 74. Search a 2D Matrix (Medium)

[LeetCode description](https://leetcode.com/problems/search-a-2d-matrix/description/) · [Saved source](problems/0074-search-a-2d-matrix/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Feb 26, 2022 21:45](https://leetcode.com/problems/search-a-2d-matrix/submissions/649285627/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Search a matrix whose rows are ascending and whose next row starts above the previous row's last element.

**Verified constraints:** 1-100 rows/columns; values and target in [-10,000,10,000].

**Intuition, algorithm and correctness:** Treat row-major cells as one sorted array. Binary-search indices and translate mid into row=mid//columns and col=mid%columns. Row boundary ordering guarantees global sortedness.

```python
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = len(matrix)
        col = len(matrix[0])
        
        start = 0
        end = row*col - 1
        
        while(start <= end):
            mid = (start + end)//2
            r = mid//col
            c = mid%col
            if(matrix[r][c] == target):
                return True
            if(matrix[r][c] < target):
                start = mid +1
            else:
                end = mid - 1
        return False
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | matrix=[[1,4],[7,10]], target=7 |
| 2 | Flat midpoint 1 has 4; search indices 2..3 |
| 3 | Midpoint 2 maps to (1,0) and contains 7; return True |

**Complexity:** O(log(rows*cols)) time; O(1) space.

**Edge cases and caveats:** Single cell/row/column, row boundaries and absent targets; this is not the weaker independently sorted rows/columns contract.

---

<a id="p328"></a>

## 63. 328. Odd Even Linked List (Medium)

[LeetCode description](https://leetcode.com/problems/odd-even-linked-list/description/) · [Saved source](problems/0328-odd-even-linked-list/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Nov 16, 2021 22:03](https://leetcode.com/problems/odd-even-linked-list/submissions/588133422/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Reorder a linked list so odd-positioned nodes precede even-positioned nodes, preserving each group's original order.

**Verified constraints:** 0-10,000 nodes; values [-10^6,10^6].

**Intuition, algorithm and correctness:** Keep separate odd/even tails and the even head. Rewire odd.next to the next odd, then even.next to the next even. Finally connect odd tail to even head. Positions, not value parity, determine grouping.

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        odd = head
        even = head.next if head.next else None
        even_start = even
        while(even and even.next):
            odd.next = even.next
            odd = even.next
            even.next = odd.next
            even = even.next

           
        odd.next = even_start
        # if even:
        #     even.next = None
        return head
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | [4,7,2,9,5] |
| 2 | Odd chain becomes 4->2->5; even chain 7->9 |
| 3 | Connect them to obtain [4,2,5,7,9] |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** Empty, one/two nodes and odd/even lengths. Original nodes must remain exactly once and the final list must be acyclic.

---

<a id="p767"></a>

## 64. 767. Reorganize String (Medium)

[LeetCode description](https://leetcode.com/problems/reorganize-string/description/) · [Saved source](problems/0767-reorganize-string/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Rearrange all lowercase letters so adjacent characters differ, or return empty when impossible.

**Verified constraints:** 1-500 lowercase characters.

**Intuition, algorithm and correctness:** A max-frequency heap chooses the most abundant available character. Hold the previously emitted character out of the heap for one step, then reinsert its remainder. This prevents equal adjacency and consumes high-frequency pressure first; an exhausted heap with held work remaining proves impossibility.

```python
from collections import Counter
import heapq

class Solution:
    def reorganizeString(self, s: str) -> str:
        heap = [(-count, character) for character, count in Counter(s).items()]
        heapq.heapify(heap)
        result = []
        previous_count, previous_character = 0, ""
        while heap:
            count, character = heapq.heappop(heap)
            result.append(character)
            if previous_count < 0:
                heapq.heappush(heap, (previous_count, previous_character))
            previous_count, previous_character = count + 1, character
        return "".join(result) if previous_count == 0 else ""
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | s='aaabb' |
| 2 | Emit a,b,a,b,a while the previous character is temporarily held |
| 3 | All counts exhausted; result 'ababa'; 'aaaab' instead fails |

**Complexity:** O(n log sigma) time; O(n+sigma) space including output for alphabet size sigma<=26.

**Edge cases and caveats:** One character, all equal, the exact feasibility boundary max_count<=ceil(n/2) and multiple valid outputs.

---

<a id="p402"></a>

## 65. 402. Remove K Digits (Medium)

[LeetCode description](https://leetcode.com/problems/remove-k-digits/description/) · [Saved source](problems/0402-remove-k-digits/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Remove exactly k digits from a nonnegative decimal string to minimize the resulting number; normalize leading zeros and return '0' if empty.

**Verified constraints:** 1 <= k <= len(num) <=100,000; no initial leading zeros except '0'.

**Intuition, algorithm and correctness:** Maintain a nondecreasing digit stack. A smaller new digit replaces larger earlier digits while deletion budget remains, improving the earliest differing place. Remove any leftover budget from the end, then strip leading zeros.

```python
class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        for digit in num:
            while k and stack and stack[-1] > digit:
                stack.pop()
                k -= 1
            stack.append(digit)
        if k:
            del stack[-k:]
        return "".join(stack).lstrip("0") or "0"
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | num='7652', k=2 |
| 2 | 7 is popped for 6; 6 is popped for 5; budget exhausted |
| 3 | Append 2; stack '52'; return '52' |

**Complexity:** O(n) time; O(n) space.

**Edge cases and caveats:** Remove all, increasing digits, repeated digits and leading zeros after deletions.

---

<a id="p181"></a>

## 66. 181. Employees Earning More Than Their Managers (Easy)

[LeetCode description](https://leetcode.com/problems/employees-earning-more-than-their-managers/description/) · [Saved source](problems/0181-employees-earning-more-than-their-managers/solution.sql) · [Inventory](#inventory)

**Original MySQL solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** From Employee(id,name,salary,managerId), return names of employees paid strictly more than their manager.

**Verified constraints:** Unique employee id; managerId links to another row or is null; result order unspecified.

**Intuition, algorithm and correctness:** Self-join employee to manager by id and filter e.salary>manager.salary. Inner join naturally excludes null or missing managers; equality is not sufficient.

```sql
SELECT e.name AS Employee
FROM Employee AS e
JOIN Employee AS manager ON e.managerId = manager.id
WHERE e.salary > manager.salary;
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | Employee (1,Ari,80,2),(2,Bea,70,NULL),(3,Cam,70,2) |
| 2 | Ari joins Bea and 80>70 |
| 3 | Cam equals manager salary; only Ari returned |

**Complexity:** With manager-id primary-key lookup O(n log n) time and O(n) result space; unindexed join O(n^2), plan-dependent.

**Edge cases and caveats:** Null manager, equal salary, several employees with one manager and duplicate display names.

---

<a id="p1523"></a>

## 67. 1523. Count Odd Numbers in an Interval Range (Easy)

[LeetCode description](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/description/) · [Saved source](problems/1523-count-odd-numbers-in-an-interval-range/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Count odd integers in the inclusive interval [low,high].

**Verified constraints:** 0 <= low <= high <=10^9.

**Intuition, algorithm and correctness:** The number of positive odd values <=high is (high+1)//2; the count strictly below low is low//2. Subtract these prefix counts to include both endpoints without iteration.

```python
class Solution:
    def countOdds(self, low: int, high: int) -> int:
        return (high + 1) // 2 - low // 2
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | low=4, high=9 |
| 2 | Odd prefix through 9 has 5 values; prefix below 4 has 2 |
| 3 | 5-2=3, corresponding to 5,7,9 |

**Complexity:** O(1) time; O(1) space.

**Edge cases and caveats:** Zero boundary, single even/odd value and both endpoint parities.

---

<a id="p260"></a>

## 68. 260. Single Number III (Medium)

[LeetCode description](https://leetcode.com/problems/single-number-iii/description/) · [Saved source](problems/0260-single-number-iii/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Return the two values appearing once when all other values appear twice, in any order.

**Verified constraints:** 2-30,000 signed 32-bit values.

**Intuition, algorithm and correctness:** XOR all values to get a XOR b, which is nonzero. Its lowest set bit differs between the two singletons. XOR only values with that bit; duplicate pairs still cancel, leaving one singleton. XOR with the combined value obtains the other.

```python
class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        combined = 0
        for value in nums:
            combined ^= value
        distinguishing_bit = combined & -combined
        first = 0
        for value in nums:
            if value & distinguishing_bit:
                first ^= value
        return [first, combined ^ first]
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[4,7,4,9]; combined=7 XOR 9=14 |
| 2 | Lowest set bit is 2; selected group cancels pairs and leaves 7 |
| 3 | Other singleton=14 XOR 7=9; return [7,9] |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** Negative values, zero, no duplicate pairs and arbitrary output order; the two singletons must differ.

---

<a id="p57"></a>

## 69. 57. Insert Interval (Medium)

[LeetCode description](https://leetcode.com/problems/insert-interval/description/) · [Saved source](problems/0057-insert-interval/solution.cpp) · [Inventory](#inventory)

**User Accepted C++**, [Dec 19, 2021 17:52](https://leetcode.com/problems/insert-interval/submissions/603998682/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Insert a closed interval into sorted disjoint closed intervals and merge any overlaps.

**Verified constraints:** 0-10,000 intervals; endpoints 0-100,000; new start<=end.

**Intuition, algorithm and correctness:** The archived C++ source first copies intervals starting before the new start, then inserts/merges the new interval. Its second scan starts from outer i=0 because the first loop shadows i: redundant old intervals are reprocessed, but their smaller endpoints cannot change the merged result. Later disjoint intervals append normally.

```cpp
class Solution {
public:
    vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& newInterval) {
        vector<vector<int>> ans;
        int i = 0;
        for(int i = 0; i<intervals.size(); i++){
            if(intervals[i][0] <= newInterval[0]){
                ans.push_back(intervals[i]);
            }
            else break;
        }
        cout<<ans.size();
        if(ans.size() && ans.back()[1] >= newInterval[0]){
                ans[ans.size() - 1][1] = max(newInterval[1], ans.back()[1]);
            }else{
                ans.push_back(newInterval);
        }
        for(int j = i; j<intervals.size(); j++){
            if(ans.back()[1] >= intervals[j][0]){
                ans[ans.size() - 1][1] = max(intervals[j][1], ans.back()[1]);
            }else{
                ans.push_back(intervals[j]);
            }
        }
        return ans;
    }
};
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | intervals=[[1,2],[6,8]], new=[3,7] |
| 2 | Copy [1,2], append [3,7]; second scan repeats [1,2] without changing [3,7] |
| 3 | [6,8] overlaps and extends to [3,8]; output [[1,2],[3,8]] |

**Complexity:** O(n) time with redundant rescan; O(n) output space.

**Edge cases and caveats:** Empty list, insertion before/after all, covering every interval and endpoint contact. Original shadowed variable and cout debug output are retained; no failing correctness case was found.

---

<a id="p387"></a>

## 70. 387. First Unique Character in a String (Easy)

[LeetCode description](https://leetcode.com/problems/first-unique-character-in-a-string/description/) · [Saved source](problems/0387-first-unique-character-in-a-string/solution.java) · [Inventory](#inventory)

**User Accepted Java**, [Nov 02, 2021 10:14](https://leetcode.com/problems/first-unique-character-in-a-string/submissions/580807778/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return the first index of a letter occurring exactly once, or -1.

**Verified constraints:** 1-100,000 lowercase characters.

**Intuition, algorithm and correctness:** The accepted Java code counts each of 26 letters, then scans left-to-right for count==1. Counting establishes uniqueness globally; the second scan chooses the earliest such position.

```java
class Solution {
    public int firstUniqChar(String s) {
        int[] hash = new int[26];
        
        for(int i = 0; i< s.length(); i++){
            char c = s.charAt(i);
            hash[c-'a'] += 1;
        }
        
        for(int i = 0; i< s.length(); i++){
            char c = s.charAt(i);
            if (hash[c-'a'] == 1)
                return i;
        }
        return -1;
    }
}
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | s='ccadadbe' |
| 2 | Counts c=2,a=2,d=2,b=1,e=1 |
| 3 | First singleton is b at index 6; return 6 |

**Complexity:** O(n) time; O(1) space for 26 counters.

**Edge cases and caveats:** All repeated, one character, several singletons and a singleton at the final position.

---

<a id="p258"></a>

## 71. 258. Add Digits (Easy)

[LeetCode description](https://leetcode.com/problems/add-digits/description/) · [Saved source](problems/0258-add-digits/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Repeatedly sum decimal digits until a single digit remains; return it without loops.

**Verified constraints:** 0 <= num <=2^31-1.

**Intuition, algorithm and correctness:** For positive integers, digit sum preserves residue modulo 9 and the final digit lies in 1..9. Therefore 1+(num-1)%9 gives that digit, with zero handled separately.

```python
class Solution:
    def addDigits(self, num: int) -> int:
        return 0 if num == 0 else 1 + (num - 1) % 9
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | num=86 |
| 2 | Ordinary process: 8+6=14, then 1+4=5 |
| 3 | Formula 1+85%9=5; return 5 |

**Complexity:** O(1) time; O(1) space.

**Edge cases and caveats:** Zero, a single digit and positive multiples of nine, whose answer is 9.

---

<a id="p134"></a>

## 72. 134. Gas Station (Medium)

[LeetCode description](https://leetcode.com/problems/gas-station/description/) · [Saved source](problems/0134-gas-station/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Jul 28, 2024 11:13](https://leetcode.com/problems/gas-station/submissions/1335887413/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Find a start station permitting a full clockwise circuit without negative fuel, or -1; tank has unlimited capacity.

**Verified constraints:** 1-100,000 gas/cost entries in [0,10,000]; any existing answer is unique.

**Intuition, algorithm and correctness:** If total gas<total cost, no route is possible. Otherwise scan net gains. Whenever a candidate prefix loses fuel, every start within that prefix also fails by its earlier nonnegative prefix balances; discard all of them and reset after the failure.

```python
class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        
        fuel_remaining = 0
        start = 0

        for i in range(len(gas)):
            fuel_remaining += gas[i] - cost[i]
            if(fuel_remaining < 0):
                start = i + 1
                fuel_remaining = 0
        return start
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | gas=[1,5,2], cost=[3,2,3]; total gain=0 |
| 2 | Start 0 loses 2; reset to 1 with zero fuel |
| 3 | Station 1 gains 3, then 2 loses 1, then 0 loses 2; start 1 works |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** Impossible total, one station, zero values and failure late in the scan. Validator permits any valid start in non-unique supplemental cases.

---

<a id="p200"></a>

## 73. 200. Number of Islands (Medium)

[LeetCode description](https://leetcode.com/problems/number-of-islands/description/) · [Saved source](problems/0200-number-of-islands/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Aug 28, 2026 18:36](https://leetcode.com/problems/number-of-islands/submissions/2122890877/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Count connected land components in a rectangular grid, with horizontal/vertical adjacency only.

**Verified constraints:** 1-300 rows/columns; cells '0' or '1'.

**Intuition, algorithm and correctness:** Recursive DFS marks visited land with '#'. The outer scan starts a DFS at every cell; only an unmarked land start returns one. All land in that component is marked, so each island is counted once.

```python
class Solution:

    def findIsland(self, grid, r, c):
        if grid[r][c] == '0' or grid[r][c] == '#':
            return 0

        grid[r][c] = '#'

        directions = [(r-1, c), (r+1, c), (r, c+1), (r, c-1)]

        for direction in directions:
            if 0 <= direction[0] < len(grid) and 0 <= direction[1] < len(grid[0]):
                self.findIsland(grid, direction[0], direction[1])
        return 1

    def numIslands(self, grid: List[List[str]]) -> int:
        row = len(grid)
        col = len(grid[0])

        count = 0
        for r in range(row):
            for c in range(col):
                count += self.findIsland(grid, r, c)
        return count
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | grid=['110','010','001'] |
| 2 | DFS from (0,0) marks (0,1),(1,1); count 1 |
| 3 | Bottom-right land starts another DFS; total 2 |

**Complexity:** O(rows*cols) time; O(rows*cols) worst recursion space; input grid is mutated.

**Edge cases and caveats:** All water/land, diagonal separation and narrow snakes. The harness raises recursion limit for 90,000-cell stress tests; production iterative DFS avoids this environment dependency.

---

<a id="p167"></a>

## 74. 167. Two Sum II - Input Array Is Sorted (Medium)

[LeetCode description](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/description/) · [Saved source](problems/0167-two-sum-ii-input-array-is-sorted/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Jul 21, 2024 16:47](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/submissions/1328370353/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return one-based indices of two distinct positions summing to target in a sorted array, using constant extra space.

**Verified constraints:** 2-30,000 values and target in [-1000,1000]; exactly one solution.

**Intuition, algorithm and correctness:** Two pointers examine the endpoint sum. If too large, discard the right endpoint; if too small, discard the left. Sorted order proves the discarded endpoint cannot pair with a remaining endpoint to meet target.

```python
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers) - 1
        while(i < j):
            sum = numbers[i] + numbers[j]
            if(sum == target):
                return [i+1, j+1]
            elif (sum > target):
                j -= 1
            else:
                i += 1
        return [i, j]
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | numbers=[1,4,6,8], target=10 |
| 2 | 1+8=9: move left; 4+8=12: move right |
| 3 | 4+6=10; return one-based [2,3] |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** Duplicate values at different indices, negatives, two elements and endpoint solution; fallback unreachable for valid inputs.

---

<a id="p207"></a>

## 75. 207. Course Schedule (Medium)

[LeetCode description](https://leetcode.com/problems/course-schedule/description/) · [Saved source](problems/0207-course-schedule/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Sep 25, 2026 00:00](https://leetcode.com/problems/course-schedule/submissions/2152343572/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Decide whether all courses can be completed when each prerequisite [a,b] means b must precede a.

**Verified constraints:** 1-2000 courses; at most 5000 unique pairs of valid course ids.

**Intuition, algorithm and correctness:** BFS topological sort (Kahn): indegree counts unfinished prerequisites; queue starts with zero-indegree courses. Removing one decrements its dependents, enqueueing those reaching zero. All courses are processed exactly when the graph has no directed cycle.

```python
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        indegree = [0]*numCourses
        adj_list = [[] for _ in range(numCourses)]


        for p in prerequisites:
            indegree[p[0]] += 1
            adj_list[p[1]].append(p[0])
        
        q = Deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        count = 0
        while len(q):
            node = q.popleft()
            count += 1
            for item in adj_list[node]:
                indegree[item] -= 1
                if indegree[item] == 0:
                    q.append(item)
        return count == numCourses
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | numCourses=3, prerequisites=[[1,0],[2,1]] |
| 2 | Indegrees [0,1,1]; queue begins [0], then releases 1 |
| 3 | Processing 1 releases 2; count=3, return True |

**Complexity:** O(V+E) time and space.

**Edge cases and caveats:** No edges, disconnected courses, self-cycle and a cycle in a disconnected component. Judge-supplied Deque is provided by the harness as collections.deque.

---

<a id="p1512"></a>

## 76. 1512. Number of Good Pairs (Easy)

[LeetCode description](https://leetcode.com/problems/number-of-good-pairs/description/) · [Saved source](problems/1512-number-of-good-pairs/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Count pairs of distinct positions i<j holding equal values.

**Verified constraints:** 1-100 values in [1,100].

**Intuition, algorithm and correctness:** Track prior occurrence counts. Each new occurrence creates one pair with every earlier equal occurrence, so add counts[value] before incrementing. Every pair is counted exactly when its later index arrives.

```python
from collections import Counter

class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        counts = Counter()
        pairs = 0
        for value in nums:
            pairs += counts[value]
            counts[value] += 1
        return pairs
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[4,7,4,4] |
| 2 | First 4 and 7 add zero; second 4 adds one |
| 3 | Third 4 adds two; total 3 pairs |

**Complexity:** O(n) time; O(u) space, u<=100.

**Edge cases and caveats:** All unique, all equal, one element and interleaved duplicates.

---

<a id="p23"></a>

## 77. 23. Merge k Sorted Lists (Hard)

[LeetCode description](https://leetcode.com/problems/merge-k-sorted-lists/description/) · [Saved source](problems/0023-merge-k-sorted-lists/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Dec 06, 2025 14:08](https://leetcode.com/problems/merge-k-sorted-lists/submissions/1848181963/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Merge k sorted linked lists into one sorted list by reusing their nodes.

**Verified constraints:** 0-10,000 lists; <=500 nodes each, <=10,000 total nodes; values [-10,000,10,000].

**Intuition, algorithm and correctness:** Heap entries are [head value,list index], not node objects, so ties remain comparable. Pop the smallest head, splice that node to the tail, advance that list's head and push its successor. Each heap head bounds all later values in that list.

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        heap = []
        for (index, node) in enumerate(lists):
            if node:
                heapq.heappush(heap, [node.val, index])
        
        ans = ListNode()
        temp = ans
        while len(heap):
            val, index = heapq.heappop(heap)
            ans.next = lists[index]
            ans = ans.next
            nextNode = lists[index].next
            lists[index] = nextNode
            if nextNode:
                heapq.heappush(heap, [nextNode.val, index])
        return temp.next
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | Lists [1,6], [2,5], [] |
| 2 | Heap selects original nodes 1,2,5 in that order |
| 3 | Remaining node 6 attaches; result [1,2,5,6] |

**Complexity:** O(N log(k+1)+k) time; O(k) heap space.

**Edge cases and caveats:** No lists, empty lists, tied values and one list. Input head array is advanced; node identity and cycles are validated.

---

<a id="p199"></a>

## 78. 199. Binary Tree Right Side View (Medium)

[LeetCode description](https://leetcode.com/problems/binary-tree-right-side-view/description/) · [Saved source](problems/0199-binary-tree-right-side-view/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Dec 05, 2021 17:37](https://leetcode.com/problems/binary-tree-right-side-view/submissions/597291097/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return the visible rightmost value at every depth, top to bottom.

**Verified constraints:** 0-100 nodes; values [-100,100].

**Intuition, algorithm and correctness:** Right-first recursive DFS records a value only when depth equals current result length. The first node reached at each depth is rightmost because right subtrees are explored before left; left nodes fill only depths not reached on the right.

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideViewHelper(self, root, right_view, startlevel):
        if(not root):
            return
        if(startlevel == len(right_view)):
            right_view.append(root.val)
        
        self.rightSideViewHelper(root.right, right_view, startlevel+1)
        self.rightSideViewHelper(root.left, right_view, startlevel+1)
        
        
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        right_view = []
        self.rightSideViewHelper(root, right_view, 0)
        return right_view
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | Root 4, left 2 with left 1, right 8 |
| 2 | Visit 4 then 8: result [4,8] |
| 3 | Right subtree has no depth 2; left descendant 1 fills it: [4,8,1] |

**Complexity:** O(n) time; O(h) recursion space excluding output.

**Edge cases and caveats:** Empty tree, right-only, left-only and a deeper left branch hidden only at shallower levels.

---

<a id="p1251"></a>

## 79. 1251. Average Selling Price (Easy)

[LeetCode description](https://leetcode.com/problems/average-selling-price/description/) · [Saved source](problems/1251-average-selling-price/solution.sql) · [Inventory](#inventory)

**Original MySQL solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Compute weighted average selling price per product from Prices periods and UnitsSold purchases; round to two decimals and return zero for unsold products.

**Verified constraints:** Price periods for a product do not overlap; (product_id,start_date,end_date) is unique; purchase rows may repeat.

**Intuition, algorithm and correctness:** Left-join sales to their matching inclusive date interval. Divide total revenue by total units, not number of purchase rows. NULLIF avoids zero division and COALESCE preserves unsold products with zero. Repeated purchases remain part of the totals.

```sql
SELECT p.product_id,
       COALESCE(ROUND(1.0 * SUM(p.price * u.units) / NULLIF(SUM(u.units), 0), 2), 0) AS average_price
FROM Prices AS p
LEFT JOIN UnitsSold AS u
  ON p.product_id = u.product_id
 AND u.purchase_date BETWEEN p.start_date AND p.end_date
GROUP BY p.product_id;
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | Product 4 costs 3 in January and 7 in February; sales 2 and 1 units |
| 2 | Revenue=3*2+7*1=13, units=3 |
| 3 | ROUND(13/3,2)=4.33; product 8 without sales yields 0 |

**Complexity:** Indexed interval join plan-dependent, typically O(P log U+J); unindexed O(P*U); O(J) intermediate/result space.

**Edge cases and caveats:** No sales, duplicate purchase rows, period endpoints, different unit counts and zero denominator.

---

<a id="p32"></a>

## 80. 32. Longest Valid Parentheses (Hard)

[LeetCode description](https://leetcode.com/problems/longest-valid-parentheses/description/) · [Saved source](problems/0032-longest-valid-parentheses/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Find the length of the longest contiguous ordinary balanced-parentheses substring.

**Verified constraints:** 0-30,000 '(' or ')' characters.

**Intuition, algorithm and correctness:** A stack holds unmatched opening indices and a base index for the last invalid close. Matching a close pops; if the stack becomes empty, reset its base to that close. Otherwise current index-stack.top is the valid suffix length; maximize it.

```python
class Solution:
    def longestValidParentheses(self, s: str) -> int:
        stack = [-1]
        longest = 0
        for index, character in enumerate(s):
            if character == "(":
                stack.append(index)
            else:
                stack.pop()
                if not stack:
                    stack.append(index)
                else:
                    longest = max(longest, index - stack[-1])
        return longest
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | s='()(()'; stack starts [-1] |
| 2 | At index 1, matched length=2; later opens at 2,3 |
| 3 | Close at 4 pops 3, suffix length=2; longest remains 2 |

**Complexity:** O(n) time; O(n) space.

**Edge cases and caveats:** Empty string, all unmatched, nested matches, concatenated matches and an unmatched opener splitting valid regions.

---

<a id="p1661"></a>

## 81. 1661. Average Time of Process per Machine (Easy)

[LeetCode description](https://leetcode.com/problems/average-time-of-process-per-machine/description/) · [Saved source](problems/1661-average-time-of-process-per-machine/solution.sql) · [Inventory](#inventory)

**Original MySQL solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Return each machine's mean process duration, rounded to three decimals, from start/end activity rows.

**Verified constraints:** Unique (machine_id,process_id,activity_type); each process has exactly one start/end; start<=end.

**Intuition, algorithm and correctness:** Join start and end on both machine and process ids, restricted to opposite activity types. Average end-start per machine. Matching both keys prevents multiplying durations across distinct machines or processes.

```sql
SELECT starts.machine_id,
       ROUND(AVG(ends.timestamp - starts.timestamp), 3) AS processing_time
FROM Activity AS starts
JOIN Activity AS ends
  ON starts.machine_id = ends.machine_id
 AND starts.process_id = ends.process_id
 AND starts.activity_type = 'start'
 AND ends.activity_type = 'end'
GROUP BY starts.machine_id;
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | Machine 4 processes (1,start=1,end=3.5),(2,start=4,end=5) |
| 2 | Durations are 2.5 and 1 |
| 3 | Average 1.75; output (4,1.750) |

**Complexity:** Indexed key joins O(A log A) time, O(A) result/intermediate space; unindexed O(A^2), plan-dependent.

**Edge cases and caveats:** Zero-duration process, repeated process ids across machines, several processes and rounding.

---

<a id="p17"></a>

## 82. 17. Letter Combinations of a Phone Number (Medium)

[LeetCode description](https://leetcode.com/problems/letter-combinations-of-a-phone-number/description/) · [Saved source](problems/0017-letter-combinations-of-a-phone-number/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Mar 01, 2022 14:29](https://leetcode.com/problems/letter-combinations-of-a-phone-number/submissions/651148031/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Generate all letter strings represented by phone-keypad digits, one letter per digit; order unspecified.

**Verified constraints:** Current description: 1-4 digits, each in '2'..'9'.

**Intuition, algorithm and correctness:** DFS backtracking appends each possible letter at the next digit, recurses and pops. At depth len(digits), copy the joined path. Each Cartesian-product choice appears exactly once. Archived class mapping and self.res remain unchanged.

```python
class Solution:
    hashmap = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
    
    def __init__(self):
        self.res = []
    
    def combinationshelpers(self, digits, index, output):
        if len(digits) == index:
            self.res.append(''.join(output)) if output else None
            return
        
        for a in self.hashmap.get(digits[index]):
            output.append(a)
            self.combinationshelpers(digits, index+1, output)
            output.pop()
        return
        
    def letterCombinations(self, digits: str) -> List[str]:
        
        self.combinationshelpers(digits, 0, [])
        return self.res
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | digits='24' |
| 2 | Choose a then g,h,i: ag,ah,ai |
| 3 | Repeat for b and c: bg,bh,bi,cg,ch,ci; nine strings |

**Complexity:** O(d*4^d) time/output space; O(d) recursion/path space excluding results.

**Edge cases and caveats:** Digits 7/9 have four choices. Empty digits are only a supplemental old-interface case; use a fresh instance because self.res is not reset.

---

<a id="p4067"></a>

## 83. 4067. Longest Subarray With Restricted Pair Sums (Medium)

[LeetCode description](https://leetcode.com/problems/longest-subarray-with-restricted-pair-sums/description/) · [Saved source](problems/4067-longest-subarray-with-restricted-pair-sums/solution.py) · [Inventory](#inventory)

**Original Python3 solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Return the longest contiguous subarray containing no three distinct indices where two values sum to the third.

**Verified constraints:** 1-1000 positive values in [1,500]; equal values at different indices still count separately.

**Intuition, algorithm and correctness:** Sliding boundary with latest and second-latest occurrence indices. On each new value x, enumerate prior a+b=x pairs and prior a+x=b pairs. To exclude a pair at i,j, move left past min(i,j); the most recent occurrences maximize that necessary boundary. For a==b use the second-latest index to enforce distinctness. Earlier triples were already excluded, so only triples involving the new index matter.

```python
class Solution:
    def maxSubarray(self, nums: list[int]) -> int:
        limit = 500
        latest, second_latest = [-1] * (limit + 1), [-1] * (limit + 1)
        left, longest = 0, 0
        for right, value in enumerate(nums):
            # The new value can be either the sum or an addend of a forbidden triple.
            for a in range(1, value // 2 + 1):
                b = value - a
                pair_start = second_latest[a] if a == b else min(latest[a], latest[b])
                left = max(left, pair_start + 1)
            for a in range(1, limit - value + 1):
                pair_start = min(latest[a], latest[a + value])
                left = max(left, pair_start + 1)
            second_latest[value], latest[value] = latest[value], right
            longest = max(longest, right - left + 1)
        return longest
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[1,4,5,4]; left=0 |
| 2 | At 5, latest 1 and 4 form 1+4=5; left becomes 1 |
| 3 | At final 4, old 1 is outside window; [4,5,4] is valid, longest=3 |

**Complexity:** O(n*V) time; O(V) space with V=500.

**Edge cases and caveats:** Repeated addends [2,2,4], permutations of the sum's position, all equal positives and singleton. Method is maxSubarray, verified from the actual editor stub, not inferred from title.

---

<a id="p189"></a>

## 84. 189. Rotate Array (Medium)

[LeetCode description](https://leetcode.com/problems/rotate-array/description/) · [Saved source](problems/0189-rotate-array/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Jul 16, 2024 19:55](https://leetcode.com/problems/rotate-array/submissions/1323014427/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Rotate a nonempty array right by k positions in place.

**Verified constraints:** 1-100,000 signed 32-bit entries; 0 <= k <=100,000.

**Intuition, algorithm and correctness:** Reduce k modulo n. Reverse the first n-k entries, reverse the last k entries, then reverse the whole array. Reversing both blocks and then their concatenation swaps their positions while restoring each block's internal order.

```python
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # reverse first part, reverse second part, reverse whole array
      
        l = len(nums)
        k = k % l
        firstpart = l - k
        i,j = 0,firstpart - 1

        # reverse first part
        while(i<=j):
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1
        print(nums)

        i, j = firstpart, l - 1
        # reverse second part
        while (i <= j):
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1
        print(nums)
        
        i,j = 0, l -1
        # reverse whole array
        while (i <= j):
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1
        print(nums)
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[1,2,3,4,5], k=2 |
| 2 | Reverse blocks: [3,2,1,5,4] |
| 3 | Reverse whole array: [4,5,1,2,3] |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** k=0, k>=n, one element and negative values. The archived three debug prints are preserved.

---

<a id="p70"></a>

## 85. 70. Climbing Stairs (Easy)

[LeetCode description](https://leetcode.com/problems/climbing-stairs/description/) · [Saved source](problems/0070-climbing-stairs/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Feb 11, 2022 01:46](https://leetcode.com/problems/climbing-stairs/submissions/638822117/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Count ways to climb n stairs using steps of size one or two.

**Verified constraints:** 1 <= n <=45.

**Intuition, algorithm and correctness:** Bottom-up DP uses the recurrence ways[i]=ways[i-1]+ways[i-2], splitting paths by final step. Saved code returns bases 1 and 2, then rolls secondLast and Last forward without an array.

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        if( n== 0 or n == 1 or n == 2):
            return n
        
        secondLast = 1
        Last = 2
        current = 0
        for i in range(n-2):
            current = secondLast + Last
            secondLast = Last
            Last = current
        return current
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | n=4; secondLast=1, Last=2 |
| 2 | First iteration produces 3, shifting state to 2,3 |
| 3 | Second produces 5; return 5 |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** n=1, n=2 and n=45; source's n=0 behavior is outside the current contract.

---

<a id="p184"></a>

## 86. 184. Department Highest Salary (Medium)

[LeetCode description](https://leetcode.com/problems/department-highest-salary/description/) · [Saved source](problems/0184-department-highest-salary/solution.sql) · [Inventory](#inventory)

**Original MySQL solution** written for this collection. Submission history was accessible; no Accepted entry was found.

**Contract (original paraphrase):** Return every employee tied for highest salary in each department, with columns Department, Employee and Salary.

**Verified constraints:** Employee has unique id and departmentId referencing Department(id,name); department names are nonnull.

**Intuition, algorithm and correctness:** Group employees by department to compute maximum salary, join that maximum back to all matching employee rows, and join department names. Equality retains every tie, unlike selecting one row per group.

```sql
SELECT d.name AS Department, e.name AS Employee, e.salary AS Salary
FROM Employee AS e
JOIN Department AS d ON d.id = e.departmentId
JOIN (
    SELECT departmentId, MAX(salary) AS max_salary
    FROM Employee
    GROUP BY departmentId
) AS maximum
  ON maximum.departmentId = e.departmentId
 AND maximum.max_salary = e.salary;
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | Dept (4,Ops); employees Ari=80, Bea=80, Cam=70 in dept 4 |
| 2 | Grouped maximum is 80 |
| 3 | Both Ari and Bea join the maximum; Cam is excluded |

**Complexity:** O(E log E+E log D) with indexed/grouped execution; O(E+D) working space, plan-dependent.

**Edge cases and caveats:** Salary ties, departments without employees, same employee names and several departments; order unspecified.

---

<a id="p53"></a>

## 87. 53. Maximum Subarray (Medium)

[LeetCode description](https://leetcode.com/problems/maximum-subarray/description/) · [Saved source](problems/0053-maximum-subarray/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Sep 23, 2026 09:10](https://leetcode.com/problems/maximum-subarray/submissions/2150378122/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return the largest sum of any nonempty contiguous subarray.

**Verified constraints:** 1-100,000 values in [-10,000,10,000].

**Intuition, algorithm and correctness:** Bottom-up rolling DP (Kadane): accumulate a candidate suffix, update maxSum before resetting a negative currentSum to zero. A negative prefix can only hurt future extensions, so discarding it loses no optimum. Updating first preserves all-negative answers.

```python
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxSum = float('-inf')
        currentSum = 0

        for n in nums:
            currentSum += n
            maxSum = max(maxSum, currentSum)

            if (currentSum < 0):
                currentSum = 0
        return maxSum
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | nums=[-4,6,-2,5,-9] |
| 2 | Discard -4; candidate 6 then 4 then 9; best=9 |
| 3 | Final candidate reaches 0; return 9 from [6,-2,5] |

**Complexity:** O(n) time; O(1) space.

**Edge cases and caveats:** All negative, one value, zeros and best subarray ending before the array end.

---

<a id="p867"></a>

## 88. 867. Transpose Matrix (Easy)

[LeetCode description](https://leetcode.com/problems/transpose-matrix/description/) · [Saved source](problems/0867-transpose-matrix/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Sep 30, 2021 00:26](https://leetcode.com/problems/transpose-matrix/submissions/563085428/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Return the transpose of a rectangular matrix, swapping rows and columns into a new matrix.

**Verified constraints:** 1-1000 rows/columns; total cells <=100,000; values [-10^9,10^9].

**Intuition, algorithm and correctness:** For each original column, collect that column's entries across all rows into one output row. Output[c][r]=input[r][c], exactly the transpose mapping.

```python
class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        result = []
        for c in range(len(matrix[0])):
            oneData = []
            for r in range(len(matrix)):
                oneData.append(matrix[r][c])
            result.append(oneData)       
        return result
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | matrix=[[2,5,8],[1,4,7]] |
| 2 | Collect column 0 as [2,1], column 1 as [5,4] |
| 3 | Collect column 2 as [8,7]; output [[2,1],[5,4],[8,7]] |

**Complexity:** O(rows*cols) time/output space; O(1) auxiliary beyond output.

**Edge cases and caveats:** One row, one column, nonsquare matrix and negative values; input is not mutated.

---

<a id="p394"></a>

## 89. 394. Decode String (Medium)

[LeetCode description](https://leetcode.com/problems/decode-string/description/) · [Saved source](problems/0394-decode-string/solution.py) · [Inventory](#inventory)

**User Accepted Python3**, [Nov 29, 2026 09:43](https://leetcode.com/problems/decode-string/submissions/2205561175/). Preserved source; historical acceptance is not a new judge run.

**Contract (original paraphrase):** Decode nested repetition expressions k[encoded], retaining ordinary lowercase letters.

**Verified constraints:** Encoded length 1-30; valid brackets; repeat counts 1-300; decoded length bounded by 100,000.

**Intuition, algorithm and correctness:** The archived character stack collects text until ']'. Pop characters to '[', then pop preceding digits to form the repeat count, and push the decoded fragment in correct order k times. Resolving innermost brackets first is equivalent to evaluating the nesting tree bottom-up.

```python
class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for i in range(len(s)):
            if s[i] == "]":
                decoded_string = []
                # get the encoded string
                while stack[-1] != "[":
                    decoded_string.append(stack.pop())
                # pop [ from the stack
                stack.pop()
                base = 1
                k = 0
                # get the number k
                while stack and stack[-1].isdigit():
                    k = k + int(stack.pop()) * base
                    base *= 10
                # decode k[decodedString], by pushing decodedString k times into stack
                while k != 0:
                    for j in range(len(decoded_string) - 1, -1, -1):
                        stack.append(decoded_string[j])
                    k -= 1
            # push the current character to stack
            else:
                stack.append(s[i])

        # get the result from stack
        return "".join(stack)
```

**Dry run (custom example):**

| Step | State / decision |
| --- | --- |
| 1 | s='2[x3[y]]' |
| 2 | Inner 3[y] expands to yyy; stack now holds 2[xyyy |
| 3 | Outer repetition expands xyyy twice; result 'xyyyxyyy' |

**Complexity:** O(encoded length + sum of expanded lengths at every nesting level) time; O(encoded+decoded length) space, not strictly O(final output) time.

**Edge cases and caveats:** Multidigit repeats, literal suffixes, nested groups and no brackets. Inner decoded text may be copied again at every outer level.
