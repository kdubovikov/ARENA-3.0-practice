def n_islands(grid: list[list[str]]) -> int:
    visited = set()
    nrow = len(grid)
    ncol = len(grid[0])
    n_islands = 0

    def bfs(i: int, j: int):
        if (i, j) not in visited and grid[i][j] == "1":
            visited.add((i, j))

            i_inc = min(i + 1, nrow - 1)
            i_dec = max(i - 1, 0)
            j_inc = min(j + 1, ncol - 1)
            j_dec = max(j - 1, 0)
            bfs(i_inc, j)
            bfs(i_dec, j)
            bfs(i, j_inc)
            bfs(i, j_dec)

    for i in range(nrow):
        for j in range(ncol):
            if grid[i][j] == "1" and (i, j) not in visited:
                n_islands += 1
                bfs(i, j)

    return n_islands


grid = [["0", "1", "0"]]
grid = [["1", "0", "1"]]
grid = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"],
]
print(n_islands(grid))
