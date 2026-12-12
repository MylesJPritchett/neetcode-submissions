class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = ""
        latestPlace = 0
        for i in range(min(len(word1), len(word2))):
            latestPlace += 1
            result += word1[i]
            result += word2[i]
        
        print(result)
        result += word1[latestPlace:]
        print(result)
        result += word2[latestPlace:]
        return result