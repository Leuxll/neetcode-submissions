import heapq

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        dist = { x: float("inf") for x in range(n)}
        dist[src] = 0
        pq = [(0, src)]
        heapq.heapify(pq)
        adj = defaultdict(list)

        for u, v, w in edges:
            adj[u].append((v, w))

        while pq:
            distance, u = heapq.heappop(pq)

            if distance > dist[u]:
                continue

            for v, w in adj[u]:
                if dist[v] > distance + w:
                    dist[v] = distance + w
                    heapq.heappush(pq, (dist[v], v))

        return {u: d if d != float("inf") else -1 for u, d in dist.items()}