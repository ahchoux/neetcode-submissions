from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # bitmask: O(n^2) time, O(n) space
        row = [0] * 9
        col = [0] * 9
        squares = [0] * 9

        for r in range(9):
            for c in range(9):
                if (board[r][c] == "."):
                    continue

                val = int(board[r][c]) - 1
                if ((1 << val) & row[r]): # val in row
                    return False
                if ((1 << val) & col[c]):
                    return False
                if ((1 << val) & squares[(r//3) * 3 + (c//3)]):
                    return False
                
                row[r] |= (1 << val)
                col[c] |= (1 << val)
                squares[(r//3) * 3 + (c//3)] |= (1 << val)

        return True

        """
        time: O(n^2):
        - nested loop
        space: O(n):
        - 3 lists, ea of size n
        """


        # # hashmap O(n^2) time and O(n^2) space
        # row = defaultdict(set)
        # col = defaultdict(set)
        # square = defaultdict(set)

        # for r in range(9):
        #     for c in range(9):

        #         if (board[r][c] == "."):
        #             continue
        #         if ((board[r][c] in row[r]) or (board[r][c] in col[c] or (board[r][c] in square[(r // 3, c // 3)]))):
        #             return False

        #         row[r].add(board[r][c])
        #         col[c].add(board[r][c])
        #         square[(r // 3, c // 3)].add(board[r][c])

        # return True

        """
        time O(n^2):
        - nested loop
        space O(n^2):
        - ea default dict worst case holds n^2 elements, where n is len(row)=len(col)=9
        """
                

            



            

            
        