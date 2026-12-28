class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        # d={")":"(","[":"]","{":"}"}
        for i in s:
            if i in "({[":
                stack.append(i)
            else:
                if len(stack)==0:
                    return False
                t=stack[-1]
                if t=="(" and i==")" or t=="[" and i=="]" or t=="{" and i=="}":
                    stack.pop()
                else:
                    return False
        return len(stack)==0