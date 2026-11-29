class Solution:
    def findCheapestPrice(
        self, n: int, flights: list[list[int]], src: int, dst: int, k: int ) -> int:
        inf = float("inf")
        cost = [inf] * n
        cost[src] = 0

        for _ in range(k + 1):
            next_cost = cost.copy()

            for origin, destination, price in flights:
                next_cost[destination] = min(
                    next_cost[destination],
                    cost[origin] + price,
                )

            cost = next_cost

        return -1 if cost[dst] == inf else cost[dst]