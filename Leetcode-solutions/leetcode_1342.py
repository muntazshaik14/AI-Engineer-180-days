class Solution(object):
    def numberOfSteps(self, num):
        steps=0
        while num>0:
            if num%2==0:
                num=num//2
                print("even")
            else:
                num=num-1
            steps+=1
        return steps