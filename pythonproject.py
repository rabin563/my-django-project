d = {"Frank":1,"Rabin":2,"Hari":3}
for a in d:
    print(a)


x = list(range(0,20,2))
print(x)

def addNum(num1,num2):
    return num1+num2

x = addNum(10,2)
print(x)

def arraycheck(nums):
    if i in range(len(nums)-2):
        if nums[i]==1 and nums[i+1]==2 and nums[i+2]==3:
            return True
    return False