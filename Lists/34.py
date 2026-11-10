# Create a list and find common elements between two lists.

list1=[10,20,30,40,50]
list2=[40,50,60,70,80]
common=[]
for i in list1:
    if i in list2:
        common.append(i)
print("Common Elements:",common)
