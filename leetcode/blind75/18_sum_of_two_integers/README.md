# Sum of Two Integers

### Description

- Given two integers `a` and `b`, return the sum of the two integers without using the operators `+` and `-`.

### Summary

- Simulate binary addition using bitwise operations:
  - **XOR (`^`)**: Computes the bitwise sum without any carry ($0 \oplus 0 = 0$, $1 \oplus 0 = 1$, $0 \oplus 1 = 1$, $1 \oplus 1 = 0$).
  - **AND (`&`) followed by Left Shift (`<< 1`)**: Computes the carry bits to be added to the next higher significant bit position.
- In Python, integers have arbitrary precision (no 32-bit overflow), so negative numbers have infinite leading ones. We use a 32-bit mask (`0xFFFFFFFF`) to constrain values to 32 bits, and convert values greater than `0x7FFFFFFF` back to standard Python negative integers at the end.

#### Example 1

```
Input: a = 1, b = 2
Output: 3
```

#### Example 2

```
Input: a = 2, b = 3
Output: 5
```

### Constraints

- $-1000 \le a, b \le 1000$

### Notes

- Traditional addition is composed of two operations:
  1. Adding bits without carrying: `a ^ b`
  2. Calculating carry: `(a & b) << 1`
- We repeat these steps until there is no carry left (`b == 0`).
- Because Python does not have fixed 32-bit signed integers, negative numbers don't wrap around at 32 bits. To handle negative inputs properly:
  - Mask all values with `mask = 0xFFFFFFFF` (ensures results stay within 32 bits).
  - If the final result `a` exceeds `0x7FFFFFFF` ($2^{31} - 1$), the sign bit is set, indicating a negative two's complement value. We convert it to a Python negative integer using `~(a ^ mask)`.

```python
class Solution:
    def sum_of_two_integers(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        max_int = 0x7FFFFFFF

        while b != 0:
            carry = ((a & b) << 1) & mask
            a = (a ^ b) & mask
            b = carry

        return a if a <= max_int else ~(a ^ mask)

    # LeetCode method alias
    getSum = sum_of_two_integers
```

- **Time Complexity:** $O(1)$ — Since we operate on fixed 32-bit integers, the loop runs at most 32 times.
- **Space Complexity:** $O(1)$ — Requires only a few variables for bitwise manipulation.

### [Link to leetcode](https://leetcode.com/problems/sum-of-two-integers/description/)
