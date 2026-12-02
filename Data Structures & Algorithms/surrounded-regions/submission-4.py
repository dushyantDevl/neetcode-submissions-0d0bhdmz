class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Any 'O' connected to boundary can never be converted to 'X', so start from boundary and start 
        connecting 'O' from there, marking them as they cannot be converted (rest of all 'O' in board can) 
        """
        ROWS, COLS = len(board), len(board[0])
        directions = [(-1,0), (0,1), (1,0), (0,-1)] # [up, right, down, left]
        visited = set()

        q = deque()
        
        # Put all border cells inside queue to run bfs on them later
        for c in range(COLS): # for 1st and last row
            # first row
            if board[0][c] == 'O':
                q.append((0,c))
                visited.add((0,c))
            # last row
            if board[ROWS-1][c] == 'O':
                q.append((ROWS-1,c))
                visited.add((ROWS-1,c))

        for r in range(ROWS): # for 1st and last column
            # first column
            if board[r][0] == 'O':
                q.append((r,0))
                visited.add((r,0))
            # last column
            if board[r][COLS-1] == 'O':
                q.append((r,COLS-1))
                visited.add((r,COLS-1))

        # Run bfs on all border elements of the board, every bfs will make certain region (if possible)
        # and will add them in visited set (of paired tuple of row and column number)
        while q:
            r, c = q.popleft()

            for dr,dc in directions:
                rdr, cdc = r+dr, c+dc
                if (
                    0 <= rdr < ROWS and 0 <= cdc < COLS and 
                    board[rdr][cdc] == 'O' and
                    (rdr,cdc) not in visited
                ):
                    visited.add((rdr,cdc))
                    q.append((rdr, cdc))

        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in visited:
                    board[r][c] = 'X'