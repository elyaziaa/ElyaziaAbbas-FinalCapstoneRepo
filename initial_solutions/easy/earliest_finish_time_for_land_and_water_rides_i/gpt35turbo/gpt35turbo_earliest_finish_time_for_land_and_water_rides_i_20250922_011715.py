class Solution:
    def earliestFinishTime(self, landStartTime, landDuration, waterStartTime, waterDuration):
        min_time = float('inf')
        
        for land_start, land_dur in zip(landStartTime, landDuration):
            for water_start, water_dur in zip(waterStartTime, waterDuration):
                land_finish = max(land_start, water_start) + land_dur
                water_finish = max(land_start, water_start) + water_dur
                min_time = min(min_time, max(land_finish, water_finish))
        
        return min_time