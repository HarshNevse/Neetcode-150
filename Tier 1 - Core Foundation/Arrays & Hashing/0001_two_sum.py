# Two Sum (LeetCode 1, Easy)
# https://leetcode.com/problems/two-sum/
# Pattern: Arrays and hashing
# What gave it away: i needed to keep track of both indexes and values and query a data structure by the numbers to find sum and return indexes, so storing the numbers by indexes made sense in a dict
# Time O(n), space O(n)
#
# History
#   2026-12-25  solved in 7 min
#   2026-12-26  redo 1 passed in 3 min

from typing import List, Optional


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} # {numbers : indexes}

        for i in range(len(nums)):  # nums[i]+nums[j] = target -> nums[j] = target - nums[i]
            if target - nums[i] in seen:
                return [i, seen[target-nums[i]]]
            seen[nums[i]] = i
