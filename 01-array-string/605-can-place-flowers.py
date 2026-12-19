class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n == 0:
            return True
        for i in range(len(flowerbed)):
            leftok = (i == 0 or flowerbed[i-1] == 0)
            rightok = (i == len(flowerbed) - 1 or flowerbed[i+1] == 0)
            if flowerbed[i] == 0 and leftok and rightok:
                flowerbed[i] = 1
                n = n - 1
                if n == 0:
                    return True
        return False
