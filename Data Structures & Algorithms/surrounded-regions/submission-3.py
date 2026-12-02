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

        # Run dfs only on border elements of the board, every dfs will make certain region (if possible)
        # and will add them in visited set (of paired tuple of row and column number)
        
        for c in range(COLS): # dfs for 1st and last row
            # first row
            if board[0][c] == 'O' and (0,c) not in visited:
                dfs(0,c)

            # last row
            if board[ROWS-1][c] == 'O' and (ROWS-1,c) not in visited:
                dfs(ROWS-1,c)

        for r in range(ROWS): # dfs for 1st and last column
            # first column
            if board[r][0] == 'O' and (r,0) not in visited:
                dfs(r,0)

            # last column
            if board[r][COLS-1] == 'O' and (r,COLS-1) not in visited:
                dfs(r,COLS-1)

        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in visited:
                    board[r][c] = 'X'