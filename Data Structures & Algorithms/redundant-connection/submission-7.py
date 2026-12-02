class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        n = len(edges)+1

        parent = list(range(n))
        size = [1] * n

        def find(i):
            boss = i

            while boss != parent[boss]:
                boss = parent[boss]

            while parent[i] != boss:
                parent[i], i = boss, parent[i]

            return boss

        def union(a, b):
            boss_a, boss_b = find(a), find(b)

            if boss_a == boss_b:
                return True

            if size[boss_a] < size[boss_b]:
                boss_a, boss_b = boss_b, boss_a

            parent[boss_b] = boss_a
            size[boss_a] += size[boss_b]

            return False

        for u,v in edges:
            if union(u, v):
                return [u, v]

        return [-1, -1]
