class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Create a hashmap
        # Store the word sorted as the key and all the words as the values
        # At the end just return the values

        word_dict = defaultdict(list)

        for word in strs:
            sort = "".join(sorted(word))
            word_dict[sort].append(word)
        
        return list(word_dict.values())

    # Time: O(n*klogk)
    # Space: O(n*k)