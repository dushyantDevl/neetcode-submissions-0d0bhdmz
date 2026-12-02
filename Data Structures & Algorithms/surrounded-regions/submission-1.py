class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Any 'O' connected to boundary can never be converted to 'X', so start from boundary and start 
        connecting 'O' from there, marking them as they cannot be converted (rest of all 'O' in board can) 
        """
        ROWS, COLS = len(board), len(board[0])
        directions = [(-1,0), (0,1), (1,0), (0,-1)] # [up, right, down, left]
        visited = set()

        def dfs(r, c):
            visited.add((r,c))

            for dr,dc in directions:
                rdr, cdc = r+dr, c+dc
                if (
                    0 <= rdr < ROWS and 0 <= cdc < COLS and 
                    board[rdr][cdc] == 'O' and
                    (rdr,cdc) not in visited
                ):
                    visited.add((rdr,cdc))
                    dfs(rdr, cdc)

        # Run dfs only on border cells of the board, every dfs will make certain region (if possible)
        # and will add them in visited set (of paired tuple of row and column number)
        for r in range(ROWS):
            for c in range(COLS):
                if (
                    (r == 0 or r == ROWS-1 or c == 0 or c == COLS-1) and 
                    (board[r][c] == 'O') and ((r,c) not in visited)
                ):
                    dfs(r, c)
                else:
                    # above check has already included the connected region from border cells, the rest
                    # will be either surrounded 'O' or just 'X' cells, so we can convert them to 'X'
                    board[r][c] = 'X'