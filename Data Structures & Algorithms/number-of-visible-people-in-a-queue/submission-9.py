class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        s = []
        out = [0]*len(heights)

        for i in range(len(heights)-1,-1,-1):
            if len(s) == 0:
                s.append(heights[i])
            else:
                cont = 0

                if heights[i]>s[-1]:
                    while len(s) > 0 and heights[i]>s[-1]:
                        popped = s.pop()
                        cont+=1
                if len(s)>0:
                    cont+=1
                out[i] = cont 
                s.append(heights[i])
        return out



