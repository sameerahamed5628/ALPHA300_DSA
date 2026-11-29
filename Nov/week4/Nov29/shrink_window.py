class Solution(object):
    def lengthOfLongestSubstring(self, s):
        doop={}
        left=0
        maax=0
        for right in range(len(s)):
            x=s[right]
            while x in doop:
                del doop[s[left]]
                left+=1
            doop[x]=doop.get(x,0)+1
            maax=max(maax,right-left+1)
        return maax