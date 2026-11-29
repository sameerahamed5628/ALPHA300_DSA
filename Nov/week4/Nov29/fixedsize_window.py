class Solution(object):
    def checkInclusion(self, s1, s2):
        n=len(s1)
        if n>len(s2):
            return False
        
        build={}
        for x in s1:
            build[x]=build.get(x,0)+1
        
        doop={}
        for y in range(n):
            y=s2[y]
            doop[y]=doop.get(y,0)+1
        if doop==build:
            return True
        
        for slide in range(n,len(s2)):
            z=s2[slide]
            doop[z]=doop.get(z,0)+1
            back=s2[slide-n]
            doop[back]-=1
            if doop[back]==0:
                del doop[back]
            if doop==build:
                return True
        return False