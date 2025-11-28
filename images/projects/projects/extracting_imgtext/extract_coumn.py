#extract matrix column

a = [(1,2,3,4),(5,6,7,8),(3,4,5,6),(9,10,4,5),(3,4,5,6),(11,23,45,67),(1,3,5,8)]
b = list(zip(*a))
c = int(input("eneter which column need to extract"))
print(b[c-1])


#extract element from the position by taking user input
a = [(1,2,3,4),(5,6,7,8),(3,4,5,6),(9,10,4,5),(3,4,5,6),(11,23,45,67),(1,3,5,8)]
e = int(input("eneter the value"))
count = 0
for row in a:
    for i in row:
        if i == e:
            count+=1
print(count)


