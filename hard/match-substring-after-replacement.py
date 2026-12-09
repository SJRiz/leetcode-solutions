class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # turn the mapping into a hashmap first obviously
        # brute force would be to check every decision, and run (sub in s)
        # we know recursively sub is a substring of s if the previous sub was + the new character
        # but lets say sub-1 was "le" and s is "leelellelelleleleelelelee", there are multiple candidates for sub-1. but then sub = "lel". how do we proceed?
        # store all the possibilities for each substring too? we know the more characters we add, the more posiblities we knock out
        # ^ this is an overcomplication. we can make a 2d dp array, and dp[i][j] (where i is index of sub and j is index of s) is true if dp[i-1][j-1] is true AND sub[i] == s[j].
        # on top of this we have to put the mapping logic. 
        # to implement the mapping logic, its just an OR operation. for every index j we loop through sub[i]'s mapping, and only one has to match for sub[i] == s[j] to be true.
        # this should be the answer.

        dp = [[False for _ in range(len(s)+1)] for _ in range(len(sub)+1)]
        hm = defaultdict(set)

        for j in range(len(s)+1):
            if (len(s)) - j >= len(sub):
                dp[0][j] = True

        for c in sub:
            hm[c].add(c)
        for old, new in mappings:
            if old in hm:
                hm[old].add(new)
        
        for ith_sub in range(1, len(sub)+1):
            for jth_s in range(1, len(s)+1):
                dp[ith_sub][jth_s] = (s[jth_s-1] in hm[sub[ith_sub-1]] and dp[ith_sub-1][jth_s-1] == True)
                if dp[ith_sub][jth_s] == True and ith_sub == len(sub):
                    return True

        return False

    # This TLE'd on Leetcode but this has the same time complexity as the sliding window approach (which is the accepted answer)
    # so i'll be taking it as a win. 
    # only thing i fucked up on was iterating through a set instead of using O(1) lookups like a dumbass