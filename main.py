class Solution:
    def addBinary(self, a: str, b: str) -> str:
        if b == "":
            return a
        if a == "":
            return b
        x = a[-1]
        y = b[-1]
        a = a[:-1]
        b = b[:-1]
        if x == "0" and y == "0":
            sol =  "0"
        elif x == "0" and y == "1":
            sol = "1"
        elif x == "1" and y == "0":
            sol = "1"
        elif x == "1" and y == "1":
            a = self.addBinary(a,"1")
            sol ="0"
        return self.addBinary(a,b) + sol


S = Solution()
a = "1011"
b = "101"
print(S.addBinary(a,b))


