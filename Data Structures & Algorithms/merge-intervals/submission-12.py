class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[1], reverse=True)
        print(intervals)
        i = 0
        out =[]
        while i < len(intervals):
                merge_start = intervals[i][0]

                merge_end = intervals[i][1]
                while i+1<len(intervals) and merge_start<= intervals[i+1][1]:
                    i+=1
                    merge_start = min(intervals[i][0],merge_start)
                out.append([merge_start,merge_end])
                i+=1
        return out


                

