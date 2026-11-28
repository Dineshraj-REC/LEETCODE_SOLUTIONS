class Solution(object):
    def plusOne(self, digits):
        X=0
        for i in range(len(digits)):
            X=X*10+digits[i]
        X+=1
        L=[int(x) for x in str(X)]
        return L
        