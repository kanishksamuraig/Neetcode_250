class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for string in strs:
            char = [0] * 26
            for ch in string:
                char[ord(ch) - ord('a')] += 1
            res[tuple(char)].append(string)
        return list(res.values())