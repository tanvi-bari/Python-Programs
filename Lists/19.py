# Create a list of 10 numbers and remove duplicates.

list=[10,20,30,10,30,30,40,50,60,70,80,50]
unique=[]
for i in list:
    if i not in unique:
        unique.append(i)
print("Original List",list)
print("Removing Duplicate:",unique)
