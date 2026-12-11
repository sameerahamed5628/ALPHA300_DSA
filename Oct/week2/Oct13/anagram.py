class Solution(object):
    def findAnagrams(self, s, p):
        out=[]
        n=len(p)
        if len(s)<n:
            return []
        doop={}
        for x in p:
            doop[x]=doop.get(x,0)+1
        build={}
        for y in range(n):
            new=s[y]
            build[new]=build.get(new,0)+1
        if build==doop:
            out.append(y-n+1)
        
        for z in range(n,len(s)):
            slide=s[z]
            build[slide]=build.get(slide,0)+1
            left=s[z-n]
            build[left]-=1
            if build[left]==0:
                del build[left]
            if build==doop:
                out.append(z-n+1)
        return out