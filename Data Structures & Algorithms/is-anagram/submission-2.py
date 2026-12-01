class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # check condition first tho they must be the same length
        if len(s) != len(t):
            return False
            
        return sorted(s) == sorted(t)