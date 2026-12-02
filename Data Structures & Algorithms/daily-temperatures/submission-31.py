class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s = []
        out = [0]*len(temperatures)
        for i,temp in enumerate(temperatures):
            if len(s) ==0:
                s.append([temp,i])
            else:
                while len(s)>0 and temp > s[-1][0]:
                    out[s[-1][1]] = i - s[-1][1]
                    s.pop()
                s.append([temp,i])

        return out



        