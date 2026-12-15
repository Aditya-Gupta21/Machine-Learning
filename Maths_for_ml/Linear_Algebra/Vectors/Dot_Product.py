
# Importing the libaray 
import numpy as np 
import pandas as pd 


# Performing the dot product 

# making the 1D tensors 
arr1 = np.array([1,2,3,4,5])
arr2 = np.array([6,7,8,9,10])

print("Dot product is : ", np.dot(arr1,arr2))
print(arr1@arr2)


# here we have perform the cummulative law 

arr3 = np.array([1,2,3,4,5])
arr4 = np.array([6,7,8,9,10])
arr5 = np.array([11,12,13,14,15])

arr3_product_arr4 = np.dot(arr3,arr4)
arr4_product_arr3 = np.dot(arr4,arr3)

# here we have to check 
if arr3_product_arr4 == arr4_product_arr3 : 
    print("here both dot product are similar")
else:
    print("Not similar ")
    
    
# here we have perform the distributive law 

ans1 = np.dot(arr3,(arr4+arr5))
ans2 = np.dot(arr3,arr4) + np.dot(arr3,arr5)


# we have to check 
if ans1 == ans2:
    print("ans is same")
else:
    print("ans is not same ")

