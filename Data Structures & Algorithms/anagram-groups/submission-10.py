class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for string in strs:
            frequency = [0] * 26 
            for char in string:
                index = ord(char) - ord('a')
                frequency[index] += 1
            key = tuple(frequency)
            if key in anagrams:
                anagrams[key].append(string)
            else:
                anagrams[key]=[string]
        return list(anagrams.values())
            
      

                

           





