class Solution:
    def longestPalindrome(self, s: str) -> str:
        best_start = 0
        best_length = 0

        for i in range(len(s)):
            #check odd length
            # i-1 and i+1
            l, r = self.expand(s, i, i)
            if r - l + 1 > best_length:
                best_start = l
                best_length = r - l + 1
            
            #check even length 
            # i and i+1
            l, r = self.expand(s, i, i+1)
            if r - l + 1> best_length:
                best_start = l
                best_length = r - l + 1
            
        return s[best_start : best_start + best_length]
        

    def expand(self, s, left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return left+1, right-1