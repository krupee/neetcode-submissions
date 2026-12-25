class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #group all anagrams together into sublists 
        #act pots tops cat stop hat would go [hat] [act,cat] [stop ptos tops]
        #approach, want to find some sort of way to go thru the array and either 
        #count the letters that exist for each? or sort the strings and then just go from there?
        #options of the top of my head we create some sort of method that keeps track of how many letters exist for each word
        # anagrams are just all the matching letters but would need to have some sort of unique -> maybe an optimization for later
        # sorting each word and keeping track of the index they actually belong to 

        # so say for pots 
        #opst [1,2] so then we build that list at the end 

        # go thru array and at each sort the current word, see if it exists as an entry already
        # if not then add to our hash
        # at the end build a list that will return lists of all the anagrams together
        # 
        groups = {}
        for i,word in enumerate(strs):
            sort_word = "".join(sorted(word))
            if sort_word in groups:
                groups[sort_word].append(i)
            else:
                groups[sort_word] = [i]

        result = [[strs[i] for i in group] for word,group in groups.items()]
        return result
            

        