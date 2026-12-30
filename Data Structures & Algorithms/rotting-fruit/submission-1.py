class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        DIRECTIONS = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        time = fresh = 0
        rotten = deque()

        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 2:
                    rotten.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1
        
        while rotten and fresh > 0:
            for _ in range(len(rotten)):
                row, col = rotten.popleft()
                for dr, dc in DIRECTIONS:
                    newRow, newCol = row + dr, col + dc
                    if (newRow in range(ROW)) and (newCol in range(COL) and grid[newRow][newCol] == 1):
                        grid[newRow][newCol] = 2
                        fresh -= 1
                        rotten.append((newRow, newCol))
            time += 1

        return time if fresh == 0 else -1 
                    
