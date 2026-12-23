class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L,R = 0, 1
        max_sequence = 0
        sub_string = set()
        if len(s) == 0 or len(s) == 1:
            return len(s)
        else:
            sub_string.add(s[0])
            # str_val = s[0]
        while R < len(s):
            if s[R] in sub_string:
                sub_string.remove(s[L])
                L = L + 1
                # str_val = s[L:R]
            else:
                sub_string.add(s[R])
                # str_val += s[R]
                max_sequence = max(max_sequence, len(sub_string))
                R += 1
        return max_sequence