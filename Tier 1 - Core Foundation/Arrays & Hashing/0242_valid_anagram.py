# Valid Anagram (LeetCode 242, Easy)
# https://leetcode.com/problems/valid-anagram/
# Pattern: Arrays and hashing
# What gave it away: dictionary, cause i needed to know frequency per character
# Time O(n), space O(1)
#
# History
#   2026-12-23  solved in 21 min
#   2026-12-23  extra practice, 2 min
#   2026-12-25  redo 1 passed in 1 min

from typing import List, Optional
from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)
