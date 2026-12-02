from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:


        # hashmap O(n^2) time and O(n^2) space
        row = defaultdict(set)
        col = defaultdict(set)
        square = defaultdict(set)

        for r in range(9):
            for c in range(9):

                if (board[r][c] == "."):
                    continue
                if ((board[r][c] in row[r]) or (board[r][c] in col[c] or (board[r][c] in square[(r // 3, c // 3)]))):
                    return False

                row[r].add(board[r][c])
                col[c].add(board[r][c])
                square[(r // 3, c // 3)].add(board[r][c])

        return True

        """
        time O(n^2):
        - nested loop
        space O(n^2):
        - ea default dict worst case holds n^2 elements, where n is len(row)=len(col)=9
        """

                

            



            

            
        