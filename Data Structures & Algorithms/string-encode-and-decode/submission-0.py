class Solution:

    def encode(self, strs: List[str]) -> str:
        chars = []
        for word in strs:
            chars += (str(len(word)) + "-")
            for letter in word:
                chars.append(letter)
        result = "".join(chars)
        return result

    def decode(self, s: str) -> List[str]:
        strs_length = len(s)
        result = []
        chars = ""
        pointer = 0
        while pointer < strs_length:
            if s[pointer] == "-":
                    start = pointer + 1
                    length = int(chars) + start
                    result.append(s[start:length])
                    pointer = length
                    chars = ""
            else:
                chars += s[pointer]
                pointer += 1
        return result
