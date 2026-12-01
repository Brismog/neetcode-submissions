class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        result = ""

        for item in range(len(strs[0])):
            for string in strs:
                if item == len(string) or string[item] != strs[0][item]:
                    return result
            result += strs[0][item]
        return result