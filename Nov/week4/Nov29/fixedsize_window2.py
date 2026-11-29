class Solution(object):
    def findAnagrams(self, s, p):
        out=[]
        n=len(p)
        if n>len(s):
            return []
        build={}
        for x in p:
            build[x]=build.get(x,0)+1
        doop={}
        for x in range(n):
            z=s[x]
            doop[z]=doop.get(z,0)+1
        if doop==build:
            out.append(x-n+1)
        
        for i in range(n,len(s)):
            slide=s[i]
            doop[slide]=doop.get(slide,0)+1
            back=s[i-n]
            doop[back]-=1
            if doop[back]==0:
                del doop[back]
            if doop==build:
                out.append(i-n+1)
        return out