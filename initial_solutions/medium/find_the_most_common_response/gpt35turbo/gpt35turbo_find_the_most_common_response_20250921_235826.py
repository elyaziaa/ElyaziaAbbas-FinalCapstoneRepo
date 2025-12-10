class Solution:
    def findCommonResponse(self, responses):
        cleaned_responses = []
        for response in responses:
            cleaned_responses.append(list(set(response)))
        
        flattened_responses = [item for sublist in cleaned_responses for item in sublist]
        
        max_count = 0
        most_common_response = ""
        for response in set(flattened_responses):
            count = flattened_responses.count(response)
            if count > max_count:
                max_count = count
                most_common_response = response
            elif count == max_count:
                most_common_response = min(response, most_common_response)
        
        return most_common_response