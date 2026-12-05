from typing import List

class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def findBound(isFirst: bool) -> int:
            left, right = 0, len(nums) - 1
            bound = -1
            
            while left <= right:
                mid = left + (right - left) // 2
                
                if nums[mid] == target:
                    bound = mid
                    if isFirst:
                        # Keep searching the left half for an earlier occurrence
                        right = mid - 1
                    else:
                        # Keep searching the right half for a later occurrence
                        left = mid + 1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
                    
            return bound

        first = findBound(isFirst=True)
        # Optimization: if target doesn't exist, no need to run the second search
        if first == -1:
            return [-1, -1]
            
        last = findBound(isFirst=False)
        return [first, last]