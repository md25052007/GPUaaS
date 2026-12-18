import numpy as np
rng=np.random.default_rng(27)
arr1=rng.integers(1,100,size=35)

print("Array: ",arr1)
print("Max:", np.max(arr1))
print("Mean:", np.mean(arr1))

