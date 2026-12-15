# Importing the library 

import numpy as np 
import pandas as pd 

# generating two  vectors 

arr1 = np.array([22,44,66,88,110,132])

arr2 = np.array([11,22,33,44,55,66])

# Here we calculate the diff 
diff = arr1 - arr2

ans = np.linalg.norm(diff)

# Printing the ans 
print("The Euclidrean distance between two vectors are : ", ans)