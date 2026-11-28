class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        # 32-bit signed integer limits
        INT_MAX = 2**31 - 1
        INT_MIN = -(2**31)

        # Edge case: overflow occurs only when dividing INT_MIN by -1
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        # Determine the sign of the result using XOR
        is_negative = (dividend < 0) ^ (divisor < 0)

        # Work with positive magnitudes
        a, b = abs(dividend), abs(divisor)
        quotient = 0

        # Subtract the largest doubled multiples of divisor
        while a >= b:
            temp_divisor = b
            multiple = 1
            while a >= (temp_divisor << 1):
                temp_divisor <<= 1
                multiple <<= 1
            
            a -= temp_divisor
            quotient += multiple

        return -quotient if is_negative else quotient