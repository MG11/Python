class Solution {
public:
    int getnext(int n){
        int sum = 0;
        while(n){
            int x = n%10;
            n = n/10;
            sum += x*x;
        }
        return sum;
    }
    bool isHappy(int n) {
        int slow = n;
        int fast = getnext(n);
        while(slow != 1 && fast != slow){
            slow = getnext(slow);
            fast = getnext(getnext(fast));
        }
        return fast == 1;
    }
};

/*
## Problem

Determine whether repeatedly replacing a number with the sum of the squares
of its digits eventually reaches `1`.

## Algorithm

Use Floyd's cycle detection:

- `slow` advances one squared-digit step.
- `fast` advances two steps.
- The loop stops when `slow` becomes `1` or both pointers meet.

If a cycle exists, it can never reach `1`.

## Complexity

- Time: `O(log n)` expected
- Space: `O(1)`

## Dry Run: `n = 19`

Initial state: `slow = 19`, `fast = getnext(19) = 82`.

| Step | `slow` | `fast` |
|---:|---:|---:|
| Start | `19` | `82` |
| Next | `82` | `getnext(getnext(82)) = 100` |
| Next | `68` | `1` |
| Stop | `slow != 1` | `fast == 1` |

Final result: `true`.

## Example

`19 -> 82 -> 68 -> 100 -> 1`, so `19` is happy.

## Edge Cases

- `1` is happy.
- `2` enters a cycle and is not happy.
*/
