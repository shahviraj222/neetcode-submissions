class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        lcp = strs[0]

        for word in strs:
            temp = []

            # min(len(lcp), len(word)) here imp
            loopvar = min(len(lcp), len(word))

            for i in range(0, loopvar):
                if lcp[i] == word[i]:
                    temp.append(word[i])
                else:
                    break

            lcp = ''.join(temp)

        return lcp