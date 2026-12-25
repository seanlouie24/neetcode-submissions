class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Every input has one pair
        # Create a hashmap to store diffs
        num_dict = {}
        # Loop through list
        for i in range(len(nums)):
        # If target - nums[curentindex] is in the map return the current index
            diff = target - nums[i]
            if diff in num_dict:
                return [num_dict[diff], i]
        # and map result
        # Else add the num to the map
            num_dict[nums[i]] = i
        
        return []

        # Time: O(n)
        # Space: O(n)