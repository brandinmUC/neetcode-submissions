class Solution:
    def getSum(self, a: int, b: int) -> int:
        # 0011 ^ 0000 = 0011 -> 0010
        # 0011 ^ 0011 = 0000 (0110)
        # 1010 + 1010 = 0001 0100

        # >>
        # <<
        # ~
        # &
        # ^
        # |
        mask = 0xFFFFFFFF
        max_int = 0x7FFFFFFF

        while b != 0:
            carry = (a & b) << 1
            a = (a ^ b) & mask
            b = carry

        return a if a <= max_int else ~(a ^ mask)