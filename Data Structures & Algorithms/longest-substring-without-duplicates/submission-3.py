class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L,R = 0, 1
        max_sequence = 0
        sub_string = ""
        if len(s) == 0 or len(s) == 1:
            return len(s)
        else:
            sub_string = s[0]
        while R < len(s):
            if s[R] in sub_string:
                L = max(L, L + 1)
                sub_string = s[L:R]
            else:
                sub_string += s[R]
                max_sequence = max(max_sequence, len(sub_string))
                R += 1
        return max_sequence