import heapq

class Solution:
    def shortestPath(self, n, edges, src):
        adj = {i: [] for i in range(n)}

        for u, v, w in edges:
            adj[u].append((v, w))

        shortest = {}
        minHeap = [(0, src)]

        while minHeap:
            dist, node = heapq.heappop(minHeap)

            if node in shortest:
                continue

            shortest[node] = dist

            for neighbor, weight in adj[node]:
                if neighbor not in shortest:
                    heapq.heappush(
                        minHeap, (dist + weight, neighbor)
                    )

        for i in range(n):
            if i not in shortest:
                shortest[i] = -1

        return shortest