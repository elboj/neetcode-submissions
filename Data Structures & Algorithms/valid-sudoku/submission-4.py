class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)
        
        for r in range(9):
            for j in range(9):
                value = board[r][j]
                box_id = (r // 3, j // 3)

                if value == ".":
                    continue

                if value in rows[r] or value in cols[j] or value in boxes[box_id]:
                    return False
            
                rows[r].add(value)
                cols[j].add(value)
                boxes[box_id].add(value)
        return True
        
        