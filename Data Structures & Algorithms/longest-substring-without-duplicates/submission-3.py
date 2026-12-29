class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dup = {} # store index in string
        sub_max = 0
        if not s:
            return 0

        left = right = 0
        for i in range(len(s)):
            if s[i] in dup:
                left = max(left,dup[s[i]] + 1)
            dup[s[i]] = i
            right += 1
            if right - left > sub_max:
                sub_max = right-left
        return sub_max

        # xyz zabc zde