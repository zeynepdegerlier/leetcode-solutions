# Valid Anagram
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_table = {}
        if len(s) != len(t):
            return False
        for j in t:
            if j in hash_table:
                hash_table[j] += 1
            else:
                hash_table[j] = 1
        for i in s:
            if i not in hash_table:
                return False
            elif hash_table[i] == 0:
                return False
            else:
                hash_table[i] -= 1
        return True
