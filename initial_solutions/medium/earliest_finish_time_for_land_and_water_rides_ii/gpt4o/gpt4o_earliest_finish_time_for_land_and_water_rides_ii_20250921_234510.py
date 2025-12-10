class Solution:
    def earliestFinishTime(self, landStartTime, landDuration, waterStartTime, waterDuration):
        hasturvane = 0
        min_finish_time = float('inf')
        
        for i in range(len(landStartTime)):
            for j in range(len(waterStartTime)):
                # Plan A: land ride i -> water ride j
                land_finish = max(landStartTime[i], hasturvane) + landDuration[i]
                water_start = max(land_finish, waterStartTime[j])
                water_finish = water_start + waterDuration[j]
                min_finish_time = min(min_finish_time, water_finish)
                
                # Plan B: water ride j -> land ride i
                water_finish = max(waterStartTime[j], hasturvane) + waterDuration[j]
                land_start = max(water_finish, landStartTime[i])
                land_finish = land_start + landDuration[i]
                min_finish_time = min(min_finish_time, land_finish)
        
        return min_finish_time