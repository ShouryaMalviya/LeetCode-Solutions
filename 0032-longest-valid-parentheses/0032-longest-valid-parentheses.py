class Solution:
    def longestValidParentheses(self, s: str) -> int:
        # Initialize stack with -1 as a base index for length calculation
        stack = [-1]
        max_len = 0
        
        for i, char in enumerate(s):
            if char == '(':
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    # Current ')' has no matching '(', update the base index
                    stack.append(i)
                else:
                    # Calculate length from the last unmatched index
                    max_len = max(max_len, i - stack[-1])
                    
        return max_len