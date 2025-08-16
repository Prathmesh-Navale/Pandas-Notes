import pandas as pd
#opration by using loc function on dataframe
#plain text
data={'A':[1,2,3],
      'B':['a','b','c']}

df=pd.DataFrame(data,index=['x','y','z'])
print(df)

#accessing rows and column using labels
print("Accessing rowa and column using labels")
print(df.loc['x']) #accessing using rows
print(df.loc[ :,'A']) #accessing using column
print(df.loc['y':,:'B']) #accessing using both rows and column



#slicing using labels
print("Slicing using label")
print(df.loc['x':'y'])


#boolean indexing using labels
print("Boolean indexing using labels")
print(df.loc[df['A']>1])


# Assigning new values using labels 
print("Assigning new values using labels")
df.loc['x','A']=10
print(df)