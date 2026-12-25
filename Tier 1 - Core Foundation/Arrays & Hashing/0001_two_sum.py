# Two Sum (LeetCode 1, Easy)
# https://leetcode.com/problems/two-sum/
# Pattern: Arrays and hashing
# What gave it away: i needed to keep track of both indexes and values and query a data structure by the numbers to find sum and return indexes, so storing the numbers by indexes made sense in a dict
# Time O(n), space O(n)
#
# History
#   2026-12-25  solved in 7 min

from typing import List, Optional


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):   # nums[i] + nums[x] = target => target - nums[i] = nums[x]
            if target - nums[i] in seen:
                return [seen[target - nums[i]], i]
            else:
                seen[nums[i]] = i
