class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # lets create our empty HashMap
        seen = set()

        for num in nums:
            if num not in seen:
                seen.add(num)
            else:
                return True
        return False
