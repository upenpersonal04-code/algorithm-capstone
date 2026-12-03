"""Phase 2b - Box filling using 0/1 knapsack dynamic programming."""


def knapsack(parcels, capacity):
    """
    dp[i][w] = best total value using the first i parcels with weight limit w.
    Time O(n * capacity).
    Returns (best_value, chosen_parcels, dp_table).
    """
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        p = parcels[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]                          # skip parcel i
            if p.weight <= w:                                # or take it
                dp[i][w] = max(dp[i][w], dp[i - 1][w - p.weight] + p.value)

    # Backtrack through the table to find which parcels were taken
    chosen, w = [], capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(parcels[i - 1])
            w -= parcels[i - 1].weight
    chosen.reverse()
    return dp[n][capacity], chosen, dp
