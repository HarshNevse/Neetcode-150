# approach 1 using Counter
from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)
# ##Runtime
# 49ms
# |
# Beats 100.00%
# Memory
# 8.5 MB
# |
# Beats 48.53%





class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # 'harsh' ==> {'h': 2, 'a': 1, 'r': 1, 's': 1}

        s_counter = {}
        t_counter = {}

        for i in s:
            s_counter[i] = s_counter.get(i, 0) + 1
        for i in t:
            t_counter[i] = t_counter.get(i, 0) + 1

        return s_counter == t_counter


# Runtime
# 55ms
# |
# Beats 100.00%
# Memory
# 8.5 MB
# |
# Beats 48.53%