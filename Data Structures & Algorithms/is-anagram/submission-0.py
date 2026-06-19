#understand:
#input: two strings of lowercase letters
#output: boolean true false
#edge case: any string empty

#plan: initilaize a hashtable/dictionary, iterate through and add each
#char in each string and add it to the dictionary for s(use incrementing)
#for t use decrementing, then if all the values in the dict add up to 0 then thery are
#anagrams

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict = {}
        for char in s:
            if char in dict.keys():
                dict[char]+=1
            else:
                dict[char] = 1
        for chars in t:
            if chars in dict.keys():
                dict[chars]-=1
            else:
                dict[chars] = -1
        for value in dict.values():
            if value!=0:
                return False
                break
        return True

        