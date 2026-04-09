class Solution:
    
    @staticmethod
    def get_area(x1, y1, x2, y2) -> int:
        return (abs(x1) + abs(x2)) * (abs(y1) + abs(y2))
    
    @staticmethod
    def is_sorted(l1, l2) -> bool:            
        return sorted(l1) == sorted(l2)
    
    @staticmethod
    def get_intersect_area(ax1, ay1, ax2, ay2, bx1, by1, bx2, by2) -> tuple:
        x, y = 0, 0
        
        x_postions = sorted([ax1, ax2, bx1, bx2])
        y_postions = sorted([ay1, ay2, by1, by2])
        x = x_postions[1] - x_postions[2]
        y = y_postions[1] - y_postions[2]
        return (x, y)
    
    def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
        rec_1 = self.get_area(ax1, ay1, ax2, ay2)
        rec_2 = self.get_area(bx1, by1, bx2, by2)
        # get x, y position for calc intersection area
        x, y = self.get_intersect_area(ax1, ay1, ax2, ay2, bx1, by1, bx2, by2)
        print(rec_1, rec_2, x*y, ((rec_1 + rec_2) - x*y))
        
Solution().computeArea(-2, -2, 2, 2, -2, -2, 2, 2)
    