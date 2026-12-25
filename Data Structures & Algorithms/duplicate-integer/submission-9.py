class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        # Given: int array nums
        # return: 
        #   True if any value appears more than once
        #   False o/w

        # Solution:
        # Create a set
        num_set = set()
        # Loop through the list of nums
        for num in nums:
        # If the current num is already in the set return false
            if num in num_set:
                return True
        # Else add it
            num_set.add(num)
        # Return True if finish all nums
        return False

        # Time: O(n)
        # Space:O(n)