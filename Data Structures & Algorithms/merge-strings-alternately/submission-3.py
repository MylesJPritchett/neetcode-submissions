class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        letters = []

        for i in range(min(len(word1), len(word2))):
            letters.append(word1[i])
            letters.append(word2[i])
        
        letters += word1[i+1:]
        letters += word2[i+1:]
        return "".join(letters)