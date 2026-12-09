class Solution:
    def candy(self, ratings: List[int]) -> int:
        # i think we can be greedy
        # everyone obviously starts with 1 candy
        # or actually, we can just run a counter that increments or resets when we go to a high rating/lower rating
        # then at the end, we adjust the edges
        # example with [4, 3, 5]: counter for each idx is; 1, 1, 2. Check the edge (where the ratings drop, and add candies to accomadate) -> 2, 1, 2
        # fuck trying to do an O(1) space solution man
        # [1 2 3 4 5 4 3 2 1 0 -1] -> [1 2 3 4 5 6 5 4 3 2 1]
        distribution = [1] * len(ratings)

        for i in range(1, len(ratings)):
            if ratings[i] > ratings[i-1]:
                distribution[i] = 1 + distribution[i-1]
        
        for i in range(len(ratings)-2, -1, -1):
            if ratings[i] > ratings[i+1]:
                distribution[i] = max(distribution[i], 1 + distribution[i+1])
                
        return sum(distribution)