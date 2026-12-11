class Solution(object):
    def checkInclusion(self, s1, s2):
        n=len(s1)
        if len(s2)<n:
            return False
        doop={}
        for x in s1:
            doop[x]=doop.get(x,0)+1
        build={}
        for y in range(n):
            x=s2[y]
            build[x]=build.get(x,0)+1
        if build==doop:
            return True
        
        for x in range(n,len(s2)):
            slide=s2[x]
            build[slide]=build.get(slide,0)+1
            left=s2[x-n]
            build[left]-=1
            if build[left]==0:
                del build[left]
            if build==doop:
                return True
        return False
        