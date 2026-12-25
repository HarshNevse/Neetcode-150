# Contains Duplicate (LeetCode 217, Easy)
# https://leetcode.com/problems/contains-duplicate/
# Pattern: Arrays and hashing
# What gave it away: i needed to know if i'd seen a value before so used a set
# Time O(n), space O(1)
#
# History
#   2026-12-23  solved in 1 min
#   2026-12-23  extra practice, 1 min
#   2026-12-25  redo 1 passed in 1 min

from typing import List, Optional


class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)

        return False
