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
    
    

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = 1
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return n

        
        left = 0
        right = 0
        hash_table = {}
        hash_table[s[0]] = 1

        while right < len(s)-1:

            if s[right+1] in hash_table:
                n = max(n,right-left+1)
                right += 1
                
                while s[left] != s[right]:
                    del hash_table[s[left]]
                    left += 1
                left += 1
            else:
                right += 1
                hash_table[s[right]] = 1

        return max(n,right-left+1)
