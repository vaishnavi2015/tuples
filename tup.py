def mutiply_tuple(numbers):
    product = 1
    for num in numbers:
        product*=num
    return product
tup_1 = (4,3,2,2,-1,18)
tup_2 = (2,4,8,8,3,2,9)
print('product of tup_1 is',mutiply_tuple(tup_1))
print('product of tup_2 is',mutiply_tuple(tup_2)) 