# zadacha 6
import random

list1 = [random.randrange (10) for i in range (10)]

newlist = []
for i in range(len(list1) -1):
    result = list1[i] * list1[i+1]
    newlist.append(result)

print(f"Първи списък {list1}") 
print(f"новият списък {newlist}")





