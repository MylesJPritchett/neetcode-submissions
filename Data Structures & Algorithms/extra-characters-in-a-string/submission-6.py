class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        
        # input: string and a dictionary of strings
        # output: how many left over letters that cant be put into the dictionary
        # limits: lowercase english letters, min 1 an max 50 length strings and dict entries, no duplicates in dictionary

        # edge cases: 
        # abcde, [ab, de, bcde] -> cant just take the first one that fits and remove it
        # abcdef, [ab, cd, ef, bcdef] -> cant start with largest one
        # max = len(s) if no letters used, min = 0 if all letters used

        # one idea: dynamic programming problem, similar to coin change. the dictionary acts as the coins, and the string acts as the total
        # for each word in the dictionary we can either use it and remove this section from s, or skip it and move onto the next word.
        # the dp array should hold the remaining letters count
        # it should pick the option that results in less remaining letters each time

        # first I will do a simple trie/tree and see if I can make it into a dp before jumping the gun
        
  
        dp = [len(s)] * (len(s) + 1)

        dp[len(s)] = 0

        for i in range(len(s)-1, -1, -1):
            skip = dp[i + 1] + 1
            include = len(s)
            for word in dictionary:
                if s.startswith(word, i):
                    include = min(include, dp[i + len(word)])
            dp[i] = min(skip, include)

        return dp[0]

    
