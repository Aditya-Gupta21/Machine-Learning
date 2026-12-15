
# Importing the library 

import numpy as np 
import pandas as pd 

#Making the vector dataset of n dimensional 
arr = np.array([13,5,66,22,99,500,55,22,77,88,40])  # here it is the 11D vector 

origin = np.linalg.norm(arr)
# function use to find the distance form origin to point 

print("The distance form origin to point is : " ,origin)
# here it show the mangnitude of the ans 

