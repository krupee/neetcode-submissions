class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        maxHeight = 0
        res = []

        for i, height in enumerate(reversed(heights)):
            index = len(heights) - 1 - i
            if (height > maxHeight):
                maxHeight = height
                res.append(index)
        res.reverse()
        return res
        