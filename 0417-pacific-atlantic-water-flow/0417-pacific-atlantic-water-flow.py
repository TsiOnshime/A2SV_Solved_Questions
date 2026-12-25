class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        directions = [[-1, 0], [1, 0], [0, 1], [0, -1]]
        pacific = set()
        atlantic = set()
        res = []

        def is_valid(neigh, parent, visited):
            nr, nc = neigh
            cr, cc = parent
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and heights[nr][nc] >= heights[cr][cc]:
                return True
            return False
        
        def dfs(r, c, visited):
            if (r, c) in visited:
                return
            visited.add((r, c)) 
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if is_valid((nr, nc), (r, c), visited):
                    dfs(nr, nc, visited)



        for c in range(cols):
            dfs(0, c, pacific)
            dfs(rows - 1, c, atlantic)
        for r in range(rows):
            dfs(r, 0, pacific)
            dfs(r, cols - 1, atlantic)

        for r in range(rows):
            for c in range(cols):
                if (r, c) in pacific and (r, c) in atlantic:
                    res.append([r, c])

        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna