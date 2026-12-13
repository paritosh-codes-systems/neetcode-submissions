class Solution:
    def wordBreak(self, s, wordDict):
        words = set(wordDict)
        maxLen = max(map(len, words))
        failed = set()

        def cut(start):
            if start == len(s):
                return True
            if start in failed:
                return False
            for end in range(start + 1, min(len(s), start + maxLen) + 1):
                if s[start:end] in words and cut(end):
                    return True
            failed.add(start)
            return False

        return cut(0)
            