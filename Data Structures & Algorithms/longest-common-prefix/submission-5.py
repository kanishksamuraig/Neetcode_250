class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0]
        for string in strs:
            length = min(len(string),len(prefix))
            i = 0
            while i < length and prefix[i] == string[i]:
                i+=1
            if i==0:
                return ""
            prefix = prefix[:i]
        return prefix