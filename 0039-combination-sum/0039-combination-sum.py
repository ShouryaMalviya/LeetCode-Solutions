from typing import List


class Solution:

  def combinationSum(
      self, candidates: List[int], target: int
  ) -> List[List[int]]:
    results = []
    # Sorting enables early pruning when a candidate exceeds the remaining target
    candidates.sort()

    def backtrack(remaining: int, start_index: int, path: List[int]):
      if remaining == 0:
        results.append(list(path))
        return

      for i in range(start_index, len(candidates)):
        num = candidates[i]

        # Since the array is sorted, no subsequent number can fit
        if num > remaining:
          break

        path.append(num)
        # Pass `i` (not `i + 1`) because the same number can be reused
        backtrack(remaining - num, i, path)
        path.pop()  # Backtrack to explore the next candidate

    backtrack(target, 0, [])
    return results