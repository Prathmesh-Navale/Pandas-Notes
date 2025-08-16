import pandas as pd
#oprations using iloc function on dataframe
data={'A':[1,2,3],
    'B':['a','b','c']}
df=pd.DataFrame(data,index=['x','y','z'])
print(df)

#Accessing using integer possitions
print("Accessing using integer possition")
print(df.iloc[0])

#Slicing using integer possition
print("Slicing using integer possition")
print(df.iloc[:,1:2])

#Boolean indexing using integer position
print("Boolean indexing using integer position")
print(df.iloc[(df['A']>1).values])


#Assigning new values using integer positon
print("Assigning new values using integer position")
df.iloc[0,0]=10
print(df)


