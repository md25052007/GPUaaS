
class Car:
    def __init__(self,name="Xyz",color="Red"):
        self.name=name
        self.color=color
    


import numpy as np

rng = np.random.default_rng(15)
arr = rng.integers(0,11,size=5)
print(f"The array is {arr}")
mn = np.mean(arr)
print(f"The mean is {mn}")
mx = np.max(arr)
print(f"The max is {mx}")


import pandas as pd

ls = [{'name': 'e'},{'name': 'a'},{'name': 'b'},]
df = pd.DataFrame(ls)
sorted_df=df.sort_values(by='name')
filtered_df=sorted_df[sorted_df['name']>'a']
print(sorted_df)
print(filtered_df)
df.to_csv('df.csv',index=False)
