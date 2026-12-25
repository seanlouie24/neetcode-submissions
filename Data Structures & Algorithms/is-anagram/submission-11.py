class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        # Solution:
        # Create two hashmaps
        sdict = {}
        tdict = {}
        # loop through each string and add all occurences of each
        # character to its respective hashmap
        for schar in s:
            sdict[schar] = sdict.get(schar, 0) + 1
        
        for tchar in t:
            tdict[tchar] = tdict.get(tchar, 0) + 1
        # Check if the two hashmaps are equal
        if sdict == tdict:
            return True
        # If they are return True
        # Else return False
        return False

    # Time: O(n+m)
    # Space: O(n+m)