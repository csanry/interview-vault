class Solution:
    def sum_of_two_integers(self, a: int, b: int) -> int:
        # 32-bit integer boundary masks:
        # Python integers have arbitrary precision (they don't naturally overflow at 32 bits).
        # We use a 32-bit mask to simulate 32-bit signed integer behavior and prevent
        # infinite loops when handling negative numbers.
        mask = 0xFFFFFFFF  # hexadecimal representation of 32 bits of 1s (0b1111...1111)
        max_int = (
            0x7FFFFFFF  # Maximum positive 32-bit signed int (2^31 - 1 = 2147483647)
        )

        while b != 0:
            # 1. Carry: AND finds positions where both bits are 1 (1 + 1 produces a carry).
            # Left shifting by 1 moves the carry into the next higher bit position.
            carry = ((a & b) << 1) & mask

            # 2. Sum without carry: XOR adds bits without carrying (0+0=0, 1+0=1, 0+1=1, 1+1=0).
            a = (a ^ b) & mask

            # 3. Propagate the carry into 'b' for the next addition iteration
            b = carry

        # If 'a' <= max_int, the 31st sign bit is 0, so it is a positive integer (or zero).
        # If 'a' > max_int, the 31st sign bit is 1, indicating a negative two's complement value.
        # ~(a ^ mask) inverts the lower 32 bits and applies bitwise NOT to restore Python's signed representation.
        return a if a <= max_int else ~(a ^ mask)

    # LeetCode method alias
    getSum = sum_of_two_integers
