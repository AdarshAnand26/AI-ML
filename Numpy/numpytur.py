import numpy as np
import time
arr=np.array([1,2,3,4,5])
print(arr)
print(type(arr))

size=10_000_000
py_list=list(range(size))
start=time.time()
sq_list=[x**2 for x in py_list]
end=time.time()
print(f"Time taken to compute squares using list comprehension: {end-start} seconds")

np_arr=np.array(py_list)
star=time.time()
sq_arr=np_arr**2
end=time.time()
print(f"Time taken to compute squares using numpy: {end-start} seconds")

