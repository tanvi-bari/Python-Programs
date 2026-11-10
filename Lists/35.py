# Create a list and remove all even numbers.

list=[1,2,3,4,5,6,7,8]
result=[]

for i in list:
    if i % 2!=0:
        result.append(i)

print("Result",result)