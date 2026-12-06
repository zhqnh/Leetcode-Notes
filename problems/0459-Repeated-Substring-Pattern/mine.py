class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        n = len(s)
        
        for i in range(1, n // 2 + 1):
            t = s[:i]
            if n % i == 0 and t * (n // i) == s:
                return True

        return False