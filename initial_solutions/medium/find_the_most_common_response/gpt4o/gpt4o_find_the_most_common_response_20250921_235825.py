class Solution:
    def findCommonResponse(self, responses):
        from collections import defaultdict
        
        response_count = defaultdict(int)
        
        for daily_responses in responses:
            unique_responses = set(daily_responses)
            for response in unique_responses:
                response_count[response] += 1
        
        max_count = max(response_count.values())
        most_common_responses = [response for response, count in response_count.items() if count == max_count]
        
        return min(most_common_responses)