# Contains Duplicate (LeetCode 217, Easy)
# https://leetcode.com/problems/contains-duplicate/
# Pattern: Arrays and hashing
# What gave it away: again submitting
# Time O(n), space O(n)
#
# History
#   2026-12-23  solved in 1 min
#   2026-12-23  extra practice, 1 min

from typing import List, Optional


class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)
        return False
