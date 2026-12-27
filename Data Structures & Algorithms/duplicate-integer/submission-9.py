class Solution:
    def hasDuplicate(self, nums)-> bool:
        check = set()

        for num in nums:
            if num in check:
                return True
            check.add(num)

        return False