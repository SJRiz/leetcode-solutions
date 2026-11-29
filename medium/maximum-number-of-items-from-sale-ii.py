class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        
        # Count how many items exist for each factor
        factor_count = [0] * (n + 1)
        for factor, _ in items:
            factor_count[factor] += 1
            
        # Calculate how many OTHER items (j != i) each factor can unlock for free
        free_unlocks = [0] * (n + 1)
        for i in range(1, n + 1):
            if factor_count[i] == 0:
                continue 
                
            # Can unlock other items with the exact same factor (since i != j)
            unlocks = factor_count[i] - 1
            
            # Plus all items whose factor is a proper multiple of i
            for multiple in range(2 * i, n + 1, i):
                unlocks += factor_count[multiple]
                
            free_unlocks[i] = unlocks
            
        # Build the sortable list of (effective_cost, real_cost, max_2_for_1_buys)
        sorted_version = []
        for factor, cost in items:
            if free_unlocks[factor] > 0:
                sorted_version.append((cost / 2.0, cost, free_unlocks[factor]))
            # Unlimited copies exist without freebies after free_unlocks are exhausted
            sorted_version.append((float(cost), cost, 0))
            
        sorted_version.sort(key=lambda x: (x[0], x[1]))
        
        # Greedily purchase
        count = 0
        for _, real, free_left in sorted_version:
            if budget < real:
                continue
                
            if free_left > 0:
                # Buy as many 2-for-1 bundles as budget and free_left allow
                can_buy = min(budget // real, free_left)
                budget -= can_buy * real
                count += can_buy * 2
            else:
                # Buy as many single copies as remaining budget allows
                can_buy = budget // real
                budget -= can_buy * real
                count += can_buy
                
        return count