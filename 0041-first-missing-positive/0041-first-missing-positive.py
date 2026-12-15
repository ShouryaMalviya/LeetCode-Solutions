from typing import List

class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        
        # Place each positive integer x (in range 1 to n) at index x - 1
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                correct_idx = nums[i] - 1
                nums[i], nums[correct_idx] = nums[correct_idx], nums[i]
                
        # Find the first index that does not hold its corresponding value
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
                
        # All integers from 1 to n are present
        return n + 1