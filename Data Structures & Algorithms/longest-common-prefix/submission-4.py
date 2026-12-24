class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0]
        for i in range(1,len(strs)):
            minlen = min(len(strs[i]),len(prefix))
            j = 0
            while j < minlen:
                if prefix[j] != strs[i][j]:
                    break
                j += 1
            if j==0:
                return ""
            prefix = prefix[:j]
        return prefix