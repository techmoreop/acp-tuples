tup1 = (4,3,2,2,-1,18)
tup2 = (2,4,8,8,3,2,9)
print(tup1)
print(tup2) 
def product(tup1, tup2):
    result = 1
    for i in range(len(tup1)):
        result *= tup1[i] * tup2[i]
    return result
print(product(tup1, tup2))