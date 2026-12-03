# Valid Palindrome


#Approach 1: Time=O(N), Space=O(N)
class Solution:
    def isPalindrome(self, s: str) -> bool:
        metin = []
        for i in s:
            if i.isdigit() or i.isalpha():
                metin.append(i.lower())

        for a in range(len(metin)//2):
            b = len(metin)-a-1
            if metin[a]!=metin[b]:
                return False
        return True


#Approach 2: Time=O(N), Space=O(1)
class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s)-1
        while left < right:
            if not s[left].isalnum():
                left += 1
            elif not s[right].isalnum():
                right -= 1
            elif s[right].lower() != s[left].lower():
                return False
            else:
                left += 1
                right -= 1
        
        return True

    

