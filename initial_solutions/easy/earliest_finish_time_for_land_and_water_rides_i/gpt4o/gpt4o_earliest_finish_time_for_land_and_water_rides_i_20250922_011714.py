class Solution:
    def earliestFinishTime(self, landStartTime, landDuration, waterStartTime, waterDuration):
        min_finish_time = float('inf')
        
        for i in range(len(landStartTime)):
            for j in range(len(waterStartTime)):
                # Plan A: land ride i -> water ride j
                start_land = max(landStartTime[i], 0)
                finish_land = start_land + landDuration[i]
                start_water = max(waterStartTime[j], finish_land)
                finish_water = start_water + waterDuration[j]
                min_finish_time = min(min_finish_time, finish_water)
                
                # Plan B: water ride j -> land ride i
                start_water = max(waterStartTime[j], 0)
                finish_water = start_water + waterDuration[j]
                start_land = max(landStartTime[i], finish_water)
                finish_land = start_land + landDuration[i]
                min_finish_time = min(min_finish_time, finish_land)
        
        return min_finish_time