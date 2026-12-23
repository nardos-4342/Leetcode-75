class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        result=[]
        for num in asteroids:
            while result and num<0 and result[-1]>0:
                if result[-1]<abs(num):
                    result.pop()
                elif result[-1]==abs(num):
                    result.pop()
                    break
                else:
                    break
            else:
                result.append(num)
        return result
