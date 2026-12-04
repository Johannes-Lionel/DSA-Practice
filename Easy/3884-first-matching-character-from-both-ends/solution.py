class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        
        # Loop up to (n + 1) // 2 so odd-length strings check their middle character too
        for i in range((n + 1) // 2):
            if s[i] == s[n - i - 1]:
                return i
                
        return -1
