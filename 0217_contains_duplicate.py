class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        hash_table = {}
        for i in nums:
            if i in hash_table:
                return True
            hash_table[i] = 1

        return False