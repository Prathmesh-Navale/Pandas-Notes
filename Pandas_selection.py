import pandas as pd
data={"A":[1,2,3,4],
      "B":["a","b","c","d"]}
df=pd.DataFrame(data)
# Selecting columns where any value is equal to 'c'
filter_col_any=df.loc[:,df.eq('c').any()]
print(filter_col_any)