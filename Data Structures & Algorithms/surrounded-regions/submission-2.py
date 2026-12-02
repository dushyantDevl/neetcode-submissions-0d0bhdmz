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
        for r in range(ROWS):
            for c in range(COLS):
                if (
                    (r == 0 or r == ROWS-1 or c == 0 or c == COLS-1) and 
                    (board[r][c] == 'O') and ((r,c) not in visited)
                ):
                    dfs(r, c)
                
                ## This below `else` case is WRONG bcoz it can convert the cell which could've connected to 
                ## any boundary cell in upcoming step 
                # else:
                #     board[r][c] = 'X'

        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in visited:
                    board[r][c] = 'X'