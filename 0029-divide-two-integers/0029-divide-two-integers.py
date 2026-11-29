class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        negative = (dividend < 0) != (divisor < 0)
        remaining = abs(dividend)
        block = abs(divisor)
        copies = 1
        blocks = []

        while block <= remaining:
            blocks.append((block, copies))
            block += block
            copies += copies

        quotient = 0
        for block, copies in reversed(blocks):
            if block <= remaining:
                remaining -= block
                quotient += copies

        if negative:
            quotient = -quotient

        return min(quotient, 2_147_483_647)