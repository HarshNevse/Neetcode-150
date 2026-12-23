# Valid Anagram (LeetCode 242, Easy)
# https://leetcode.com/problems/valid-anagram/
# Pattern: Arrays and hashing
# What gave it away: for counting frequency , dict was a good choice
# Time O(n), space O(1)
#
# History
#   2026-12-23  solved in 21 min
#   2026-12-23  extra practice, 2 min

from typing import List, Optional


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        counter_s = {}
        for ch in s:
            counter_s[ch] = counter_s.get(ch,0)
            counter_s[ch] += 1
            
        counter_t = {}
        for ch in t:
            counter_t[ch] = counter_t.get(ch,0) 
            counter_t[ch] += 1

        return counter_s == counter_t
