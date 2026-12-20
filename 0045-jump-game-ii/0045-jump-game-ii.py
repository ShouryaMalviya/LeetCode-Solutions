from typing import List


class Solution:

  def jump(self, nums: List[int]) -> int:
    jumps = 0
    current_end = 0
    farthest = 0

    # We stop at len(nums) - 1 because once we reach or pass it, no more jumps are needed.
    for i in range(len(nums) - 1):
      # Track the farthest index reachable from the current window
      farthest = max(farthest, i + nums[i])

      # When we reach the end of the current jump's range, we must take another jump
      if i == current_end:
        jumps += 1
        current_end = farthest

        # Early exit if we can already reach the end
        if current_end >= len(nums) - 1:
          break

    return jumps