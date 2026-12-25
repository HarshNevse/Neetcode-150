# Group Anagrams (LeetCode 49, Medium)
# https://leetcode.com/problems/group-anagrams/
# Pattern: Arrays and hashing
# What gave it away: basically, i needed a standard way to group anagrams, the thing anagrams have common with each other is the frequency of their characters. if we group each word keyed by the frequency of the alphabets, we'd end up with a words list grouped by anagrams - dict{(tuple): [strs]}.
# Time O(n * k), space O(n * k)
#
# History
#   2026-12-25  solved in 4 min

from typing import List, Optional


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        master_result = {}

        for word in strs:
            freq = [0 for i in range(27)]
            for ch in word:
                freq[ord(ch)-ord('a')] += 1

            master_result[tuple(freq)] = master_result.get(tuple(freq), [])
            master_result[tuple(freq)].append(word)

        return list(master_result.values())
