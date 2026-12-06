class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        n = len(tiles)
        used = [False] * n


        def solve():
            res=0

            already = set()

            for j in range(n):
                if used[j] or tiles[j] in already:
                    continue

                already.add(tiles[j])

                used[j] = True
                
                res+=1+solve()

                used[j] = False

            return res    

        return solve()
        