import numpy as np

a = np.arange(10,dtype=np.int64)
print("Original array consisting elements between 0 to 10 in one dimension: ",a)
print('\n')

def is_even(num):
    """Return True if `num` is an even integer."""
    return num % 2 == 0

# iterate with indices so we can modify the array in place
for  idx,val in enumerate(a):
    if is_even(val):
        a[idx] = -1
a[0] = 0
print("New array: ", a)

b = np.arange(8,dtype=np.int64).reshape(2,4)
print("Two dimensioned array: ",b)
sum = 0
for i in b :
    print(i)
    sum+=i
print("Sum of all the elements in the array b: ",sum)
