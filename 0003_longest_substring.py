# Longest Substring Without Repeating Characters

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = 0
        left = 0
        hash_table = {}

        for right in range(0, len(s)):
            while s[right] in hash_table:
                del hash_table[s[left]]
                left += 1

            hash_table[s[right]] = 1
            n = max(n, right - left + 1) 

        return n
    
