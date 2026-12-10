class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        n=len(s)

        path=[]
        res=[]

        def solve(i):

            if i==n and len(path)==4:
                a="".join(path)
                a=a[0:len(a)-1]
                res.append(a)
                return

            if len(path)>=4:
                return             

            

            if i<n :
                path.append(s[i]+".")
                solve(i+1)
                path.pop()

            if i+1<n and s[i]!='0':
                path.append(s[i:i+2]+".")
                solve(i+2)
                path.pop()

            if i+2<n and s[i]!='0' and int(s[i:i+3])<=255:
                path.append(s[i:i+3]+".")
                solve(i+3)
                path.pop()

        solve(0)
        return res        

        