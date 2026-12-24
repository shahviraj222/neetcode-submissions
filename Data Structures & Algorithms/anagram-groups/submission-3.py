class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        def frequcny(word1):
            hash = [0]*26
            for i in range(0,len(word1)):
                hash[ord(word1[i])%26]+=1

            return tuple(hash)

        # important key : frequency hash
        hashmap = {}

        for i in range(0,len(strs)):
            key = frequcny(strs[i])
            if key in hashmap:
                hashmap[key].append(strs[i]) 
            else:
                hashmap[key] = [strs[i]]    

        # making the output as required
        
        return list(hashmap.values())

# complexity is O(n*k) k = max length of the words